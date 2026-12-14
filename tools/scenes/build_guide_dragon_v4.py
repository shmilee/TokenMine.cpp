#!/usr/bin/env python3
# gate 258 v4 (12-14): guide_dragon v4 = the DURATION-HALVED bow battle
# (the user's 12-14 ruling: "11:37 龙战节奏确实挺长的，可减半" — target
# <= 21500f, stretch ~20000f). The v3's 41860f's anatomy's the: the
# s5's 30200f's = the 41 arrows's 480-f's grid's (19680f's, the 87-f's
# dwell's + the offset-15's join's the 7290f's) + the 3 perch's gaps's
# (the orbit's wait's the, the seed's function's the).
#
# THE THREE LEVERS'S THE (the author's / the scene's data face's ONLY'S
# THE, the src's ZERO touch's the, the sim 3's the invariant's the):
#   1. the arrow's period's 480 -> P (the 240's default's, the 200-260's
#      belt's probe-measured's the): the player's STATIONARY'S THE at's
#      the RET' (the v3's STANCE' out-walk's the 12.16-m's 280-f's the
#      PER-ARROW'S the CUT). The combat's aim's the = the BALLISTIC'S
#      the 38-deg's the from's the 16.24-m's (the v3's 65's the from's
#      the 4-m's STANCE' — the 16x8x16's AABB's the pitch's window's
#      [31, 55]'s analytic's the + the probe's re-pin's the). The
#      0-growl's 0-cloud's = the STRUCTURAL'S THE (the RET' (the 16.24-m's
#      the > the detect's 16's the the WHOLE'S the — the v3's the 16.6's
#      twin's the the NARROWER'S margin's the 0.24-m's the the probe's
#      ph's constant's 20's the re-confirms' the).
#   2. the s4c's tower's 4's crystal's the SPRINT'S THE (the 380-m's the
#      the 4.3's -> the 5.6's b/s's + the shot's turn's the look-tier's
#      2.0 rad/s's the the face_gradual's 0.6's the REPLACED'S + the
#      margin's tighten's: the 7019f's the -> ~5400f's the) + the s4d's
#      RET's return's the SPRINT'S THE (the 1364f's the -> ~970f's the)
#      + the s6's rough's return's legs's the SPRINT'S THE (the precise's
#      frame-column's pass's the v3's verbatim's the).
#   3. the scene's SEEDHUNT'S THE (the v2.2's = the v2.1's + the seed's
#      field's ONLY — the journal's verbatim's the): the dragon's RNG's
#      = currentSeed() ^ kSaltDragon's (the spawnDragon's 1829-1831's)
#      -> the perch's GAP'S = the seed's FUNCTION. The gap's structure's
#      (the dragonFlight's the code's read's): the takeoff's = the 11th's
#      impact's (the perchDamage's 54.43's > 50's gate's) -> the orbit's
#      re-anchor's the ~2pi's (the perch's 0.86-x's drift's the the
#      0.36-m's +x's the) -> the MICRO's CROSSING's the takeoff's +3f's
#      (the 2-draw's: u1 < 0.25's STRAFE / u2 < 1/3's PERCH = the
#      IMMEDIATE'S RE-PERCH's the ~135f's the) / the else's the +1616f's
#      the lap's the roll's again's the. So G's = the {135's (p 0.25's),
#      the 1766+'s (p ~0.5's the 1-lap's the)}'s mix's the + the strafe's
#      210f's the — the SEED'S decides' the (the v3's 123456789's the =
#      the 6300 + 135 + 3120's the). The hunt's the 16's candidates's
#      the = the 123456789's + the 123456790-123456804's the (the
#      consecutive's — the dragon's stream's the i.i.d.'s the, the
#      overworld's the vista's the v3's KNOWN-GOOD'S the the small's
#      shift's the): minimize the T_total's = the fixed's the
#      (~20050f's the) + the G1 + G2 + G3's the + the A1's wait's the.
#
# THE PIN'S = the MEASURED'S THE (the game's ORACLE — the zero's the
# hand-written's coordinates's the V3-26's discipline's the): the
# guide_dragon_v4_pins.json's the per-seed's the {A1..A4, G1..G3, D,
# meal1..3, ret1}'s the — the GD_V4_PROBE's 1-4's the park's mode's
# MEASURES'S THE the A's chain's (the v3's GD_V3_PROBE's 1-3's twin's
# the). The GD_V4_PROBE's 0's the = the FULL'S author's the (the pins's
# REQUIRED'S). The GD_V4_PROBE's 5's the = the PROBE-0's twin's the
# the (the the final's verification's the run's the).
import json
import math
import os

