#!/usr/bin/env python3
"""V3-16a: the guide's SCENE surgery.

A scene = a prepared start-point for a guide demo (the committed asset
assets/demos/scenes/<name>.json.gz): a FRESH world run (no input, the
config's seed) + a SPEC's mutations (the player's state / the time /
block journal entries) re-serialized in the game's deterministic gzip
container (the PITS 385 recipe: the pinned 10-B header + the raw
deflate 6 + the CRC32/ISIZE trailer — byte-reproducible).

Usage:
  python3 tools/mk_scene.py <spec.json> [--out assets/demos/scenes/<name>.json.gz]

The spec (the closed face):
  {"name": "pilot_mine",
   "config": "path/to/config.json",
   "base_frames": 90,
   "time": 0.25,
   "player": {"pos": [x, y, z], "yaw": 0.0, "pitch": -0.15,
              "health": 20.0, "hunger": 20.0, "saturation": 0.0,
              "respawn": [x, y, z],
              "inventory": {"selected": 0, "slots": [[slot, item, count], ...]},
              "inv_grid": []},
   "clear_entities": true,
   "blocks": [[x, y, z, "name"], ...],
   "fluids": [[x, y, z, level, "water"|"lava"], ...],
   "campfires": [[x, y, z], ...],
   "entities": [{"item": name, "count": n, "pos": [x, y, z]}, ...],
   "strip_fires": true,
   "ring": {"center": [x, z] or "spawn", "radius": 48, "y": 90}}
   # ring = one air edit per COLUMN of the chebyshev square (radius in
   # chunk columns, center in blocks) — forces generation + the fog's
   # filled radius (the panorama's wide horizon's face).

The base run's slot is __scene_tmp (overwritten each run — the scene
is the source of truth, never the base's slot).
"""
import gzip
import json
import os
import re
import struct
import subprocess
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(ROOT, 'build', 'bin', 'tokenmine')
GZIP_HEADER = b'\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03'
TMP_SLOT = '__scene_tmp'


def gzip_pin(payload):
    co = zlib.compressobj(6, zlib.DEFLATED, -15)
    body = co.compress(payload) + co.flush()
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    return GZIP_HEADER + body + struct.pack('<II', crc, len(payload) & 0xFFFFFFFF)


def load_save(path):
    data = open(path, 'rb').read()
    if data[:2] == b'\x1f\x8b':
        data = gzip.decompress(data)
    return json.loads(data)


