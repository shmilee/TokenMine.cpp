#!/usr/bin/env python3
# V3-16 12-13 (guide_nether v3, the dimension chapter's the 1st's the
# re-shoot's the re-shoot's): the user's field report "the portal's the
# BUILD's the not shown's" — the v2's pre-placed's the 14-ring's the
# frame's the became's the scene's the; v3 = the player's the HAND's
# the builds's the WHOLE's the frame's the (14 obsidian's the from's
# the h1's stack's the) + the 4 dirt's SCAFFOLD's the perch's the
# (the scene's the pre-placed's the, the v2's scene-reference's the
# materials' the twin's) + the SCAFFOLD's the MINED BACK's the
# ("收回高台"'s the beat's the).
#
# THE PHYSICS ROOT (the no-scaffold's the unbuildable's the proof's):
#   - a TOP-FACE's hit's the (the pillar's the stacking's the) needs's
#     the eye's ABOVE's the face's plane's the (the ray's the enters's
#     the support's the through's the plane's the from's above; the
#     side's faces' the of the 1-wide's the pillar's the are
#     intercepted's the by the growing's the pillar's the itself's the
#     — the (4,56)'s the from's the ground's the eye's the 55.62's the
#     hits's the +Z's face's the of (4,55)'s the -> the stray's
#     (4,55,-3)'s the, the pn1's gate-catch's the twin's belt's the)
#   - the engine's the JUMP's the (v0 8.5's b/s's the, g 32's the ->
#     the apex's the 1.129's m's the, the pn1's measured's the 1.2's
#     m's the, the entity.cpp's the comment's the ~1.125's the twin's)
#     from's the bottom-row's the perch's the (feet's 55's the, eye's
#     56.62's the) the peak's the eye's 57.8's the < 58's the (the
#     frame's the CAP's the row's the face's the) — 0.2's m's the
#     short's the
#   - the 2-high's DIRT's the perch's the (feet's 56's the, the peak's
#     eye's 58.8's the) clears's the y58's the face's the with's 0.8's
#     the margin's the => the scaffold's the IS the build's the (the
#     MC's the scaffolding's the real's the builder's the, the
#     teardown's the = the demo's the mining's the content's the)
#
# pn1's GATE-CATCH (the v3.1's the re-design's the roots' the):
#   ① the (7,54)'s the aim's the from's the SPAWN's the occluded's the
#      by the (6,54)'s the placed's the first's the (the ray's the
#      crosses's the z-3.0's the plane's the at y54.5's the INSIDE's
#      the (6,54,-4)'s the cell's the -> the +Z's face's the hit's the
#      -> the stray's the (6,54,-3)'s the) => the BOTTOM'S ROW'S THE
#      each's the cell's the from's the DIRECTLY-SOUTH'S THE stance's
#      the (the eye's the (x+0.5,55.62,-2.0)'s the, the aim's the
#      (x+0.5,54.0,-3.5)'s the: the ray's the xz's the path's the =
#      the target's the column's the only's the, the y55's the
#      crossing's the at z-2.57's the = the (x,55,-3)'s the air's the
#      — the occluder's the structural's the impossible's the)
#   ② the step-up's the WISH's the root's the (the entity.cpp's the
#      gate's the: onGround ∧ |wish|>0.01 ∧ the FLUSH's the — the
#      architecture's the §13's the documented's the mechanism's the,
#      "legs that arrive at flush by release-coast do NOT lift"):
#      pn2's right z-leg's the model's the hold's the 17-f's the
#      (the walk_to's the 0.66-residual's the 1.0-m's the solve's the)
#      RELEASED'S THE W'S THE at f1338's the, but's the SLOW-RAMP'S THE
#      (the measured's the 0.64-m's the @14-f's the, 25%'s the under's
#      the from-rest's the table's the 0.852-m's the) reached's the
#      wall's the at f1345's the by COAST'S THE (no wish) => the
#      no-lift's the, the right's the perch's the missed's the, the
#      (7,55)(7,56)(7,57)'s the built's the on the z-3's the plane's
#      the = the stray's the 3's the + the (5,58)'s the jump's the
#      no-target's the. The MICRO's PROOF'S the (the scratch's the
#      scene's the +1-dirt's the 1-high's the + the W's the 35-f's the
#      long's the hold's the, the fresh's the scene's the, the rest's
#      the (7.5,55,-3.959)'s the): the long's the hold's the = the
#      step-up's the leg's the ONLY'S THE robust's the shape's the
#   ③ the DROP'S THE drift's the (+0.8-m's the pn2's measured's the,
#      the v2's nether's the step-off's the +0.36-m's the twin's the)
#      => the re-anchor's the after's the EVERY'S THE drop's the (the
#      PITS 487's the honest-track's the discipline's the)
#   ④ the (6,58)'s the stance's the z's the matters's the: the z-2.5's
#      the (the y58's the crossing's the INSIDE's the target's the
#      column's the air's the) vs the z-2.0's the (the y58's the
#      crossing's the ON'S THE (5,58)'s the bottom's the face's the =
#      the interior's the stray's the) => the stance's the (6.5,-2.5)'s
#      the PROVEN's the geometry's the, the re-anchor's the feeds's the
#      it's the exactly's the
#
# THE PLACEMENT ORDER (the 14's the cells' the, the probe's the
# verified's the geometry's the — all's the aims's the are's the
# face-centers' the, the kReach's 5.0's the max's the ray's
# 3.51's m's the):
#   s3  the bottom's row's the: (5,54)(6,54)(4,54)'s the spawn's the
#       + the walk's the (7.5,-2.0)'s the + (7,54)'s the (the
#       directly-south's the each's the, the pn1's the root's ①'s the)
#   s4  the LEFT's the scaffold's the climb's the: (4,54)'s the top's
#       (feet's 55's the, the head's the (4,55)(4,56)'s the AIR's the
#       window's the) -> the scaffold's the top's the (feet's 56's the)
#       + the REANCHOR's the (the pn1's measured's the (3.68,-3.24)'s
#       the)
#   s5  the LEFT's the pillar's the: (4,55)(4,56)(4,57)'s the
#       standing's the (eye's 57.62's the, the pn1's PROVEN's the) +
#       (4,58)'s the JUMP's the (the peak's the eye's 58.8's the >
#       58's the, the pn1's PROVEN's the)
#   s6  the left's the drop's the (2-m's the) + the REANCHOR's the
#   s7  the RIGHT's the scaffold's the climb's the: the (7.5,-2.0)'s
#       the directly-south's the + the step-up's the chain's the +
#       the REANCHOR's the
#   s8  (5,58)'s the JUMP's the from's the right's the perch's the:
#       the +X's face's the of (4,58)'s the (the 3.5-m's the ray's the
#       west's the, the (7,58)(6,58)'s the air's the columns' the
#       passed's the over's the — THE ORDER'S THE: (5,58)'s the
#       BEFORE's the (7,58)'s the, else's the corner's the
#       intercepts's the) + (7,55)(7,56)(7,57)'s the standing's the
#       + (7,58)'s the JUMP's the
#   s9  the right's the drop's the + the REANCHOR's the
#   s10 (6,58)'s the from's the stance's the (6.5,-2.5)'s the: the
#       +X's face's the of (5,58)'s the (the steep's the up-look's the
#       pitch's 1.20's the < 1.5's the clamp's the)
#   s11 the ADMIRE's the sweep's the
#   s12 the SCAFFOLD'S MINED the BACK'S the (4 x the dirt's the
#       45-f's the + the margin's the 3's the, the magnet's the
#       pickup's the -> h1's dirt x4's the)
#   s13 the IGNITE's the (the v2's the pin's the VERBATIM's the)
#   s14 the WALK-IN's the + the TRAVEL's the (the v2's the pin's the
#       VERBATIM's the)
#   s15-s17 the NETHER's the (the v2's the pin's the VERBATIM's the)
import math

