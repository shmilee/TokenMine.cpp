#!/usr/bin/env python3
# vw3: the B=7's offer's evidence probe (the panel's open's the
# BEFORE's the 8th's bookshelf's the place's the — the 7's vs the 8's
# rows' diff's the the bookshelf's count's the poolLevel's face's the
# live's verify's the, the mirror's the cross-check's twin's).
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                ".."))
from demo_author import Guide  # noqa: E402

SLOT0 = (60.7, 520.7)
ITEM = (851.6, 390.9)
TABLE_CENTER = (5.5, 54.5, -10.5)

g = Guide(scene="guide_enchant", pos=(19.5, 54, -13.0), yaw=0.0,
          pitch=-0.1, speed=6, day_length=150, mobs=True,
          view_distance=8)


def ui_click(f, wx, wy, button="left"):
    g.actions.append({"at_frame": f, "action": "mouse_move", "dx": 0.0,
                      "dy": 0.0, "x": wx, "y": wy})
    g.actions.append({"at_frame": f + 4, "action": "mouse_down",
                      "button": button})
    g.actions.append({"at_frame": f + 8, "action": "mouse_up",
                      "button": button})
    g._to(f + 8)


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
            assert abs(C) < 0.15, "transverse %.2fm" % C
            return f
        R = R if abs(R) < 2.7 else 2.0 * (1 if R > 0 else -1)
        if abs(dx) >= abs(dz):
            f = g.walk_leg(f, g.x + R, g.z)
        else:
            f = g.walk_leg(f, g.x, g.z + R)
    raise AssertionError("unbounded")


g.capture(0)
f = 30
# the mobs' the ignore (the this probe's the the 900-f's the, the
# the zombie's the f322's contact's the the armor's no-die's)
f = walk_to(f, 7.5, -9.5)
f = walk_to(f, 7.5, -8.5)
f += 30
f = g.look_point(f + 20, *TABLE_CENTER)
f += 25
g.click(f, "right", hold=6)
f += 60
ui_click(f, *SLOT0)
f += 30
ui_click(f, *ITEM)
f += 400
g.tap(f, "e")
f += 60
g.at(f + 120)
f = g.cursor
g.dump(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "vw3_b7.json"))
print("b7 probe %df" % int(g.cursor))
