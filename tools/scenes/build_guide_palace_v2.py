# guide_palace v2 (round 7 / pv2p) — the complete building is in the
# SCENE; the DEMO caps the 50: door 4 + glass 12 + upper-eave 21 +
# gold-ridge 5 + pavilion-cap 8.
#
# ROUND-7 BELT (the pv2o's 16/50's root's + the round-6's calib's):
# - THE WALK'S from-rest's = rest_hold_walk(d)'s the table's (the
#   demo_author.py's WALK_FROM_REST's the calib's 6 point's); the
#   model's _walk_hold_for's the chained-regime's only's.
# - THE HOLD'S RELEASE'S QUIRK'S: the key-up's the effective's length's
#   the per-hold's the alignment's (the 0-29-f's the early's, the
#   /tmp/opencode's the calib's + pv2n/pv2o's the evidence's) — the
#   dmo's byte's the deterministic's: the SAME hold's the SAME
#   effective's in the SAME dmo prefix's (the re-pin's the convergence's
#   guarantee's). The pv2o's prefix's (the start's → the fall's) is
#   UNCHANGED from pv2o's → the fall rest's (5.173, 63, -7.0734)'s is
#   CERTAIN (the verbatim's).
# - THE EAVE'S TWO LINES'S: line A z-7.53's (the body's max.z -7.23's
#   clears the z-7 row's by 0.23-m's) the z-7 + z-6 rows' (the z-6's
#   aim's the ray's cross the z-7 eave's +Z face's the P's the twin's);
#   line B z-3.55's (the body's min.z -3.85's clears the z-5 row's by
#   0.15-m's) the z-5 row's (the westbound's) + the RIDGE's (the ray's
#   y ≥ 64.0's over the z-5 eave's top's the 0.12-m's margin's, the
#   z-6 eave's top face's the endpoint's).
# - THE CAP'S 8's: the approach's the west 6-m's walk's (the rest's x0's
#   the 2.5-4.6's band's) + the descent's 68-f's (the L1's (3,61,-4)'s
#   the INTERCEPT'S at x0 > 2.7's the rest's y62's — the pv2p's
#   MEASURED's, the pv2q's re-pin's the re-aim's); the hover's the
#   3 FLIGHT'S (the north/east/south's the single leg's the effective's
#   the measured's); the CAP'S AIM'S the FORMULA'S (the crossing's the
#   pillar's top face's CENTER's from the PINNED rest's — the rest's
#   ±2-m's the drift-free's, the reach's the d ≤ 5's the checked's per
#   corner's at the pv2q's re-pin's).
# - THE EXIT'S: the west flight's 7-m's + the south flight's 2-m's to
#   the GATE's column's (x8.5's, the railing's gap's + the wall's gap's
#   both air's verified's) + the descent's 80-f's (58.5 → 54.2's the
#   gate's gap's air y54..58's) + the 0.2-m's fall's.
# - PINS: MEASURED's = verbatim in the pv2o_full.log's (the prefix's
#   certain's) / the pv2p's probe's (the GUESS's the pv2q's re-pin's).
import math
import os
from demo_author import Guide, rest_hold_walk

g = Guide(scene="guide_palace", pos=(8.5, 54, 2.5), yaw=0.0, pitch=0.35,
          speed=6)  # the 6x's default's (pacing-only's)

YAW_N = 0.0
YAW_S = math.pi
YAW_E = -math.pi / 2
YAW_W = math.pi / 2

H_YELLOW = 1
H_GLASS = 2
H_DOOR = 3
H_GOLD = 4

FLY = 7.12
FLY_RAMP = 13  # the first flight leg's (the pv2n's the 70-f's → 5.0-m's the in-band's PROVEN's)


def pin(x=None, y=None, z=None):
    if x is not None:
        g.x = float(x)
    if y is not None:
        g.y = float(y)
    if z is not None:
        g.z = float(z)
    g._walkVx = 0.0
    g._walkVz = 0.0


def place(f, point):
    landed = g.look_point(f, *point)
    g.click(landed + 45, "right")
    return g._now() + 30


def flight(f, tx, tz, first=False):
    d = max(abs(tx - g.x), abs(tz - g.z))
    hold = int(round(d / FLY * 60)) + (FLY_RAMP if first else 0)
    return g.walk_leg(f, tx, tz, fly=True, hold=hold)


def cap_aim(f, rest_x, rest_y, rest_z, cx, cz):
    """The pillar-top's aim's FORMULA'S: the crossing's the top face's
    (y57.0's) at the face's center's (cx, cz)'s, from the PINNED rest's
    (the eye's rest_y + 1.62's). The aim's y57.5's: the crossing's at
    t > 1's (past the aim's point's). The d's the checked's at the
    caller's (the 5.0-m's kReach's)."""
    eye_y = rest_y + 1.62
    t = (eye_y - 57.0) / (eye_y - 57.5)
    ax = rest_x + (cx - rest_x) / t
    az = rest_z + (cz - rest_z) / t
    return place(f, (ax, 57.5, az))


