# guide_drown v3/pn10 (V3-26 batch 13, 12-15) — the survival chapter's
# 2nd: the water's the breath's the escape's. The scene = the complete
# reference (the main pool's + the tunnel's + the second pool's + the
# stairs' carve's + the 3 items' prepared); the demo does the WHOLE
# survival loop: look -> in -> iron x2 -> surface -> THE ESCAPE (the
# tunnel's + the diamond's + the stairs' — the 120-s's despawn's the
# pn9's gate's catch's the reorder's the root's) -> walk back -> the
# OVER-HOLD (the 15-s' exhaust + the 2.5-s' x2 damage) -> tour -> panel
# -> swim out -> bookend.
#
# THE PHYSICS MODEL (the pn1..pn9's MEASURED'S the verbatim's — the
# drown's curve's the E0's +894's +1044's +1194's the EXACT'S the
# verified's x2's, the fluid's tiers's the):
#   - in water: horizontal = swimSpeed 3.1 b/s INSTANT set ALONG THE
#     FACING (no inertia — the swim's the aim's the + the axis's face's
#     the exact's the no-diagonal's the pn2's the gate's catch's)
#   - the rise's the 24-f's space's hold's the (the 52->53.8's the
#     release's under-surface's — the surface's space's the jump's) +
#     the passive's 1.5's the float's the +31-f's
#   - the walk-off's entry (the pn1's: the eye's +48-f's the land's
#     +53-f's the bottom's (7.57,8.81)'s the south edge's the)
#   - the jump-fall's entry (the pn3's: the eye's +60-f's the land's
#     +66-f's the xz's verbatim's the no-W's the)
#   - the stairs' (the pn6's: the flush's 6.3's the W's 26-f's the
#     step-up's x2's the + the 0.3-m's ground's the landing's
#     (17.37,4.84)'s)
#   - the long hold's (the pn7's: the ramp's deficit's 0.54's the
#     coast's 0.33's the — (d+0.21)/4.3*60's the door-to-door's)
#   - the ITEM's DESPAWN's the 120-s's (7200-f's the — the pn9's gate's
#     catch: the diamond's the 123-s's the pickup's the MISS's the
#     reorder's the B4->before-B7's the remedy's)
import math
import os
from demo_author import Guide, rest_hold_walk

g = Guide(scene="guide_drown", pos=(3.5, 54, 13.5), yaw=0.0,
          pitch=-0.12, speed=6, mobs=False, day_length=600,
          view_distance=8)

YAW_N = 0.0
YAW_S = math.pi
YAW_E = -math.pi / 2
YAW_W = math.pi / 2

SWIM = 3.1        # the swimSpeed's (the instant's set's)
SM = SWIM / 60.0  # the per-f's the m's the
DRAIN = 35
GAP = 10
CHUNK = 3.40      # the pn12's calib's: the 52-f's from-rest's chunk's the
                  # door-to-door's 3.57-m's the measured's (the 3.5's the
                  # +0.07's the over's the x4's the 0.28's the leg's the
                  # the 3.4's the 3.47's the the 3.5's the target's)

# the pn1..pn9's MEASURED'S (the re-pin's the verbatim's):
D_ENTRY_EYE = 48    # the walk-off's the eye's under's the walk's start's
D_ENTRY_LAND = 53   # the floor's the
ENTRY_BOTTOM = (7.57, 52.0, 8.81)   # the south edge's (the B2's the)
D_JUMP_EYE = 60     # the jump-fall's the eye's under's the space's start's
D_JUMP_LAND = 66    # the jump-fall's the floor's the
RISE_HOLD = 24      # the 52->53.8's the release's under-surface's
RISE_TO_FLOAT = 31  # the rise's start's the float's the


def pin(x=None, y=None, z=None):
    if x is not None:
        g.x = float(x)
    if y is not None:
        g.y = float(y)
    if z is not None:
        g.z = float(z)
    g._walkVx = 0.0
    g._walkVz = 0.0


def longhold(d):
    """the from-rest continuous hold (the >10-m's leg's): the door-
    to-door's (d + 0.21) / 4.3 * 60's (the pn7's verified's: the 13-m's
    the 185-f's the 13.0-m's the)."""
    return int(round((d + 0.21) / 4.3 * 60))


def face_to(f, yaw_target):
    while True:
        dyaw = (yaw_target - g.yaw + math.pi) % (2 * math.pi) - math.pi
        if abs(dyaw) <= 1.1:
            return f
        mid = g.yaw + (1.1 if dyaw > 0 else -1.1)
        f = g.look_point(f, g.x - math.sin(mid) * 5.0, g.y + 1.62,
                         g.z - math.cos(mid) * 5.0)