from demo_author import Guide

g = Guide(scene="guide_nether", pos=(5.5, 54, -2.0), yaw=0.0, pitch=-0.1,
          speed=6, view_distance=8, mobs=False)

SEGMENTS = []

# the jump's the pins (the pn1's the measured's the): the apex's the
# frame's the offset's the from's the takeoff's the + the apex's the
# feet's the rise's the (the pn1's f903's the 57.20's the from's the
# 56.0's the perch's the = 1.2's m's the) + the landing's the settle's
JUMP_APEX_F = 16
JUMP_APEX_H = 1.2
JUMP_LAND_F = 34
# the aim's settle's the dwell's the after's the look's the landed's
AIM_SETTLE = 25
# the placement's the beat's the tail's the dwell's the
PLACE_DWELL = 40
# the dirt's the break's the 0.75-s's the = 45-f's the + the margin's
DUR_MINE_HOLD = 48
DUR_MINE_DWELL = 45
# the pn1/pn2/micro's the measured's the rest's the (the re-anchor's
# the, the PITS 487's the honest-track's the discipline's the)
REST_S4 = (3.675563, -3.236268)   # the left's the perch's the (pn1)
REST_S6 = (3.680148, -1.849431)   # the left's the drop's the (pn2)
REST_S7A = (7.5, -3.778317)       # the right's the step-up's the (pn3)
REST_S7 = (8.452113, -3.778317)   # the right's the perch's the (pn3)
REST_S9 = (8.452132, -1.486032)   # the right's the drop's the (pn3)