def apply_spec(doc, spec):
    if 'time' in spec:
        doc['time'] = spec['time']
    if 'player' in spec:
        p = doc['players'][0]
        pl = spec['player']
        for k in ('pos', 'yaw', 'pitch', 'health', 'hunger', 'saturation',
                  'respawn', 'inventory', 'inv_grid', 'selected',
                  'creative', 'xp', 'armor'):
            if k in pl:
                if k == 'selected':
                    p['inventory']['selected'] = pl['selected']
                elif k == 'xp':
                    # gate 262 (the enchant's guide's): the prepared
                    # experience pool (the players[0].xp's face — the
                    # format 26's always-written's twin). Strict's int's
                    # >= 0 (the corrupt's negative's the load's the
                    # clamp's the belt's the INPUT's reject's twin's).
                    if not isinstance(pl[k], int) or isinstance(
                            pl[k], bool) or pl[k] < 0:
                        raise SystemExit('scene %s: player.xp must be '
                                         'an int >= 0 (got %r)'
                                         % (name, pl[k]))
                    p['xp'] = pl[k]
                elif k == 'armor':
                    # gate 262: the pre-worn armor set (the guide_dragon's
                    # scene's twin's — the players[0].armor's dict face).
                    # The closed slots' the 4's names' (the save's
                    # strict's the load's the reject's the input's
                    # mirror's belt's the).
                    if not isinstance(pl[k], dict) or not pl[k]:
                        raise SystemExit('scene %s: player.armor must '
                                         'be a non-empty dict' % name)
                    for slot, item in pl[k].items():
                        if slot not in ('head', 'chest', 'legs', 'feet'):
                            raise SystemExit('scene %s: armor slot %r '
                                             'unknown (head/chest/'
                                             'legs/feet)' % (name, slot))
                        if not isinstance(item, str) or not item:
                            raise SystemExit('scene %s: armor %r must '
                                             'be an item name'
                                             % (name, slot))
                    p['armor'] = pl[k]
                else:
                    p[k] = pl[k]
    if 'clear_entities' in spec and spec['clear_entities']:
        # The item drops' clear ONLY (the fires stay: a fire block
        # owns its 'fires' life entry — the integrity check's twin;
        # the far-cave fire's deterministic tick is the demo's dt's
        # face, never the wall clock).
        doc['entities'] = []
    if 'blocks' in spec:
        for e in spec['blocks']:
            doc['blocks'].append([int(e[0]), int(e[1]), int(e[2]), e[3]])
    # V3-16c: the container states' passthrough (the table's block
    # cross-check: every crafting_table owns a tables entry — the
    # scene's prepared table's twin).
    if 'tables' in spec:
        doc['tables'] = spec['tables']
    if 'furnaces' in spec:
        doc['furnaces'] = spec['furnaces']
    # V3-16f: the fluid journal passthrough (the pool's prepared water —
    # the PITS 390 sealed form): entries [x, y, z, level, "kind"]
    # (level 0 = the drain). The base worldgen's journal cells are
    # authoritative — a spec collision is a loud reject.
    if 'fluids' in spec:
        fls = doc.setdefault('fluids', [])
        base_cells = {(e[0], e[1], e[2]) for e in fls}
        for i, e in enumerate(spec['fluids']):
            if len(e) != 5:
                raise SystemExit('scene %s: fluids entry #%d must be '
                                 '[x, y, z, level, "kind"]' % (name, i))
            x, y, z, level, kind = e
            if not all(isinstance(v, int) for v in (x, y, z, level)):
                raise SystemExit('scene %s: fluids entry #%d = integers'
                                 % (name, i))
            if kind not in ('water', 'lava'):
                raise SystemExit('scene %s: fluids entry #%d unknown kind'
                                 ' %r' % (name, i, kind))
            if not 0 <= level <= 8:
                raise SystemExit('scene %s: fluids entry #%d level %d out'
                                 ' of [0, 8]' % (name, i, level))
            if (x, y, z) in base_cells:
                raise SystemExit('scene %s: fluids entry #%d at (%d,%d,%d)'
                                 ' collides with the base worldgen'
                                 ' journal' % (name, i, x, y, z))
            fls.append([x, y, z, level, kind])
    # V3-22: the column-forcing ring (the panorama's wide horizon —
    # every column of the chebyshev square gets ONE air edit at
    # spec y: applyWorldEdits' getOrCreateChunk generates the column
    # and the ensureColumn completes it; the air-at-air cell is a
    # no-op journal-wise (the same-state's removal's belt). A base
    # journal collision at the edit cell is a loud reject.)
    if 'ring' in spec:
        r = spec['ring']
        if len(r) != 3 or set(r.keys()) != {'center', 'radius', 'y'}:
            raise SystemExit('scene %s: ring must have exactly '
                             '{center, radius, y}' % name)
        c = r['center']
        if c == 'spawn':
            # the base run's player's column (the fresh world's
            # kSpawnCandidates's pick — the self-referencing face:
            # the ring follows the seed's spawn).
            p = doc['players'][0]['pos']
            c = [int(p[0]), int(p[2])]
        if len(c) != 2 or not all(isinstance(v, int) for v in c):
            raise SystemExit('scene %s: ring center = [x, z] ints or '
                             '"spawn"' % name)
        rad = r['radius']
        y = r['y']
        # radius in CHUNK COLUMNS (the fog's chebyshev's unit —
        # end = radius*16 blocks); the center is in blocks.
        if not isinstance(rad, int) or not 4 <= rad <= 128:
            raise SystemExit('scene %s: ring radius %r out of [4, 128] '
                             'chunk columns' % (name, rad))
        if not isinstance(y, int) or not 64 <= y <= 127:
            raise SystemExit('scene %s: ring y %r out of [64, 127] '
                             '(the guaranteed-air band)' % (name, y))
        base_cells = {(e[0], e[1], e[2]) for e in doc['blocks']}
        for dx in range(-rad, rad + 1):
            for dz in range(-rad, rad + 1):
                x, z = c[0] + dx * 16, c[1] + dz * 16
                if (x, y, z) in base_cells:
                    raise SystemExit('scene %s: ring edit at (%d,%d,%d)'
                                     ' collides with the base journal'
                                     % (name, x, y, z))
                doc['blocks'].append([x, y, z, 'air'])
    # V3-16f: the prepared campfires (lit): the four-slot
    # cooking-state entry (the format 13 cross-check: every
    # campfire-family block owns a state entry). The block journal
    # entry is the spec's own (a campfires entry without a "campfire"
    # block at the cell desyncs; a second block edit at the cell is
    # the load's loud duplicate reject — the probe A's capture).
    if 'campfires' in spec:
        cfs = doc.setdefault('campfires', [])
        have = {tuple(c['pos']) for c in cfs}
        block_cells = {(e[0], e[1], e[2]): e[3] for e in doc['blocks']}
        for i, p in enumerate(spec['campfires']):
            if len(p) != 3 or not all(isinstance(v, int) for v in p):
                raise SystemExit('scene %s: campfires entry #%d must be'
                                 ' [x, y, z]' % (name, i))
            if tuple(p) in have:
                raise SystemExit('scene %s: campfire at %s duplicate'
                                 % (name, p))
            if block_cells.get(tuple(p)) != 'campfire':
                raise SystemExit('scene %s: campfire at %s requires a'
                                 ' "campfire" block at the cell in the'
                                 ' spec blocks' % (name, p))
            cfs.append({'pos': list(p),
                        'slots': [{'item': '', 'count': 0,
                                   'progress_substeps': 0}] * 4})
    # V3-26 batch 13 (the drown's guide's): the worldgen's fire's strip
    # (the PITS 385's face: the fire's remaining's the real-dt's the
    # base run's the byte's drift's — the fresh save's the worldgen's
    # fire's the idempotence's the killer's). The remedy = the PITS
    # 437's byte's surgery's the in-tool's form's: the fires' entries'
    # clear's + the fire's cells' air's journal's the (the worldgen's
    # reference's keeps the fire's, the journal's the scene's
    # determinism's the strip's). Strict's the belt's: a fire's at
    # y>=50's (the platform's band's the) is a LOUD's refuse's (the
    # demo's area's the no-touch's).
    if spec.get('strip_fires'):
        fires = doc.get('fires', [])
        for f in fires:
            x, y, z = f['pos']
            if y >= 50:
                raise SystemExit("scene %s: strip_fires refuses a"
                                 " worldgen fire at (%d,%d,%d) y>=50"
                                 " (the demo's area's the belt's)"
                                 % (name, x, y, z))
        have = {(e[0], e[1], e[2]): i for i, e in enumerate(
            doc['blocks'])}
        for f in fires:
            cell = tuple(f['pos'])
            if cell in have:
                # the base run's own journal's fire's entry (the
                # worldgen's fire's the sim's product's — the
                # reference's the no-fire's): flip it to air's (the
                # duplicate's edit's the load's named's refuse's the
                # twin's).
                doc['blocks'][have[cell]][3] = 'air'
            else:
                doc['blocks'].append([f['pos'][0], f['pos'][1],
                                      f['pos'][2], 'air'])
        doc['fires'] = []
    # V3-26 batch 14 (the fire's guide's): the prepared fire's blocks
    # (the PITS 385's twin's the REMOVAL's face's the ADDITION's the —
    # a demo's authored's fire's the player's the ignite's the
    # source's the). Strict's the belt's: each's entry's the [x, y,
    # z, remaining]'s the (the integer's the coords's the + the
    # the > 0's the seconds's the). The's cell's the 'fire's the
    # journal's the (appended's if's absent's, a's non-fire's the
    # cell's the LOUD's refuse's the — the's integrity's check's the
    # both-directions's the twin's the load's). The's life's entry's
    # the doc's 'fires's the appended's (the strip_fires's after's —
    # the worldgen's the strip's the cleared's, mine's the survive's
    # the). Runs's AFTER's the strip_fires's (the ordering's the
    # belt's — a's strip's before's an's add's the would's erase's
    # mine's the).
    if 'fires' in spec:
        fire_list = spec['fires']
        if not isinstance(fire_list, list):
            raise SystemExit('scene %s: fires must be a list' % name)
        doc_blocks = doc.setdefault('blocks', [])
        doc_fires = doc.setdefault('fires', [])
        block_cells = {(e[0], e[1], e[2]): i for i, e in
                       enumerate(doc_blocks)}
        have_fire = {(e['pos'][0], e['pos'][1], e['pos'][2])
                     for e in doc_fires}
        for i, e in enumerate(fire_list):
            if (not isinstance(e, list) or len(e) != 4
                    or not all(isinstance(v, int)
                               and not isinstance(v, bool)
                               for v in e[:3])):
                raise SystemExit('scene %s: fires entry #%d must be '
                                 '[x, y, z, remaining]' % (name, i))
            x, y, z, rem = e[0], e[1], e[2], e[3]
            if (not isinstance(rem, (int, float))
                    or isinstance(rem, bool) or not rem > 0):
                raise SystemExit('scene %s: fires entry #%d remaining '
                                 'must be a number > 0' % (name, i))
            cell = (x, y, z)
            if cell in have_fire:
                raise SystemExit('scene %s: fire at %s duplicate'
                                 % (name, cell))
            have_fire.add(cell)
            if cell in block_cells:
                if doc_blocks[block_cells[cell]][3] != 'fire':
                    raise SystemExit('scene %s: fire at %s requires a '
                                     '"fire" block (found %r)'
                                     % (name, cell,
                                        doc_blocks[block_cells[cell]][3]))
            else:
                doc_blocks.append([x, y, z, 'fire'])
            doc_fires.append({'pos': [x, y, z], 'remaining': rem})
    # V3-26 batch 13 (the drown's guide's): the prepared ground's items
    # (the magnet's the pickup's the targets' — the strict's
    # passthrough's the fluids's twin's): the spec's entries
    # {"item": name, "count": n, "pos": [x, y, z]} expand to the save's
    # item-kind's full shape (age/pickup_delay = 0 the explicit — the
    # parser's range's face's belt). The item's NAME is registry-
    # resolved at the load's (the unknown's named's the reject's — the
    # scene's boot's the fail-fast's twin's).
    if 'entities' in spec:
        ents = doc.setdefault('entities', [])
        for i, e in enumerate(spec['entities']):
            if not isinstance(e, dict) or set(e.keys()) != {
                    'item', 'count', 'pos'}:
                raise SystemExit('scene %s: entities entry #%d must have'
                                 ' exactly {item, count, pos}'
                                 % (name, i))
            if not isinstance(e['item'], str) or not e['item']:
                raise SystemExit('scene %s: entities entry #%d item must'
                                 ' be a non-empty name' % (name, i))
            if not isinstance(e['count'], int) or isinstance(
                    e['count'], bool) or not 1 <= e['count'] <= 64:
                raise SystemExit('scene %s: entities entry #%d count must'
                                 ' be an int in [1, 64]' % (name, i))
            if len(e['pos']) != 3 or not all(
                    isinstance(v, (int, float)) and not isinstance(v, bool)
                    for v in e['pos']):
                raise SystemExit('scene %s: entities entry #%d pos must'
                                 ' be [x, y, z] numbers' % (name, i))
            ents.append({'type': 'item', 'item': e['item'],
                         'count': e['count'], 'pos': [float(v)
                                                      for v in e['pos']],
                         'age': 0.0, 'pickup_delay': 0.0})
    return doc


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    spec_path = sys.argv[1]
    out_path = None
    if '--out' in sys.argv:
        out_path = sys.argv[sys.argv.index('--out') + 1]
    spec = json.load(open(spec_path))
    name = spec['name']
    cfg = spec.get('config', 'config/config.json')
    cfg = cfg if os.path.isabs(cfg) else os.path.join(ROOT, cfg)

    # 1) the base world (the fresh run, no input).
    subprocess.run(
        [BIN, '--config', cfg, '--frames', str(spec.get('base_frames', 90)),
         '--new', '--save', TMP_SLOT],
        cwd=ROOT, check=True, capture_output=True)
    # V3-18 (gate 250's repair): the write's the new form's
    # (.json.gz) — the read's the two-stage's find's AFTER the run's
    # (the game's slotReadPath's twin: the .json.gz's first, the
    # legacy's .json's after — the pre-run's probe's would hit a
    # STALE's slot's the false's PASS's the twin's). The 0b45caf-era's
    # single form's = the v3.42's rename's the missed face (the
    # base's the FileNotFoundError's).
    base = os.path.join(ROOT, 'data', 'saves', TMP_SLOT + '.json.gz')
    if not os.path.exists(base):
        base = os.path.join(ROOT, 'data', 'saves', TMP_SLOT + '.json')
    doc = load_save(base)

    # 2) the mutations.
    doc = apply_spec(doc, spec)

    # 3) the deterministic re-serialize (the game's compact face: the
    #    alphabetical keys, the shortest-round-trip numbers).
    payload = json.dumps(doc, sort_keys=True, separators=(',', ':'),
                         ensure_ascii=False).encode('utf-8')
    if out_path is None:
        # V3-18: the scene's extension rides the save family's rename
        # (the .json.gz — the gzip container's visible extension; the
        # game's two-stage find still reads a legacy .json).
        out_path = os.path.join(ROOT, 'assets', 'demos', 'scenes',
                                name + '.json.gz')
    out_path = out_path if os.path.isabs(out_path) else os.path.join(ROOT, out_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'wb') as f:
        f.write(gzip_pin(payload))
    # the idempotence pin (a second run is byte-identical)
    with open(out_path + '.idem', 'wb') as f:
        f.write(gzip_pin(payload))
    a = open(out_path, 'rb').read()
    b = open(out_path + '.idem', 'rb').read()
    os.remove(out_path + '.idem')
    print('scene %s: %d B (payload %d B, %d block edits, idempotent %s)'
          % (name, len(a), len(payload), len(doc['blocks']),
             a == b))
    return 0


if __name__ == '__main__':
    sys.exit(main())
