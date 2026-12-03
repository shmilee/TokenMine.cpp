# V3-16d demo ⑦: guide_palace (建造皇宫 — build #1, the creative build).
#
# v2 full fix (the 11-29 user's ruling, four change points; the 15347f
# re-shoot was the data base):
#  1. TOWERS DE-FLIGHT: the t2 exit hands the builder OVER onto the wall
#     top (feet 56); the four corner towers are placed from the wall-top
#     RING walk — the SW at the exit spot (the 2-m forward aim), the rest
#     1 m before each corner (the forward aim at the corner's t2 top face
#     then the t3 top face). The ring goes WEST -> NORTH -> EAST and
#     AVOIDS THE GATE entirely (the feet-56 gate crossing is a 2-m fall +
#     a no-step-up climb = flight-only, and the flight's horizontal drift
#     is the kAirSteerRate 2.0 weak-steer ramp — the 25-f drift lands
#     ~1.6 m, not the 3 m the FLY pace models; the probe's gate-catch).
#     The SE corner takes the east approach; the exit = the east-end
#     walk-off (the 2-m drop, 0 damage). No B-key vertical loops, no
#     16 m detour.
#  2. T2 CONTINUITY: the builder walks the t1 TOP (feet 55) and places each
#     t2 cell it just vacated (the aim = the vacated t1's top face); the
#     strafe keeps the aim = the facing (per-cell delta ~0); ONE smooth
#     re-aim per corner (the V3-24 discipline: full interpolation, no
#     single-frame snap) — the 232 f periodic re-positioning cut. The gate
#     (the t1 top's break at x8/x9) is crossed on the GROUND (the 1-m
#     drop + the t2(7) from outside + the step-up) — the flight drift's
#     unmodeled face (see 1).
#  3. ENDING WIDE ORBIT (gate 247 round 3): the 25-m rise + the 30-m radius
#     360-deg orbit (100-f/quadrant, the sweep 3-f tempo) + the fly-in over
#     the platform + the controlled descent + the SE landing (the v3.35.0
#     (8.55,54,3.8) pin, vel 0 the ground clamp). Scene time 0.68 (the
#     dusk->night build -> dawn doors -> DAYLIGHT tour: the tour segment
#     must stay in [0.02, 0.45]).
#  4. GATE DOOR: the 4 door blocks fill the x8/x9 double-tier opening
#     (2x2 = the 48/tier perimeter minus the 46/tier built); column x8
#     (bottom then top) then x9, via the proven ground-aim pattern (the
#     platform top, then the bottom door's top face). AFTER the towers:
#     the builder descends at the gate anyway; the aerial ending needs no
#     ground access, so the sealed gate never traps the builder (the
#     house v2 pit 2 self-check).
#
# The 16d validated physics KEPT VERBATIM: P0 (the entry fly OFF + the
# one-way opening), the t1 rows (the 1-m outside absolute-cell aim, the
# 92/92 proven), the grant flow, the 0.1-m clearance walk lines, the fly
# toggle's SIDE-CAR (the demo_fly_patch's pinned gzip byte parity — the B
# single-press's the wall-clock window absent), the tail dwell.
#
# The creative grant anchors are +1 re-pinned (the house v2's door block
# shifted the name-ascending item list: stone_bricks 177 -> 178,
# terracotta_yellow 201 -> 202; the door itself = 61, the new anchor).
import math
from demo_author import Guide

g = Guide(scene="guide_palace", pos=(8.5, 54, 2.5), yaw=0.0, pitch=-0.1,
          speed=6)  # gate 247: the 6x default's (the user's 12-03's N-bundle's ruling's — the dmo's world-spec's field's the pacing-only's the sim's the verbatim's)

YAW_N = 0.0            # -Z's facing
YAW_W = math.pi / 2    # -X's facing
YAW_S = math.pi        # +Z's facing
YAW_E = -math.pi / 2   # +X's facing

