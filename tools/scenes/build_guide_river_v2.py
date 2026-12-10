# guide_river v2 (batch 10, gate 250, 12-05) — the palace/materials v2's
# paradigm's (the scene's the complete reference's — the west half's
# pre-dug's open channel's the campfire's lit's the pool's; the DEMO
# does the last part: the east half's dig's 7's the real duration's +
# the water's line's the scoop/pour's x2's the torch's the swim's +
# the BOOKEND's). The 12-05's user's ruling's (b) + time's the dusk's
# 0.6's + the mobs' PIN'S (the night window's hostile spawn's the
# rv1's off-script's death's the gate catch — the dmo's world-spec's
# `mobs`'s the growth_speed's twin's).
#
# RV8 = the re-pin round 2 (the rv7's MEASURED's the anchor's the
# verbatim's the PITS 479's discipline's): every's leg's hold's the
# rv6/rv7's measured's m/f's calibrated's (the long hold's the
# 0.069-0.077-m/f's the 90-f+ domain's); the aim's the re-derived's
# from the measured's stand's (the pour's the straight-down's variant's
# the 1-m's band's the robust's); the boundary's comp's REMOVED's (the
# rv6's 7-m's leg's the comp-less's the exact's the proof's — the rv7's
# comp's the step-up's the +0.5-m's over's the x11's miss's root's).
import math
import os
from demo_author import Guide, rest_hold_walk

g = Guide(scene="guide_river", pos=(1.5, 54, -4.5), yaw=-math.pi / 2,
          pitch=-0.25, speed=6, mobs=False)

YAW_N = 0.0
YAW_S = math.pi
YAW_E = -math.pi / 2
YAW_W = math.pi / 2

DRAIN = 35       # the coast's drain's
GAP = 10         # the chunk's gap's
CHUNK = 3.5      # the leg's chunk's max's (the rest_hold_walk's domain's)
# the long hold's the m/f's (the rv6/rv7's MEASURED's the 90-f+'s
# domain's — the table's the 0.0707's the 30-f's ramp's under's):
MF_LONG = 0.078  # the rv8's MEASURED's (the 296-f's the 23.08-m's)
                 # the rv7's 0.067-0.069's the mid's the 0.070's pick's)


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
    """the long leg's hold (the d > 6-m's the continuous's the MF_LONG's
    the measured's domain's the verbatim's)."""
    return int(round(d / MF_LONG))


def face_to(f, yaw_target):
    """the pre-turn's SPLIT (the Δ>1.1-rad's the clamp's the root's)."""
    while True:
        dyaw = (yaw_target - g.yaw + math.pi) % (2 * math.pi) - math.pi
        if abs(dyaw) <= 1.1:
            return f
        mid = g.yaw + (1.1 if dyaw > 0 else -1.1)
        f = g.look_point(f, g.x - math.sin(mid) * 5.0, g.y + 1.62,
                         g.z - math.cos(mid) * 5.0)


def wleg(f, tx=None, tz=None):
    """the axis-aligned's legs's (the chunk's ≤3.5-m's the from-rest's
    hold's + the gap's + the drain's + the pin's the zero's; the
    >6-m's the longhold's the continuous's)."""
    def axis(cur, tgt, fixed, fixv, face):
        nonlocal f
        if abs(tgt - cur) > 0.05:
            f = face_to(f, face)
            d = abs(tgt - cur)
            if d > 10.0:
                if fixv == "x":
                    f = g.walk_leg(f, tgt, fixed, face=face,
                                   hold=longhold(d))
                else:
                    f = g.walk_leg(f, fixed, tgt, face=face,
                                   hold=longhold(d))
                f += GAP + DRAIN
                return f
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
        f = axis(g.x, tx, g.z, "x",
                 YAW_E if tx > g.x else YAW_W)
        pin(tx, None, None)
    if tz is not None:
        f = axis(g.z, tz, g.x, "z",
                 YAW_S if tz > g.z else YAW_N)
        pin(None, None, tz)
    return f


def xleg(f, tx, ty=None, hold=None):
    f = g.walk_leg(f, tx, g.z, y=ty, hold=hold)
    f += 15 + DRAIN
    return f


def zleg(f, tz, ty=None, hold=None):
    f = g.walk_leg(f, g.x, tz, y=ty, hold=hold)
    f += 15 + DRAIN
    return f


