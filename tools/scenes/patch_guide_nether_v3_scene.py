#!/usr/bin/env python3
"""gate 255 (v3.53.0 12-13): guide_nether scene v2 -> v3 byte surgery.

The user's 12-13 field report: "the portal's BUILD is not shown" — the v2
scene pre-placed the 4x5 obsidian frame (14 ring cells) and the demo only
ignited + traveled. v3 = the demo BUILDS the frame by hand:

  - the 14 obsidian journal entries are REMOVED (the frame starts as air;
    the player places all 14 from the h1 stack)
  - the inventory's h1 = obsidian x14 (the build's material — the
    prepared-start's the materials v2's the scene-reference's twin)
  - +4 DIRT SCAFFOLD blocks pre-placed (the 2-high columns flanking the
    frame: (3,54/-4),(3,55/-4) west + (8,54/-4),(8,55/-4) east, on the
    platform top y54): the physics root — the frame's y58 cap row needs
    the eye ABOVE y58 (a top-face hit enters the support through the
    plane from above; side faces of the 1-wide pillar columns are
    intercepted by the growing pillar itself), and the engine's jump
    (v0 8.5 b/s, g 32 -> the ~1.129-m's apex) from the 1-high bottom-row
    perch (feet 55, the eye 56.62's peak's 57.75) falls 0.25 short of
    the y58 plane. The 2-high dirt perch (feet 56, the peak's eye
    58.75) clears it with 0.75 margin; the demo MINES the 4 dirt back
    (the bare-hand's 0.75-s's the, the "收回高台"'s beat) so the final
    world = the clean 14-cell frame (the journal's net's +14 obsidian
    + 4 dirt->air's edits).

Everything else is VERBATIM the v2 scene (seed 123456789 / time 0.25 /
SURVIVAL / the 12x11 platform / the nether 266-cell surface patch /
the player pose).

Usage: python3 patch_guide_nether_v3_scene.py [v2.json.gz] [out.json.gz]
(default v2 = assets/demos/scenes/guide_nether.json.gz committed;
default out = the same path in place)
"""
import gzip
import hashlib
import json
import os
import struct
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
GZIP_HEADER = b"\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03"

# the v2's frame's the 14 ring's cells (the plane's z-4's, the x[4,7]'s
# the y[54,58]'s): removed from the journal in v3 (the player places
# them)
FRAME_CELLS = [
    [4, 54, -4], [5, 54, -4], [6, 54, -4], [7, 54, -4],
    [4, 55, -4], [4, 56, -4], [4, 57, -4], [4, 58, -4],
    [7, 55, -4], [7, 56, -4], [7, 57, -4], [7, 58, -4],
    [5, 58, -4], [6, 58, -4],
]
# the DIRT scaffold's the 2-high's columns (the build's the perch's):
# west (3, y54/y55, -4) + east (8, y54/y55, -4) on the platform top
SCAFFOLD_CELLS = [[3, 54, -4, "dirt"], [3, 55, -4, "dirt"],
                  [8, 54, -4, "dirt"], [8, 55, -4, "dirt"]]
OBSIDIAN_STACK = 14


def gzip_pin(payload):
    co = zlib.compressobj(6, zlib.DEFLATED, -15, 8)
    body = co.compress(payload) + co.flush()
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    return GZIP_HEADER + body + struct.pack("<II", crc, len(payload)
                                            & 0xFFFFFFFF)


def load(path):
    raw = open(path, "rb").read()
    data = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
    return json.loads(data)


def surgery(doc):
    # the v2's invariants (the loud's gate — a wrong input's the reject)
    assert doc.get("seed") == 123456789, "the v2 scene's the seed's"
    p = doc["players"][0]
    assert p["dimension"] == "overworld", "the v2's the player's"
    assert p["pos"] == [5.5, 54, -2.0], "the v2's the player's pose's"
    blocks = doc["blocks"]
    obs = sorted([b for b in blocks if len(b) == 4 and b[3] == "obsidian"])
    assert obs == sorted([[c[0], c[1], c[2], "obsidian"]
                          for c in FRAME_CELLS]), \
        "the v2's the 14 obsidian ring's (the frame's the cells' the)"
    inv = p["inventory"]
    assert inv["selected"] == 0 and \
        inv["slots"][0] == {"count": 1, "item": "flint_and_steel"}, \
        "the v2's the flint's h0's"
    assert all(s["count"] == 0 for s in inv["slots"][1:]), \
        "the v2's the h1+ empty's"
    # the patch
    doc["blocks"] = sorted(
        [b for b in blocks if not (len(b) == 4 and b[3] == "obsidian")] +
        SCAFFOLD_CELLS)
    inv["slots"][1] = {"count": OBSIDIAN_STACK, "item": "obsidian"}
    return json.dumps(doc, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def main():
    default = os.path.join(ROOT, "assets", "demos", "scenes",
                           "guide_nether.json.gz")
    v2 = sys.argv[1] if len(sys.argv) > 1 else default
    out = sys.argv[2] if len(sys.argv) > 2 else default
    a = gzip_pin(surgery(load(v2)))
    b = gzip_pin(surgery(load(v2)))
    if a != b:
        print("FATAL: the surgery's not idempotent")
        return 1
    with open(out, "wb") as f:
        f.write(a)
    d = json.loads(zlib.decompress(a[10:-8], -15))
    n_obs = len([x for x in d["blocks"] if x[-1] == "obsidian"])
    n_dirt = len([x for x in d["blocks"] if x[-1] == "dirt"])
    print("scene v3: %d B md5 %s (obsidian %d, dirt %d, idempotent x2)"
          % (len(a), hashlib.md5(a).hexdigest()[:8], n_obs, n_dirt))
    return 0


if __name__ == "__main__":
    sys.exit(main())
