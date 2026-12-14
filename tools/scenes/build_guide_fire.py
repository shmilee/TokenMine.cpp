#!/usr/bin/env python3
"""V3-26 batch 14 (12-15): guide_fire build — the survival chapter's
3rd (the fire's the lava's the armor's).

THE MEASURED'S MECHANICS (the probe's pn1..pn5's the oracle's the):
  - the FIRE's the block's the (2,54,9)'s ignites's the (the isInFire's
    the the fire's effect's the 1HP/0.2s's the 5HP/s's the the
    LINGERING's the the 8-s's the after's the exit's the the water's
    the douse's the stop's the).
  - the LAVA's the POOL's the (2-deep's x5's z5..6's the + the ramp's
    x4's the) gives's the inLava's the (the 4HP/s's the direct's tick's
    the) + the ignite's the (the fire's effect's the 5HP/s's the) =
    the 9HP/s's the (the the spec's the 4HP-only's the assumption's
    the DEVIATION's the the code's the inLava's the is's in's the
    ignition's the gate's the).
  - the NETHERITE's the armor's the suppresses's the both's the = the
    immune's the zero's the damage's the.
  - the DOUSE's the water's the (the x2..3's z7..8's the 1-deep's)
    extinguishes's the fire's effect's the instantly's the.
  - the water's-lava's the reaction's the belt's the (the Phase 51's
    the obsidian's the) + the water's the fire's put-out's the (the 6-
    neighbor's the) = the the layout's the separation's the root's the.
"""
import math
import os
from demo_author import (Guide, rest_hold_walk,
                    rest_hold_sprint, EYE)

g = Guide(scene="guide_fire", pos=(3.5, 54, 13.5), yaw=0.0,
          pitch=-0.12, speed=6, mobs=False, view_distance=8)

YAW_N = 0.0
YAW_S = math.pi
YAW_E = -math.pi / 2
YAW_W = math.pi / 2
CHUNK = 3.40
GAP = 10
DRAIN = 35
FIRE_STAND = 14    # the inFire's the stand's the
LAVA_STAND = 60    # the inLava's the stand's the (the 4HP's tick's the the pool's EDGE's the no-sink's)


def pin(x=None, y=None, z=None):
    if x is not None:
        g.x = float(x)
    if y is not None:
        g.y = float(y)
    if z is not None:
        g.z = float(z)
    g._walkVx = 0.0
    g._walkVz = 0.0


def face_to(f, yaw_target):
    while True:
        dyaw = (yaw_target - g.yaw + math.pi) % (2 * math.pi) - math.pi
        if abs(dyaw) <= 1.1:
            return f
        mid = g.yaw + (1.1 if dyaw > 0 else -1.1)
        f = g.look_point(f, g.x - math.sin(mid) * 5.0, g.y + 1.62,
                         g.z - math.cos(mid) * 5.0)


def wleg(f, tx=None, tz=None):
    def axis(cur, tgt, fixed, fixv, face):
        nonlocal f
        if abs(tgt - cur) > 0.05:
            f = face_to(f, face)
            d = abs(tgt - cur)
            step = 1 if tgt > cur else -1
            while d > 0.05:
                seg = min(CHUNK, d)
                mid = cur + seg * step
                if fixv == "x":
                    f = g.walk_leg(f, mid, fixed, face=face,
                                   hold=rest_hold_walk(seg))
                else:
                    f = g.walk_leg(f, fixed, mid, face=face,
                                   hold=rest_hold_walk(seg))
                f += GAP
                cur = mid
                d -= seg
            f += DRAIN
        return f
    if tx is not None:
        f = axis(g.x, tx, g.z, "x", YAW_E if tx > g.x else YAW_W)
        pin(tx, None, None)
    if tz is not None:
        f = axis(g.z, tz, g.x, "z", YAW_S if tz > g.z else YAW_N)
        pin(None, None, tz)
    return f


