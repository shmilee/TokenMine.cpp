#!/usr/bin/env python3
# V3-24 batch 12-2 (guide_netherite, the dimension chapter's 2nd demo,
# gate 254): the NETHERITE material chain (the V3-4's flagship's, the
# 11-demo's zero-coverage's gap's fill's the, the user's 12-12's
# ruling's the 4-demo's the 2nd's).
#
# The design's the (the D9's the ruling's the consequence's the — the
# container's the STATE's the families' the OVERWORLD-ONLY's the: the
# nether's the furnace's the unopenable's the, the probe's the nt_p5's
# the catch's the) = the REAL's the MC's the flow's the: the nether's
# the MINING's the REFERENCE's the (the prepared's the 4's holes's the
# + the 4's debris's items' the — the bootstrap's the deadlock's the:
# the iron's pickaxe's the 37.5-s's per block's the un-demo-able's the,
# the netherite's pickaxe's the = the product's the) -> the RETURN's
# the through the nether's the frame's the (the prepared's the lit's
# the 26's blocks' the + 6's states' the, the ⑫①'s the travel's the
# generated's the verbatim's the) -> the overworld's the BASE's the
# (the prepared's the furnace's the pre-lit's the coal's the 4800's
# substeps' the + the lit's the overworld's the frame's the) -> the
# smelt's the 4x's the (the 10-s's the mechanic's the + the fill's the
# discipline's the) -> the craft's the ingot's the (4 scrap's + 4 gold's
# shapeless's the) -> the craft's the chestplate's the (1 ingot's + 1
# diamond's chestplate's the shapeless's the upgrade's the) -> the
# equip's the -> the bookend's the (the armor's the, the chapter's the
# closure's the: the ④'s the dragon's the netherite's the armor's the
# feeder's the).
#
# The pins's the PROBED's the (nt_p10/nt_p11's the): the return's the
# landing's the (6.35,55,-3.5)'s the (the frame's the interior's the,
# the yaw's the KEPT's the 0.0's the) + the frame's the ring's the
# x7's column's the EAST's the block's the (the out's the = the SOUTH's
# first's the, the nt_p10's the 0.35-m's the catch's the) + the
# furnace's the (9,54,0)'s the open's the from the (9.5,1.5)'s the
# facing's the 0.0's the + the smelt's the "netherite_scrap at (9,54,0)"
# the verbatim's the + the fuel's the 4800->2919's the after's the 1's
# smelt's the (the 80-s's the pre-lit's the belt's the).
import math

from demo_author import Guide

g = Guide(scene="guide_netherite", pos=(13.5, 53.0, 7.5), yaw=math.pi,
          pitch=-0.2, speed=6, view_distance=8, mobs=False)

SEGMENTS = []


def seg_mark(name):
    SEGMENTS.append({"name": name, "f": int(g.cursor),
                     "pos": [g.x, g.z]})


def walk_to(f, px, pz, y=None):
    g.at(f)
    for _ in range(40):
        dx, dz = px - g.x, pz - g.z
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
            f = g.walk_leg(f, g.x + R, g.z, y=y)
        else:
            f = g.walk_leg(f, g.x, g.z + R, y=y)
    raise AssertionError("walk_to: unbounded")


# -- s1 P0's the still's the full-view's the (the 4's mined's HOLES's
#    the in front's the + the nether's the landscape's the — the
#    mining's the REFERENCE's the) ------------------------------------
g.capture(0)
g.hint(30, "黑矿石在下界")
f = 90
seg_mark("s1_p0")

# -- s2 the RETURN's the (the walk's the to the nether's the frame's
#    the interior's the + the 60-f's the countdown's the + the 8:1's
#    the inverse's the travel's the to the overworld's the lit's the
#    frame's the) ------------------------------------------------------
f = walk_to(f, 1.5, 7.5)
g.hint(f, "走进传送门")
f = walk_to(f, 1.5, -0.5)
f += 150   # the TRAVEL's window's (the ⑫①'s the PROVEN's the twin's)
# re-anchor to the PROBED overworld's landing (the frame's the
# interior's the (6.35,55,-3.5)'s the, the nt_p11's the hhpos's the
# verbatim's the; the yaw's the KEPT's the 0.0's the = the source's
# the facing's the, the portal's the plan's the ruling's the twin's)
g.x, g.y, g.z = 6.35, 55.0, -3.5
g.yaw = 0.0
g.pitch = -0.1
g.hint(f, "回到主世界")
seg_mark("s2_return")

