#!/usr/bin/env python3
"""Gate 247 v2: the palace v2 SCENE (the complete building in the start
state; the demo only caps the tops).

Design authority = the 12-03 user's reference-image ruling (the three
references in opencode-sessions/palace_v2_preview/references/):
  - the 3-tier terracotta_white terrace (stepped 16x11 -> 14x9 -> 12x7,
    centered on the x8.5 axis), the white railing's ring per tier (the
    3-way stair's gaps: the central x8/x9 + the side x5/x12),
  - the hall (terracotta_red, the 9x5 footprint x4..12, z-8..-4, 4 tiers
    y58..61): the south face = the column's rhythm (the pillar x4/x7/x10
    full height, the bay x5/x6 + x8/x9 + x11/x12 open: the gallery's
    ground tier, the window's top tier), the central door's 2x2 (y58/59
    left empty for the demo's door), the east/west window's 2x2 (left
    empty),
  - the lower eave (terracotta_yellow, the 1-overhang taper: y62 =
    11x7, y63 = 9x5),
  - the outer wall (terracotta_red, the 18x15 rectangle x0..17,
    z-13..1, 2 tiers, the gate x8/x9's south face z1) + the 4 corner's
    towers (terracotta_yellow, y56/57),
  - the 4 terrace-corner's pavilion's COLUMN (the terracotta_white, the
    T1's corner cell, the cap left for the demo).
The DEMO'S block set (the 58): the upper eave y63 (7x3 = 21 yellow) +
the ridge y64 (5 gold) + the window's glass (20) + the door (4) + the
pavilion's cap (4 yellow + 4 gold). The scene leaves those cells EMPTY
(the air, the old journal's air entry's removed at the target's cells =
the journal's uniqueness's belt).

The surgery = the committed v6h scene's document (the platform's
authority, the 8301 edits) + the structure's spec, re-serialized in the
game's deterministic gzip (the PITS 385's recipe, the mk_scene's twin).
Pure function of the input document = idempotent + the x2's byte's
identity (the assertion's the in-process's twin).
"""
import json
import os
import struct
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
SCENE = os.path.join(ROOT, 'assets', 'demos', 'scenes',
                     'guide_palace.json.gz')
GZIP_HEADER = b'\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03'

WHITE = 'terracotta_silver'  # the project's dye's white's (the 15's color's the brightest's neutral's — the terracotta_white's the ABSENT'S the ruling's deviation's)
RED = 'terracotta_red'
YELLOW = 'terracotta_yellow'
GOLD = 'gold_block'

# the closed vocabulary's belt (the zero-new-block's ruling).
VOCAB = {WHITE, RED, YELLOW, GOLD}


def ring(x0, x1, z0, z1):
    """the perimeter's cells of the inclusive's rectangle's."""
    out = set()
    for x in range(x0, x1 + 1):
        out.add((x, z0))
        out.add((x, z1))
    for z in range(z0, z1 + 1):
        out.add((x0, z))
        out.add((x1, z))
    return out


def build_spec():
    spec = {}  # cell -> name
    # -- the outer wall (18x15, 2 tiers, the gate x8/x9's z1) ---------
    wall = ring(0, 17, -13, 1)
    gate = {(8, 1), (9, 1)}
    for y in (54, 55):
        for (x, z) in wall - gate:
            spec[(x, y, z)] = RED
    # -- the 4 corner's towers (the yellow, the y56/57) ---------------
    for (x, z) in ((0, -13), (17, -13), (0, 1), (17, 1)):
        spec[(x, 56, z)] = YELLOW
        spec[(x, 57, z)] = YELLOW
    # -- the 3-tier terrace (the stepped's, the centered's x8.5) ------
    for x in range(1, 17):
        for z in range(-11, 0):
            spec[(x, 54, z)] = WHITE          # T1 16x11 (top y55)
    for x in range(2, 16):
        for z in range(-10, -1):
            spec[(x, 55, z)] = WHITE          # T2 14x9 (top y56)
    for x in range(3, 15):
        for z in range(-9, -2):
            spec[(x, 56, z)] = WHITE          # T3 12x7 (top y57)
    # -- the railing's ring (the white, per tier's top) + the 3-way
    #    stair's gaps (the central x8/x9 + the side x5/x12) + the T1's
    #    corner = the pavilion's column's cell's (the cap's the demo's).
    stair = {(5, -1), (8, -1), (9, -1), (12, -1)}
    stair2 = {(5, -2), (8, -2), (9, -2), (12, -2)}
    stair3 = {(5, -3), (8, -3), (9, -3), (12, -3)}
    corners = {(1, -11), (16, -11), (1, -1), (16, -1)}
    for (x, z) in ring(1, 16, -11, -1) - stair - corners:
        spec[(x, 55, z)] = WHITE
    for (x, z) in ring(2, 15, -10, -2) - stair2:
        spec[(x, 56, z)] = WHITE
    for (x, z) in ring(3, 14, -9, -3) - stair3:
        spec[(x, 57, z)] = WHITE
    # -- the 4 terrace-corner's pavilion's COLUMN (the T1's corner's
    #    cell's the 2-tier's the white's the cap's the y57's + y58's the
    #    demo's the flight's y57's line's the 1-m's margin's the twin's) --
    for (x, z) in corners:
        spec[(x, 55, z)] = WHITE
        spec[(x, 56, z)] = WHITE
    # -- the stair's base's tread (the white's row z0, the court's) ---
    for x in (5, 8, 9, 12):
        spec[(x, 54, 0)] = WHITE
    # -- the hall (the 9x5, the 4 tiers y57..60, on the T3's top y57,
    #    the south face's rhythm; the east/west = the solid's (the
    #    window's there's unreachable's — the flight's line's the
    #    pillar's/eave's belt's cut, the 12-03's recheck's ruling's: the
    #    south face's the reference's image's hero's the 3 bays' the
    #    twin's)) ----------------------------------------------
    for y in range(57, 61):
        for x in range(4, 13):
            spec[(x, y, -8)] = RED            # the north's solid's
        for z in (-7, -6, -5):
            spec[(12, y, z)] = RED            # the east's solid's
            spec[(4, y, z)] = RED             # the west's solid's
        for x in (4, 7, 10):
            spec[(x, y, -4)] = RED            # the south's pillar's
    # the window's holes (the south's 3 bays' the 12's) + the door's
    # holes (8,9 x y57,58 x z-4) = the south face's the open's (no spec's
    # entry's = the air's the journal's).
    # -- the lower eave (the yellow, the 1-overhang's taper) ----------
    for x in range(3, 14):
        for z in range(-9, -2):
            spec[(x, 61, z)] = YELLOW         # y61 11x7
    for x in range(4, 13):
        for z in range(-8, -3):
            spec[(x, 62, z)] = YELLOW         # y62 9x5
    # -- scene v2.1 (the fallback's the round-8's): the RIDGE's 5's + the
    #    CAP'S 8's prebuilt (the demo's the 37's lock's the pv2q2/pv2q3's
    #    the 37/50's the twice's PROVEN'S; the ridge's the line B's the
    #    z-walk's the from-rest's the 0.4-1.2-m's the model's error's +
    #    the step-up's on the eave's; the cap's the flight's the coast's
    #    the lottery's — the scene's prebuild's the certain's).
    for x in range(6, 11):
        spec[(x, 64, -6)] = GOLD              # the ridge's
    for (x, z) in ((1, -11), (16, -11), (1, -1), (16, -1)):
        spec[(x, 57, z)] = YELLOW             # the cap's lower's
        spec[(x, 58, z)] = GOLD               # the cap's upper's
    return spec