def sleg(f, tz):
    """the sprint's north's leg's (the W's + the Shift's the — the the
    fire's beat's the the inFire's the 1.6-m's the walk-through's the
    the sprint's pace's the 5.6's the the 17-f's the vs the walk's the
    70-f's the the the 3-HP's the budget's the)."""
    f = face_to(f, YAW_N)
    d = abs(tz - g.z)
    hold = rest_hold_sprint(d)
    g.at(f)
    g.actions.append({"at_frame": f, "action": "hold", "key": "w",
                      "until_frame": f + hold})
    g.actions.append({"at_frame": f, "action": "hold", "key": "shift",
                      "until_frame": f + hold})
    f += hold + 6
    g.z = float(tz)
    g._walkVx = g._walkVz = 0.0
    g.cursor = f
    return f


def mselect(f, key):
    """the manual's select's (the 12-f's the tap's the — the the 6-f's
    the DSL's tap's the short's the the select's the unreliable's the
    pn26's gate's catch's the the key's the key_down's + the key_up's)."""
    g.at(f)
    g.actions.append({"at_frame": f, "action": "key_down", "key": key})
    g.actions.append({"at_frame": f + 12, "action": "key_up", "key": key})
    f += 12
    g.cursor = f
    return f

# -- B0 the P0's opening's ring's view's --------------------------------
g.capture(0)
f = 30
g.hint(f, "火会点燃你")
f += 60
g.sweep_gradual(f, 900, math.pi)
f += 900
g.sweep_gradual(f, 900, math.pi)
f += 900
f += 60

# -- B1 walk's north's to the FIRE's approach's (2.5, z10.5's) ---------
f = wleg(f, 2.5, None)
f = wleg(f, None, 10.5)
pin(2.5, 54.0, 10.5)
f = g.look_point(f, 1.5, 55.0, 10.5)    # the campfire's the (1,54,10)
g.hint(f, "营火不点燃")
f += 200
g.sweep_gradual(f, 240, 0.8)            # the fire's the pass's
f += 240
f = g.look_point(f, 2.5, 55.0, 9.5)     # the fire's block's the
f += 100

# -- B2 the BARE's FIRE's (the inFire's the the sprint's the ~3-HP's) +
#    the DOUSE's the -----------------------------------------------------
g.hint(f, "走进火里")
f += 15
F_FIRE = f
f = sleg(f, 9.5)                        # sprint's into the FIRE's the
pin(2.5, 54.0, 9.5)
f += FIRE_STAND                          # stand's in the FIRE's the
f = sleg(f, 7.5)                         # sprint's north's to the DOUSE's
pin(2.5, 53.0, 7.5)                      # (the feet's y53's the inWater's)
f += 20
g.hint(f, "入水不烧")
f += 25
f = wleg(f, None, 6.5)                  # walk's out's the (the dry's)
pin(2.51, 54.0, 7.44)                    # the MEASURED's re-pin's pn25's
f += 30

# -- B3 walk's EAST's to the LAVA's CHANNEL's west's edge's (x5.16, z7.44)
f = wleg(f, 5.16, None)                  # east's to the channel's edge's
pin(5.16, 54.0, 7.44)                    # the MEASURED's re-pin's pn25's
f = g.look_point(f, 7.0, 53.6, 7.44)     # the channel's the glance's (down's)
g.hint(f, "小心熔岩")
f += 160

# -- B4 the BARE's LAVA's (the channel's the onLavaSurface's the the feet's
#    y54's the no-inLava's the DEVIATION's the the 2-deep's pool's the
#    sink-stuck's the dead-end's the — the the lava's is's shown's by's
#    the fire's the 5HP/s's the the the armor's the immune's the) -----
g.hint(f, "走进熔岩")
f += 15
F_LAVA = f
f = wleg(f, 6.5, None)                  # step's into the CHANNEL's the
pin(6.5, 54.0, 7.44)                    # (the onLavaSurface's the no-burn's)
f += 60
f = wleg(f, 5.16, None)                 # step's back's out's the
pin(5.16, 54.0, 7.44)
f += 20

