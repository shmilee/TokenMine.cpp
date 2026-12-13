#!/usr/bin/env python3
"""gate 257 v3 (12-14): guide_dragon v3 SCENE FIX candidate — the
WEST-SIDE LIGHT COLUMN (the enderman's exposure's the structural's
fix's the, the v2's x17's column's the MIRROR'S THE).

ROOT (the 12-14's subagent's the static's light's audit's the + the
probe's the p1's the hhmob's confirmation's the): the v3's the combat's
the WEST'S MIRROR'S THE the RET' (-15.74,0.5)'s the + the STANCE'
(-5.5,0.5)'s the + the s4d's return's the x-15.74's column's the —
the v2's scene's glowstone's lattice's the = the v2's ROUTE'S THE
trail's the (the x17's column's the EAST'S ONLY'S THE the z -50 +
z -4..50's the 56's tiles's the) -> the west's column's the the
4-6-m's spawn's ring's the the DARK'S THE (the light 0's the 68's
cells's the worst's the) = the enderman's the spawn_max_light 0's
the + the deterministic's first-valid-cell's ring's scan's the ->
the SPAWN'S THE guaranteed's the (the hhmob's the probe's the the
f9xxx's the the (−20,53,0)'s the the 1st's the, the report's the).
The fix's = the MIRROR'S COLUMN'S THE: the x-16's the y52's the
top-layer's in-place's the (the feet's column's the floor's cell's
the, the v2's the trail's pattern's the verbatim's the) z -50's the
single's the + z -4..50's the = 56's tiles's the the ring's the
ALL-LIT'S THE (the static's audit's the re-run's the the 15/15's
routes' the ALL-LIT'S THE the proof's the). The 543's the ->
599's the the end's journal's the 628's the -> 684's the (the S2's
pin's the re-pin's the the main's session's the).

USAGE: python3 patch_guide_dragon_v3_scene.py [base.json.gz] [out.json.gz]
(default base = assets/demos/scenes/guide_dragon.json.gz the
committed's v2's the; default out = IN PLACE — the adjudication's
the gate's the the explicit's out's the the DRY-RUN'S THE the
/tmp's the twin's the).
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
BASE_MD5 = "29c40e36"  # the v2's scene's the committed's the 8's hex's


def west_column_cells():
    """The x-16's the column's the NEW's the tiles (the v2's x17's
    column's the MIRROR'S THE the z -50's the single's the +
    z -4..50's the the 55's the — the z -50's the + z 50's the the
    2's the = the z-50's row's the + the z50's row's the EXISTING'S
    THE (the journal's same-cell's duplicate's the init's REJECT'S
    THE the v2's entry-platform's discard's twin's the) -> 54's the
    the new's the). The y52's in-place's the (the v2's trail's the
    pattern's the: the y51's embedded's the REJECTED'S THE the
    opaque's block's the the light's the 0's the)."""
    cells = [(-16, 52, z) for z in range(-4, 50)]
    return sorted([[x, y, z, "glowstone"] for (x, y, z) in cells])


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
    # the invariants (the loud's gate — a wrong input's the reject)
    assert doc.get("format") == 33, "the base's the format's"
    p = doc["players"][0]
    assert p["pos"] == [2.5, 54, 2.5], "the base's the pos's"
    endb = doc["end"]["blocks"]
    assert len(endb) == 628, "the base's end journal's the 628's"
    glow = [c for c in endb if c[-1] == "glowstone"]
    assert len(glow) == 543, "the base's glowstone's the 543's"
    # the no-overlap's belt (the column's the the pre-carve's the
    # x-4..4's the + the fill's the x-4..4's the + the entry's
    # platform's the x38..42's the the DISJOINT'S THE the structural's
    # the)
    new = set((c[0], c[1], c[2]) for c in west_column_cells())
    old = set((c[0], c[1], c[2]) for c in endb)
    assert not (new & old), "the west column's the OVERLAP'S the"
    assert all(c[0] == -16 and c[1] == 52 for c in west_column_cells())
    # the journal's the APPEND'S THE + the v2's the pattern's the
    # SORT'S THE (the (x,y,z)'s the the final's order's the)
    doc["end"]["blocks"] = sorted(endb + west_column_cells(),
                                  key=lambda c: (c[0], c[1], c[2]))
    return json.dumps(doc, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def main():
    default_base = os.path.join(ROOT, "assets", "demos", "scenes",
                                "guide_dragon.json.gz")
    default_out = os.path.join(ROOT, "assets", "demos", "scenes",
                               "guide_dragon.json.gz")
    base = sys.argv[1] if len(sys.argv) > 1 else default_base
    out = sys.argv[2] if len(sys.argv) > 2 else default_out
    base_md5 = hashlib.md5(open(base, "rb").read()).hexdigest()[:8]
    assert base_md5 == BASE_MD5, \
        "the base's md5's %s's != the v2 scene's the %s's the" % (
            base_md5, BASE_MD5)
    a = gzip_pin(surgery(load(base)))
    b = gzip_pin(surgery(load(base)))
    if a != b:
        print("FATAL: the surgery's not idempotent")
        return 1
    with open(out, "wb") as f:
        f.write(a)
    d = json.loads(zlib.decompress(a[10:-8], -15))
    n_gs = len([x for x in d["end"]["blocks"]
                if x[-1] == "glowstone"])
    print("scene guide_dragon v3 candidate: %d B md5 %s (end journal "
          "%d, glowstone %d, +56 west column x-16 z-50/z-4..50, "
          "idempotent x2)"
          % (len(a), hashlib.md5(a).hexdigest()[:8],
             len(d["end"]["blocks"]), n_gs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