DIG = 60         # the dirt's bare hand's 45-f's (the 0.75-s's) + the
                 # 15-f's margin's (the materials v2's idiom's twin's)

# -- P0 (the STATIC's 60-f's full view's: facing EAST's the pre-dug's
#    channel's + the campfire's lit's + the pool's one glance's) -----
g.capture(0)
f = 30
g.hint(f, "引水成河")
f += 60

# -- s1 the entry (the west bank's edge's the + the step-in's the
#    pre-dug's channel's) ----------------------------------------------
f = wleg(f, None, -6.5)                     # 2-m's south's (the bank's)
f = g.walk_leg(f, 2.5, -6.5, y=53, hold=18)  # the step-in's (the 1-m's
f += 15                                      # the drop's no-damage's)
pin(2.5, 53.0, -6.5)

# -- s2 the channel floor's walk (the x2.5's -> the x10.5's the
#    campfire's the pass-over's the rv6's comp-less's the exact's) -----
f = wleg(f, 9.5, None)
f = wleg(f, 10.5, None)

# -- s3 the step-up's the + the dig's x11's the top face's (the hold's
#    8-f's the rv4's MEASURED's the 1.04-m's the 11.54's landing's) ----
f = g.walk_leg(f, 11.5, -6.5, y=54, hold=8)
f += 15 + DRAIN
pin(11.54, 54.0, -6.47)         # the rv4's MEASURED's verbatim's
g.hint(f, "挖土")
f += 20
f = g.look_point(f, 11.54, 54.02, -6.37)
f += 10
g.click(f, "left", hold=DIG)
f = g._now() + 15
f += 20
pin(11.54, 53.0, -6.47)         # the drop's back's the channel's

# -- s4 the dig's the x12..x17's (the rv4's chain's the self-align's
#    the 1-m's advance's the 0.99-m's the verbatim's) ------------------
for x in range(12, 18):
    f = g.look_point(f, float(x), 53.5, -6.5)
    f += 10
    g.click(f, "left", hold=DIG)
    f = g._now() + 15
    f += 20                       # the magnet's dwell's
    f = wleg(f, x + 0.5, None)    # the 1-m's advance's

# -- s5 the exit's (the east bank's step-up's the 8-f's the rv4's
#    MEASURED's the 1.02-m's the 18.51's landing's) ---------------------
f = g.walk_leg(f, 18.5, -6.5, y=54, hold=8)
f += 15 + DRAIN
pin(18.5, 54.0, -6.47)

# -- the pool's approach (the v1's ORDER's: the x leg's FIRST's the
#    17.5's column's the dry's bank's) -----------------------------------
g.y = 53.0                        # the x17's column's the trench's
f = xleg(f, 17.5, ty=53, hold=16)  # the 1-m's west's (the rv4's the
pin(17.2, 53.0, -6.47)             # 0.31-m's over's the MEASURED's)
f = zleg(f, -11.66, ty=54, hold=79)  # the 5.2-m's south's (the rv4's
pin(17.2, 54.0, -11.66)            # MEASURED's the verbatim's)

# -- s6 the scoop's 1 (the rv4's the (18,53,-13)'s the collect's the
#    MEASURED's stand's the verbatim's) ----------------------------------
g.hint(f, "舀起一桶水")
f += 20
f = g.look_point(f, 19.5, 53.5, -12.5)
f += 20
g.click(f, "right")
f += 60

# -- s7 the pour's W (the rv4's MEASURED's the route's verbatim's: the
#    north's 6-m's the trench's row's + the west's 15-m's + the jog's) --
f = zleg(f, -6.3, ty=53, hold=83)   # the 5.4-m's north's (the rv4's the
pin(17.2, 53.0, -6.3)               # 5.36-m's the MEASURED's the prior's)
f = wleg(f, 9.5, None)              # the west's 7.7-m's (the rv4's the
pin(9.5, 53.0, -6.3)                # exact's the comp-less's proof's)
f = wleg(f, 2.5, None)              # the west's 7-m's (the rv4's exact's)
pin(2.5, 53.0, -6.3)
f = zleg(f, -7.0, ty=54, hold=16)   # the jog's z's (the 1.1-m's the
pin(2.02, 54.0, -7.22)              # rv6's MEASURED's the -7.22's the
                                    # x's the 0.48-m's coast's the)
g.hint(f, "倒水")
f += 20
f = g.look_point(f, 2.3, 53.05, -6.5)     # the RV8's re-derived's
                                          # straight-down's (the stand's
                                          # the (2.02,-7.22)'s the cell's
                                          # the (2,53,-7)'s the 1-m's
                                          # band's)