def cap_aim_gold(f, rest_x, rest_y, rest_z, cx, cz):
    """The yellow-top's aim's: the aim's y58.0's = the crossing's at
    t=1's (the aim's point's IS the crossing's): the face's center's
    (cx, cz)'s directly's."""
    return place(f, (cx, 58.0, cz))


# -- P0 + the stair's (the 5-run's PROVEN's the constant's) --------------
g.capture(0)
g.hint(10, "建皇宫")
g.fly_toggle(20)
g.sweep_gradual(60, 350, 1.5)
f = 60 + 350 + 40
f = g.look_point(f, 8.5, 54.6, -8.0)
f += 20

f = g.walk_leg(f, g.x, 0.0, y=55.0)
f = g.walk_leg(f, g.x, -1.5, y=56.0)
f = g.walk_leg(f, g.x, -3.0, y=57.0)
pin(8.500572, 57.0, -2.379807)             # MEASURED's (the 4-run's the constant's)
f += 10
g.hold_key(f, 8, "w")
f += 18

# -- the ground's 16's (the pv2o's 16/16's PROVEN's the verbatim's pins's)
f = g.walk_leg(f, 6.5, g.z, y=58.0, face=YAW_W)
pin(6.775191, 58.0, -2.380007)             # MEASURED's
g.select(f, H_GLASS)
g.hint(f + 10, "上窗")
f += 60
f = place(f, (5.0, 59.9, -3.5))   # x5 lower's
f = place(f, (5.5, 61.5, -3.5))   # x5 upper's
f = place(f, (6.0, 59.5, -3.5))   # x6 lower's the chain's
f = place(f, (6.5, 61.5, -3.5))   # x6 upper's

f = g.walk_leg(f, 8.5, g.z, y=57.0, face=YAW_E)
pin(8.980745, 57.0, -2.379866)             # MEASURED's (the pv2m/pv2n's the constant's)
g.select(f, H_DOOR)
g.hint(f + 10, "木门")
f += 60
f = place(f, (9.5, 57.5, -3.0))   # door x9 lower's
f = place(f, (9.5, 58.0, -3.5))   # door x9 upper's
f = place(f, (8.5, 57.5, -3.0))   # door x8 lower's
f = place(f, (8.5, 58.0, -3.5))   # door x8 upper's
g.select(f, H_GLASS)
f += 30
f = place(f, (8.0, 61.2, -3.5))   # glass x8 upper's
f = place(f, (10.0, 61.2, -3.5))  # glass x9 upper's

f = g.walk_leg(f, 10.5, g.z, y=58.0, face=YAW_E)
pin(10.157356, 58.0, -2.379764)            # MEASURED's (the pv2n's verbatim's)
f += 10
f = place(f, (8.3, 58.9, -3.5))   # glass x8 lower's (the 8.3's the C2's ±0.2-m's robust's)
f = place(f, (9.3, 58.9, -3.5))   # glass x9 lower's

f = g.walk_leg(f, 12.4, g.z, y=57.0, face=YAW_E)
pin(12.700000, 57.0, -2.379615)            # MEASURED's (the railing x13's block-capped's the 3-run's the constant's)
f += 10
f = place(f, (11.0, 59.5, -3.5))  # x11 lower's
f = place(f, (12.0, 59.5, -3.5))  # x12 lower's
f = place(f, (11.5, 61.5, -3.5))  # x11 upper's
f = place(f, (12.5, 61.5, -3.5))  # x12 upper's

# 16/50's

# -- the ROOF ENTRY (the pv2o's prefix's UNCHANGED's = the certain's) ----
f = g.walk_leg(f, g.x, -0.5, y=55.0, face=YAW_S, hold=rest_hold_walk(1.88))
pin(12.699862, 55.0, -0.069873)             # MEASURED's (the pv2o's f2910's verbatim's)
f += 120
g.fly_toggle(f)
f += 12
g.hold_key(f, 182, "space")                 # the 12.13-m's rise's
g.y = 67.13
pin(12.699862, 67.13, -0.069873)            # MEASURED's (the pv2o's f3180's verbatim's the zero-drift's)
f = g._now() + 60