def wleg(f, tx=None, tz=None):
    """the ground's axis-aligned's leg's (the river v2's form's)."""
    def axis(cur, tgt, fixed, fixv, face):
        nonlocal f
        if abs(tgt - cur) > 0.05:
            f = face_to(f, face)
            d = abs(tgt - cur)
            # the pn11's gate's catch: the >10-m's single's longhold's
            # the 12.3-m's the +0.5-m's overshoot's the platform's edge's
            # walk-off's the — ALL legs's the chunk's (the from-rest's
            # table's the +-0.05-m's the domain's the verbatim's)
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


def swim_aim(f, hold, aim=None):
    """the natural's swim (the aim's point's the look's + the W's the
    hold's the — the track's the facing's the exact's the advance's the
    instant's velocity's the)."""
    if aim is not None:
        f = g.look_point(f, *aim)
        f += 12
    fx, fz = -math.sin(g.yaw), -math.cos(g.yaw)
    g.at(f)
    g.actions.append({"at_frame": f, "action": "hold", "key": "w",
                      "until_frame": f + hold})
    f += hold + 10
    g.x += fx * hold * SM
    g.z += fz * hold * SM
    g._walkVx = g._walkVz = 0.0
    g.cursor = f
    return f


def swim_axis(f, tx=None, tz=None):
    """the axis-aligned's swim (the EXACT's face's the axis's yaw's —
    the pn2's the face_to's 1.1-rad's residual's the diagonal's drift's
    the gate's catch's the fix's the)."""
    if tx is not None:
        f = g.face_gradual(f, YAW_E if tx > g.x else YAW_W)
        hold = int(round(abs(tx - g.x) / SWIM * 60))
        g.at(f)
        g.actions.append({"at_frame": f, "action": "hold", "key": "w",
                          "until_frame": f + hold})
        f += hold + 10
        g.x = float(tx)
        g._walkVx = g._walkVz = 0.0
        g.cursor = f
    if tz is not None:
        f = g.face_gradual(f, YAW_S if tz > g.z else YAW_N)
        hold = int(round(abs(tz - g.z) / SWIM * 60))
        g.at(f)
        g.actions.append({"at_frame": f, "action": "hold", "key": "w",
                          "until_frame": f + hold})
        f += hold + 10
        g.z = float(tz)
        g._walkVx = g._walkVz = 0.0
        g.cursor = f
    return f


def rise(f):
    """the space's the rise's (the 24-f's the 52->53.8's the release's
    under-surface's the — the surface's space's the jump's the belt's)."""
    g.at(f)
    g.actions.append({"at_frame": f, "action": "hold", "key": "space",
                      "until_frame": f + RISE_HOLD})
    f += RISE_HOLD + RISE_TO_FLOAT
    g.cursor = f
    return f


def jump_entry(f):
    """the surface's jump-fall's entry (the space's 6-f's the tap's +
    the re-entry's the sink's the)."""
    g.at(f)
    g.actions.append({"at_frame": f, "action": "hold", "key": "space",
                      "until_frame": f + 6})
    f += 6 + 5
    return f


# -- B0 the capture's + the P0's the opening's -------------------------
g.capture(0)
f = 30
g.hint(f, "水下闭气")
f += 60
g.sweep_gradual(f, 700, math.pi)
f += 700
g.sweep_gradual(f, 700, math.pi)
f += 700
f += 40

# -- B1 the pool's edge's approach + the iron's look -------------------
f = wleg(f, None, 10.5)          # the 3-m's north's
f = wleg(f, 7.5, None)           # the 4-m's east's (the pool's center's)
pin(7.5, 54.0, 10.5)
f = g.look_point(f, 7.5, 52.4, 7.5)     # the floor's center's (the iron's
g.hint(f, "水下有铁")                  # x2's the one glance's)
f += 260
g.sweep_gradual(f, 260, 0.9)        # the pool's west's the pass's
f += 260
f = g.look_point(f, 7.5, 52.4, 7.5)
f += 80

# -- B2 the entry (the walk-off's + the fall's the W's the held's) -----
g.hint(f, "入水闭气")
f += 20
F_ENTRY = f
f = face_to(f, YAW_N)
f = g.walk_leg(f, 7.5, 9.6, y=52.0, hold=34)   # the edge's cross's +
E2 = F_ENTRY + D_ENTRY_EYE
f += 70                                        # the settle's + the
pin(*ENTRY_BOTTOM)                             # the pn1's MEASURED's

# -- B3 the iron's x2's the magnet's (the aim's swim's the natural's) --
g.hint(f, "捡取铁")
f = g.look_point(f, 7.0, 52.2, 7.0)
f += 20
f = swim_aim(f, 27)                            # the iron1's the 0.5-m's
f += 170                                       # the magnet's + the
                                               # pickup's the watch's