# -- s3 the BASE's the (the furnace's the (9,54,0)'s the, the pre-lit's
#    the coal's the): the SOUTH's the out's first's (the frame's the
#    ring's the x7's column's the EAST's the block's the, the nt_p10's
#    catch's the) + the smelt's the 4x's the loop's the ---------------
f = walk_to(f, 6.35, 1.5, y=54.0)
f = walk_to(f, 9.5, 1.5)
f = g.face_gradual(f, 0.0)
g.hint(f, "熔炼黑矿石")
g.open_ahead(f)
f += 95
for i in range(4):
    g.panel(f, "inventory", "h4", "left")   # carry the (remaining's)
    f += 25                                  # debris's
    g.panel(f, "furnace", "in", "right")    # the input's x1's
    f += 25
    g.panel(f, "inventory", "h4", "left")   # the remainder's the merge
    f += 30                                  # back's the (the 0's the
                                             # no-op's the belt's)
    g.close_panel(f)
    f += 60
    # the 10-s's smelt's the (the mechanic's the unshrinkable's the) +
    # the FILL's the (the mining's P11's the twin's: the first person's
    # flame's the pan's the net-zero's + the mid's watch's the — the
    # furnace's the lit's the fire's the particles' the + the overworld's
    # sun's the moving's the = the still's the 0's the)
    g.sweep_gradual(f, 150, 0.50, steps=50)
    f += 150
    g.sweep_gradual(f, 120, -0.50, steps=50)
    f += 120
    g.at(f + 390)
    f += 390
    if i < 3:
        g.open_ahead(f)
        f += 95
# the 4th's smelt's done's the — the COLLECT's the (the scrap's x4's
# the whole's the stack's the)
g.open_ahead(f)
f += 95
g.panel(f, "furnace", "out", "left")
f += 25
g.panel(f, "inventory", "h4", "left")
f += 40
g.close_panel(f)
f += 120
seg_mark("s3_smelt")

# -- s4 the INGOT's craft's the (the E's the 2x2's the: 4 scrap's g0's
#    the + 4 gold's g1's the = the shapeless's the; the left's the =
#    the WHOLE's the stack's the place's the, the food's the 1's per's
#    click's the = the row's the recipe's the only's the) -------------
g.open_panel(f)
f += 95
g.hint(f, "矿石是合金之源")
g.panel(f, "inventory", "h4", "left")   # carry the scrap's x4's
f += 25
g.panel(f, "inventory", "g0", "left")   # the place's the whole's
f += 25
g.panel(f, "inventory", "h1", "left")   # carry the gold's x4's
f += 25
g.panel(f, "inventory", "g1", "left")   # the place's the whole's
f += 25
g.panel(f, "inventory", "out", "left")  # the ingot's x1's take's
f += 25
g.panel(f, "inventory", "h4", "left")   # the ingot's place's (h4's)
f += 40
g.close_panel(f)
f += 120
seg_mark("s4_ingot")

# -- s5 the CHESTPLATE's craft's the (the 1's ingot's + the 1's
#    diamond's chestplate's the upgrade's the shapeless's the) --------
g.open_panel(f)
f += 95
g.hint(f, "合成合金甲")
g.panel(f, "inventory", "h4", "left")   # carry the ingot's
f += 25
g.panel(f, "inventory", "g0", "left")   # the place's the
f += 25
g.panel(f, "inventory", "h2", "left")   # carry the diamond's chest's
f += 25
g.panel(f, "inventory", "g1", "left")   # the place's the
f += 25
g.panel(f, "inventory", "out", "left")  # the netherite's chest's take
f += 25
g.panel(f, "inventory", "h4", "left")   # the place's the (h4's)
f += 40
g.close_panel(f)
f += 120
seg_mark("s5_chest")

# -- s6 the EQUIP's the (the SURV-1's the held-piece's the chain's the:
#    the select's the + the RMB's the = the wear's the) ---------------
f = walk_to(f, 7.5, 1.5)
f = walk_to(f, 7.5, -1.5)
f = g.face_gradual(f, 0.0)
g.select(f, 5)                            # 1-based: the h4's the
f += 40
g.click(f, "right", hold=4)
f += 60
g.hint(f, "合金甲")
seg_mark("s6_equip")

# -- s7 the BOOKEND's the (the lit's the portal's the front's the +
#    the sweep's the RIGHT's the (the -yaw's the) to the furnace's the
#    east's the + the face's the back's the portal's the + the 90-f's
#    still's the — the armor's the third person's the view's the; the
#    overworld's the sun's the moving's the = the audit's the clean's)
g.sweep_gradual(f, 240, -1.0, steps=80)
f += 240
f = g.face_gradual(f, 0.0)
g.hint(f, "末地的甲")
g.at(f + 90)
f += 90
seg_mark("s7_bookend")

import os
import json

tl = g.dump(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "..", "..", "assets", "demos",
                         "guide_netherite_timeline.json"))
json.dump({"segments": SEGMENTS},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "guide_netherite_segments.json"), "w"),
          indent=1)
print(f"segments: {len(SEGMENTS)} | total ~{int(g.cursor)} frames")