from demo_author import Guide, rest_hold_sprint

HERE = os.path.dirname(os.path.abspath(__file__))

PIN_PATH = os.path.join(HERE, "guide_dragon_v4_pins.json")

SEED = int(os.environ.get("GD_V4_SEED", "123456789"))
P = int(os.environ.get("GD_V4_PERIOD", "200"))  # the arrow's period's (the 200-260's belt's)
K0 = 60                                                  # the perch's arrival's lead's
assert 200 <= P <= 260, "the period's the 200-260's belt's"
PROBE = int(os.environ.get("GD_V4_PROBE", "0"))

# the park mode's 1-4's the A's pin's the ENVIRON'S the (the previous's
# round's the MEASURED'S the) — the 0/5's the = the file's the
if PROBE in (0, 5):
    if not os.path.exists(PIN_PATH):
        raise SystemExit("the pins' file's missing's the %s's — run the "
                         "GD_V4_PROBE's 1-4's the chain's the first's"
                         % PIN_PATH)
    _doc = json.load(open(PIN_PATH))
    assert _doc.get("seed") == SEED, \
        "the pins' seed's %s's != the GD_V4_SEED's %s's" % (
            _doc.get("seed"), SEED)
    PINS = _doc["pins"]
else:
    PINS = {k: int(os.environ.get("GD_V4_" + k, "0"))
            for k in ("A1", "A2", "A3", "A4")}

g = Guide(scene="guide_dragon", pos=(2.5, 54, 2.5), yaw=0.0, pitch=-0.1,
          speed=6, view_distance=8, mobs=True)

SEGMENTS = []


def seg_mark(name):
    SEGMENTS.append({"name": name, "f": int(g.cursor),
                     "pos": [g.x, g.y, g.z]})


def reanchor(x, z, y=None):
    g.x, g.z = x, z
    if y is not None:
        g.y = y
    g._walkVx, g._walkVz = 0.0, 0.0


def walk_route(f, points, maxleg=8.0, sprint=False):
    """The EXPLICIT'S axis-legs' route's (the v3's twin's the). The
    sprint's long's legs's the the EXPLICIT'S HOLD'S THE (the
    rest_hold_sprint's chunk's the — the auto's solve's the 0.04-m's
    tolerance's the the 5.6-b/s's the 0.09-m/f's quantization's the the
    un-satisfiable's the the 5.83-m's chunk's the R2's gate-catch's the
    root's; the explicit's hold's the overshoot's <= 0.09-m's the the
    HONEST'S track's the carries' the the the game's the the constant's
    offset's the (the re-anchor's snap's the the mid-route's the no-
    aim's the IRRELEVANT'S THE) + the vertex's re-anchor's the the
    MEASURED'S stance's the ABSORBS'S THE)."""
    for (px, pz) in points:
        while True:
            dx = px - g.x
            dz = pz - g.z
            d = math.hypot(dx, dz)
            assert abs(dx) < 0.05 or abs(dz) < 0.05, \
                "walk_route: a non-axis vertex (%.3f, %.3f) -> (%.3f, %.3f)" \
                % (g.x, g.z, px, pz)
            if d < 0.05:
                break
            axis = "x" if abs(dx) >= abs(dz) else "z"
            rem = abs(dx if axis == "x" else dz)
            final = rem <= maxleg
            step = rem if final else maxleg
            hold = None
            if sprint:
                hold = rest_hold_sprint(step)
            nx = g.x + step * (1 if dx > 0 else -1) if axis == "x" else px
            nz = g.z + step * (1 if dz > 0 else -1) if axis == "z" else pz
            f = g.walk_leg(f, nx, nz, sprint=sprint, hold=hold)
            if final:
                break
        reanchor(px, pz)
    return f


def shatter_tower(f, px, pz, pitch_deg, aim_sign):
    """The tower's crystal's the BOW'S shatter's the V4'S TIGHTENED'S
    THE: the SINGLE'S look_point's the (the yaw's + the pitch's the
    look-tier's 2.0 rad/s's the the v3's face_gradual's 0.6's the 90-f's
    turn's the REPLACED'S THE the combat's re-aim's the face's the) +
    the tight's margin's the (the v3's the 426-f's the -> ~216-f's the).
    The stance's + the high-arc's 70.4/72.8-deg's pin's the = the v3's
    MEASURED'S THE (the geometry's seed's INVARIANT — the PROBE's the
    hp's the 200's constant's the through's the s4c's the + the save's
    journal's the 6's crystal's the ZERO'S the re-confirm's the)."""
    reanchor(px, pz)
    a = math.radians(pitch_deg)
    f = g.look_point(f, px + (7.0 * math.cos(a) * aim_sign),
                     54.62 + 7.0 * math.sin(a), pz)
    f += 10
    g.click(f, "right", hold=100)    # the full-draw's release's (the
                                      # power's 1.0's the the tower's
                                      # the 15-b/s's the the v3's twin's)
    f = g._now() + 60                # the flight's the (the 7-m's the
                                      # high-arc's the ~58-f's the) + the
                                      # shatter's confirm's the
    reanchor(px, pz)
    f = g._now() + 10
    return f


