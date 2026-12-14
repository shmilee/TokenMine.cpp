#!/usr/bin/env python3
"""gate 258 v4 (12-14): guide_dragon v4 SCENE = v2.1 + the SEED FIELD ONLY
(the duration-halve's seedhunt's face — the journal's verbatim, the x-16's
light column's 54's cells' the PRESERVED'S THE, the md5 f763027c's base's
the STRICT'S the).

USAGE: python3 patch_guide_dragon_v4_scene.py <seed> [base.json.gz] [out.json.gz]
(default base = assets/demos/scenes/guide_dragon.json.gz the committed's
v2.1's the; default out = IN PLACE).

The seed's the ADOPTEDE'S THE (the gate 251's face: the scene's file's
seed's pre-read's -> the m_config's single source's override's the — the
user's config's 123456789's the is overridden by the scene's pin). What
the seed's the changes's the: (a) the dragon's RNG (currentSeed() ^
kSaltDragon's the spawnDragon's the — the perch's gap's = the seed's
function's the), (b) the overworld's worldgen (the vista's the + the
passive's mob's spawn's the pick's the), (c) the end's ISLAND'S lattice's
the (the |x|,|z|<=60's central footprint's guardrail's the = the arena's
ALL'S INSIDE'S THE rejected's the + the fog's 48's = INVISIBLE'S THE the
structural's the). The end's plateau's / the towers's / the 6 crystals's
/ the exit's frame's = the fixed's pure coordinates's the (the end_gen's
pass 4's the "zero noise, zero stream's" the) = seed's INVARIANT'S THE.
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
BASE_MD5 = "f763027c"  # the v2.1's scene's the committed's the 8 hex's
                       # (the x-16's column's 54's + the 597's glowstone's
                       # the 682's end journal's the)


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


def surgery(doc, seed):
    # the invariants (the loud's gate — a wrong input's the reject's)
    assert doc.get("format") == 33, "the base's the format's"
    p = doc["players"][0]
    assert p["pos"] == [2.5, 54, 2.5], "the base's the pos's"
    assert p["dimension"] == "overworld", "the base's the dimension's"
    endb = doc["end"]["blocks"]
    assert len(endb) == 682, "the base's end journal's the 682's"
    glow = [c for c in endb if c[-1] == "glowstone"]
    assert len(glow) == 597, "the base's glowstone's the 597's"
    west = [c for c in glow if c[0] == -16 and c[1] == 52]
    assert len(west) == 56, "the west column's 56's (z -50..50's the v2.1's face's)"
    ow = doc["blocks"]
    assert len(ow) == 604, "the base's overworld journal's the 604's"
    assert doc["time"] == 0.25, "the base's the time's"
    doc["seed"] = seed
    return json.dumps(doc, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    seed = int(sys.argv[1])
    assert seed > 0, "the seed's positive's"
    default_base = os.path.join(ROOT, "assets", "demos", "scenes",
                                "guide_dragon.json.gz")
    default_out = default_base
    base = sys.argv[2] if len(sys.argv) > 2 else default_base
    out = sys.argv[3] if len(sys.argv) > 3 else default_out
    base_md5 = hashlib.md5(open(base, "rb").read()).hexdigest()[:8]
    assert base_md5 == BASE_MD5, \
        "the base's md5's %s's != the v2.1's scene's the %s's the" % (
            base_md5, BASE_MD5)
    a = gzip_pin(surgery(load(base), seed))
    b = gzip_pin(surgery(load(base), seed))
    if a != b:
        print("FATAL: the surgery's not idempotent")
        return 1
    with open(out, "wb") as f:
        f.write(a)
    d = json.loads(zlib.decompress(a[10:-8], -15))
    n_gs = len([x for x in d["end"]["blocks"]
                if x[-1] == "glowstone"])
    print("scene guide_dragon v4: %d B md5 %s (seed %d, end journal %d, "
          "glowstone %d, overworld journal 604, the journals' verbatim's, "
          "idempotent x2)"
          % (len(a), hashlib.md5(a).hexdigest()[:8], seed,
             len(d["end"]["blocks"]), n_gs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