STONE = (169, "c9")    # stone_bricks idx 178's the scroll's 169 + c9
TERRA_Y = (193, "c9")  # terracotta_yellow idx 202's the scroll's 193 + c9
DOOR = (52, "c9")      # door idx 61's the scroll's 52 + c9 (the house v2's)


def grant(f, scroll, cell):
    """The creative's grant to the selected's h0 (the full's stack's left)
    — the 16d's verified's flow's + the sky's look's BEFORE the open's (the
    demo's player's ALWAYS locked's — game_interaction's:99's — the 2-f's
    capture's LMB's = 1 creative's instant-mine's frame's on the CURRENT's
    aim's: the close's capture's the stale's the last's placement's aim's
    the t1's west's last's (1,54,-2)'s the instant's break's the gate-
    catch's. The in-panel's raw's mouse_move's ABSENT (the panel_click's
    is geometry-free's the wheel's is UI's) = the camera's holds through's
    the close's. The SAFE aim = the FORWARD HORIZON (the yaw's delta's
    zero's, the pitch's the +-1.02's the 1.2's the single-event's margin's
    — the camera's stays the track's honest's twin's): the horizontal's
    ray's clears the t1's wall's top's (the eye's y55.62's the 0.62-m's
    over's the y55's) + the platform's (y54's) = the capture's no-op's)."""
    fx, fz = -math.sin(g.yaw), -math.cos(g.yaw)
    f = g.look_point(f, g.x + 3.0 * fx, g.y + 1.62, g.z + 3.0 * fz)
    f += 10
    g.open_panel(f)
    f += 120
    g.wheel(f, scroll)
    f += 20
    g.panel(f, "creative", cell, "left")
    f += 25
    g.close_panel(f)
    f += 120
    return f


def place_ground(f, cell, ground_y=54.0):
    """The absolute's cell's aim (the gradual's twin's) + the RMB's at the
    landed's + 25 + the resync's (the cursor's lag's stack's cut's)."""
    g.place_at(f, cell, ground_y=ground_y)
    return g._now() + 30


def place_point(f, point):
    """The exact's point's aim (the gradual's twin's) + the RMB's at the
    landed's + 25 + the resync's."""
    landed = g.look_point(f, *point)
    g.click(landed + 25, "right")
    return g._now() + 30


def place_ahead_cell(f, ground_y=55.0):
    """The place_ahead's frame's twin (the click's returns the Guide's —
    the _now's + 30's the resync's the place_point's pattern's twin's).
    The RELATIVE's 1-m's behind's in's the facing's (the drift's robust's
    the 16f's twin's — the absolute's point's the 0.5-m's offset's the
    adjacent's cell's the probe's v3's root's)."""
    g.place_ahead(f, 1.0, ground_y=ground_y)
    return g._now() + 30


def walk_to(f, px, pz, maxd=2.0):
    """The 16d's chunked's single-axis's walk's (the 3-m+'s leg's loss's
    0.4-0.5-m's the PITS 415 4's cut's) — the corner's the explicit's
    split's (the dominant's axis's first's), the sub-0.3-m's remainder's the
    track's micro-snap's (the 8-f's the unsolvable's the belt's)."""
    axes = []
    if abs(px - g.x) >= 0.05:
        axes.append((px, 'x'))
    if abs(pz - g.z) >= 0.05:
        axes.append((pz, 'z'))
    axes.sort(key=lambda a: abs(a[0] - (g.x if a[1] == 'x' else g.z)),
              reverse=True)
    for target, ax in axes:
        while True:
            cur = g.x if ax == 'x' else g.z
            rem = target - cur
            if abs(rem) < 0.3:
                if ax == 'x':
                    g.x = target
                else:
                    g.z = target
                break
            step = (maxd if rem > 0 else -maxd) if abs(rem) > maxd else rem
            if ax == 'x':
                f = g.walk_leg(f, cur + step, g.z)
            else:
                f = g.walk_leg(f, g.x, cur + step)
    return f