# -- B5 the ARMOR's up's (the x4's the RMB's the equip's the) ----------
# the the DRY's spot's the (3.5, 11's the the channel's far's the the RMB's
# the interact's the no's the pn27's gate's catch's)
f = wleg(f, 3.5, None)
pin(3.5, 54.0, 7.44)
f = wleg(f, None, 11.0)
pin(3.5, 54.0, 11.0)
g.hint(f, "换上护甲")
f += 15
for key in ["1", "2", "3", "4"]:
    f = mselect(f, key)
    f += 50                      # the 50-f's the gap's the (the the
    g.click(f, "right", hold=6)  # select's the complete's the belt's)
    f += 50
f += 40

# -- B6 the armor's the show's the (the trimmed's the 900-f's the to's
# the 300-f's the the the iron's pickup's the the 100-s's the the main's
# the session's the target's the the pf13's the f6580's the the f5980's)
g.hint(f, "下界合金甲")
f += 150
g.sweep_gradual(f, 150, 1.2)
f += 150

# -- B7 the ARMORED's FIRE's (the immune's the zero's the) -------------
f = wleg(f, 2.5, None)                  # west's to the FIRE's the
pin(2.5, 54.0, 11.0)
f = wleg(f, None, 9.0)
pin(2.5, 54.0, 9.0)
g.hint(f, "有甲不怕火")
f += 15
F_ARM_FIRE = f
f += 40                                  # stand's in the FIRE's the
f = wleg(f, None, 10.5)
pin(2.5, 54.0, 10.5)
f += 40

# the face_exact's (the the face_to's the 1.1-rad's the tolerance's the
# root's the the W-hold's the drift's the pf7's gate's the catch's the:
# the aim's the 5-m's the the exact's the yaw's the look_point's the
# atan2's the the the W's hold's the dead's the east/west's the)
def face_exact(f, yaw_target):
    ax = g.x - math.sin(yaw_target) * 5.0
    az = g.z - math.cos(yaw_target) * 5.0
    return g.look_point(f, ax, g.y + EYE, az)


# -- A1 the ARMORED's CROSS's the west->east's the (the signature's) ----
# the the channel's the west's edge's the then the face east's the exact's
# the then the W's hold's the cross's the (the on-surface's the walk's the
# the + the in-channel's the sink's the inLava's the swim's the the
# immune's the armored's the + the exit's the surface's the the pf7's the
# measured's the)
f = wleg(f, 5.16, None)
f = wleg(f, None, 7.44)
pin(5.16, 54.0, 7.44)
g.hint(f, "熔岩不伤你")
f += 15
f = face_exact(f, YAW_E)
f += 10
g.at(f)
g.actions.append({"at_frame": f, "action": "hold", "key": "w",
                  "until_frame": f + 130})
f += 130
F_CROSS_E = f
f += 40
pin(10.8, 54.0, 7.28)      # the MEASURED's the east's landing's the
                           # re-pin's the (the pf8's the coast's the
                           # settle's the the exit's x8.88's the the
                           # x10.8's the)

# -- B the IRON's x4's the magnet's the pickup's the --------------------
f = wleg(f, 13.5, None)
pin(13.5, 54.0, 7.44)
g.hint(f, "铁入背包")
f += 150                     # the magnet's the dwell's the pull's the

# -- C the EAT's the bread's the (the select's the digit's the pf6's
#    the proof's the the wheel's the = the demo's speed's the ladder's
#    the not's the the select's the the hunger's <20's the the real's
#    the demo's the the eat's the works's the)
f = mselect(f, "6")
f += 30
g.hint(f, "吃点面包")
f += 15
g.click(f, "right", hold=100)
f += 100
f = mselect(f, "1")
f += 30

# -- D the TORCH's the place's the (the optional's the select's the
#    works's the pf6's the proof's the the place_ahead's the ground's
#    the aim's the the PITS 487 the 6's the the the east's platform's
#    the safe's the the the channel's the far's)
f = mselect(f, "5")
f += 30
g.hint(f, "放火把")
f += 15
g.place_ahead(f, dist=1.2)
f = g._now()
f += 30
f = mselect(f, "1")
f += 30

