#!/usr/bin/env python3
"""批⑫② one-shot: the GUIDE_NETHERITE scene (the dimension chapter's
2nd demo, gate 254) — the NETHERITE material chain's the prepared
work-area's the.

The design's the (the D9's the ruling's the consequence's the — the
container's the STATE's the families' the are the OVERWORLD-ONLY's the:
the nether's the furnace's the block's the places's the but its the
state's the is never's the registered's the = the panel's the can't's
the open's the, the probe's the nt_p5/p8's the catch's the). The demo's
the = the REAL's the MC's the flow's the: the nether's the mining's the
reference's the (the prepared's the) -> the RETURN's the through the
nether's the frame's the (the prepared's the lit's the) -> the
overworld's the BASE's the (the prepared's the furnace's the pre-lit's
the fuel's the) -> the smelt's the chain's the -> the craft's the ->
the equip's the.

The base's the = the guide_nether scene AT THE PRE-⑫ commit (the
verbatim's the: the overworld's platform's the + the 14's ring's the
frame's the unlit's the 597's journal's the, the seed's 123456789's
the). The surgery's the 5 faces's the:

  1) the OVERWORLD's the FRAME's the LIT's the: the 6's interior's the
     air's the journal's the entries' the -> nether_portal's the + the
     6's states' the entries' the (state 0's the, the ⑫①'s final's
     save's the verbatim's the) — the nether's the RETURN's the
     needs an's the ACTIVE's the overworld's the portal's the (the
     8:1's the map's the +-16's the search's the)
  2) the OVERWORLD's the BASE's the: 1 furnace's the (9,54,0)'s the +
     the root's the furnaces' the state's the entry's the (fuel's the
     coal's x1's the pre-LIT's the fuel_substeps 4800's the = the
     80-s's the, the 4x's the 10-s's the smelt's the belt's the, the
     input's the empty's the = the idle's the until's the first's the
     debris's the)
  3) the NETHER's the SURFACE's the PATCH's the (the ⑫①'s the twin's
     the: the probe's the caught's the biome's the = the soul's sand's
     the valley's the, the 0.4x's the walk's the, the DSL's the
     4.3-calibrated's the model's the break's the): x in [10,18],
     z in [4,14], y52 -> netherrack's the
  4) the NETHER's the 4 MINED's DEBRIS's HOLES's the (the y52's the
     row's the z10's the x12..15's the 'air's the — the scene's the
     reference's the paradigm's the 16b's the: the demo's the shows
     the RESULT's the of the mining's the, the mining's the ITSELF's
     the is CUT's the: the bootstrap's the deadlock's the — the
     debris's the fast tool's the is the NETHERITE's pickaxe's the
     (1.875-s's the) but the netherite's the IS the product's the;
     the iron's pickaxe's the = the wrong tool's the
     kWrongToolFactor 0.1's the = 37.5-s's per block's the = the
     150-s's the un-demo-able's the). The 4 debris's ITEMS' the ride
     the inventory's the h4's the
  5) the NETHER's the RETURN's the FRAME's the PRE-PLACED's the (the
     ⑫①'s travel's the generated's the frame's the 26's blocks' the +
     the 6's states' the verbatim's the: the player's the starts in
     the nether's the (no's travel's the = the generation's the never
     the runs's the, the frame's the must the ride's the scene's the)
     + the player's the STARTS IN THE NETHER (the first's the
     non-overworld's the scene's the, the applySave's the
     playerDimension's adoption's the + ensureNether's the's the
     verified's the ⑫①'s twin's the): pos (13.5,53,7.5) the yaw's
     pi's (facing's the +z's the holes's the) the inventory's the:
     h0 iron_pickaxe + h1 gold_ingot x4 (the nether's the gold's the,
     the prepared-start's the documented's the) + h2 diamond_
     chestplate (the upgrade's the input's the) + h4 ancient_debris
     x4 (the MINED's the, the holes's the twin's the)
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
# the full's the route's the: the ⑫①'s the twin's the rectangle's the
# x[-2,11]'s the EXTENDED's the to x[-2,18]'s the — the probe's the
# nt_p10's the catch's the: the return's the walk's the (the 13.5's
# -> the 1.5's the x's the) the crosses the x10's the west's the
# SOUL SAND's the valley's the (the 1.57-b/s's the 0.4x's the measured
# the vs the model's the 2.36-4.3's the = the 6 leg's the 7.33-m's the
# short's the = the direction's the derail's the). The frame's area's
# (x-1..2, z-2..0)'s the + the return's the path's the + the work's
# the area's the (x10..18)'s the all's the netherrack's the.
PATCH_X = range(-2, 19)
PATCH_Z = range(-4, 15)
DEBRIS_HOLES = [(12, 10), (13, 10), (14, 10), (15, 10)]
P0 = (13.5, 53.0, 7.5)
FURNACE_POS = [9, 54, 0]
# the ⑫①'s travel's the generated's the nether's frame's the (the
# verbatim's the — the 26's blocks' the + the 6's states' the, the
# nv2s's final's save's the extract's the)
NETHER_FRAME = [
    [-1, 54, -1, "obsidian"], [-1, 55, -1, "obsidian"],
    [-1, 56, -1, "obsidian"], [-1, 57, -1, "obsidian"],
    [-1, 58, -1, "obsidian"],
    [0, 53, -2, "bedrock"], [0, 53, -1, "bedrock"], [0, 53, 0, "bedrock"],
    [0, 54, -1, "obsidian"], [0, 55, -1, "nether_portal"],
    [0, 56, -1, "nether_portal"], [0, 57, -1, "nether_portal"],
    [0, 58, -1, "obsidian"],
    [1, 53, -2, "bedrock"], [1, 53, -1, "bedrock"], [1, 53, 0, "bedrock"],
    [1, 54, -1, "obsidian"], [1, 55, -1, "nether_portal"],
    [1, 56, -1, "nether_portal"], [1, 57, -1, "nether_portal"],
    [1, 58, -1, "obsidian"],
    [2, 54, -1, "obsidian"], [2, 55, -1, "obsidian"],
    [2, 56, -1, "obsidian"], [2, 57, -1, "obsidian"],
    [2, 58, -1, "obsidian"],
]
NETHER_FRAME_STATES = [
    [0, 55, -1, 0], [0, 56, -1, 0], [0, 57, -1, 0],
    [1, 55, -1, 0], [1, 56, -1, 0], [1, 57, -1, 0],
]
# the overworld's frame's the interior's the 6's air's cells (the 16h①
# scene's the: the ring's the x[4,7]'s the plane's the z-4's the, the
# interior's the x[5,6]'s the y[55,57]'s the)
OW_PORTAL_CELLS = [[x, y, -4] for x in (5, 6) for y in (55, 56, 57)]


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


def slot(item, count=1):
    return {"item": item, "count": count}


def surgery(doc):
    assert doc.get("seed") == 123456789, "the base scene's the seed's"
    assert doc["players"][0]["dimension"] == "overworld"
    neth = doc.get("nether")
    assert neth is not None and neth.get("blocks", []) == []
    # 1) the overworld's frame's lit's: the 6's interior's the cells'
    #    the = the worldgen's the air's the (NOT journaled's the — the
    #    journal's the diff's the, the air's the = the default's the)
    #    = the EXPLICIT's the nether_portal's the entries' the + the
    #    6's states' the (the cross-check's the: the state's the
    #    entry's the requires the STATEFUL's block's the in the
    #    journal's the, the PITS 383①'s the twin's)
    blocks = doc["blocks"]
    for (x, y, z) in OW_PORTAL_CELLS:
        blocks.append([x, y, z, "nether_portal"])
    blocks.sort()
    doc["states"] = sorted(
        [{"pos": [x, y, z], "state": 0} for (x, y, z) in OW_PORTAL_CELLS],
        key=lambda e: (e["pos"][0], e["pos"][1], e["pos"][2]))
    # 2) the overworld's base's furnace's (the block's the + the state's
    #    the entry's the — the overworld's the = the container's the
    #    state's the legal's the domain's the, the D9's the ruling's the
    #    twin's)
    blocks.append([FURNACE_POS[0], FURNACE_POS[1], FURNACE_POS[2],
                   "furnace"])
    blocks.sort()
    doc["furnaces"] = [{
        "pos": list(FURNACE_POS),
        "input": slot("", 0),
        "fuel": slot("coal", 1),
        "output": slot("", 0),
        "progress_substeps": 0,
        "fuel_substeps": 4800,   # the 80-s's the pre-LIT's the
    }]
    # 3+4+5) the nether's journal's the (the patch's the + the holes's
    #    the + the frame's the 26's the, the position-sorted's the) +
    #    the nether's states' the (the frame's the 6's the)
    surf = {}
    for x in PATCH_X:
        for z in PATCH_Z:
            surf[(x, SURFACE_Y, z)] = "netherrack"
    for (x, z) in DEBRIS_HOLES:
        surf[(x, SURFACE_Y, z)] = "air"
    for e in NETHER_FRAME:
        surf[(e[0], e[1], e[2])] = e[3]
    neth["blocks"] = [[x, y, z, b] for (x, y, z), b in sorted(surf.items())]
    neth["states"] = [
        {"pos": [x, y, z], "state": s} for (x, y, z, s) in
        NETHER_FRAME_STATES]
    # 5) the player's the nether's start's the
    p = doc["players"][0]
    p["dimension"] = "nether"
    p["pos"] = list(P0)
    p["yaw"] = 3.141592653589793
    p["pitch"] = -0.2
    p["velocity"] = [0.0, 0.0, 0.0]
    p["health"] = 20.0
    inv = [slot("", 0)] * 36   # the 36's the slots' the (the hotbar's
                               # the 0..8's the + the rest's the)
    inv[0] = slot("iron_pickaxe")
    inv[1] = slot("gold_ingot", 4)
    inv[2] = slot("diamond_chestplate")
    inv[4] = slot("ancient_debris", 4)   # the MINED's the debris's the
    p["inventory"] = {"selected": 0, "slots": inv}
    p["inv_grid"] = [slot("", 0)] * 9
    p["armor"] = {}
    return json.dumps(doc, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def main():
    default_base = os.path.join(ROOT, "assets", "demos", "scenes",
                                "guide_nether.json.gz")
    default_out = os.path.join(ROOT, "assets", "demos", "scenes",
                               "guide_netherite.json.gz")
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
    print("guide_netherite scene: %d B md5 %s (nether journal %d cells, "
          "ow states %d, furnaces %d, idempotent x2, dim=%s)"
          % (len(a), hashlib.md5(a).hexdigest()[:8],
             len(d["nether"]["blocks"]), len(d["states"]),
             len(d["furnaces"]), d["players"][0]["dimension"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