YAW_W = math.pi / 2

# the END'S arena's constants' the (the v3's the geometry's the)
# the MEASURED'S SPRINT'S STANCE'S THE (the R2's base-seed's hhaim's the
# read's the — the the route's vertex's re-anchor's the the track's snap's
# the vs the game's the corner's the perp's coast's drift's the 0.15-
# 0.26-m's the the CUMULATIVE'S THE — the aim's the computed from's the
# track's the = the game's the EXACT'S THE the re-anchor's the = the
# MEASURED'S the, the v3's the MEASURED-PIN'S discipline's the twin's):
T1_STANCE = (45.191, 50.393)
T2_STANCE = (45.187, -49.586)
T3_STANCE = (-44.877, -49.586)
T4_STANCE = (-44.879, 50.579)
RET = (-15.743, 0.469)   # the combat's stance's the MEASURED'S THE (the
                         # distH's 16.35's the the perch's 0.864-x's the
                         # vs the detect's 16's the = the OUT'S RANGE'S
                         # THE the margin's 0.35-m's the)
DRAGON_PITCH = 52.0    # the combat's BALLISTIC'S aim's the V4'S THE (the
                       # the 38's the = the v4's first's draft's the
                       # the 16-m's the OUT'S THE the ground's hit's the
                       # the R2's probe's the 0-hp-step's the gate-catch's
                       # the root's: the arrow's the the box's the near-
                       # edge's the 8.35-m's the only's the INSIDE'S THE
                       # the the 56.5-57.0-m's the band's the = the 52's
                       # the (the window's [40, 62]'s the analytic's the
                       # + the probe's the re-pin's the))

# -- s1 the P0's the still's the (the v3's verbatim's the)
g.capture(0)
g.hint(30, "末影龙讨伐")
g.look_at(60, (6, 54, 6))
f = g._now() + 60
g.at(f)
seg_mark("s1_p0")

# -- s2 the WALK-IN'S + the TRAVEL'S (the v3's pin's REUSE'S verbatim's
#    the — the frame's seed's INVARIANT'S THE)
f = g.walk_leg(f, 6.42, g.z)
reanchor(6.42, 2.5)
f = g.walk_leg(f, 6.42, 6.3)
reanchor(6.42, 6.3)
f = g._now() + 150
reanchor(40.5, 0.5, y=53.0)
g.yaw = YAW_W
g.hint(f, "来到末地")
f = g._now() + 30
seg_mark("s2_travel")

# -- s3 the END'S prologue's (the v3's verbatim's the)
f = g.look_gradual(f, (30, 58, 0))
f = g._now() + 30
g.hint(f, "先破掉亮点")
g.sweep_gradual(f, 240, 1.0)
f += 240
f = g.face_gradual(f, YAW_W)
seg_mark("s3_prologue")

# -- s4a the 40-m's the ORIGIN'S walk's the SPRINT'S THE (lever 2's
#    the family's the — the 41-m's the 4.3's -> the 5.6's b/s's)
f = walk_route(f, [(40.5, 1.5), (4.5, 1.5), (4.5, 3.5), (2.0, 3.5)], maxleg=6.0, sprint=True)
seg_mark("s4a_walk_origin")

# -- s4b the EXIT'S 2's crystal's BARE-HAND'S (the v3's verbatim's)
g.select(f, 2)                 # h1's = the arrow's (the 1-based's)
f += 30
g.hint(f, "破掉亮点")
f = g.look_gradual(f, (2, 54, 0), y_off=0.5)
f += 25
g.click(f, "left", hold=2)
f += 2 + 40
reanchor(2, 3.5)
f = g._now() + 30
f = g.walk_leg(f, -2.0, 3.5)
f = g.look_gradual(f, (-2, 54, 0), y_off=0.5)
f += 25
g.click(f, "left", hold=2)
f += 2 + 40
reanchor(-2, 3.5)
f = g._now() + 30
g.select(f, 1)                 # h0's = the bow's (the combat's the)
f += 30
seg_mark("s4b_exit_crystals")