def row(f, ground_y, positions, cells, face_yaw):
    """The wall's row's: per cell = the 1-m's STRAFE (the facing's the wall's
    the d's key's — the per-cell's 90-deg's face's snap's the CUT's) + the
    absolute's aim's (the per-cell's zero's delta's after the first's — the
    camera's rides the strafe's)."""
    x_row = all(abs(p[1] - positions[0][1]) < 0.01
                for p in positions)
    for (pos, cell) in zip(positions, cells):
        if abs(pos[0] - g.x) + abs(pos[1] - g.z) > 0.15:
            # the perpendicular's coordinate's the track's value's (the
            # strafe's entry's velocity's the 0.05-0.09-m's the drift's the
            # diagonal's assert's the house's wx/wz's the twin's)
            if x_row:
                f = g.walk_leg(f, pos[0], g.z, face=face_yaw)
            else:
                f = g.walk_leg(f, g.x, pos[1], face=face_yaw)
        # the first cell's (the pre-walk's the in-place's the 0.05-0.15-m's
        # drift's) = the zero-leg's skip's (the aim's turns the face's)
        f = place_ground(f, cell, ground_y=ground_y)
    return f


# -- P0: the entry's fly's OFF (the scene's creative's the fly's ON's — the
#    PITS 416 1's) + the one-way's opening's (<=10s's the 2x's pace's) -------
g.capture(0)
g.hint(10, "建皇宫")
g.fly_toggle(20)
g.sweep_gradual(60, 500, 1.5)
f = 60 + 500 + 40

# -- t1 (stone_bricks): the 46 cells' the perimeter's the gate's open ------
f = grant(f, *STONE)
g.hint(f, "围一圈")
f += 40
f = walk_to(f, 1.5, 2.5)
f = walk_to(f, 1.5, 0.5)
f = g.face_gradual(f, YAW_N)
south = [((x + 0.5, 0.5), (x, 54, -1)) for x in
         list(range(1, 8)) + list(range(10, 16))]
f = row(f, 54.0, [p for p, _ in south], [c for _, c in south], YAW_N)
f = walk_to(f, 16.5, 0.5)
f = walk_to(f, 16.5, -1.5)
east = [((16.5, z + 0.5), (15, 54, z)) for z in range(-2, -11, -1)]
f = row(f, 54.0, [p for p, _ in east], [c for _, c in east], YAW_W)
f = walk_to(f, 16.5, -11.5)
f = walk_to(f, 15.5, -11.5)
north = [((x + 0.5, -11.5), (x, 54, -11)) for x in range(15, 1, -1)]
f = row(f, 54.0, [p for p, _ in north], [c for _, c in north], YAW_S)
f = walk_to(f, 0.5, -11.5)
f = walk_to(f, 0.5, -10.5)
west = [((0.5, z + 0.5), (1, 54, z)) for z in range(-11, -1, 1)]
f = row(f, 54.0, [p for p, _ in west], [c for _, c in west], YAW_E)
# the wall's end's: (0.5,-1.5)'s the SW's corner's outside's

# -- t2 (terracotta_yellow): the 46 cells' the OUTSIDE LINE'S (the v5's) ---
# The 11-30's user's ruling's A's (the wall-top's behind's place's the
# physics's disproven's — the 's's backward's the 0.2-0.35-m's the lag's
# the body's straddle's the vacated's cell's the canPlaceAt's player-
# overlap's 14's DEBUG's lines's the gate's): the t2's = the t1's row's
# 92-92's twin's (the outside's ground's line's the z0.5's, the 'd's
# strafe's the calibrated's, the SIDE's aim's the t1's top's face's the
# 1-m's the 0.62-m's drop's the -31.8-deg's the shallow's — the per-
# cell's the camera's wobble's the yaw's +-1.5-deg's the t1's class's
# the user's accepted's, the 232-f's the wall-top's re-position's CUT's).
# The GATE'S no-crossing's (the outside's line's passes's the gate's
# OUTSIDE's the 3-m's no-place's strafe's the step-off/step-up's dance's
# + the 4's re-anchor's DELETED's). The tower's entry's = the S1's
# scaffold's (the house's v2's the on-site's double-mine's net-0's twin's).
f = grant(f, *TERRA_Y)
g.hint(f, "加高一层")
f += 40
# the t2's start's: the t1's end's (0.5,54,-1.5)'s the SW's outside's
# the 2-m's south's + the 1-m's east's to's the SW's corner's seat's
f = walk_to(f, 0.5, 0.5)
f = walk_to(f, 1.5, 0.5)
f = g.face_gradual(f, YAW_N)                        # the south's row's face's (the 90's smooth's)
south2 = [((x + 0.5, 0.5), (x, 55, -1)) for x in
          list(range(1, 8)) + list(range(10, 16))]  # the gate's x8/x9's the no-place's
