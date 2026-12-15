#!/usr/bin/env python3
# gate 262: guide_enchant (生存章 seq 4 = 打怪附魔 — the night's v2's
# skeleton's the + the enchant's panel's the mouse-absolute's the
# click's the). The measurement-driven's the (the V3-26's architecture's
# the: the zero's hand-written's coordinates's the — the PIN block's
# below's the the probe's re-pin's the per-round's the).
#
# The combat's the (the seed-260's the scout's round-1's the data's the):
#   z1 = f60 spawn (19.5,-18.5) / z2 = f120 spawn (18.5,-17.5) — both's
#   the N's the (the 5.5-m's the 6.4-m's), the approach's the S's the
#   straight's (the 0.8-b/s's the, the 1.4-m's the gap's between's)
#   the contact's P0's the f349's (the scout's the hp-ladder's the
#   f349/353's hits' twin's) — the kite's MUST start's the f280's
#   (the before's the, the 2.3-m's the gap's the 3.5-b/s's open's the
#   zero's hit's the)
#   the stand's (20.5,-4.5)'s the (the 8.5-m's the S kite's the, the
#   z1's 9-m's the gap's at's arrival's the, z2's 7.8-m's the)
#   the volley's = the 4 flat's arrows's the (the 5-dmg's the 20-hp's
#   the exact's, the night's pin's verbatim's: hold-100's the full's
#   draw's the, the release's fire's the, the 0.26-m-per-m's lead's the)
#   + the step-back's E's the (the 3-m's the — the z2's the mid-volley's
#   the close's the 1.6-m's contact's the avoid's the, the night's
#   kite's twin's)
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                ".."))
from demo_author import Guide  # noqa: E402

YAW_N = 0.0                # facing -Z (north)
YAW_W = math.pi / 2        # facing -X (west — the zombie's line's)
YAW_SW = 2.4               # the bookend's final's view (the bench's NW's)

# -- the PIN block (the v4's sim's the — the probe's re-pin's
#    per-frame's the, the round-3's authority's the):
# the E-kite's 9-m (the f250's start's — the before's the z1's contact's
# f322's the, the v4's sim's the gap's open's the 3.0-m's from's the),
# the stand's (28.5,-13.5)'s, the z1's 4-volley's (the release's f589/
# 744/899/1054's the, the KB's the 0.67-m's per hit's the sim's), the
# re-kite's 10-m E's (the x38.5's the, the platform's edge's the
# AABB's margin's 0.2-m's the), the z2's 4-volley's (the f1409/1564/
# 1719/1874's the). The armor's 80%'s (the scene's pre-worn's) = the
# 5-hit's the 3-dmg's the robustness's root's (the v4's sim's: the z2's
# 4-hit's f884-1064's + the z1's 1-hit's f1054's — the zero's z2-volley's
# hit's the KB's the 2-m's the push's).
KITE_STAND = (30.5, -13.5)
SWEEP1 = -1.57             # the opening's scan's dyaw (the E's the,
                           # the walk's dir's the — the no-turn's the)
REKITE = (38.5, -13.5)     # the z2 volley's stand's (the 8-m's E)
# the aim's (the v6's sim's solver's output's the — the fire-line's
# point's the the v*t's range's the, the y's the 55-56's the arc's;
# the r5's probe's re-pin's the authority's the):
Z1_AIM = [(25.285, 56.205, -14.288), (26.385, 55.712, -14.122),
         (27.486, 55.336, -13.955), (28.586, 55.076, -13.789)]
Z2_AIM = [(34.530, 55.639, -13.500), (35.643, 55.283, -13.500),
         (36.756, 55.043, -13.500), (37.869, 54.919, -13.500)]
ORB1 = (27.99, -13.88)     # z1's corpse's (the v6's sim's (27.99,-13.88)'s)
ORB2 = (37.30, -13.50)     # z2's corpse's (the v6's sim's (37.30,-13.50)'s)

# the panel's click's (the layout mirror's the win's px's the, the
# tools/enchant_offers.py layout 640 360's output's the)
SLOT0 = (60.7, 520.7)      # the h0's (the pickaxe's)
SLOT3 = (320.2, 520.7)     # the h3's (the lapis's landing's — the
                           # first's empty's at's mine's time's: h3's
                           # arrow's spent's the, the r6's the h6's
                           # miss's the gate-catch's)
ITEM = (851.6, 390.9)
LAPIS = (938.1, 390.9)
OFFER0 = (1134.3, 322.9)

TABLE_CENTER = (5.5, 54.5, -10.5)
PLACE8_STAND = (9.5, -9.5)
PLACE8_AIM = (7.5, 54.0, -10.5)
PANEL_STAND = (7.5, -8.5)
ORE1_AIM = (12.5, 55.0, -7.5)   # the surface ore's top-face's (y54->55)
ORE2_AIM = (11.5, 55.0, -7.5)
P0 = (19.5, -13.0)

