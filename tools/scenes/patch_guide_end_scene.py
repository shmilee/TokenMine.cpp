#!/usr/bin/env python3
"""gate 256 (v3.53.0 12-13): guide_end scene = guide_dragon byte surgery.

The dimension chapter's 3rd demo (the END PORTAL's the build's the + the
travel's the + the return's the) reuses the v1 guide_dragon scene's the
OVERWORLD'S SEGMENT'S the VERBATIM'S THE (the 12x12's the platform's the
x0..11's the z0..11's the top's the y54's the, the 5x5's the frame's the
ring's the 12's the un-eyed's the, the spawn's the (2.5,54,2.5)'s the,
time 0.25's the, seed 123456789's the) and ONLY the inventory's the
DIFFERS'S THE: h1..h5 are CLEARED (the ender_pearl's the + the
netherite's the armor's the 4's the pieces' the — the ③'s the demo's the
NEVER'S THE consumes' the them's the, the walk's the 40-m's the the
tour's the replaces' the the pearl's the throw's the, the mobs' the
false's the pin's the makes' the the armor's the pointless' the) leaving
h0 = ender_eye x12 (the build's the material's the, the prepared-start's
the twin's the, the frame's the survival's the unobtainable's the = the
scene's the pre-placed's the).

Everything else is VERBATIM the guide_dragon scene (the platform's the
journal's the 595's the cells' the, the lava's the pocket's the fires'
the 4's the y35's the, the nether/end's the segments' the empty's the,
the player's the pose's the).

Usage: python3 patch_guide_end_scene.py [base.json.gz] [out.json.gz]
(default base = assets/demos/scenes/guide_dragon.json.gz committed;
default out = assets/demos/scenes/guide_end.json.gz in place)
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

# the v1's frame's the 12 ring's cells (the 5x5's the boundary's the
# x[4,8]'s the z[4,8]'s the MINUS the 4 corners' the = the gaps' the)
FRAME_CELLS = sorted([
    [4, 54, 5], [4, 54, 6], [4, 54, 7],
    [5, 54, 4], [5, 54, 8],
    [6, 54, 4], [6, 54, 8],
    [7, 54, 4], [7, 54, 8],
    [8, 54, 5], [8, 54, 6], [8, 54, 7],
])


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
    # the v1's invariants (the loud's gate — a wrong input's the reject)
    assert doc.get("seed") == 123456789, "the v1 scene's the seed's"
    assert doc.get("time") == 0.25, "the v1 scene's the time's"
    assert doc.get("format") == 33, "the v1 scene's the format's"
    p = doc["players"][0]
    assert p["dimension"] == "overworld", "the v1's the player's dim's"
    assert p["pos"] == [2.5, 54, 2.5], "the v1's the player's pos's"
    assert p["yaw"] == 0.0 and p["pitch"] == -0.1, \
        "the v1's the player's pose's"
    blocks = doc["blocks"]
    assert len(blocks) == 595, "the v1's the journal's the 595's"
    frames = sorted([b[:3] for b in blocks
                     if b[-1] == "end_portal_frame"])
    assert frames == FRAME_CELLS, \
        "the v1's the 12 un-eyed's frame's cells' the"
    inv = p["inventory"]
    assert inv["selected"] == 0
    assert inv["slots"][0] == {"count": 12, "item": "ender_eye"}, \
        "the v1's the eyes' h0's"
    assert inv["slots"][1] == {"count": 1, "item": "ender_pearl"}, \
        "the v1's the pearl's h1's"
    assert [inv["slots"][i]["item"] for i in (2, 3, 4, 5)] == \
        ["netherite_helmet", "netherite_chestplate", "netherite_leggings",
         "netherite_boots"], "the v1's the armor's h2..h5's"
    assert all(inv["slots"][i] == {"count": 0, "item": ""}
               for i in range(6, 36)), "the v1's the h6+ empty's"
    assert len(doc.get("nether", {}).get("blocks", [])) == 0
    assert len(doc.get("end", {}).get("blocks", [])) == 0
    # the patch: clear h1..h5 (the ③'s the inventory's the = the eyes'
    # the ONLY'S THE)
    for i in range(1, 6):
        inv["slots"][i] = {"count": 0, "item": ""}
    return json.dumps(doc, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def main():
    default_base = os.path.join(ROOT, "assets", "demos", "scenes",
                                "guide_dragon.json.gz")
    default_out = os.path.join(ROOT, "assets", "demos", "scenes",
                               "guide_end.json.gz")
    base = sys.argv[1] if len(sys.argv) > 1 else default_base
    out = sys.argv[2] if len(sys.argv) > 2 else default_out
    a = gzip_pin(surgery(load(base)))
    b = gzip_pin(surgery(load(base)))
    if a != b:
        print("FATAL: the surgery's not idempotent")
        return 1
    with open(out, "wb") as f:
        f.write(a)
    d = json.loads(zlib.decompress(a[10:-8], -15))
    p = d["players"][0]
    n_items = sum(1 for s in p["inventory"]["slots"] if s["count"] > 0)
    n_frames = len([x for x in d["blocks"]
                    if x[-1] == "end_portal_frame"])
    print("scene guide_end: %d B md5 %s (journal %d, frames %d, "
          "inventory slots %d, idempotent x2)"
          % (len(a), hashlib.md5(a).hexdigest()[:8], len(d["blocks"]),
             n_frames, n_items))
    return 0


if __name__ == "__main__":
    sys.exit(main())