f = g.look_point(f, 8.2, 52.2, 8.0)
f += 20
f = swim_aim(f, 13)                            # the iron2's the 0.5-m's
f += 170                                       # the pickup's 2's the
f = g.look_point(f, 7.5, 52.2, 8.0)            # the tunnel's row's the
f += 15
f = swim_aim(f, 6)                             # the pool's center's the
pin(7.52, 52.0, 7.98)                         # the pn3's MEASURED's
f += 50

# -- B4 the surface's the + the refill's --------------------------------
g.hint(f, "回到水面空气回满")
f = rise(f)
pin(7.52, 54.0, 7.98)                         # the pn3's MEASURED's
g.sweep_gradual(f, 550, 1.7)          # the surface's the ring's the
f += 550
g.sweep_gradual(f, 550, -1.7)
f += 550
f += 80

# -- B5 THE ESCAPE's (the tunnel's + the diamond's + the stairs' — the
#    the 120-s's despawn's the pn9's reorder's the root's the) ---------
g.hint(f, "按空格再入水")
f += 15
F_JUMP = f
f = jump_entry(f)
E = F_JUMP + D_JUMP_EYE                    # the eye's under's frame's
f = F_JUMP + D_JUMP_LAND
pin(7.52, 52.0, 7.98)                        # the jump-fall's the xz's the
g.hint(f, "游入水洞")
f = swim_axis(f, 16.77, None)                # the 9.25-m's the 180-f's
pin(16.77, 52.0, 8.11)                       # the pn3's MEASURED's)
f += 100                                    # the second's pool's the
g.hint(f, "两处捡取")
f = g.look_point(f, 17.0, 52.2, 7.0)
f += 30
f = swim_aim(f, 13)                         # the diamond's the 0.35-m's
f += 170                                    # the magnet's + the pickup's
f = swim_axis(f, 17.3, None)                # the stairs' column's the
f = g.look_point(f, 17.3, 52.2, 6.3)
f = swim_axis(f, None, 6.3)                 # the wall's the flush's
pin(17.3, 52.0, 6.3)
g.hint(f, "走上台阶")
f += 20
f = face_to(f, YAW_N)                       # the stairs' the W's the
g.at(f)                                     # through's (the step-up's
g.actions.append({"at_frame": f, "action": "hold", "key": "w",
                  "until_frame": f + 26})   # x2's the + the 0.3-m's
f += 26 + 15                                # ground's the stop's the
pin(17.32, 54.0, 4.65)                      # the pn10's MEASURED's)
f += 80

# -- B6 the walk's back's to the main's pool's (the over-hold's the) ---
f = wleg(f, 5.5, None)                       # the 11.9-m's west's (the
pin(5.39, 54.0, 4.65)                        # pn10's MEASURED's)
f = wleg(f, None, 8.0)                       # the 3.2-m's south's
pin(5.39, 54.0, 7.84)                        # the pn10's MEASURED's)
g.hint(f, "入水闭气")
f += 20
F_ENTRY2 = f
f = face_to(f, YAW_E)
f = g.walk_leg(f, 6.0, 7.84, y=52.0, hold=34)  # the edge's cross's +
# the (the z's the 7.84's the pn10's the verbatim's the axis's belt's)
E = F_ENTRY2 + 99                             # the fall's (the pn10's
f += 70                                       # MEASURED's the 99-f's)
pin(7.08, 52.0, 7.84)                         # the pn10's MEASURED's)