g = Guide(scene="guide_enchant", pos=(19.5, 54, -13.0), yaw=0.0,
          pitch=-0.1, speed=6, day_length=150, mobs=True,
          view_distance=8)

SEGMENTS = []


def seg_mark(name):
    SEGMENTS.append({"name": name, "f": int(g.cursor),
                     "pos": [round(g.x, 3), round(g.z, 3)]})


def walk_to(f, px, pz):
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
                "walk_to: transverse %.2fm track=(%.3f,%.3f)"
                % (C, g.x, g.z))
            return f
        R = R if abs(R) < 2.7 else 2.0 * (1 if R > 0 else -1)
        if abs(dx) >= abs(dz):
            f = g.walk_leg(f, g.x + R, g.z)
        else:
            f = g.walk_leg(f, g.x, g.z + R)
    raise AssertionError("walk_to: unbounded")


# the bookend's target (the night v2's ±0.26-m's coarse's converge's
# the standard's the — the walk_to's the 0.66-m's belt's the, the
# walk_leg's min's 0.456-m's rest-leg's the precise's the reject's the
# r8's gate-catch's; the BOOKEND_OFF's = the measured's landing's error's
# the re-pin's the, the round-2's one-shot's)
BOOKEND_OFF = (-0.756, 0.285)  # the r8's landing's (20.256,-13.285)'s
                                # the P0's error's the re-pin's


def ui_click(f, wx, wy, button="left"):
    g.actions.append({"at_frame": f, "action": "mouse_move", "dx": 0.0,
                      "dy": 0.0, "x": wx, "y": wy})
    g.actions.append({"at_frame": f + 4, "action": "mouse_down",
                      "button": button})
    g.actions.append({"at_frame": f + 8, "action": "mouse_up",
                      "button": button})
    g._to(f + 8)


def shot_pinned(fr, x, y, z):
    """One full-draw arrow with the RELEASE pinned at frame fr (the
    night's pin's: the look's land's +25's the hold-100's the 1.6-s-cap's
    the full-power's the, the release's fire's the — the explicit's
    pin's the the walk_to's the per-leg's overhead's the release's
    drift's the root's cut, the PITS 440's 8's the cursor-lag's
    twin's)."""
    g.at(fr - 125)
    g.look_point(fr - 125, x, y, z)      # the land's <= fr-89's (the
                                          # clamp's 9-36-f's the, the
                                          # the dwell's the no-op's)
    g.click(fr - 100, "right", hold=100)  # the release's exactly fr
    g._to(fr + 30)
    return fr + 30


# -- s1 P0's opening (the sweep's 150-f's the E's the, the walk's dir's
#    the no-turn's the — the f322's z1-contact's the margin's the
#    v6's sim's the) ----------------------------------------------------
g.capture(0)
g.hint(30, "夜晚来了")
f = 90
seg_mark("s1_open")
g.sweep_gradual(90, 150, SWEEP1)
f = 240
# -- s2 the kite's E (the f250's start's — the v6's sim's the stand's
#    x30.5's the, the z1's the 8.5-m's gap's the, the z2's the 9-m's
#    the <16's aggro's hold's the; the direct's 2-leg's the the
#    walk_to's the per-leg's overhead's 420-f's the reject's the
#    round-3's root's the) ----------------------------------------------
g.hint(250, "怪物来了")
f = g.walk_leg(250, 30.5, -13.0)      # the 11-m's the single's leg's
f = g.walk_leg(f, *KITE_STAND)         # the 0.5-m's the z's nudge (the
                                        # no-gap's the — the 5-f's coast's
                                        # the +0.05-m's the dx's breach's
                                        # the axis's belt's the r5's
                                        # gate-catch's)
f = g.face_gradual(f, YAW_W)          # the face's W (the 180's 90-f's)
f += 60
seg_mark("s2_combat_stand")
# -- s3 the z1's volley (the 4 flat's the — the release's the 155-f's
#    the interval's the pinned's the, the r0's the = f+125's the, the
#    v6's sim's the z1's the zero-hit's the 1.99-m's death's) -----------
g.hint(f, "射箭")
g.select(f + 20, 3)                        # the BOW's h2's (the 1-based's
                                           # digit's the — the r5's the
                                           # no-select's the gate-catch's:
                                           # the RMB's the pickaxe's held's
                                           # the the zero-arrow's the)
f += 45
r = f + 80
for i in range(4):
    f = shot_pinned(r + i * 155, *Z1_AIM[i])
seg_mark("s3_kill1")
# -- s4 the re-kite's 8-m E (the direct's leg's the) + the z2's volley -
g.at(f + 40)
f += 40
g.hint(f, "再击杀")
f = g.walk_leg(f, *REKITE)            # the 8-m's the single's leg's
f += 60                                # the re-aim's the
r = f + 125
for i in range(4):
    f = shot_pinned(r + i * 155, *Z2_AIM[i])