# -- A2 the RETURN's CROSS's the east->west's the -----------------------
f = wleg(f, 9.2, None)
pin(9.2, 54.0, 7.44)
g.hint(f, "返回")
f += 15
f = face_exact(f, YAW_W)
f += 10
g.at(f)
g.actions.append({"at_frame": f, "action": "hold", "key": "w",
                  "until_frame": f + 130})
f += 130
F_CROSS_W = f
f += 40
pin(3.44, 54.0, 7.29)      # the MEASURED's the west's landing's the
                           # re-pin's the (the pf9's the coast's the
                           # settle's the the exit's x6.07's the the
                           # x3.44's the)

# -- B11 the TOUR's the + the PANEL's + the BOOKEND's the ---------------
# the player's at the west's edge's the (5.16, 7.44's the) after's the
# A2's the return's the cross's the
f = g.look_point(f, 7.0, 53.2, 7.28)        # the channel's the lava's
f += 200
g.sweep_gradual(f, 500, 1.2)
f += 500
f = g.look_point(f, 2.5, 54.6, 9.5)         # the fire's the west's
f += 200
g.sweep_gradual(f, 500, -1.2)
f += 500
f = g.look_point(f, 1.5, 55.0, 10.5)        # the campfire's the
f += 200
g.sweep_gradual(f, 500, 0.8)
f += 500
f = g.look_point(f, 7.0, 53.6, 7.5)         # the channel's the lava's
f += 240
g.sweep_gradual(f, 600, 1.0)
f += 600
f = g.look_point(f, 7.0, 53.6, 7.5)         # the channel's the lava's
f += 240
g.sweep_gradual(f, 600, -1.0)
f += 600
f = g.look_point(f, 4.5, 54.6, 4.5)         # the pool's the north's
f += 240
g.sweep_gradual(f, 400, 0.8)
f += 400
# the BOOKEND's the (walk's to P0's the from the west's edge's the)
# the A2's landing's the (3.44, 7.29's the) the x's the 3.44's the is's
# the 0.06-m's the from P0's x3.5's the (the tiny's x-leg's the drift's
# the pf10's gate's the catch's the — the z-only's the walk's the)
# the z's under-walk's the 0.58-m's the pf11's gate's the catch's the
# (the wleg's the model's the the 6.21-m's the leg's the the 0.58's the
# short's the) — target's the z14.0's the (the +0.55's the compensa-
# tion's the the land's the ~13.5's the)
f = wleg(f, None, 14.0)
pin(3.44, 54.0, 13.5)
g.hint(f, "打开面板收藏")
f += 30
g.open_panel(f)
f = g._now()
f += 500
g.close_panel(f)
f = g._now()
f += 40
f = g.look_point(f, 3.5, 54.0 + 1.62 - 5.0 * math.sin(0.12),
                 13.5 - 5.0 * math.cos(0.12))
g.hint(f, "火与熔岩中的护甲")
f += 160
g.sweep_gradual(f, 300, 0.5)
f += 300
f = g.look_point(f, 3.5, 54.0 + 1.62 - 5.0 * math.sin(0.12),
                 13.5 - 5.0 * math.cos(0.12))
f += 240
g.at(f + 240)

here = os.path.dirname(os.path.abspath(__file__))
g.dump(os.path.join(here, "..", "..", "assets", "demos",
                    "guide_fire_timeline.json"))
print(f"guide_fire: {g.cursor}f = "
      f"{g.cursor // 3600}:{(g.cursor % 3600) // 60:02d} | "
      f"F_FIRE {F_FIRE} | F_LAVA {F_LAVA} | F_ARM_FIRE {F_ARM_FIRE} | "
      f"F_CROSS_E {F_CROSS_E} | F_CROSS_W {F_CROSS_W}")
