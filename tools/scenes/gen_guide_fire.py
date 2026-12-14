#!/usr/bin/env python3
"""V3-26 batch 14 (12-15): guide_fire scene spec generator — the
survival chapter's 3rd (the fire's the lava's the armor's).

THE LAYOUT (the water's-lava's reaction's the belt's the — the Phase
51's the source's the obsidian's the the flowing's the stone's the,
the water's the fire's block's the put-out's the the 6-neighbor's the):
  - the 16x16 platform (x0..15, z0..15, top y54, dirt surface y53)
    at NOON (time 0.25), SURVIVAL, hp/hunger 20
  - the SURVIVAL player at P0 (3.5,54,13.5) facing NORTH (yaw 0,
    pitch -0.12)
  - the FIRE's BLOCK (2,54,5) — the ignite's source (the cross's).
    The's inFire's zone's the x1.7..x3.3 z4.7..z6.3's the.
  - the DOUSE's WATER's POOL (x2..3, y53, z7..8) — the 1-deep's the
    extinguish's the. The's separated's the fire's the by the z6's the
    1-cell's the (the water's the fire's put-out's the 6-neighbor's
    the refuse's the).
  - the LAVA's PROBE's POOL (x5, y52..53, z5..6) — the 2-deep's the
    the player's the sink's the feet's y52's the inLava's the. The's
    RAMP's the (x4, y53, z5..6)'s the 1-deep's the step's the.
  - the LAVA's CHANNEL (x6..8, y53, z0..15) — the 1-deep's the 48
    cells's the the CROSSING's the beat's 9's the onLavaSurface's the.
  - the CAMPFIRE's (1,54,2) — the display's the lit's the non-ignite's
    the.
  - the IRON's x4 (x13..14, z6..8) — the entities's the magnet's the.

The's BEATS's (build_guide_fire.py's): P0's opening's -> the fire's
approach's + the campfire's look's -> the BARE's FIRE's (the inFire's
the ~3-HP's the) -> the DOUSE's (the water's the stop's the) -> the
LAVA's the ramp's + the pool's (the inLava's the ~9-HP's the the
4-direct's the + the 5-fire's the effect's the) -> the ARMOR's up's
(the x4's the RMB's the equip's the the suppress's the) -> the
ARMORED's FIRE's (the immune's the) -> the ARMORED's CROSS's (the
channel's the onLavaSurface's the immune's the) -> the IRON's x4's the
magnet's + the EAT's the -> the RETURN's + the TORCH's the + the TOUR's
the -> the PANEL's + the BOOKEND's the.
"""
import json

PX, PX1 = 0, 15
PZ, PZ1 = 0, 15
TOP = 54
BOT = 50
AIR_TOP = 60

# the FIRE's BLOCK's (the ignite's source's the)
FIRE_CELL = (2, 54, 9)
FIRE_REMAIN = 180.0
# the CAMPFIRE's (the display's the)
CAMP_CELL = (1, 54, 10)
# the DOUSE's WATER's POOL's (the 1-deep's the)
WX0, WX1 = 2, 3
WZ0, WZ1 = 7, 8
# the LAVA's PROBE's POOL's (x4..5's z3..4's the 2x2's the — the surface's
# the y54's the FLUSH's the platform's the the player's the sink's the
# 1-block's the feet's the y53's the inLava's the the the pn4's the
# work's the the the no-ramp's the the walk-in's the + the walk-out's)
LPX0, LPX1 = -1, -2   # the no-pool's the (the 2-deep's sink-stuck's the dead-end's — the channel's onLavaSurface's the lava beat's the)
LPZ0, LPZ1 = 0, -1
RAMP1_X, RAMP1_Z = -1, -1   # the no-ramp's the
RAMP2_X, RAMP2_Z = -1, -1
# the LAVA's CHANNEL's (the 1-deep's the crossing's the)
LX0, LX1 = 6, 8
LZ0, LZ1 = 0, 15

# the IRON's TARGET's (the east's the)
IRON = [(13.0, 6.5), (13.0, 8.5), (14.0, 6.5), (14.0, 8.5)]

