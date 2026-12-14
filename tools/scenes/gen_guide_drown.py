#!/usr/bin/env python3
"""V3-26 batch 13 (12-15): guide_drown scene spec generator — the
survival chapter's 2nd (the water's the breath's the escape's):

  - the 20x16 platform (x0..19, z0..15, top y54, the dirt's surface
    y53) at NOON (time 0.25), SURVIVAL, hp/hunger 20
  - the SURVIVAL player at P0 (3.5,54,13.5) facing NORTH (yaw 0,
    pitch -0.12) — the pool's one glance's the opening's
  - the 2-deep sealed MAIN POOL (x6..9, z6..9): y52+y53 double
    level-8 sources, surface y54 flush with the platform — the feet's
    52's the eye's 53.62's under's the breath's the
  - the 2-wide 6-long UNDERWATER TUNNEL (x10..15, z7..8): y52+y53
    sources + the y54 stone's cap (the eye's 53.62's under's — the
    breath's continues's)
  - the 2-deep SECOND POOL (x16..18, z6..8): y52+y53 sources
  - the 2-STEP STAIRS at the second pool's north wall: the carve's
    (17,53,5) leaves step A (17,52,5) top 53 + step B (17,53,4) top
    54 (the platform's verbatim) — the pool floor's swim's the
    step-up's x2's the land's the (PITS 494①'s the step-over's
    the 1-wide's the belt's)
  - the target items (the prepared start's the twin's): iron_ingot
    x2 at the main pool's floor + diamond x1 at the second pool's
    (the entities' strict face — the magnet's the pickup's the
    targets')

The demo's beats (build_guide_drown.py's):
  P0's opening's ring's view -> the pool's edge's the iron's look ->
  the entry's (the walk-off's the fall's the) -> the floor's iron's
  x2's magnet's -> the surface's the refill's -> the over-hold's
  (15-s's exhaust's + the 2.5-s's x2's damage's the) -> the tunnel's
  swim's -> the second pool's diamond's -> the stairs' land's -> the
  tour's -> the panel's -> the BOOKEND's.

Geometry delta vs the spec draft: the platform is 20 wide (x0..19)
not 16 — the pools' x6..x18's span + the west margin's the P0's
don't fit 16 (the 4+6+3 = 13's content's + the 4's west's + the
2's east's). Everything else is verbatim.
"""
import json
import math

PX, PX1 = 0, 19
PZ, PZ1 = 0, 15
TOP = 54          # the platform's top's (the feet's y's)
BOT = 50          # the stone's fill's y's range's 50..52
AIR_TOP = 60      # the tree's squash's the air's fill's y's range's

# the main pool's interior (the 4x4's 2-deep's)
MX0, MX1 = 6, 9
MZ0, MZ1 = 6, 9
# the tunnel's (the 6-long's 2-wide's 2-deep's + the cap's)
TX0, TX1 = 10, 15
TZ0, TZ1 = 7, 8
# the second pool's interior (the 3x3's 2-deep's)
SX0, SX1 = 16, 18
SZ0, SZ1 = 6, 8
# the stairs' carve (the second pool's north wall's the x17's column's
# the y53's — the step's A's the (17,52,5)'s top's 53's remains's)
STAIR_X, STAIR_Z = 17, 5

P0 = (3.5, 54, 13.5)   # the opening's + the bookend's verbatim's

cells = {}
fluids = []


def put(x, y, z, name):
    cells[(x, y, z)] = name


def pool(x0, x1, z0, z1):
    """the 2-deep's sealed's water's (the y52+y53's double's source's
    the — the floor's top's y52's the standing's the)."""
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            for y in (52, 53):
                put(x, y, z, "air")
                fluids.append([x, y, z, 8, "water"])


# the platform's (the explicit's fill's — the worldgen's the trees'
# squash's + the caves' the seal's the)
for x in range(PX, PX1 + 1):
    for z in range(PZ, PZ1 + 1):
        for y in range(BOT, TOP):
            put(x, y, z, "stone" if y < 53 else "dirt")
        for y in range(TOP, AIR_TOP + 1):
            put(x, y, z, "air")

# the water's bodies
pool(MX0, MX1, MZ0, MZ1)              # the main's 32 sources
pool(SX0, SX1, SZ0, SZ1)              # the second's 18 sources
for x in range(TX0, TX1 + 1):         # the tunnel's 24 sources + cap
    for z in range(TZ0, TZ1 + 1):
        for y in (52, 53):
            put(x, y, z, "air")
            fluids.append([x, y, z, 8, "water"])
        put(x, 54, z, "stone")        # the cap's (12 stones)

# the stairs' carve
put(STAIR_X, 53, STAIR_Z, "air")

spec = {
    "name": "guide_drown",
    "config": "config/config.json",
    "base_frames": 90,
    "time": 0.25,
    "player": {
        "pos": list(P0),
        "yaw": 0.0,
        "pitch": -0.12,
        "health": 20.0,
        "hunger": 20.0,
        "saturation": 0.0,
        "respawn": list(P0),
        "inventory": {"selected": 0,
                      "slots": [{"item": "", "count": 0}] * 36},
        "inv_grid": [{"item": "", "count": 0}] * 9,
    },
    "clear_entities": True,
    "strip_fires": True,
    "entities": [
        {"item": "iron_ingot", "count": 1, "pos": [7.0, 52.05, 7.0]},
        {"item": "iron_ingot", "count": 1, "pos": [8.2, 52.05, 8.0]},
        {"item": "diamond", "count": 1, "pos": [17.0, 52.05, 7.0]},
    ],
    "blocks": [[x, y, z, n] for (x, y, z), n in sorted(cells.items())],
    "fluids": fluids,
}

out = "tools/scenes/guide_drown.json"
json.dump(spec, open(out, "w"), indent=1)
print(f"spec {out}: {len(spec['blocks'])} block edits, "
      f"{len(fluids)} fluid edits (32+24+18), 3 items, "
      f"stair carve ({STAIR_X},53,{STAIR_Z}), P0 {P0}")