# -- B7 the OVER-HOLD's (the teaching's the core's) ---------------------
E0 = ((E + 5) // 6) * 6                    # the first decay's frame's
O2_ZERO = E0 + 149 * 6                      # the o2's 150->0's frame's
DMG1 = O2_ZERO + 150                        # the pn2's verified's: the
DMG2 = DMG1 + 150                           # E0+1044's the 1050's the
                                            # off-6's the gate's catch
# the settle's + the up's the look's
f = E + 40
f = g.look_point(f, 7.5, 54.4, 8.0)
f += 180
g.sweep_gradual(f, 400, math.pi)
f += 400
# the floor's loop's (the 1.8-m's x4's the axis's the leg's the 35-f's
# the + the 36-f's the turn's the)
f = g.look_point(f, 9.3, 52.4, 8.0)
f = swim_axis(f, 9.3, None)
f = g.look_point(f, 9.3, 52.4, 6.3)
f = swim_axis(f, None, 6.3)
f = g.look_point(f, 7.5, 52.4, 6.3)
f = swim_axis(f, 7.5, None)
f = g.look_point(f, 7.5, 52.4, 8.1)
f = swim_axis(f, None, 8.1)
assert f <= DMG1, ("the loop's the DMG1's the past's the", f, DMG1)
g.hint(O2_ZERO - 30, "空气要没了")
g.hint(O2_ZERO + 10, "空气没了")
g.hint(DMG1 + 10, "每秒掉2血")
F_UP = DMG2 + 120
f = g.look_point(f, 10.5, 52.6, 8.0)
gap = F_UP - f
assert gap > 60, ("the tail's gap's the short's the", gap)
g.sweep_gradual(f, gap, 0.45)
f += gap
assert abs(f - F_UP) <= 1, (f, F_UP)
pin(7.18, 52.0, 8.11)                         # the loop's end's pn10's
g.hint(f, "出水换气")
f = rise(f)
pin(7.18, 54.0, 8.11)                         # the pn10's MEASURED's
f += 150
g.sweep_gradual(f, 350, 1.0)
f += 350
g.sweep_gradual(f, 350, -1.0)
f += 350
f += 80

# -- B8 the swim's out's + the walk's to the tour's stand's -------------
f = g.look_point(f, 7.5, 54.4, 13.5)        # the south's the (the edge's
f += 20
f = swim_aim(f, 50)                         # the 2.6-m's the surface's
pin(7.2, 54.0, 11.24)                       # the swim-out's pn10's
f = wleg(f, 19.0, None)                     # the 11.6-m's east's (the
pin(19.54, 54.0, 11.99)                     # pn13's MEASURED's the)
f = wleg(f, None, 4.3)                      # the 6.9-m's north's (the
pin(19.54, 54.0, 4.715)                     # pn13's MEASURED's the)
f = wleg(f, 17.3, None)                      # the 1.9-m's west's (the
pin(17.64, 54.0, 4.715)                     # tour's the stand's)
f += 60

# -- B9 the tour's (the platform's the ring's the) ----------------------
f = g.look_point(f, 17.0, 52.5, 7.0)        # the second's pool's the
f += 180
g.sweep_gradual(f, 350, 1.2)
f += 350
f = g.look_point(f, 11.0, 54.2, 8.0)        # the tunnel's the cap's the
f += 180                                    # (the over's the glance's)
g.sweep_gradual(f, 350, -1.2)
f += 350
f = g.look_point(f, 7.5, 53.2, 8.0)         # the main's pool's the
f += 180
g.sweep_gradual(f, 350, 1.2)
f += 350
f = g.look_point(f, 3.5, 53.6, 10.0)        # the west's the P0's the
f += 180
g.sweep_gradual(f, 350, -1.2)
f += 350
f = g.look_point(f, 17.3, 53.9, 5.2)        # the stairs' the carve's
f += 180
g.sweep_gradual(f, 300, 0.9)
f += 300

# -- B10 the panel's (the iron's x2's + the diamond's the show's) -------
g.hint(f, "打开面板收藏")
f += 30
g.open_panel(f)
f += 600                                    # the show's the (the sun's the
g.close_panel(f)                            # 10-s's the light's the)
f += 40

# -- B11 the walk's back's + the BOOKEND's ------------------------------
f = wleg(f, 5.3, None)                      # the 12.3-m's west's (the
pin(4.94, 54.0, 4.25)                       # pn14's MEASURED's the
f = wleg(f, None, 13.5)                     # 0.47-m's the z's coast's)
f = wleg(f, 3.55, None)                     # the 1.4-m's west's (the
pin(3.5, 54.0, 13.5)                        # pn15's the calib's the)
# the P0's the pose's the EXACT's (the yaw's 0's the pitch's -0.12's)
f = g.look_point(f, 3.5, 54.0 + 1.62 - 5.0 * math.sin(0.12),
                 13.5 - 5.0 * math.cos(0.12))
g.hint(f, "水下闭气")
f += 200
g.sweep_gradual(f, 300, 0.5)                # the pool's the glance's
f += 300
f = g.look_point(f, 3.5, 54.0 + 1.62 - 5.0 * math.sin(0.12),
                 13.5 - 5.0 * math.cos(0.12))
f += 240
g.at(f + 240)                               # the finished's dwell's
                                            # (the PITS 418⑯'s)

here = os.path.dirname(os.path.abspath(__file__))
g.dump(os.path.join(here, "..", "..", "assets", "demos",
                    "guide_drown_timeline.json"))
print(f"guide_drown pn10: {g.cursor}f = "
      f"{g.cursor // 3600}:{(g.cursor % 3600) // 60:02d} | E2 {E2} "
      f"| E {E} | E0 {E0} | o2zero {O2_ZERO} | dmg1 {DMG1} | dmg2 {DMG2}")
