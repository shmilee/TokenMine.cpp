#!/usr/bin/env python3
"""Gate 249: the guide_materials v2 SCENE (the complete reference in the
start state; the demo only does the last part: mine the 7 specimens and
mount them on the wall).

The palace-v2's paradigm's (the gen_palace_v2_scene's the twin's):
the committed's OLD's guide_materials's scene's document's (the 30x26's
platform's x0..29's z-25..0's top y54's the 8580's edits's the authority's)
+ the structure's spec's re-serialized's the game's deterministic's
gzip's (the PITS 385's recipe's). Pure function of the input document =
idempotent + the x2's byte's identity.

THE LAYOUT'S (the 7 BEDS' the zigzag's 2 rows' the left-right's order's =
the wall's column's order's the 1-to-1's the readable's):
  bed 1 allium    ( 9, 54, -15)  the flower's (1-f's the tap's the FIRST's)
  bed 2 wood      (11, 54, -13)  the forest's
  bed 3 cactus    (13, 54, -15)  the desert's
  bed 4 snow      (15, 54, -13)  the taiga's
  bed 5 iron_ore  (17, 54, -15)  the ore's (the wooden pickaxe's the lesson's)
  bed 6 wool      (19, 54, -13)  the sheep's
  bed 7 glowstone (21, 54, -15)  the glow's
  the WALL'S (the stone_bricks' backdrop's x11..17's z-8's y54..56's + the
  7 display's slots' air's (x11..17, 55, -7)' in front of the north's face)
  the DEMO'S cells' (the 7 beds' + the 7 slots') = air entries in the
  journal's (the old's 33 specimens' + the old's trees' cleared in the
  box's the idempotence's belt).
"""
import json
import os
import struct
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
SCENE = os.path.join(ROOT, 'assets', 'demos', 'scenes',
                     'guide_materials.json.gz')
GZIP_HEADER = b'\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03'

BEDS = ((9, 'allium'), (11, 'wood'), (13, 'cactus'), (15, 'snow'),
        (17, 'iron_ore'), (19, 'wool'), (21, 'glowstone'))


def build_spec():
    spec = {}
    for (x, name) in BEDS:
        spec[(x, 54, -15 if x in (9, 13, 17, 21) else -13)] = name
    for x in range(11, 18):
        for y in (54, 55, 56):
            spec[(x, y, -8)] = 'stone_bricks'
    # scene v2.2: slot 5 (15,55,-7) PRESET iron_ore block (the 12-04 user's
    # ruling (c) 合并案: iron_ore's drops's = iron_ingot's the material's the
    # no block's form's the survival's the mine→mount's the unreachable's the
    # spec's contradiction's the (a) empty's slot's / (b) hotbar's preset's
    # both REJECTED's → the wall's display's preset's = the 6 placed's +
    # the 1 preset's reference's the 7/7's the visual's complete's; the demo's
    # L5 = mine the bed's + the ingot's in hand's the display's the no place's).
    spec[(15, 55, -7)] = 'iron_ore'
    # scene v2.1.1: the WALK ZONE's explicit air's carve (the PITS new's —
    # the no-journal cell's = the WORLDGEN DEFAULT'S (the natural's 1-m's
    # bumps's the seed's 123456789's surface's the y54's) NOT air's: the
    # mm2c's the x leg's the blocked's at x10.7's (the body's max x's
    # 11.0's the (11,54,-12)'s the bump's) + the z leg's the z-8.3's row's
    # (the x6..9's the x16's the bump's) the invisible's the 1-m's walls's.
    # The carve's the walk's corridors's flat's the certain's (the beds'/
    # wall's cells's are in the spec's = the excluded's).)
    for x in range(3, 28):
        for z in range(-17, 0):
            for y in (54, 55, 56):
                if (x, y, z) not in spec:
                    spec[(x, y, z)] = 'air'
    return spec


def demo_cells():
    """the 7 slot cells the DEMO fills (the beds' are spec's solids —
    the demo's MINES them, it doesn't place them)."""
    return [(11 + i, 55, -7, name) for i, (_, name) in enumerate(BEDS)]


def main():
    raw = open(SCENE, 'rb').read()
    if raw[:2] == b'\x1f\x8b':
        raw = zlib.decompress(raw[10:-8], -15)
    doc = json.loads(raw)
    old = doc['blocks']
    # the idempotence's belt: the content's box (the old's specimens'/
    # trees' span's y54..60 — the platform's top's y53's is BELOW the
    # box's the untouched's) — EVERY old entry inside is replaced by
    # the spec or the demo's air's (a re-run on the v2's own output
    # removes the previous structure's and re-adds it byte-identically;
    # the fresh tree's old entries there are the air's + the old's
    # 33 specimens'/trees' = all cleared).
    in_box = lambda e: (2 <= e[0] <= 29 and -22 <= e[2] <= -2
                        and 54 <= e[1] <= 60)
    spec = build_spec()
    demo = {c[:3] for c in demo_cells()}
    target = set(spec) | demo | {tuple(e[:3]) for e in old if in_box(e)}
    new = [e for e in old if (e[0], e[1], e[2]) not in target]
    for (x, y, z) in sorted(target):
        name = spec.get((x, y, z))
        if name is None:
            name = 'air'
        new.append([x, y, z, name])
    cells = [(e[0], e[1], e[2]) for e in new]
    assert len(cells) == len(set(cells)), 'duplicate journal cell'
    doc['blocks'] = new
    doc['time'] = 0.25
    p = doc['players'][0]
    p['pos'] = [15.5, 54.0, -1.5]
    p['yaw'] = 0.0
    p['pitch'] = -0.1
    p['health'] = 20.0
    p['hunger'] = 20.0
    p['saturation'] = 0.0
    p['creative'] = False
    p['respawn'] = [15.5, 54.0, -1.5]
    p['inventory'] = {
        'selected': 0,
        'slots': [
            {'item': 'wooden_pickaxe', 'count': 1},
        ] + [{'item': '', 'count': 0}] * 35,
    }
    p['inv_grid'] = [{'item': '', 'count': 0}] * 9
    payload = json.dumps(doc, sort_keys=True, separators=(',', ':'),
                         ensure_ascii=False).encode('utf-8')
    co = zlib.compressobj(6, zlib.DEFLATED, -15)
    body = co.compress(payload) + co.flush()
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    out = GZIP_HEADER + body + struct.pack('<II', crc,
                                           len(payload) & 0xFFFFFFFF)
    co2 = zlib.compressobj(6, zlib.DEFLATED, -15)
    body2 = co2.compress(payload) + co2.flush()
    crc2 = zlib.crc32(payload) & 0xFFFFFFFF
    out2 = GZIP_HEADER + body2 + struct.pack('<II', crc2,
                                             len(payload) & 0xFFFFFFFF)
    assert out == out2
    with open(SCENE, 'wb') as f:
        f.write(out)
    import collections
    c = collections.Counter(e[3] for e in new if e[3] != 'air')
    print('scene v2: %d B (%d edits; structure %s; demo cells %d)'
          % (len(out), len(new), dict(c), len(demo)))


if __name__ == '__main__':
    sys.exit(main())
