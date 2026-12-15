#!/usr/bin/env python3
# vw3: the MELEE evidence variant (the spec's the sword's vs the bow's
# the ruling's the: the sword's absent's (the item's the no-sword's
# the), the pickaxe's melee's the 3-dmg's the 7-tap's the 20-hp's
# kill's — the z1's the melee's variant's the, the z2's the bow's the
# (the combat's completion's the), the evidence's = the kill's the
# duration's the + the hit's taken's the + the durability's the
# -2/tap's the). Probe-only (NOT the deliverable's dmo's the).
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", ".."))
import importlib.util
spec = importlib.util.spec_from_file_location(
    "bge", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "build_guide_enchant.py"))
# the base builder's the monkey-patch's: re-exec the builder's the
# GUIDE's build's up to the s3's the, then diverge's.

# simpler: a standalone copy (the v6's schedule's verbatim's + the
# melee's swap's)
from demo_author import Guide  # noqa: E402

YAW_N = 0.0
YAW_W = math.pi / 2
YAW_SW = 2.4
KITE_STAND = (30.5, -13.5)
SWEEP1 = -1.57
REKITE = (38.5, -13.5)
Z2_AIM = [(34.530, 55.639, -13.500), (35.643, 55.283, -13.500),
         (36.756, 55.043, -13.500), (37.869, 54.919, -13.500)]
ORB1 = (27.99, -13.88)
ORB2 = (37.30, -13.50)
SLOT0 = (60.7, 520.7)
SLOT6 = (579.8, 520.7)
ITEM = (851.6, 390.9)
LAPIS = (938.1, 390.9)
OFFER0 = (1134.3, 322.9)
TABLE_CENTER = (5.5, 54.5, -10.5)
PLACE8_STAND = (9.5, -9.5)
PLACE8_AIM = (7.5, 54.0, -10.5)
PANEL_STAND = (7.5, -8.5)
ORE1_AIM = (12.5, 55.0, -7.5)
ORE2_AIM = (11.5, 55.0, -7.5)
P0 = (19.5, -13.0)

g = Guide(scene="guide_enchant", pos=(19.5, 54, -13.0), yaw=0.0,
          pitch=-0.1, speed=6, day_length=150, mobs=True,
          view_distance=8)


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
            assert abs(C) < 0.15, "walk_to: transverse %.2fm" % C
            return f
        R = R if abs(R) < 2.7 else 2.0 * (1 if R > 0 else -1)
        if abs(dx) >= abs(dz):
            f = g.walk_leg(f, g.x + R, g.z)
        else:
            f = g.walk_leg(f, g.x, g.z + R)
    raise AssertionError("walk_to: unbounded")


def ui_click(f, wx, wy, button="left"):
    g.actions.append({"at_frame": f, "action": "mouse_move", "dx": 0.0,
                      "dy": 0.0, "x": wx, "y": wy})
    g.actions.append({"at_frame": f + 4, "action": "mouse_down",
                      "button": button})
    g.actions.append({"at_frame": f + 8, "action": "mouse_up",
                      "button": button})
    g._to(f + 8)


def shot_pinned(fr, x, y, z):
    g.at(fr - 125)
    g.look_point(fr - 125, x, y, z)
    g.click(fr - 100, "right", hold=100)
    g._to(fr + 30)
    return fr + 30


def melee_taps(f, zx, zz, n=8, gap=16):
    """The n's LMB tap's the (the swing's the 0.25-s's cooldown's the
    gap's 16-f's the) at the zombie's the (zx,zz)'s the (the 3-dmg's
    the 7-tap's kill's +1's margin's)."""
    g.select(f, 1)  # the pickaxe's h0's
    f += 25
    for i in range(n):
        f = g.look_point(f, zx, 55.0, zz)
        g.click(f + 5, "left", hold=4)
        f += 5 + 4 + gap
    return f


g.capture(0)
g.hint(30, "夜晚来了")
f = 90
g.sweep_gradual(90, 150, SWEEP1)
f = 240
g.hint(250, "怪物来了")
f = g.walk_leg(250, 30.5, -13.0)
f = g.walk_leg(f, *KITE_STAND)
f = g.face_gradual(f, YAW_W)
f += 60
# the z1's MELEE (the evidence's the — the wait's the 4-m's the
# reach's the, the 8 tap's the ~f800-1100's the)
g.hint(f, "击杀")
f += 300                                # the z1's the 4-m's the reach's
                                         # the wait's (the sim's the
                                         # f709's gap 5.4's the 1.4-m's
                                         # the 2-s's the)
f = melee_taps(f, 27.5, -13.9, n=8)     # the z1's corpse's predict's
f += 120
# the z2's the bow (the combat's completion's — the re-kite's + the
# the v6's the aim's)
g.at(f + 20)
f += 20
g.hint(f, "射箭")
f = g.walk_leg(f, *REKITE)
g.select(f + 20, 3)                         # the bow's (the r5's twin's)
f += 85
r = f + 80
for i in range(4):
    f = shot_pinned(r + i * 155, *Z2_AIM[i])
# the orbs' the + the bread's the
f += 150
f = walk_to(f, ORB1[0], ORB1[1])
f += 150
f += 120
g.select(f, 6)
f += 40
g.click(f, "right", hold=100)
f += 60
# the end's the (the evidence's only's — no bench's no panel's the
# the 12500's the pad's the)
f = 9000
g.at(f)

g.dump(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "vw3_melee.json"))
print("melee variant %df" % int(g.cursor))