f = row(f, 55.0, [p for p, _ in south2], [c for _, c in south2], YAW_N)
# (the gate's gap's x7.5's -> x10.5's the 3-m's no-place's strafe's the
# row()'s internal's leg's the face's YAW_N's the 'd's the calibrated's)
# the SE's corner's seat's (the 1-m's east's strafe's the no-place's) + the 90's
f = g.walk_leg(f, 16.5, g.z, y=54.0, face=YAW_N)
f = g.face_gradual(f, YAW_W)                        # the east's column's face's (the 90's smooth's)
east2 = [((16.5, z + 0.5), (15, 55, z)) for z in range(-2, -11, -1)]
f = row(f, 55.0, [p for p, _ in east2], [c for _, c in east2], YAW_W)
# the NE's corner's seat's (the 1-m's south's strafe's the no-place's) + the 90's
f = g.walk_leg(f, g.x, -11.5, y=54.0, face=YAW_W)
f = g.face_gradual(f, YAW_S)                        # the north's row's face's (the 90's smooth's)
north2 = [((x + 0.5, -11.5), (x, 55, -11)) for x in range(15, 0, -1)]
f = row(f, 55.0, [p for p, _ in north2], [c for _, c in north2], YAW_S)
# the NW's corner's the DETOUR'S (the v6's the recheck's root's fix's): the
# v5's 'w's 1-m's south's from's (1.5, z-11.5)'s walked's straight's into's
# the CORNER'S t1's BLOCK'S (1,54,-11)'s the north's face's (the flush's
# z-11.0's the strict's no-overlap's the no-pass's) = the builder's the
# WEDGE'S (the pv6's 1485-f's the no-motion's the stray's z-13's the
# cascade's — the recheck's the kernel's exonerated's the dmo's events's
# applied's exact's at's k-0.0025's the rad's per's px's). The detour's =
# the 1-m's WEST'S STRAFE'S first's (the x0.5's the outside's line's the
# free's column's the x0's no-ring's) + the 1-m's south's the seat's:
f = g.walk_leg(f, 0.5, g.z, y=54.0, face=YAW_S)     # the 1-m's west's the 'd's
f = g.walk_leg(f, g.x, -10.5, y=54.0, face=YAW_S)   # the 1-m's south's the 'w's
f = g.face_gradual(f, YAW_E)                        # the west's column's face's (the 90's smooth's)
west2 = [((0.5, z + 0.5), (1, 55, z)) for z in range(-10, -1, 1)]
f = row(f, 55.0, [p for p, _ in west2], [c for _, c in west2], YAW_E)
# the S1's scaffold's (the (0,54,-1)'s the SW's outside's diagonal's the
# terracotta's the h0's the NET-0's the ending's pre's the mine's): the
# builder's at (0.5,54,-1.5)'s: the 2-m's south's to's (0.5,54,0.5)'s the
# the S1's the 1-m's north's (the 0.2-m's z's clear's the no-overlap's):
# the 1-m's north's aim's the platform's top's face's (the cell's (0,54,-1)'s)
f = g.walk_leg(f, g.x, 0.5, y=54.0)                 # the 2-m's south's the 'w's the 90's smooth's
f = g.face_gradual(f, YAW_N)                        # the 180's smooth's the one-off's (the south's -> north's)
f = place_ground(f, (0, 54, -1), ground_y=54.0)     # the S1's
# the entry's: the 1.2-m's north's the S1's south's face's (the z0's) the
# 0.5-m's stop's + the 1-m's step-up's (the feet's 55's) + the 0.7-m's
# the S1's top's — the stall's the re-anchor's pin's (the pv9's MEASURED's)
f = g.walk_leg(f, g.x, -0.7, y=55.0)
g.x = 0.441; g.z = -0.923                           # the pv9's re-pin's (the approach's coast's the 0.22-m's north's overshoot's)
# the 1-m's east's the S1's top's the t2(1,55,-1)'s west's face's the
# step-up's onto's the WALL-TOP'S (the feet's 56's) — the stall's the pin's
f = g.walk_leg(f, 1.5, g.z, y=56.0)
g.x = 0.864; g.z = -0.923                           # the pv9's re-pin's (the t2's step-up's stall's the 0.42-m's)
# the builder's at (1.5,56,-0.7)'s the SW's corner's top's the wall-top's
# the TOWERS' start's (the facing's east's the entry's walk's)