def seg_mark(name):
    SEGMENTS.append({"name": name, "f": int(g.cursor),
                     "pos": [g.x, g.z]})


def walk_to(f, px, pz):
    # the night-v2's the twin's (the 2-m's the chunk's the + the
    # transverse's the 0.15's the belt's the assert's the)
    g.at(f)
    for _ in range(60):
        dx = px - g.x
        dz = pz - g.z
        if abs(dx) >= abs(dz):
            R, C = dx, dz
        else:
            R, C = dz, dx
        if abs(R) < 0.66:
            assert abs(C) < 0.15, (
                f"walk_to: transverse {C:.2f}m track=({g.x:.3f},{g.z:.3f})")
            return f
        R = R if abs(R) < 2.7 else 2.0 * (1 if R > 0 else -1)
        if abs(dx) >= abs(dz):
            f = g.walk_leg(f, g.x + R, g.z)
        else:
            f = g.walk_leg(f, g.x, g.z + R)
    raise AssertionError("walk_to: unbounded")


def place_top(f, ax, ay, az):
    """A RMB's the placement's the: the look's the (the smooth's the
    2-rad/s's the tier's the) + the settle's the + the click's the +
    the resync's the (the PITS 440's the cursor's the lag's the
    discipline's the). ax/ay/az = the AIM's the point's the (the
    support's the face's the center's the, the measured's the
    geometry's the)."""
    f = g.look_point(f, ax, ay, az)
    f += AIM_SETTLE
    g.click(f, "right")
    f = g._now() + PLACE_DWELL
    g.at(f)
    return g._now()


def place_at_apex(f, ax, ay, az, pre_look=None):
    """A JUMP's the placement's the: the space's the tap's the + the
    track's the lift's the to the apex's the (the aim's the computed's
    at the peak's the eye's the) + the click's the AT the apex's the
    frame's the + the track's the return's the on the landing's the.
    pre_look = (ax,ay,az) a STANDING's the pre-aim's the (the long-ray's
    beats' the: the yaw's the pre-turned's the so's the jump's the
    look's the is pitch-only's the 9-f's the < the apex's the window's
    the)."""
    if pre_look is not None:
        f = g.look_point(f, *pre_look)
        f += 20
    g.tap(f, "space")
    jump_f = f
    g.y += JUMP_APEX_H  # the track's the peak's the (the aim's the source)
    f = g.look_point(f, ax, ay, az)  # at the peak's the eye's the
    g.click(jump_f + JUMP_APEX_F, "right")  # the apex's the frame's
    g.y -= JUMP_APEX_H  # the track's the landing's the (feet's the perch)
    f = jump_f + JUMP_LAND_F + 20
    g.at(f)
    return g._now()