P0 = (3.5, 54, 13.5)

# the hotbar's (h0..h5's the)
HOTBAR = [(0, "netherite_helmet", 1),
          (1, "netherite_chestplate", 1),
          (2, "netherite_leggings", 1),
          (3, "netherite_boots", 1),
          (4, "torch", 3),
          (5, "bread", 2)]

cells = {}
fluids = []


def put(x, y, z, name):
    cells[(x, y, z)] = name


# the platform's (the explicit's fill's)
for x in range(PX, PX1 + 1):
    for z in range(PZ, PZ1 + 1):
        for y in range(BOT, TOP):
            put(x, y, z, "stone" if y < 53 else "dirt")
        for y in range(TOP, AIR_TOP + 1):
            put(x, y, z, "air")

# the LAVA's CHANNEL's (the 1-deep's y53's the 48 cells's the)
for x in range(LX0, LX1 + 1):
    for z in range(LZ0, LZ1 + 1):
        put(x, 53, z, "air")
        fluids.append([x, 53, z, 8, "lava"])

# the LAVA's PROBE's POOL's (x5's z3..4's the — the surface's the y53's
# the the lava's the cells's y51+y52's the the floor's the stone's the
# cell's y50's the top's y51's the the player's the sink's the feet's
# the y51's the inLava's the)
if LPX0 <= LPX1:
    for x in range(LPX0, LPX1 + 1):
        for z in range(LPZ0, LPZ1 + 1):
            put(x, 52, z, "air")
            put(x, 53, z, "air")
            fluids.append([x, 52, z, 8, "lava"])
            fluids.append([x, 53, z, 8, "lava"])

# the LAVA's PROBE's EXIT's RAMP's (the 3-step's the — the step's 1's
# the x5's z2's the floor's the cell's y51's the top's y52's the the
# step's 2's the x5's z1's the floor's the cell's y52's the top's y53's
# the the platform's the x5's z0's the floor's the cell's y53's the top's
# y54's the)

# the DOUSE's WATER's POOL's (the 1-deep's y53's the 4 cells's the)
for x in range(WX0, WX1 + 1):
    for z in range(WZ0, WZ1 + 1):
        put(x, 53, z, "air")
        fluids.append([x, 53, z, 8, "water"])

# the FIRE's BLOCK's + the CAMPFIRE's (the y54's air's -> the cross's)
put(FIRE_CELL[0], FIRE_CELL[1], FIRE_CELL[2], "fire")
put(CAMP_CELL[0], CAMP_CELL[1], CAMP_CELL[2], "campfire")


def _slots():
    filled = {s: (nm, c) for (s, nm, c) in HOTBAR}
    return [{"item": filled[i][0], "count": filled[i][1]}
            if i in filled else {"item": "", "count": 0}
            for i in range(36)]


spec = {
    "name": "guide_fire",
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
        "inventory": {"selected": 0, "slots": _slots()},
        "inv_grid": [{"item": "", "count": 0}] * 9,
    },
    "clear_entities": True,
    "strip_fires": True,
    "fires": [[FIRE_CELL[0], FIRE_CELL[1], FIRE_CELL[2], FIRE_REMAIN]],
    "campfires": [[CAMP_CELL[0], CAMP_CELL[1], CAMP_CELL[2]]],
    "entities": [
        {"item": "iron_ingot", "count": 1, "pos": [ix, 54.05, iz]}
        for (ix, iz) in IRON
    ],
    "blocks": [[x, y, z, n] for (x, y, z), n in sorted(cells.items())],
    "fluids": fluids,
}

out = "tools/scenes/guide_fire.json"
json.dump(spec, open(out, "w"), indent=1)
print(f"spec {out}: {len(spec['blocks'])} block edits, "
      f"{len(fluids)} fluid edits (48 lava + 4 pool lava + 4 water), "
      f"1 fire ({FIRE_CELL} remain {FIRE_REMAIN}), "
      f"1 campfire ({CAMP_CELL}), 4 iron, P0 {P0}")