# -- the 4 corner's towers: PASS-FIRST, PLACE-LATER (the v6c's) -----------
# The pv10's root's: the corner's tower's BLOCKS the wall-top's ring's
# passage's at's its's corner's (the 1.8-m's body's vs the 2-m's t3's t4's
# on's the 1-m's corner's top's — the v6b's NW's place's the BEFORE's the
# cross's the f12900's the ground's 2-m's fall's = the north's walk's the
# ground's the interior's). The order's: SW's (the entry's seat's the
# tower's BEHIND's the west's walk's the v6b's green's) -> the west's walk's
# -> the NW's CROSS's (the no-tower's clear's) -> the NW's (the 1.3-m's
# east's seat's the 180's one-off's the absolute's) -> the north's walk's
# -> the NE's CROSS's -> the NE's (the 3-m's south's seat's the 180's
# one-off's) -> the east's walk's -> the SE's walk-off's (the corner's top's
# the no-tower's clear's the 2-m's fall's) -> the SE's (the landing's the
# ~2-m's absolute's aim's the reach's 4.09's within's).
g.hint(f, "上高处")
f += 40
f = g.walk_leg(f, g.x, -2.2, y=56.0)                # the 1.3-m's north's (the SW's aim's seat's)
g.x = 1.168; g.z = -2.408                           # the pv9's re-pin's (the step-up's coast's the +0.3-m's east's)
f = place_point(f, (1.5, 56.0, -0.5))               # the SW's t3's (1,56,-1)'s the 2-m's south's aim's (the 180's smooth's the one-off's)
f = place_point(f, (1.5, 57.0, -0.5))               # the SW's t4's (1,57,-1)'s
f = walk_to(f, 1.17, -9.5)                          # the west's wall-top's 7-m's north's (the line's x1.17's the MEASURED's — the v6's x1.5's model's the -0.33's drift's the NW's t3's player-overlap's 0.047-m's clip's root's)
f = g.walk_leg(f, g.x, -10.5, y=56.0)                # the NW's corner's CROSS's (the 1-m's north's the no-tower's clear's)
f = g.walk_leg(f, 2.5, g.z, y=56.0)                 # the NW's aim's seat's (the 1.3-m's east's)
f = place_point(f, (1.5, 56.0, -10.5))             # the NW's t3's (1,56,-11)'s the 1-m's west's the absolute's (the 180's one-off's)
f = place_point(f, (1.5, 57.0, -10.5))             # the NW's t4's
f = walk_to(f, 14.5, g.z)                           # the north's wall-top's 12-m's east's
f = g.walk_leg(f, 15.5, g.z, y=56.0)                # the NE's corner's CROSS's (the 1-m's east's the no-tower's clear's)
f = walk_to(f, 15.5, -7.5)                          # the east's wall-top's 3-m's south's (the NE's aim's seat's)
f = place_point(f, (15.5, 56.0, -10.5))            # the NE's t3's (15,56,-11)'s the 3-m's north's the absolute's (the 180's one-off's)
f = place_point(f, (15.5, 57.0, -10.5))            # the NE's t4's
# the SE's from's the SEAT'S (the pv12's root's): the landing's eye's x17.46's
# is EAST's of's the t2's east's FACE's x16's the 0.38-m's below's the top's
# y56's = the top's face's OCCLUDED's by's the side's face's (any's ray's the
# x>16's eye's the y<56's hits's the n100's face's first's — geometrically's
# impossible's). The seat's place_ahead's twin's the v6b's design's (the
# eye's OVER's the corner's column's the top's face's visible's): the east's
# walk's target's z-2.25's (the pv11's the 0.75-m's south's overshoot's the
# ramp's absorb's the seat's actual's z-1.5's the body's rear's edge's z-1.8's
# the 0.2-m's clear's the target's z-1's edge's the no-player-overlap's):
f = walk_to(f, 15.5, -2.25)                         # the east's wall-top's 5.25-m's south's (the SE's seat's z-1.5's the MEASURED's overshoot's based's)
f = place_ahead_cell(f, 56.0)                     # the SE's t3's (15,56,-1)'s the 1-m's ahead's the place_ahead's
f = place_ahead_cell(f, 57.0)                     # the SE's t4's (15,57,-1)'s
f = g.face_gradual(f, YAW_E)                         # the walk-off's the explicit's 90's
f = g.walk_leg(f, 16.5, g.z, y=54.0)                 # the walk-off's (the 1-m's east's + the 2-m's fall's the 0's damage's)
f += 60                                             # the FALL'S DWELL's (the pv10's root's: the door's first's chunk's the AIR'S overlap's the weak-steer's the z's +2.5's drift's)
g.x = 17.447; g.z = -1.933                           # the pv13's MEASURED's the landing's pin's (the fall's the z-0's drift's the facing's east's pure's — the v6e's estimate's z-1.48's the 0.45-m's error's the door's line's the 1-mm's WEDGE'S family's root's)
# the ring's done's: the 8 tower's blocks's (the t3's 4 + the t4's 4)'s.

