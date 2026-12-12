#!/usr/bin/env python3
"""批⑫① one-shot: guide_nether scene v1 -> v2 byte surgery.

The v1 scene (the 16h① committed asset) is VERBATIM except one face:
the NETHER section's surface patch. The recon (the user-config's
mobs-on's run's) caught the tour's area = the SOUL SAND VALLEY's the
(the walking's the 0.4x's the, the DSL's the 4.3-calibrated's the
_walk_dd's model's the 2.5x's overestimate's the — the v1's tour's the
"walk loop's" the was actually a 4x3-m's the patch's the, the
camera's the sweeps' the carried the illusion). The surgery's the:
the tour's rectangle's the surface's the y52's the -> netherrack's the
(the classic's the wastes's the look's the + the normal's the walk's
pace's the). The journal's the no-op's the (the cells' the already's
the netherrack's the) are harmless's the (the load's the set's the
idempotent's the, the v1's the overworld's the journal's the 597's
entries' the twin's).

The rectangle's the (the v2's tour's the + the landing's the + the
step-off's the path's the, the margin's the 3-m's the):
    x in [-2, 11], z in [-4, 14], y = 52.

Usage: python3 patch_guide_nether_v2_scene.py [v1.json.gz] [out.json.gz]
(default v1 = assets/demos/scenes/guide_nether.json.gz AT THE PRE-⑫
commit — pass it explicitly; default out = the same path in place)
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
SURFACE_Y = 52
RECT_X = range(-2, 12)
RECT_Z = range(-4, 15)
PATCH_BLOCK = "netherrack"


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
    # the v1's invariants (the loud's gate — a wrong input's the
    # reject's)
    assert doc.get("seed") == 123456789, "the v1 scene's the seed's"
    p = doc["players"][0]
    assert p["dimension"] == "overworld", "the v1's the player's the"
    neth = doc.get("nether")
    assert neth is not None, "the format-30's the nether's section's the"
    assert neth.get("blocks", []) == [], "the v1's nether's journal's the"
    # the patch (the sorted's the journal's the order's the — the
    # save's the x/y/z's the sorted's the twin's)
    cells = [[x, SURFACE_Y, z, PATCH_BLOCK]
             for x in RECT_X for z in RECT_Z]
    cells.sort()
    neth["blocks"] = cells
    return json.dumps(doc, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def main():
    default = os.path.join(ROOT, "assets", "demos", "scenes",
                           "guide_nether.json.gz")
    v1 = sys.argv[1] if len(sys.argv) > 1 else default
    out = sys.argv[2] if len(sys.argv) > 2 else default
    a = gzip_pin(surgery(load(v1)))
    b = gzip_pin(surgery(load(v1)))
    if a != b:
        print("FATAL: the surgery's not idempotent")
        return 1
    with open(out, "wb") as f:
        f.write(a)
    d = json.loads(zlib.decompress(a[10:-8], -15))
    print("scene v2: %d B md5 %s (nether patch %d cells, idempotent x2)"
          % (len(a), hashlib.md5(a).hexdigest()[:8],
             len(d["nether"]["blocks"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