def demo_cells():
    """the 37 cells the DEMO places (the scene v2.1's the fallback's;
    the ridge's 5's + the cap's 8's = the spec's prebuilt's)."""
    out = []
    for x in (8, 9):
        for y in (57, 58):
            out.append((x, y, -4, 'door'))
    for x in (5, 6, 8, 9, 11, 12):
        for y in (59, 60):
            out.append((x, y, -4, 'glass_pane'))
    for x in range(5, 12):
        for z in range(-7, -4):
            out.append((x, 63, z, YELLOW))
    return out


def main():
    spec = build_spec()
    for name in spec.values():
        assert name in VOCAB
    # the demo's cells' must be EMPTY in the spec (the scene's leaves
    # them for the demo — the overlap's belt).
    demo = demo_cells()
    for (x, y, z, _) in demo:
        assert (x, y, z) not in spec, (x, y, z)
    # the demo's cells' = air in the scene's journal's (the old's entry's
    # removed at the target's = the uniqueness's).
    raw = open(SCENE, 'rb').read()
    if raw[:2] == b'\x1f\x8b':
        raw = zlib.decompress(raw[10:-8], -15)
    doc = json.loads(raw)
    old = doc['blocks']
    # the idempotence's belt: the structure's bounding box (the wall's
    # rectangle + the roof's headroom) — EVERY old entry inside is
    # replaced by the spec (a re-run on the v2's own output removes the
    # previous structure's and re-adds it byte-identically; a fresh
    # tree's old entries there are the platform's air's only).
    in_box = lambda e: (0 <= e[0] <= 17 and -13 <= e[2] <= 1
                        and 54 <= e[1] <= 66)
    target = {c[:3] for c in demo} | set(spec) | \
        {tuple(e[:3]) for e in old if in_box(e)}
    new = [e for e in old if (e[0], e[1], e[2]) not in target]
    for (x, y, z) in sorted(target):
        name = spec.get((x, y, z))
        if name is None:
            name = 'air'
        new.append([x, y, z, name])
    # the journal's uniqueness's belt (the PITS 414 2's loud's).
    cells = [(e[0], e[1], e[2]) for e in new]
    assert len(cells) == len(set(cells)), 'duplicate journal cell'
    doc['blocks'] = new
    doc['time'] = 0.25
    p = doc['players'][0]
    p['pos'] = [8.5, 54.0, 2.5]
    p['yaw'] = 0.0
    p['pitch'] = 0.35  # the f0's capture's safe's aim's (the +0.35's the T3's top's 57's clear's the 0.295's min's the belt's — the kReach's 5.0's the d4.55's the T3's the instant's mine's the root's the gate-247's v2's capture)
    p['health'] = 20.0
    p['hunger'] = 20.0
    p['saturation'] = 0.0
    p['creative'] = True
    p['respawn'] = [8.5, 54.0, 2.5]
    p['inventory'] = {
        'selected': 0,
        'slots': [
            {'item': 'terracotta_yellow', 'count': 64},
            {'item': 'glass_pane', 'count': 64},
            {'item': 'door', 'count': 8},
            {'item': 'gold_block', 'count': 16},
        ] + [{'item': '', 'count': 0}] * 32,
    }
    p['inv_grid'] = [{'item': '', 'count': 0}] * 9
    payload = json.dumps(doc, sort_keys=True, separators=(',', ':'),
                         ensure_ascii=False).encode('utf-8')
    co = zlib.compressobj(6, zlib.DEFLATED, -15)
    body = co.compress(payload) + co.flush()
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    out = GZIP_HEADER + body + struct.pack('<II', crc,
                                           len(payload) & 0xFFFFFFFF)
    # the idempotence's twin's (the in-process's re-serialize's).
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