f += 25
g.click(f, "right")
F_POUR_W = g.cursor
f += 90
# the campfire's out's law's (the v1's probe A's verbatim's):
T0 = F_POUR_W + ((3 - F_POUR_W % 3) % 3)
CAMPFIRE_OUT = T0 + 22

# -- s8 the watch's W (the cascade's + the campfire's out's the C's) ----
g.tap(f, "c")
f += 25
f = g.look_point(f, 7.5, 53.5, -6.5)
f += 15
g.hint(f, "水来了")
g.sweep_gradual(f, 240, 1.05)
f += 240 + 60

# -- s9 the scoop's 2 (the rv6's MEASURED's the jog-back's the -5.73's
#    the bank's row's + the east's 15.8-m's the split's the comp-less's) --
g.tap(f, "c")
f += 15
g.tap(f, "c")
f += 20
f = xleg(f, 1.6, hold=14)            # the jog-back's x's (the 0.7-m's
pin(1.53, 54.0, -7.39)          # the rv16's MEASURED's
                                     # full-support's bank's x1's column's)
f = zleg(f, -5.5, ty=54, hold=27)    # the jog-back's z's (the 1.5-m's the
pin(1.53, 54.0, -5.63)          # the rv16's MEASURED's
f = face_to(f, YAW_E)                 # the rv11's 14.73-m's the 226-f's
f = g.walk_leg(f, 17.8, g.z, face=YAW_E, hold=229)
f += GAP + DRAIN
pin(17.76, 54.0, -5.62)      # the rv16's MEASURED's
                                   # 2-boundary's loss's the scoop2's miss's
                                   # the root's fix's)
f = zleg(f, -6.1, ty=54, hold=8)    # the hop 1's (the row's entry's the fall's in the DRAIN's)
pin(17.76, 54.0, -6.1)               # the z-6's bank's the 0.4-m's in's)
f = zleg(f, -6.6, ty=53, hold=8)    # the hop 2's (the FLOOR's y53's the fall's DONE's)
pin(17.76, 53.0, -6.6)
f = zleg(f, -7.05, ty=53, hold=8)   # the hop 3's (the row's exit's the step-up's)
pin(17.76, 54.0, -7.05)
f = zleg(f, -11.75, ty=54, hold=68) # the 4.7-m's leg D's (the DRY's z-8..-12's x17's)
pin(17.76, 54.0, -11.75)            # the scoop2's stand's the rv22's LOCKED's)
g.hint(f, "舀起一桶水")
f += 20
f = g.look_point(f, 18.5, 53.5, -11.5)   # the RV8's re-derived's (the
                                          # stand's the (17.79,-11.8)'s the
                                          # collect's the (18,53,-12)'s the
                                          # v1's the 2nd's dent's the x18's
                                          # column's the twin's)
f += 20
g.click(f, "right")
f += 60

# -- s10 the pour's E (the rv7's MEASURED's the -11.8's start's the
#    north's the 5.3-m's the rv7's 0.067-m/f's + the step-up's) ---------
f = zleg(f, -8.55, ty=54, hold=44)  # the 3.2-m's north's leg A's (the DRY's z-9..-11's)
pin(17.76, 54.0, -8.55)
f = zleg(f, -7.0, ty=54, hold=20)   # the 1.5-m's leg B's (the row's entry's at the END's)
pin(17.76, 54.0, -6.98)
f = zleg(f, -6.5, ty=53, hold=8)    # the hop 1's (the floor's y53's the fall's done's)
pin(17.76, 53.0, -6.5)
f = zleg(f, -6.05, ty=53, hold=8)   # the hop 2's (the row's exit's the step-up's)
pin(17.76, 54.0, -6.05)
f = xleg(f, 18.5, ty=54, hold=14)   # the 0.74-m's east's (the embankment's (18,53,-7)'s solid's)
pin(18.5, 54.0, -6.05)
f = zleg(f, -6.6, ty=54, hold=8)    # the 0.5-m's south's (the pour's STAND's the window's center's)
pin(18.5, 54.0, -6.7)               # the window's [-7.05,-5.95]'s the rv23's)
g.hint(f, "倒水")
f += 20
f = g.look_point(f, 17.6, 53.05, -6.7)
                                          # crossing's x's the 17.23's the
                                          # band's the z's the 1-m's the
                                          # rv9's the in-trench's root's)