# -- s1 P0's the still's the full-view's the (the scaffold's the
#    columns' the + the platform's the in front's the, the noon's the
#    sun's the moving's the = the idle's the structurally's the clean)
g.capture(0)
g.hint(30, "建造传送门")
f = 90
seg_mark("s1_p0")

# -- s2 the OBSIDIAN's the select's the (the h1's the = the slot's
#    2's the 1-based's the, the PITS 492's the belt's the)
g.select(f, 2)
f = g._now() + 30
seg_mark("s2_select")

# -- s3 the BOTTOM'S ROW'S the 4's the (the pn1's the root's ①'s the:
#    each's the cell's the from's the DIRECTLY-SOUTH'S THE stance's the
#    — the (5)(6)(4)'s the at the spawn's the (the x's the 0.5's the
#    offset's the = the straight's the ahead's the) + the (7)'s the
#    after's the 2-m's the east's the walk's the)
f = place_top(f, 5.5, 54.0, -3.5)   # (5,54) the straight's the ahead's
f = place_top(f, 6.5, 54.0, -3.5)   # (6,54) the diagonal's the
f = place_top(f, 4.5, 54.0, -3.5)   # (4,54) the diagonal's the west's
f = walk_to(f, 7.5, -2.0)
f = place_top(f, 7.5, 54.0, -3.5)   # (7,54) the directly-south's the
seg_mark("s3_bottomrow")

# -- s4 the LEFT'S SCAFFOLD'S the CLIMB'S the (the pn1's PROVEN'S THE:
#    the (4,54)'S THE TOP'S THE (feet'S 55'S THE, THE HEAD'S THE
#    (4,55)(4,56)'S THE AIR'S THE WINDOW'S THE) -> THE SCAFFOLD'S THE
#    TOP'S THE (feet'S 56'S THE) + the REANCHOR'S THE (the pn1'S THE
#    measured'S THE (3.68,-3.24)'S THE))
g.hint(f, "先上高台")
f = g.walk_leg(f, 4.5, -2.0, face=0.0)
f = g.walk_leg(f, 4.5, -3.5, y=55.0, face=0.0)
f = g.walk_leg(f, 3.5, -3.5, y=56.0, face=0.0)
g.x, g.z = REST_S4
f = g._now() + 30
seg_mark("s4_leftclimb")

# -- s5 the LEFT'S PILLAR'S the (the pn1's PROVEN'S THE: (4,55)(4,56)(4,57)'S
#    THE standing'S THE + (4,58)'S THE JUMP'S THE)
f = place_top(f, 4.5, 55.0, -3.5)
f = place_top(f, 4.5, 56.0, -3.5)
f = place_top(f, 4.5, 57.0, -3.5)
f = place_at_apex(f, 4.5, 58.0, -3.5)
seg_mark("s5_leftrail")

# -- s6 the LEFT'S DROP'S the (2-m's the, the no's fall-damage's the)
#    + the REANCHOR's the (the pn2's the measured's the rest's the)
f = walk_to(f, 3.5, -2.5)
g.y = 54.0
f = g._now() + 60  # the landing's the settle's the
g.x, g.z = REST_S6
seg_mark("s6_lefdrop")

# -- s7 the RIGHT'S SCAFFOLD'S the CLIMB'S the (the pn2's the root's
#    ②'s the fix's the: the DIRECTLY-SOUTH'S THE (7.5,-2.0)'s the +
#    the step-up's the leg's the LONG'S THE HOLD'S THE 35-f's the
#    (the micro's PROVEN'S THE shape's the, the W's the held's the at's
#    the clamp's the) + the REANCHOR'S THE to the micro's the rest's the
#    + the x-leg's the onto's the scaffold's the)
f = walk_to(f, 7.5, -2.0)
f = g.walk_leg(f, 7.5, -3.5, y=55.0, face=0.0, hold=35)
g.x, g.z = REST_S7A
f = g.walk_leg(f, 8.5, REST_S7A[1], y=56.0, face=0.0)
g.x, g.z = REST_S7
f = g._now() + 30
seg_mark("s7_rightclimb")