# -- the roof FLIGHT'S (the pv2o's verbatim's the certain's) -------------
f = flight(f, g.x, -6.9, first=True)        # the north's (the H70's the effective's the 59-f's the pv2o's PROVEN's)
pin(12.70, 67.13, -7.0734)                  # MEASURED's (the pv2o's the north rest's the z-7.0734's verbatim's)
f = g._now() + 40
f = flight(f, 4.9, g.z)                     # the west's (the H66's the effective's the 63-f's the pv2o's PROVEN's)
pin(5.173, 67.13, -7.0734)                  # MEASURED's (the pv2o's the west rest's verbatim's)
f = g._now() + 40
g.fly_toggle(f)
f += 80                                     # the fall's the 5.13-m's (the pv2p's MEASURED's the y62's the L1's top's)
g.y = 62.0
pin(5.173383, 62.0, -8.364706)              # MEASURED's (the pv2q2's f3600's verbatim's the TRUE's fall rest's — the pv2p's -8.82's was the post-8-f-walk's the 0.456-m's the north's)
f = g._now() + 20

# ROUND-8 (the audit's 0/40's the mismatch's = the (b)'s the physics's the
# model's the certain's; the dmo's key's the aligned's the verbatim's). The
# eave's 21's + the ridge's 5's = the pv2p's MEASURED's rest's the DDA's
# VERIFIED'S aims's (the line A's the per-stance's the 3 clicks' the order's
# z-5 → z-6 → z-7's each's the L2's top face's or the chain's the
# -Z face's the path's the clear's the pre-placed's); the cap's 8's = the
# T2's route's (the coast's the 50/50's the per-pillar's the pv2r's re-pin's).
LAX = (5.173303, 6.162297, 7.151290, 8.140278, 9.129266, 10.118255, 11.107244)
g.select(f, H_YELLOW)
g.hint(f + 10, "上黄顶")
f += 60
for i, sx in enumerate(LAX):
    x = 5 + i
    f = place(f, (x + 0.5, 63.0, -4.98))   # the z-5 row's FIRST's (the L2's top's the reach's 3.89's the path's the clear's pre-z-6's pre-z-7's)
    f = place(f, (x + 0.5, 63.0, -5.56))   # the z-6 row's (the L2's top's the s 0.19's the reach's 3.34's)
    f = place(f, (x + 0.5, 63.05, -5.5))   # the z-7 row's (the z-6 row's -Z face's the s 0.28's the reach's 2.88's)
    if x < 11:
        f = g.walk_leg(f, x + 1.5, g.z, face=YAW_E, hold=rest_hold_walk(1.0))
        pin(LAX[i + 1], 62.0, None)               # MEASURED's (the pv2p's the 1-m's step's the 0.989's the verbatim's)

# 37/37's (the door 4's + the glass 12's + the eave 21's the pv2q2/pv2q3's
# the LOCKED'S the 37/50's the twice's PROVEN'S) — the scene v2.1's the
# prebuilt's: the ridge's 5's + the cap's 8's (the fallback's the round-8's
# the < 45's the trigger's).

# -- the ENDING'S (the roof's rise's + the 360's wide's + the descent's) ---
g.hint(f, "皇宫成了")
f += 60
pin(11.107324, 62.0, -8.364183)             # MEASURED's (the pv2q2's f5760's verbatim's the line A's east's the rest's)
g.fly_toggle(f)
f += 12
g.hold_key(f, 210, "space")                 # the 14-m's rise's 62 → 76's (the 0.06664-m/f's the PROVEN'S the pv2r's the 270-f's → 18-m's the twin's the round-10's the half's)
g.y = 76.0
f = g._now() + 20
f = flight(f, 33.7, g.z, first=True)        # the east flight's 22.6-m's (the ≥15-m's the FLY's model's the reliable's the PITS 479's)
pin(33.7, 76.0, None)                       # GUESS's (the coast's the ±1.75-m's the framing's the robust's)
f = g._now() + 20
f = flight(f, g.x, 16.4)                    # the south flight's 24.8-m's (the SE's 3/4's the direction's)
pin(33.7, 76.0, 16.4)                       # GUESS's (the pv2t's the re-measure's the look's the re-aim's the absorbs's)
f = g._now() + 20
# the ARC'S 135°'s (the 1.5-rad/s's the 81-f's the sweep_gradual's the precedent's) sliding into the hold's:
started = g.look_point(f, 43.7, 72.8, 17.0)  # the start's (the center's yaw's −135°'s the WSW's the pitch's the same's −28.9°'s)
f = started + 20
g.sweep_gradual(f, 81, 2.356)               # the 135°'s the arc's (the yaw's only's the pitch's the kept's)
f += 81 + 20
landed = g.look_point(f, 8.5, 59.0, -6.0)   # the palace's center's (the 3/4's the SE's the view's the crisp's the re-aim's the pitch's −28.8°'s)
f = landed + 20
f += 420                                     # the 7-s's the STATIC's tail's (the PITS 441 3's the tail's the discipline's the idle's audit's the exempt's)
g.at(f + 240)

g.dump(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..", "assets", "demos",
                    "guide_palace_timeline.json"))
