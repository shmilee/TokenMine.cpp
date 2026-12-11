#!/usr/bin/env python3
"""批⑪ one-shot: guide_night scene v1 -> v2 byte surgery (the committed
asset's the rebuild's chain — the 16g v1 scene's the seed-7's the spawn's
pin's the PRESERVE's: the frame-absolute roll's (the type's f(seed,
frame)'s) the scene's start time's / day_length's independent's the
twin's — the config-seed's the re-hunt's reject's: the 123456789's
first batch's the zombie/cow/SKELETON/zombie's).

The surgery's 4 faces:
  1) the inventory's full preset (the user's ruling): the bow's h0's
     (damage 0's) + the arrow's x4's h1's + the torch's x4's h2's —
     replacing the v1's craft inputs (planks/coal/flint/feather +
     backpack b4/b5)
  2) the prepared table (38,54,-2): the journal's air entry's REPLACE
     (no append — the duplicate block edits' named reject's twin) +
     the tables' entry
  3) the fires' remaining's PIN 3.0 (the real-dt noise's the
     idempotence's fix — PITS 385's scene asset's face)
  4) everything else VERBATIM (seed 7 / time 0.55 / P0 / platform)

Usage: python3 patch_guide_night_v2_scene.py [v1.json.gz] [out.json.gz]
(default v1 = assets/demos/scenes/guide_night.json.gz AT THE PRE-⑪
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
FIRE_REMAINING_PIN = 3.0
TABLE_CELL = (38, 54, -2)


def gzip_pin(payload):
    co = zlib.compressobj(6, zlib.DEFLATED, -15)
    body = co.compress(payload) + co.flush()
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    return GZIP_HEADER + body + struct.pack(
        "<II", crc, len(payload) & 0xFFFFFFFF)


def load(path):
    raw = open(path, "rb").read()
    data = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
    return json.loads(data)


def surgery(doc):
    # the v1's invariants (the loud's gate — a wrong input's the reject's)
    assert doc.get("seed") == 7, "the v1 scene's seed must be 7"
    assert doc.get("time") == 0.55, "the scene's start's time"
    assert doc.get("tables", []) == [], "the v1's has no table entry"
    cells = [(e[0], e[1], e[2]) for e in doc["blocks"]]
    assert cells.count(TABLE_CELL) == 1, "the table cell's the unique's"
    assert doc["blocks"][cells.index(TABLE_CELL)][3] == "air", \
        "the table cell's must be the v1's air's"
    # 1) the full preset's inventory
    inv = [{"item": "", "count": 0}] * 36
    inv[0] = {"item": "bow", "count": 1, "damage": 0}
    inv[1] = {"item": "arrow", "count": 4}
    inv[2] = {"item": "torch", "count": 4}
    doc["players"][0]["inventory"]["slots"] = inv
    # 2) the prepared table (the REPLACE's)
    for e in doc["blocks"]:
        if (e[0], e[1], e[2]) == TABLE_CELL:
            e[3] = "crafting_table"
    doc["tables"] = [{"pos": list(TABLE_CELL),
                      "slots": [{"item": "", "count": 0}] * 9}]
    # 3) the fires' pin
    for e in doc.get("fires", []):
        e["remaining"] = FIRE_REMAINING_PIN
    return json.dumps(doc, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def main():
    default = os.path.join(ROOT, "assets", "demos", "scenes",
                           "guide_night.json.gz")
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
    print("scene v2: %d B md5 %s (fires %d pinned %s, idempotent x2, "
          "seed %d)" % (len(a), hashlib.md5(a).hexdigest()[:8],
                        len(d.get("fires", [])), FIRE_REMAINING_PIN,
                        d["seed"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