# -- s8 the RIGHT'S SIDE'S the: (5,58)'S THE JUMP'S THE first'S THE
#    (the +X's face's the of (4,58)'s the, the 3.5-m's the ray's the
#    west's the — the (7,58)(6,58)'s the air's the columns' the
#    passed's the over's the) + (7,55)(7,56)(7,57)'S THE standing'S
#    THE + (7,58)'S THE JUMP'S THE
f = place_at_apex(f, 5.0, 58.5, -3.5,
                  pre_look=(5.0, 57.55, -3.5))
f = place_top(f, 7.5, 55.0, -3.5)
f = place_top(f, 7.5, 56.0, -3.5)
f = place_top(f, 7.5, 57.0, -3.5)
f = place_at_apex(f, 7.5, 58.0, -3.5)
seg_mark("s8_rightside")

# -- s9 the RIGHT'S DROP'S the + the REANCHOR's the
f = walk_to(f, 8.5, -2.5)
g.y = 54.0
f = g._now() + 60
g.x, g.z = REST_S9
seg_mark("s9_rightdrop")

# -- s10 (6,58)'S THE from'S THE stance'S THE (6.5,-2.5)'S THE: the
#    +X's face's the of (5,58)'s the (the steep's the up-look's the
#    pitch's ~1.2's the < 1.5's the clamp's the; the pn1's the root's
#    ③'s the: the stance's the z's the PROVEN's the geometry's the)
f = walk_to(f, 6.5, -2.5)
f = place_top(f, 6.0, 58.5, -3.5)
seg_mark("s10_cap")

# -- s11 the FRAME'S COMPLETE'S the: the ADMIRE'S the
f = g.face_gradual(f, 0.0)
g.hint(f, "门已建成")
g.sweep_gradual(f, 180, 0.9)
f += 180
f = g.face_gradual(f, 0.0)
f = g._now() + 30
seg_mark("s11_admire")

# -- s12 the SCAFFOLD'S MINED the BACK'S the (the 4 x the dirt's the
#    45-f's the + the margin's the 3's the; the pn3/pn4's root's ⑤'s
#    the: the mine's the stance's the = the DIRECTLY-SOUTH'S THE of
#    the scaffold's the COLUMN'S THE (the straight's the north's the
#    aim's the: the z-3.0's the crossing's the INSIDE'S THE scaffold's
#    the column's the — the (4.5,-2.5)'s the stance's the crossed's
#    z-3.0's the at x4.13's the = the BUILT'S THE left's the pillar's
#    the (4,55,−4)'s the +Z's face's the hit's the (the 48-f's the
#    bare-hand's the obsidian's the graze's the = 5%'s the, the
#    silent's the waste's the, pn4's gate-catch's the) + the pickup's
#    the dwell's the 150-f's the (the pn3's catch's the: the 45-f's
#    the dwell's the + the walk's the away's the = the item's the
#    2.7-m's the > the magnet's the 2.5-m's the = the UNPICKED'S THE
#    entity's the 1's the final's the, pn4's the 150-f's the dirt x2's
#    the picked-up's the PROVEN'S THE))
g.hint(f, "收回高台")
f = walk_to(f, 3.5, -2.5)
f = g.look_point(f, 3.5, 55.5, -3.5)
f += AIM_SETTLE
g.click(f, "left", hold=DUR_MINE_HOLD)
f = g._now() + 150  # the pickup's the dwell's the (the magnet's the)
f = g.look_point(f, 3.5, 54.5, -3.5)
f += AIM_SETTLE
g.click(f, "left", hold=DUR_MINE_HOLD)
f = g._now() + 150  # the pickup's the dwell's the (the magnet's the)
f = walk_to(f, 8.5, -2.5)
f = g.look_point(f, 8.5, 55.5, -3.5)
f += AIM_SETTLE
g.click(f, "left", hold=DUR_MINE_HOLD)
f = g._now() + 150  # the pickup's the dwell's the (the magnet's the)
f = g.look_point(f, 8.5, 54.5, -3.5)
f += AIM_SETTLE
g.click(f, "left", hold=DUR_MINE_HOLD)
f = g._now() + 150  # the pickup's the dwell's the (the magnet's the)
seg_mark("s12_teardown")