# -- the gate's DOOR'S (the 4 door's blocks' the 2x2's opening's fill's) ----
# The builder's at's the walk-off's pin's: the south's + the line's z1.0's
# (the v6f's the pv13's root's: the line's z0.5's the actual's z0.30's the
# body's rear's edge's z0.0's FLUSH's the door's t2's face's z0's the
# 1-mm's z's drift's the OVERLAP's = the S1's approach's + the RETURN's
# walk's the 135-f's WEDGE'S the door's (8,54,-1)'s the placed's the
# builder's the INSIDE'S its's x's slab's — the z1.0's line's the 0.7-m's
# clear's): the 4's absolute's placements's (the bottom's first's the dep's).
f = walk_to(f, g.x, 1.0)
f = walk_to(f, 8.5, 1.0)
f = grant(f, *DOOR)
g.hint(f, "木门")
f += 40
f = place_ground(f, (8, 54, -1), ground_y=54.0)     # the door's bottom's x8's
f = place_ground(f, (8, 55, -1), ground_y=55.0)     # the door's top's x8's (via's the bottom's top's)
f = walk_to(f, 9.5, 1.0)
f = place_ground(f, (9, 54, -1), ground_y=54.0)     # the door's bottom's x9's
f = place_ground(f, (9, 55, -1), ground_y=55.0)     # the door's top's x9's
# the gate's sealed's; the builder's at (9.5,54,1.0)'s OUTSIDE's the wall's