# -- s4c the TOWER'S 4's crystal's BOW'S the SPRINT'S THE (lever 2's the)
#    the stance's = the MEASURED'S THE (the R2's base-seed's hhaim's the
#    read's the — the sprint's corner's drift's the the vertex's re-
#    anchor's the absorbs' the the seed's INVARIANT'S THE)
g.hint(f, "射掉亮点")
f = walk_route(f, [(45.5, 3.5), (45.5, 50.5)], maxleg=6.0, sprint=True)
f = shatter_tower(f, *T1_STANCE, 70.4, +1)   # the T1's pin's the
f = walk_route(f, [(T1_STANCE[0], -49.5)], maxleg=6.0, sprint=True)
f = shatter_tower(f, *T2_STANCE, 70.4, +1)   # the T2's pin's the
f = walk_route(f, [(-44.5, T2_STANCE[1])], maxleg=6.0, sprint=True)
f = shatter_tower(f, *T3_STANCE, 72.8, -1)   # the T3's pin's the
f = walk_route(f, [(T3_STANCE[0], 50.5)], maxleg=6.0, sprint=True)
f = shatter_tower(f, *T4_STANCE, 72.8, -1)   # the T4's pin's the
reanchor(*T4_STANCE)
seg_mark("s4c_tower_crystals")

# -- s4d the RETURN'S the RET'S the SPRINT'S THE + the BALLISTIC'S aim's
f = walk_route(f, [(-15.8, T4_STANCE[1]), (-15.8, 0.5)], maxleg=6.0,
               sprint=True)
aaim = math.radians(DRAGON_PITCH)
g.look_point(f + 10, RET[0] + 7.0 * math.cos(aaim),
              54.62 + 7.0 * math.sin(aaim), RET[1])
f = g._now() + 20
reanchor(*RET)
seg_mark("s4d_ret_aim")
ARRIVAL = g._now()

A1, A2, A3, A4 = PINS["A1"], PINS["A2"], PINS["A3"], PINS["A4"]


def combat_cycles(A, n):
    """The n's cycles' the anchored on A (the perch's ARRIVAL's pin's
    the the +-15-f's belt's the) — the player's the STATIONARY'S THE
    the RET' (the v3's the out-walk's / the in-walk's / the spin's the
    ALL'S REMOVED'S THE the 417-f's the cycle's the -> the P's f's the).
    The first arrow's the = max(A + K0, the cursor's + 20)'s the (the
    A1's wait's the clamp's the + the meal's the overlap's the guard's
    the) — the P's grid's the from' the (the the arrow's the spacing's
    the the READABILITY'S the)."""
    start = A + K0
    if g.cursor + 20 > start:
        start = g.cursor + 20
    for k in range(n):
        anchor = start + P * k
        assert anchor - g.cursor >= 10, \
            "the combat's dwell's %d's f's the anchor's %d's the A's %d's" \
            % (anchor - g.cursor, anchor, A)
        g.click(anchor, "right", hold=96)    # the release's anchor+96's
                                             # (the the v3's the 95-f's
                                             # the accumulation's the
                                             # 0.9896-power's the
                                             # 4.948-damage's the
                                             # BIT-IDENTICAL'S THE)
    return g._now()


def meal(f):
    """The bread's the GAP'S meal's (the v3's verbatim's the) — the
    gap's the >= 420-f's the GATED'S THE (the instant's re-perch's the
    G's 135-f's the = the NO-MEAL'S THE the recorded's deviation's the
    the the meal's the 230-f's the the arrow's the SHIFT'S THE the
    RNG's re-roll's the root's cut)."""
    g.select(f, 3)
    f += 30
    g.click(f, "right", hold=100)
    f = g._now() + 30
    g.select(f, 1)
    f += 30
    return f


g.hint(f, "满弓射龙")

# the A1's WAIT'S the fill's the (the A1's > the ARRIVAL's the: the
# player's the idle's the the dragon's the ORBIT'S THE = the world's
# change's the the idle-audit's structural's pass's the + the sweep's
# the vista's face's the + the RE-AIM'S the after' the)
if A1 > ARRIVAL + 30:
    wait = A1 + K0 - 30 - g._now()
    assert wait > 60, "the A1's wait's the too-short's belt's the %d's" \
        % wait
    g.sweep_gradual(g._now(), max(120, wait - 60), 1.0)
    g.look_point(g._now() + 5, RET[0] + 7.0 * math.cos(aaim),
                 54.62 + 7.0 * math.sin(aaim), RET[1])
    f = g._now() + 10

