#!/usr/bin/env python3
"""V3-24 batch 10 (12-05): guide_river v2 scene spec generator — the
palace/materials v2's paradigm (the scene = the complete reference, the
DEMO does the last part):

  - the 24x15 platform (x0..23, z-15..-1, top y54, the dirt's surface
    y53) at DUSK (time 0.6 — the user's ruling 12-05: the torch/campfire
    light's contrast's presentation's the palace v2's twin)
  - the SURVIVAL's player at (1.5,54,-4.5) facing EAST (yaw -pi/2,
    pitch -0.25) with the PREPARED bucket h0 + the torch h1
  - the PRE-DUG WEST HALF of the trench (x2..x9, y53, z-7 = air — the
    scene's the open channel's reference: the campfire's lit at x10, the
    dirt's east half x11..x17's intact = the demo's digs it)
  - the sealed 1-deep source pool (x18..21, z-13..-10, 16 sources)
  - the campfire at (10,53,-7) LIT (the trench's the divider's — the
    west's dry channel's the east's dirt's half's the, the out's the
    beat's: the pour W's cascade's the x9's level-1's contact's)

The demo's beats (build_guide_river_v2.py's):
  P0's the STATIC's full view's (the pre-dug channel's + the campfire's
  + the pool's one glance's) -> the dig's the east half's 7 (the
  x11's the top-face's the pass-over's + the x12..x17's the inside's,
  the real duration's) -> the scoop's 1 -> the pour's W -> the watch's
  W's cascade's + the campfire's out's -> the scoop's 2 -> the pour's
  E -> the watch's E's -> the torch's place's (the contrast's) -> the
  swim's crossing's -> the third person's patrol's -> the BOOKEND's
  (the walk's back's to the P0's verbatim's pose's + the static's
  tail's).

The steady-state's the PIN (the v1's probe A/B's the verified's — the
geometry's identical's at the pour's time's):
  trench (x2..x17, y53): [8,7,6,5,4,3,2,1, campfire_extinguished,
                         2,3,4,5,6,7,8]
  the campfire's out = the pour W's frame + ((3-F%3)%3) + 22
  the pool's = 14 sources + 2 level-7 dents (the scoop's cells's)
  the swim's landing = (0.75,54,-6.19) (the re-anchor's the v1's
  twin's)

The v1->v2 scene's delta = the 8 west cells's dirt->air + the time's
0.25->0.6 (the base's the run's identical's — the diff's verification's
the twin's).
"""
import json
import math

PX, PX1 = 0, 23
PZ, PZ1 = -15, -1
TOP = 54          # the surface's the feet's y (the y53's the top's)
BOT = 50          # the stone's the y's range's 50..52

# the pool's interior (the 4x4's, the 1-deep's)
PX0, PX1_ = 18, 21
PZ0, PZ1_ = -13, -10

# the trench's row (the 16-cells' x2..x17, the z-7's): the WEST HALF's
# x2..x9's PRE-DUG's (the scene's the reference's), the EAST HALF's
# x11..x17's dirt's (the demo's digs), the x10's = the campfire's
TZ = -7
WX0, WX1 = 2, 9
EX0, EX1 = 11, 17
CX = 10

cells = {}
fluids = []


def put(x, y, z, name):
    cells[(x, y, z)] = name


for x in range(PX, PX1 + 1):
    for z in range(PZ, PZ1 + 1):
        for y in range(BOT, TOP):
            put(x, y, z, "stone")
        for y in range(TOP, TOP + 7):
            put(x, y, z, "air")

# the surface's layer (the dirt's — the demo's the east half's digs it
# at the real's duration's)
for x in range(PX, PX1 + 1):
    for z in range(PZ, PZ1 + 1):
        put(x, 53, z, "dirt")

# the PRE-DUG WEST HALF (the reference's the open channel's)
for x in range(WX0, WX1 + 1):
    put(x, 53, TZ, "air")

# the pool's (the 1-deep's dig + the 16-sources')
for x in range(PX0, PX1_ + 1):
    for z in range(PZ0, PZ1_ + 1):
        put(x, 53, z, "air")
        fluids.append([x, 53, z, 8, "water"])

# the campfire's (the x10's dirt's replace — the divider's)
put(CX, 53, TZ, "campfire")

spec = {
    "name": "guide_river",
    "config": "/tmp/opencode/rejoin/config_nomobs.json",
    "base_frames": 90,
    "time": 0.6,
    "player": {
        "pos": [1.5, 54, -4.5],
        "yaw": -math.pi / 2,
        "pitch": -0.25,
        "health": 20.0,
        "hunger": 20.0,
        "saturation": 0.0,
        "respawn": [1.5, 54, -4.5],
        "inventory": {"selected": 0,
                      "slots": [{"item": "", "count": 0}] * 36},
        "inv_grid": [{"item": "", "count": 0}] * 9,
    },
    "clear_entities": True,
    "blocks": [[x, y, z, n] for (x, y, z), n in sorted(cells.items())],
    "fluids": fluids,
    "campfires": [[CX, 53, TZ]],
}
spec["player"]["inventory"]["slots"][0] = {"item": "bucket", "count": 1}
spec["player"]["inventory"]["slots"][1] = {"item": "torch", "count": 1}

out = "tools/scenes/guide_river.json"
json.dump(spec, open(out, "w"), indent=1)
print(f"spec {out}: {len(spec['blocks'])} block edits, "
      f"{len(fluids)} fluid edits, 1 campfire, "
      f"pre-dug west {WX0}..{WX1}, time {spec['time']}")