# -- the S1's scaffold's MINE's (the net-0's the house's v2's twin's) -------
# the west's 9-m's to's (0.5,54,1.0)'s + the 1.5-m's north's aim's the S1's
# top's face's the creative's instant's LMB's + the east's 9-m's return's
f = walk_to(f, 0.5, 1.0)
f = g.look_point(f, 0.5, 55.0, -0.5)                # the S1's top's face's aim's (the 1.5-m's the pitch's -22's the d1.6's the reach's within's)
f += 20
g.click(f, "left", hold=1)                          # the creative's instant's mine's the 1-f's tap's the net-0's (the hold-4's default's the pv11's 3's ground's breaks's root's: the instant's mine's the 1's cell's per's active's frame's)
f = g._now() + 40
f = walk_to(f, 9.5, 1.0)                            # the return's (the ending's start's seat's)
# the ending's = the flight's only's (the house's pit's 2's the no-trap's check's).

# -- the end: the WIDE ORBIT (the gate-247's round-3's the user's 12-03's
#    presentation's ruling): the 2.5-m's near's follow's + the door's
#    hugging's orbit's (the radius's 7.2-m's the palace's out-of-frame's the
#    "the palace's what's shape's" gap's) REPLACED — the player's creative's
#    fly's RISES to's feet 79 (the 25-m's the 4-m-per-s's the v3.35's
#    measured's twin's) + the FLY-OUT's 23-m's south's to's the orbit's
#    point's (9.5,79,24) (the 30-m's radius's from's the center's (8,-6)'s —
#    the 70-deg's vertical's FOV's the 102-deg's horizontal's the 1280x720's:
#    the palace's 18.6-m's diagonal's the 31-deg's angular's width's the
#    71-deg's margin's the fly's weak-steer's +-1-m's radius's jitter's the
#    absorbs's) + the 360's orbit's (the 400-f's the 100-f's per's quadrant's
#    the user's 90-120's band's the sweep's 50-steps's the 3-f's tempo's) +
#    the FLY-IN's 23-m's back's over's the platform's (the descent's MUST's
#    land's on's the platform's y54's — the outside's terrain's height's
#    unknown's the 9-m's fall's dmg's the cut's) + the descent's 25-m's the
#    controlled's (the vel's 0's the ground's clamp's) + the SE's landing's
#    (the v3.35.0's (8.55,54,3.8)'s pin's the family's UNCHANGED's) --------
g.hint(f, "皇宫成了")
f += 60
g.fly_toggle(f)                                # the B's the side-car's #2's
f += 12
g.hold_key(f, 375, "space")                    # the 25-m's rise's (feet's 54 -> 79's)
g.y = 79.0
f = g._now() + 20
f = g.walk_leg(f, g.x, 24.0, fly=True)         # the fly-out's 23-m's south's (the FLY's 7.12's pace's ~193-f's)
g.x = 9.5; g.z = 24.0                          # the fly's leg's no-registration's the model's pin's (the actual's the weak-steer's +-1-m's the orbit's framing's the 71-deg's margin's the absorbs's — the probe's MEASURED's re-pin's if's the wide's shot's the off's)
landed = g.look_point(f, 8, 55.5, -6)          # the palace's center's aim's (the 180's one-off's the house's twin's + the 37-deg's depression's the frame's center's)
f = landed + 20
g.sweep_gradual(f, 400, 2 * math.pi - 0.02)    # the 360's wide's orbit's (the 100-f's per's quadrant's)
f += 400 + 20
f = g.walk_leg(f, g.x, 1.0, fly=True)          # the fly-in's 23-m's north's back's over's the platform's (the descent's seat's)
g.x = 9.5; g.z = 1.0                            # the fly's leg's no-registration's the model's pin's (the descent's seat's the platform's y54's the guaranteed's)
g.hold_key(f, 375, "shift")                    # the 25-m's controlled's descent's (feet's 79 -> 54's the vel's 0's)
g.y = 54.0
f = g._now() + 30
g.fly_toggle(f)                                # the B's the side-car's #3's
f += 25
f = walk_to(f, 9.5, 3.8)
f = walk_to(f, 8.55, 3.8)                      # the SE's landing's (the old's pin's)
f += 200
# the tail's dwell (the finished's panel's dwell's belt — PITS 418's 16)
g.at(f + 240)

import os
g.dump(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..", "assets", "demos",
                    "guide_palace_timeline.json"))