f += 25
g.click(f, "right")
f += 120

# -- s11 the watch's E ----------------------------------------------------
f = g.look_point(f, 12.5, 53.5, -6.5)
f += 15
g.hint(f, "水来了")
g.sweep_gradual(f, 240, 1.05)
f += 240 + 60

# -- s12 the torch's (the rv7's MEASURED's the -1.6's the stand's the
#    band's the [-2.1,-1.1)'s the verbatim's + the v1's aim's point's) --
g.select(f, 2)
f += 20
f = face_to(f, YAW_W)               # the rv16's 1.67-m's drift's fix's
f = wleg(f, 14.5, None)            # 4-m's west's (the rv15's form's)
pin(14.5, 54.0, -6.7)
g.at(f + 20)
g.hint(f, "火把不怕水")
f += 20
f = g.look_point(f, 14.5, 54.0, -4.5)    # the top-face's CENTER's aim's (the
f += 20                                    # stand's the -1.6's the cell's
g.click(f, "right")                         # the (14,53,-5)'s the v1's
f += 60
g.select(f, 1)
f += 20

# -- s13 the swim's crossing (the rv7's MEASURED's the -1.6's stand's +
#    the v1's probe B's pinned's holds's the 15/252/space25/30's) ------
g.hint(f, "过河")
f += 15
f = wleg(f, 18.5, None)            # 4-m's east's (the rv15's form's the
pin(18.5, 54.0, -6.7)
f = g.face_gradual(f, math.pi / 2)
f += 15
sx = g.x - 1.0
f = g.walk_leg(f, sx, g.z, y=53, hold=15)   # the step-in's the water's
f += 10

f = g.walk_leg(f, 1.4, g.z, y=53, hold=227)  # the 16-m's WADE's the SINGLE's (the
f += 30
pin(1.4, 54.0, -6.7)
                                   # the rv8's the -6.5's the prior's

# -- s14 the third person's the 2-row's patrol (the rv7's MEASURED's the
#    -5.73's row's + the longhold's the 0.070-m/f's the 21.5's terminus's) --
g.tap(f, "c")
f += 25
f = zleg(f, -5.2, ty=54, hold=20)
pin(1.4, 54.0, -5.4)
f = face_to(f, YAW_E)
f = g.walk_leg(f, 21.5, g.z, face=YAW_E, hold=278)
pin(21.4, 54.0, -5.4)
f = g.look_point(f, 9.5, 53.0, -6.5)
f += 15
g.sweep_gradual(f, 240, 1.6)
f += 240
f = zleg(f, -8.4, ty=54, hold=46)
pin(21.4, 54.0, -8.4)
f = face_to(f, YAW_W)
f = g.walk_leg(f, 12.5, g.z, face=YAW_W, hold=128)
pin(12.4, 54.0, -8.4)
f = face_to(f, YAW_W)
f = g.walk_leg(f, 1.4, g.z, face=YAW_W, hold=150)
pin(1.4, 54.0, -8.4)
f = g.look_point(f, 15.5, 53.5, -11.0)
f += 15
g.sweep_gradual(f, 240, 1.6)
f += 240
g.tap(f, "c")
f += 20

# -- s15 the BOOKEND (the walk's back's to the P0's verbatim's pose's) ---
g.tap(f, "c")
f += 15
f = zleg(f, -4.5, ty=54, hold=58)
pin(1.4, 54.0, -4.5)
f = face_to(f, -math.pi / 2)
ax = 1.5 + 5.0 * math.cos(0.25)
ay = 54.0 + 1.62 - 5.0 * math.sin(0.25)
f = g.look_point(f, ax, ay, -4.5)
f += 20
g.hint(f, "一条河成了")
f += 300                          # the 5-s's static's tail's (PITS 441③'s)
g.at(f + 240)                     # the finished's dwell's (the sim's
                                  # frozen's ≥240-f's the PITS 418⑯'s)

here = os.path.dirname(os.path.abspath(__file__))
g.dump(os.path.join(here, "..", "..", "assets", "demos",
                    "guide_river_timeline.json"))
print(f"guide_river v2 rv24: {g.cursor}f = {g.cursor // 3600}:{(g.cursor % 3600) // 60:02d} "
      f"| F_POUR_W {F_POUR_W} | campfire_out {CAMPFIRE_OUT}")