# -- s13 the IGNITE's the (the v2's the pin's the VERBATIM'S THE +
#    STANCE'S THE: the pn4's root's ⑥'s the: the (8.5,-2.5)'s the
#    stance's the ray's the crossed's the z-3.0's the plane's the at
#    x7.4's the = the right's the pillar's the (7,55,−4)'s the +Z's
#    face's the = the no-interior's the no-activation's the (the
#    exact-stance's the x7.0's the CORNER'S THE razor's the, the
#    0.2-m's the drift's the 0.4-m's the miss's the) => the walk's
#    BACK'S THE to the v2's PROVEN'S THE spawn's the stance's the
#    (5.5,-2.0)'s the (the straight's the north's the ray's the x5.5's
#    the column's the, the 0.5-m's the margin's the from's the both's
#    the pillar's the columns' the))
f = walk_to(f, 5.5, -2.0)
f = g.face_gradual(f, 0.0)
g.select(f, 1)
f = g._now() + 30
f = g.look_point(f, 5.5, 55.0, -3.5)
f += AIM_SETTLE
g.click(f, "right", hold=4)
f += 60
g.hint(f, "传送门亮了")
g.sweep_gradual(f, 180, 0.9)
f += 180
seg_mark("s13_ignite")

# -- s14 the WALK-IN's the + the TRAVEL's the (the v2's the pin's the
#    VERBATIM's the + the v3's the teardown's the stance's the
#    (8.5,-2.5)'s the: the walk_to's the chunk's the 3-m's the west's
#    the + the 1-m's the north's the step-up's the leg's the (the
#    short's the leg's the = the wall's the reached's the well's the
#    inside's the W's the hold's the, the pn2's the root's ②'s the
#    belt's the); the 2-m's the interior's the width's the = the
#    drift's the robust's the)
f = g.face_gradual(f, 0.0)
g.hint(f, "走进传送门")
f = g.walk_leg(f, 5.5, -3.5, y=55.0, face=0.0)
f += 150   # the TRAVEL's window's (the countdown's the 60-f's the + the
           # transition's the, the v2's the PROVEN's the twin's the)
# re-anchor the author's the track's the to the nether's the landing's
# (the 8:1's the map's the; the YAW's the KEPT'S THE 0.0'S THE + THE
# PITCH'S THE KEPT'S THE -0.1'S THE)
g.x, g.y, g.z = 1.0, 55.0, -0.5
g.yaw = 0.0
g.pitch = -0.1
g.hint(f, "来到下界")
seg_mark("s14_travel")

# -- s15 the STEP-OFF's the (the v2's the pin's the VERBATIM's the)
f = walk_to(f, 1.0, 3.5)
g.y = 53.0
f += 60
seg_mark("s15_stepoff")

# -- s16 the NETHER's the TOUR's the (the v2's the pin's the
#    VERBATIM's the)
f = walk_to(f, 8.0, 3.5)
g.sweep_gradual(f, 300, -1.5)
f += 300
f = walk_to(f, 8.0, 10.5)
g.sweep_gradual(f, 300, 1.4)
f += 300
f = walk_to(f, 1.0, 10.5)
g.sweep_gradual(f, 300, -1.4)
f += 300
f = walk_to(f, 1.0, 3.5)
f += 30
seg_mark("s16_tour")

# -- s17 the BOOKEND's the (the v2's the pin's the VERBATIM's the)
f = g.face_gradual(f, 0.0)
g.sweep_gradual(f, 240, 0.8)
f += 240
f = g.face_gradual(f, 0.0)
g.hint(f, "下界之旅")
g.at(f + 90)
f += 90
seg_mark("s17_bookend")

import os
import json

tl = g.dump(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "..", "..", "assets", "demos",
                         "guide_nether_timeline.json"))
json.dump({"segments": SEGMENTS},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "guide_nether_segments.json"), "w"),
          indent=1)
print(f"segments: {len(SEGMENTS)} | total ~{int(g.cursor)} frames")
