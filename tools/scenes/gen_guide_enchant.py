#!/usr/bin/env python3
"""gate 262: guide_enchant scene spec generator (生存章 seq 4 = 打怪
附魔：夜窗弓杀双僵尸 → XP orb 升级 → 挖青金石 → 补第 8 书架 →
附魔台三行 offer → LMB 消耗 → 已附魔 no-op 教学).

The scene = the 40x26 platform (x0..39, z-25..-1, top y54, stone
y50-52 + dirt y53 — the night v1's verbatim's the) at the night's
(time 0.55) SURVIVAL, the player's the P0 (19.5,54,-13)'s the
(night's twin's), + the enchant's work's area's the NW's the:
  - the table's (5,54,-11)'s the (the RMB's the interact's "enchant"'s
    the — the row's roll's the table-anchored's the seed-independent's
    first's roll's the (worldSeed ^ xpSeed = kXpSeedInit's constant's —
    the gate's discovery's): row0 = efficiency I + unbreaking I
    xpCost 4 lapisCost 2's the the B-8's the (the (5,54,-22)'s the
    xpCost-5's the reject's the the level-4's budget's the))
  - the 7's bookshelves' ring's the (the 5x5's Chebyshev-2's the
    (3..7,-13..-9)'s the): the north's row's 5's the + the west's
    column's 2's the = (3,-13)(4,-13)(5,-13)(6,-13)(7,-13)(3,-12)
    (3,-11)'s the; the 8th's empty's = (7,-11)'s the (the demo's
    place's the beat's — the aim's top-face's (7.5,54,-10.5)'s the)
  - the lapis_ore's x4's the (9..12,53,-8)'s the (the depth-1's the
    exposure's the river's the twin's: the dirt's y53's replace's,
    the top-face's the flush's y54's the the walk's level's the —
    the pickaxe's 0.56-s's the true's duration's the 1.5x3/8's)
the PREPARED's hotbar's the (the guide's the prepared-start's the
face's the): h0 iron_pickaxe (the enchant's target's — 0-dmg's the
the bow's combat's keeps's the durability's clean's the) + h2 bow
(damage 0) + h3 arrow x8 (2 zombies x 4 flat's the exact's) + h4
bookshelf x1 (the 8th's source's) + h5 bread x1 (the end's heal's
the face's — the hp's the below-20's the conditional's); h1 = the
rotten_flesh's landing's the first's empty's the (the 2 kills' the
x1's the magnet's the); the xp's preset's 45 (the level-4's the
bar's 5/15's the 33%'s the — the 2 kills' +10's the = 55 = T(5)'s
exact's: the level-up's frame's the second's orb's the (the
prepared-start's the face's the night's the full-preset's twin's)).
"""
import json
import os
import sys

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 0  # the seedhunt's carrier
assert SEED > 0, "the seed's the argument's required's"

PX, PX1 = 0, 39
PZ, PZ1 = -25, 0
TOP = 54
BOT = 50

TABLE = (5, 54, -11)
SHELVES = [(3, -13), (4, -13), (5, -13), (6, -13), (7, -13),
           (3, -12), (3, -11)]
EIGHTH = (7, 54, -11)  # the empty's ring's cell (the demo's 8th's)
# the ore's the SURFACE's level's (the y54's the — the r6's the y53's
# the aim's-over's the reject's the: the y53's depth-1's the top-face's
# y54's the the aim's y55's the fly-over's the 0-ore's the; the y54's
# the full-block's the surface's strip's the the materials' outcrop's
# precedent's the, the top-face's y55's the the aim's match's the)
ORES = [(9, 54, -8), (10, 54, -8), (11, 54, -8), (12, 54, -8)]

cells = {}


def put(x, y, z, name):
    cells[(x, y, z)] = name


for x in range(PX, PX1 + 1):
    for z in range(PZ, PZ1 + 1):
        for y in range(BOT, TOP):
            put(x, y, z, "stone")
        for y in range(TOP, TOP + 7):
            put(x, y, z, "air")
for x in range(PX, PX1 + 1):
    for z in range(PZ, PZ1 + 1):
        put(x, 53, z, "dirt")
put(*TABLE, "enchanting_table")
for (sx, sz) in SHELVES:
    put(sx, 54, sz, "bookshelf")
for (ox, oy, oz) in ORES:
    put(ox, oy, oz, "lapis_ore")
# the belt: the eighth's cell's the must's the air's (the journal's
# sweep's the covers's the — the assert's the loud's the)
assert cells[EIGHTH] == "air"
# the belt: the shelves' the + the table's the the ring's the (the
# bookshelfCount's the Chebyshev-2's the exactly's)
for (sx, sz) in SHELVES:
    assert max(abs(sx - TABLE[0]), abs(sz - TABLE[2])) == 2
assert max(abs(EIGHTH[0] - TABLE[0]), abs(EIGHTH[2] - TABLE[2])) == 2
for (ox, oy, oz) in ORES:
    assert max(abs(ox - TABLE[0]), abs(oz - TABLE[2])) > 2, \
        "an ore in the ring's the B's count's the pollutes's"

inv = [{"item": "", "count": 0}] * 36
inv[0] = {"item": "iron_pickaxe", "count": 1}
inv[2] = {"item": "bow", "count": 1, "damage": 0}
inv[3] = {"item": "arrow", "count": 8}
inv[4] = {"item": "bookshelf", "count": 1}
inv[5] = {"item": "bread", "count": 1}

# the PRE-WORN netherite's full set (the guide_dragon's scene's the
# pre-worn's twin's the — the 20-AP's 80%'s reduction's the combat's
# robustness's root's: the 5-hit's the 3-dmg's the vs the 15-dmg's
# death's risk's, the zombie's 3-dmg's 0.6's the per hit's)
armor = {
    "head": "netherite_helmet",
    "chest": "netherite_chestplate",
    "legs": "netherite_leggings",
    "feet": "netherite_boots",
}

spec = {
    "name": "guide_enchant",
    "config": "/tmp/opencode/vw3/config_seed_%d.json" % SEED,
    "base_frames": 90,
    "time": 0.55,
    "player": {
        "pos": [19.5, 54, -13.0],
        "yaw": 0.0,
        "pitch": -0.1,
        "health": 20.0,
        "hunger": 20.0,
        "saturation": 0.0,
        "respawn": [19.5, 54, -13.0],
        "inventory": {"selected": 0, "slots": inv},
        "inv_grid": [{"item": "", "count": 0}] * 9,
        "xp": 45,
        "armor": armor,
    },
    "clear_entities": True,
    "strip_fires": True,
    "blocks": [[x, y, z, n] for (x, y, z), n in sorted(cells.items())],
}

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
out = os.path.join(ROOT, "tools", "scenes", "guide_enchant.json")
json.dump(spec, open(out, "w"), indent=1)
print("spec %s: %d block edits (seed %d)" % (out, len(spec["blocks"]),
                                              SEED))
# the seed's config (the user's config's twin's + the world.seed's
# patch's the — the orchestrator's the single's entry's the, the
# PITS 500's 5's the scene's in-place's the inter-step's on's)
cfg = json.load(open(os.path.join(ROOT, "config", "config.json")))
cfg["world"]["seed"] = SEED
cpath = "/tmp/opencode/vw3/config_seed_%d.json" % SEED
json.dump(cfg, open(cpath, "w"), indent=1)
print("config %s (seed %d)" % (cpath, SEED))
