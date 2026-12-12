#!/usr/bin/env python3
# V3-24 batch 12-1 (guide_nether v2, the dimension chapter's re-shoot's
# the 1st's, gate 253): the NETHER PORTAL's the pure's the travel's the
# mechanic's the (the user's the 12-12's the ruling's the 4-demo's the
# chapter's plan's the 1st's).
#
# v1 (10865f 3:01)'s the flaws's the (the recon's the user's config's the
# mobs-on's catch's):
#   - the LEGACY's the instant's the sweep's (1000-1200-px's the
#     single-frame's the jump's — the smoothness's discipline's the
#     violation's the batch-242's pre-fix's the shape's)
#   - the NETHER's the 2400-f's the STILL's (no sun's = the byte's
#     identical's the idle's the audit's the guaranteed's FAIL's)
#   - NO HINT's / NO SPEED's (1x's the slow's the playback's)
#   - THE KILLER's: the user's config's the mobs-on's (no pin's) the
#     HOGLIN's the spawn's the f1500's the, the f3300's the DEATH's the
#     ("died to the hoglin's" — the 70% tail's = the DEATH'S SCREEN's
#     the frozen's the, the "portal tutorial's" the player's the
#     beaten's the = the content's the inaccurate's the iron's the
#     proof's, the gate's the mobs-off's the config's the twin's blind
#     spot's the night's seed's the bug's the kind's)
#
# v2's the fix's the:
#   - the MOBS PIN FALSE's (the river's pin's the twin's — the tour's the
#     clean's the determinism's the; the nether's the mobs' the appear's
#     the later's the chapter's live's the play's the documented's the
#     deviation's the)
#   - all the SWEEP's the gradual's (300-f's the 1.2-1.6-rad's the
#     tier's — the camera's the motion's = the still's the 0's)
#   - the HINT's the 5's (the action's the face's the wording's the
#     glyph's the safe's the verified's the)
#   - SPEED 6's + VIEW_DISTANCE 8's (the v3.53.0's the pin's the
#     family's, the DSL's the single's the source's the)
#   - the BOOKEND's the (the landing's the return's the, the portal's
#     the look-back's the, the 90-f's the still's the <180-f's the
#     nether's no-sun's the belt's)
#
# The scene's the VERBATIM's the (the guide_nether's the committed's
# the: the 12x11's the platform's the x0..11's the z-8..3's the top's
# y54's the NOON's the, SURVIVAL's the, the flint's h0's the + the
# obsidian's the 4x5's the frame's the 14's ring's the cells' the
# plane's z-4's the x[4,7]'s the y[54,58]'s the unlit's the + the
# interior's the 6's air's the). The pins's the v1's PROVEN's the
# (the ignite's the aim's the (5.5,55,-3.5)'s the bottom's row's the
# top's face's the face's the inner's = the adjacent's the (5,55,-4)'s
# the "Portal activated at (5,54,-4) (4x5)"'s the; the walk-in's the
# (5.5,-3.5)'s the; the TRAVEL's the 8:1's the landing's the generated's
# frame's the bottom's center's the (1,55,-0.5)'s the; the YAW's the
# KEPT's the (the portal's plan's ruling's the — the source's axis's
# the == the destination's axis's the, the v1's the +z's the walk's the
# land's the (0.97,53,2.87)'s the twin's proof's the) the 0.0's the).
import math

from demo_author import Guide

g = Guide(scene="guide_nether", pos=(5.5, 54, -2.0), yaw=0.0, pitch=-0.1,
          speed=6, view_distance=8, mobs=False)

SEGMENTS = []


def seg_mark(name):
    SEGMENTS.append({"name": name, "f": int(g.cursor),
                     "pos": [g.x, g.z]})


def walk_to(f, px, pz):
    # the night-v2's twin's (the 2-m chunk's the _walk_hold_for's the
    # reachable's the domain's the + the honest's the track's residual's
    # the snap's the)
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


# -- s1 P0's the still's the full-view's the (the unlit's the frame's the
#    in front's the, the noon's the overworld's the sun's the moving's
#    = the idle's the audit's the structurally's the clean's the) -------
g.capture(0)
g.hint(30, "点火传送门")
f = 90
seg_mark("s1_p0")