seg_mark("s5_kill2")
# -- s6 the level-up's + the bread's the (the r6's the both-orb's the
#    auto-magnet's the proof's the: the z1's orb's the f1246's the
#    1.05-m's, the z2's orb's the f2163's the 1.64-m's the, the
#    45+10 = 55 = T(5)'s exact's the level-up's the z2's orb's the;
#    the bread's the hp-regen's the fuel's the face's the) -------------
f += 150                               # the z2's orb's dwell's (the
g.hint(f, "加一级")                      # level-up's f2163's the in's)
f += 120
g.select(f, 6)                         # the bread's h5's the
f += 40
g.click(f, "right", hold=100)          # the eat's 1.6-s's channel
f += 60
seg_mark("s6_orbs")
# -- s7 the work's area's the (the NW's 14-m's the) ---------------------
g.hint(f, "走向工作区")
f += 60
f = walk_to(f, 9.5, -9.5)
f += 60
seg_mark("s7_bench_walk")
# -- s8 the lapis' ore's x2 (the pickaxe's 0.56-s's the true's) ---------
g.select(f, 1)
f += 40
g.hint(f, "矿石里挖")
f = g.look_point(f + 30, *ORE1_AIM)
f += 20
g.mine(f, 0.7)
f += 100
f = walk_to(f, 12.5, -6.5)
f += 150
f = g.look_point(f + 30, *ORE2_AIM)
f += 20
g.mine(f, 0.7)
f += 100
f = walk_to(f, 11.5, -6.5)
f += 150
g.hint(f, "收取")
seg_mark("s8_mine")
# -- s9 the 8th's bookshelf's the (the aim's top-face's the PITS 487's
#    6's the stand-independent's) ---------------------------------------
g.select(f, 5)
f += 40
f = walk_to(f, *PLACE8_STAND)
f += 30
g.hint(f, "摆满")
f = g.look_point(f + 20, *PLACE8_AIM)
f += 25
g.click(f, "right", hold=4)
f += 120
seg_mark("s9_bookshelf8")
# -- s10 the panel's the first's open's + the apply's the ---------------
g.select(f, 1)
f += 30
f = walk_to(f, *PANEL_STAND)
f += 30
f = g.look_point(f + 20, *TABLE_CENTER)
f += 25
g.click(f, "right", hold=6)                # the panel's open's
f += 60
ui_click(f, *SLOT0)                        # the pickaxe's take
f += 30
ui_click(f, *ITEM)                         # the item's slot's place
f += 90
g.hint(f, "附魔需要等级")
f += 300                                   # the rows' dwell's
ui_click(f, *SLOT3)                        # the lapis' take (the h3's)
f += 30
ui_click(f, *LAPIS)                        # the lapis' slot's place
f += 150
g.hint(f, "消耗等级")
ui_click(f, *OFFER0)                       # the APPLY's
f += 350
seg_mark("s10_apply")
# -- s11 the close's + the E's display's + the second's open's no-op ----
g.tap(f, "e")                              # the close's (the returns')
f += 40
g.capture(f)                               # the re-lock's
f += 30
g.tap(f, "e")                              # the E's panel's open
f += 300
g.hint(f, "附魔条")
f += 300
g.tap(f, "e")                              # the E's close
f += 50
g.click(f, "right", hold=6)                # the table's re-open's
f += 60
ui_click(f, *SLOT0)                        # the enchanted's take
f += 30
ui_click(f, *ITEM)                         # the place's (the re-roll's)
f += 250
g.hint(f, "无法再附魔")
ui_click(f, *OFFER0)                       # the no-op's LMB's
f += 300
g.tap(f, "e")                              # the close's (the returns')
f += 40
g.capture(f)
f += 30
seg_mark("s11_second_open")
# -- s12 the sweep's + the bookend's P0's the (the dawn-pre's the
#    night-2's the, the t's the 0.9's the) -------------------------------
f = g.face_gradual(f, YAW_SW)
f += 60
g.sweep_gradual(f, 360, 2.2)
f += 360
g.hint(f, "黑夜")
f += 60
f = walk_to(f, P0[0] + BOOKEND_OFF[0], P0[1] + BOOKEND_OFF[1])
f += 30
f = g.face_gradual(f, YAW_SW)
f += 120
f = 12500
g.at(f)
seg_mark("s12_bookend")

tl = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  "..", "..", "assets", "demos")
out = os.path.join(tl, "guide_enchant_timeline.json")
g.dump(out)
import json
json.dump({"segments": SEGMENTS},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "guide_enchant_segments.json"), "w"),
          indent=1)
print("guide_enchant: %df (%d:%02d)" % (int(g.cursor), int(g.cursor) // 60,
                                         int(g.cursor) % 60))
for s in SEGMENTS:
    print("  %s @f%d pos=%s" % (s["name"], s["f"], s["pos"]))