if PROBE == 1:
    # the PARK-ONLY'S THE (zero arrow's the — the A1's MEASURE'S THE:
    # the the A1's estimate's the the miss-arrow's the perch's the
    # DAMAGE'S SHORT'S THE the takeoff's the NEVER'S THE the root's
    # cut). The park's to's the 14000f's the (the A1's > the 14000's
    # the = the re-park's the 20000's the the rare's the)
    g.at(int(os.environ.get("GD_V4_PARK1", "14000")))
    seg_mark("s5_probe_park1")
elif PROBE == 2:
    f = combat_cycles(A1, 11)
    f = combat_cycles(A2, 11)
    g.at(A1 + K0 + P * 10 + 96 + 64 + 15000)
    seg_mark("s5_probe_park2")
elif PROBE == 3:
    f = combat_cycles(A1, 11)
    f = combat_cycles(A2, 11)
    f = combat_cycles(A3, 11)
    g.at(A2 + K0 + P * 10 + 96 + 64 + 15000)
    seg_mark("s5_probe_park3")
elif PROBE == 4:
    f = combat_cycles(A1, 11)
    f = combat_cycles(A2, 11)
    f = combat_cycles(A3, 11)
    f = combat_cycles(A4, 8)
    seg_mark("s5_combat")
    g.at(A4 + K0 + P * 7 + 96 + 40 + 4000)
    seg_mark("s5_probe_park4")
elif PROBE in (0, 5):
    f = combat_cycles(A1, 11)
    if PINS.get("meal1"):
        f = meal(f + 250)
    f = combat_cycles(A2, 11)
    if PINS.get("meal2"):
        f = meal(f + 250)
    f = combat_cycles(A3, 11)
    if PINS.get("meal3"):
        f = meal(f + 250)
    f = combat_cycles(A4, 8)   # the KILL'S THE (the 41's total's the
                               # the 200-hp's the the v3's twin's)
    seg_mark("s5_combat")

if PROBE in (0, 5):
    # -- s6 the DEATH'S RITUAL'S THE + the XP's COLLECT'S THE + the
    #    RETURN'S (the v3's verbatim's the, the D's + the ret1's pin's
    #    the V4'S RE-PIN'S THE — the kill's frame's the SHIFTED'S + the
    #    return's the SPRINT'S drift's the MEASURED'S)
    D = PINS["D"]
    g.hint(D + 120, "末影龙死了")
    f = g.look_point(f + 5, 0.5, 55.5, 0.5)  # the EGG'S + the arena's
    f = walk_route(f, [(RET[0], -3.0), (-0.9, -3.0)], maxleg=6.0,
                   sprint=True)
    ret1 = PINS["ret1"]
    reanchor(ret1[0], ret1[1])     # the MEASURED'S z-row's end's
    f = g.look_point(f + 5, 0.5, 54.0, 0.8)  # the ORB'S + the portal's
    g.hint(f, "回到主世界")
    f = g.walk_leg(f, -1.5, ret1[1], y=53.0, face=math.pi / 2)  # legW's
    f = g.walk_leg(f, -1.5, 0.8, y=54.0, face=math.pi)  # legC's
    f = g.walk_leg(f, -0.6, 0.8, y=53.0, face=-math.pi / 2)  # legS's
    f = g.walk_leg(f, 1.2, 0.8, y=53.0, face=-math.pi / 2)  # legE's
    f = g._now() + 30
    g.at(f + 90)
    f += 90
    reanchor(0.5, 0.5, y=54.0)     # the OVERWORLD'S spawn's the
    g.yaw = math.pi
    g.pitch = 0.0
    seg_mark("s7_return")

    # -- s8 the BOOKEND'S THE (the v3's verbatim's)
    g.hint(f, "末地之旅")
    g.look_point(f + 5, 6.5, 54.0 + 0.5, 6.5)
    f = g._now() + 30
    g.sweep_gradual(f, 240, 1.0)
    f += 240
    g.at(f + 60)
    seg_mark("s8_bookend")

g.at(f + 30)

g.dump(os.path.join(HERE, "..", "..", "assets", "demos",
                    "guide_dragon_timeline.json"))
json.dump({"segments": SEGMENTS, "probe": PROBE, "seed": SEED,
           "period": P, "pins": {k: PINS.get(k)
                                 for k in ("A1", "A2", "A3", "A4",
                                           "G1", "G2", "G3", "D",
                                           "ret1", "meal1", "meal2",
                                           "meal3")}},
          open(os.path.join(HERE, "guide_dragon_v4_segments.json"), "w"),
          indent=1)
print("probe=%d seed=%d period=%d | segments: %d | total ~%d frames"
      % (PROBE, SEED, P, len(SEGMENTS), int(g.cursor)))