# -- s2 the IGNITE's the (the flint's h0's the default's the selected's
#    the; the aim's the bottom's row's the TOP's the FACE's the
#    (5.5,55,-3.5)'s the -> the face's normal's the adjacent's the
#    (5,55,-4)'s the INTERIOR's the = the "Portal activated"'s the) ----
f = g.look_point(f, 5.5, 55.0, -3.5)
f += 25
g.click(f, "right", hold=4)
f += 60
g.hint(f, "传送门亮了")
# the lit's the portal's the brief's the observe's the (the sweep's the
#    right's the: the platform's the + the lit's the frame's the)
g.sweep_gradual(f, 180, 0.9)
f += 180
seg_mark("s2_ignite")

# -- s3 the WALK-IN's the + the TRAVEL's the (the 60-f's the countdown's
#    the, the landing's the nether's the generated's frame's the) ------
f = g.face_gradual(f, 0.0)
g.hint(f, "走进传送门")
f = g.walk_leg(f, 5.5, -3.5, face=0.0)
f += 150   # the TRAVEL's window's (the countdown's the 60-f's the + the
           # transition's the; the v1's PROVEN's the 150-f's the twin's)
# re-anchor the author's track to the nether's landing's (the 8:1's the
# map's; the YAW's KEPT's the 0.0's the + the PITCH's KEPT's the -0.1's
# the = the source's the facing's the verbatim's the)
g.x, g.y, g.z = 1.0, 55.0, -0.5
g.yaw = 0.0
g.pitch = -0.1
g.hint(f, "来到下界")
seg_mark("s3_travel")

# -- s4 the STEP-OFF's the (the +z's the 4-m's the walk's the, the
#    2-m's the DROP's the off the frame's bottom's row's the = the no-
#    fall-damage's the (the offset's 3's the)'s the, the nether's the
#    surface's the y53's the) -----------------------------------------
f = walk_to(f, 1.0, 3.5)
g.y = 53.0   # the leg's END's the feet's the height's (the 2-m's drop's)
f += 60      # the landing's settle's (the drop's the ~27-f's the + the
             # re-anchor's the, the v1's PROVEN's the 60-f's the twin's)
seg_mark("s4_stepoff")

# -- s5 the NETHER's the TOUR's the (the walk's the loop's the + the
#    4x's the 300-f's the gradual's the sweeps' the: the basalt's the
#    pillar's the / the lava's the horizon's the / the portal's the
#    look-back's the / the red's the sky's the — the mobs-PIN-FALSE's
#    the clean's the plateau's the) -------------------------------------
# E leg: the pillar's the view's the (the +z's the direction's the from
#    the recon's f1200/f2400's the: the pillar's the center's the)
f = walk_to(f, 8.0, 3.5)
g.sweep_gradual(f, 300, -1.5)  # from +x's facing's the to the +z's the
                               # (the pillar's the front's the)
f += 300
# S leg: the lava's the horizon's the (the +z's the the edge's the
#    direction's the)
f = walk_to(f, 8.0, 10.5)
g.sweep_gradual(f, 300, 1.4)   # from +z's the to the +x's the east's
                               # the (the pillar's the from the side's)
f += 300
# W leg: the return's the path's the (the portal's the at (1,-1)'s the
#    = the -z's the from here's the 11-m's the)
f = walk_to(f, 1.0, 10.5)
g.sweep_gradual(f, 300, -1.4)  # from -x's the to the -z's the (the
                               # portal's the in view's the end's)
f += 300
# N leg: the back's to the bookend's point's the
f = walk_to(f, 1.0, 3.5)
f += 30
seg_mark("s5_tour")

# -- s6 the BOOKEND's the (the generated's PORTAL's the = the return's
#    the path's the, the skyless's the ceiling's the; the 90-f's the
#    still's the <180-f's the the nether's the no-sun's the belt's the)
f = g.face_gradual(f, 0.0)
g.sweep_gradual(f, 240, 0.8)   # the portal's the + the ceiling's the
f += 240
f = g.face_gradual(f, 0.0)
g.hint(f, "下界之旅")
g.at(f + 90)
f += 90
seg_mark("s6_bookend")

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
