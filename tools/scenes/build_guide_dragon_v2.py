#!/usr/bin/env python3
# gate 257 (the dimension chapter's the ⑫④'s the): guide_dragon v2 =
# the Ender-dragon's the REAL-BOW BATTLE'S THE (the user's the 12-12's
# the ruling's the A's the: the 6's crystal's shatter's the FIRST'S THE
# (the heal-source's the cut's the) + the bow's the 40+'s arrows' the
# the 200-HP's the kill's the — the v1's the --dragon-damage 200's
# the one-shot's the REPLACED'S THE).
#
# THE SCENE'S THE (patch_guide_dragon_v2_scene.py's the): the portal's
# the PRE-LIT'S THE + h0's the bow's the + h1's the arrow's x60's the +
# the netherite's armor's PRE-WORN'S THE + the END'S the GLOWSTONE'S
# light-trail's (the enderman's the enrage's structural's suppression's
# the, the p1a's the gate-catch's the).
#
# THE MECHANICS' THE (the source's read's the, the probe's oracle's):
#   - the dragon's spawn's the = the playerInEnd's + 60-f's (the angle
#     0's the -> the +X's point's (30.5,58,0.5)'s the).
#   - the orbit's r30's the the omega 7/30's the = the lap's 1616-f's
#     the. The lap-crossing's 2's rolls' the: u1<0.25's the STRAFE'S
#     (3.5-s's the + the fireball's 2.5-s's cooldown's the, the
#     gravity's 6.5-m's fall-short's the = the SAFE'S THE); else's
#     the u2 < 1/(3+live)'s PERCH'S (1/9's the 6's crystal's the /
#     1/3's the 0's the).
#   - the perch's the: the 14-b/s's straight-in's (the td<0.5's
#     arrival's A's the) -> the 1.25-s's state0's wait's -> the CHECK'S
#     (the distH<=16's the + the dy<=8's the): in's range's -> the
#     growl's 1.25-s's -> the BREATH CLOUD'S at the FEET'S (the r2's +
#     0.15/s's, the 3-s's, the 1.5/0.5-s's tick's the 0.3-hp's armored's
#     = the UNAVOIDABLE'S the the RED-LINE'S the VIOLATE'S THE);
#     out's range's -> the 8-s's RE-ARM'S (the no cloud's the, the
#     perch's the UNBOUNDED'S THE). The takeoff's the: the breathCount
#     >=4's / the dead's / the >150's / the perchDamage>50's STRICT'S
#     (the 10's arrows' 50's NOT'S, the 11's arrows' 55's YES'S).
#   - THE COMBAT'S STRATEGY'S (the p1a's cloud's damage's CONFIRM'S):
#     the GROWL'S SUPPRESS'S (the >16-m's the at the check's frame's,
#     the safe's point's (17.5,0.5)'s the) + the 11's arrows' the
#     PERCH'S (the 55's the >50's takeoff's the, the zero's cloud's).
#     One's arrow's per's the 8-s's cycle's (the 4-m's walk-in's 56-f's
#     + the 100-f's full-draw's + the 11-m's walk-out's 156-f's =
#     the 312-f's the < 480-f's the).
#   - the LMB's the bow-selected's the = the MELEE'S THE the NEVER'S
#     the MINES'S THE (the p1a's the crystal's tap's the SILENT'S NO-OP'S
#     THE catch's the): the exit's crystal's the = the h1's arrow's
#     SELECTED'S THE the tap's (the mining's branch's the), the combat's
#     the = the h0's bow's the.
import math
import json
import os

from demo_author import Guide, rest_hold_sprint

HERE = os.path.dirname(os.path.abspath(__file__))

# the PROBE'S mode's (the p1a's observation's vs the p1b+'s authored's
# combat's — the s5's swap's the, the s1..s4's SHARED'S the verbatim's)
PROBE = os.environ.get("GD_V2_PROBE", "1") == "1"
OBS = 30000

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


def walk_route(f, points, maxleg=8.0):
    """The EXPLICIT'S axis-legs' route's (the vertex's list's the, each's
    consecutive's pair's the ONE's axis's the — the caller's the
    VERTEX'S the owns' the the axis's split's the). The long's leg's
    the CHUNKED'S the the maxleg's 8-m's sub-legs' the (the walk_leg's
    the 159-f's hold's solve's the ~11-m's the REACH'S the cap's the —
    the 48-m's the single's leg's the the assert's the REJECT'S THE).
    The same-axis's the chain's the = the the calibrated's the
    chained-coast's regime's (the 0.0005-m's the 15.5-m's the belt's
    the) — the NO'S the walk_to's the diagonal's the STAIRCASE'S THE
    (the 2-m's chunk's the the 90-deg's per-chunk's turn's the = the
    the choppy's the + the the corner's dwell's the the exposure's the
    amplifier's, the p1a's the catch's the)."""
    for (px, pz) in points:
        dx = px - g.x
        dz = pz - g.z
        if abs(dx) < 1e-9 and abs(dz) < 1e-9:
            continue
        assert abs(dx) < 0.05 or abs(dz) < 0.05, \
            "walk_route: a non-axis vertex (%.3f, %.3f) -> (%.3f, %.3f)" % (
                g.x, g.z, px, pz)
        axis = "x" if abs(dx) >= abs(dz) else "z"
        d = dx if axis == "x" else dz
        steps = max(1, math.ceil(abs(d) / maxleg))
        inc = d / steps
        for _ in range(steps):
            f = g.walk_leg(f, g.x + inc if axis == "x" else px,
                           g.z + inc if axis == "z" else pz)
        reanchor(px, pz)          # the vertex's snap's (the drift's the
                                  # +-0.04-m's the the next's axis's the
                                  # assert's the 0.05's the belt's the
                                  # the tight's the; the probe's the
                                  # hhpos's the the MEASURED'S the
                                  # overrides's the in's the final's the)
    return f


def shatter_tower(f, face_yaw, px, pz, pitch_deg):
    """The tower's crystal's the BOW'S shatter's (the shatter_on_arrow's
    sweep's). The HIGH-ARC'S the aim's (the p1a2's the 69-deg's low-arc's
    the miss's the ROOT'S THE: the 6-m's column's the TOP'S (y59's) the
    the low's arc's the SEALS'S THE the crystal's the cell's the — the
    exhaustive's the ballistic's search's the: the Rh 5-m's the band's
    the ~4-deg's the WINDOW'S THE). The stance's the + the pitch's the
    = the MEASURED'S PIN'S THE (the p1a's the route's probe's the walk's
    drift's the 0.3-0.7-m's the the model's the vs the game's the
    truth's the — the reanchor's the MEASURED'S the always's the, the
    PITS 487's 4's the honest-track's the twin's). The stance's the
    8.5-m's the 3D's the the blast's r3's OUT'S SIDE'S THE the zero's
    the damage's the."""
    reanchor(px, pz)
    f = g.face_gradual(f, face_yaw)
    f += 20
    # the aim's point's = the eye's the + the 7-m's the the pitch's the
    # direction's the (the look_point's the pitch's the from's the the
    # point's the, the yaw's the face's the keeps's the)
    a = math.radians(pitch_deg)
    g.look_point(f, px + (7.0 * math.cos(a) if face_yaw < 0
                          else -7.0 * math.cos(a)),
                 54.62 + 7.0 * math.sin(a), pz)
    f += 25
    g.click(f, "right", hold=100)    # the full-draw's release's
    f += 100 + 40                     # the flight's 44-f's the + the
                                      # shatter's the confirm's the
    reanchor(px, pz)
    f = g._now() + 15
    return f


YAW_W = math.pi / 2
YAW_E = -math.pi / 2

# the END'S the arena's the constants' the
STANCE = (5.5, 0.5)    # the combat's stance's (the Rh 5-m's the, the
                       # the exact-box's window's 33-86's the WIDE'S
                       # the, the crater's rim's OUT'S SIDE'S the
                       # (the 4.9's the OLD'S stance's the the pit's
                       # y50's the EYE 51.62's the the H_max 4.77's
                       # the the box's bottom's 58.3's the UNREACHABLE'S
                       # THE the p1a8's gate-catch's the))
RET = (17.5, 0.5)      # the growl-check's OUT'S RANGE'S (the 16.64-m's
                       # the the dragon's hover's (0.86,0.5)'s the vs
                       # the detectRadius's 16's the, the 0.64-m's
                       # margin's the)
DRAGON_PITCH = 65.0    # the aim's pitch's (the window's 33-86's the
                       # the 65's the the 10-14-f's flight's the the
                       # visual's the steep's arc's the)

# -- s1 the P0's the still's the (the PRE-LIT'S portal's in front's the)
g.capture(0)
g.hint(30, "末影龙讨伐")
g.look_at(60, (6, 54, 6))
f = g._now() + 60
g.at(f)
seg_mark("s1_p0")

# -- s2 the WALK-IN'S + the TRAVEL'S (the ③'s s4's pin's REUSE'S: the
#    step-over's the z4's frame's row's mid-walk's the W's held's the)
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

# -- s3 the END'S prologue's (the dragon's the spawn's f+59's the ->
#    the +X's point's the the 10-m's ahead's the high's the) ----------
f = g.look_gradual(f, (30, 58, 0))
f = g._now() + 30
g.hint(f, "先破掉亮点")
g.sweep_gradual(f, 300, 1.0)
f += 300
f = g.face_gradual(f, YAW_W)
seg_mark("s3_prologue")

# -- s4a the 40-m's the ORIGIN'S walk's (the z1.5's row's the ③'s pin's
#    REUSE'S, the ring's x2's border's OUT'S the stop's the, then the
#    z3.5's row's step's the the crystal's stances' the) ---------------
f = walk_route(f, [(40.5, 1.5), (4.5, 1.5), (4.5, 3.5), (2.0, 3.5)])
seg_mark("s4a_walk_origin")

# -- s4b the EXIT'S 2's crystal's BARE-HAND'S (the h1's arrow's
#    SELECTED'S THE — the bow's the LMB's melee's no-mine's the p1a's
#    catch's the): the +X's stance's (2,3.5)'s the = the 3-m's north's
#    the (the 3D's 3.35-m's the r3's OUT'S = the ZERO'S blast's damage's
#    the, the reach's 3.04-m's the IN'S the) --------------------------
g.select(f, 2)                 # h1's = the arrow's (the 1-based's)
f += 30
g.hint(f, "破掉亮点")
f = g.look_gradual(f, (2, 54, 0), y_off=0.5)
f += 25
g.click(f, "left", hold=2)     # the 2-f's = the EXACTLY'S one's locked-
                               # mine's frame's (the hardness-0's instant's
                               # the, the PITS 440's 3's twin's)
f += 2 + 40
reanchor(2, 3.5)
f = g._now() + 30
f = g.walk_leg(f, -2.0, 3.5)   # the -X's stance's the 4-m's the leg's
f = g.look_gradual(f, (-2, 54, 0), y_off=0.5)
f += 25
g.click(f, "left", hold=2)
f += 2 + 40
reanchor(-2, 3.5)
f = g._now() + 30
g.select(f, 1)                 # h0's = the bow's (the combat's the)
f += 30
seg_mark("s4b_exit_crystals")

# -- s4c the TOWER'S 4's crystal's BOW'S (the EXPLICIT'S axis legs' the
#    the clean's route's the, the HIGH-ARC'S the aim's the the MEASURED'S
#    the pin's the; the Z-AXIS'S THE the route's (the crystal's the
#    z-center's the 50/-50's the — the p1a9's the z-49.173's the stance's
#    the 0.33-m's z-OFF's the the arrow's the z-MISS'S THE the T2/T3's
#    the double's the gate-catch's the: the arrow's the z = the player's
#    z's the constant's the, the crystal's the z-box's the +-0.5's the
#    the 0.327-m's the outside's the = the PHANTOM'S window's the) +
#    the pitch's = the z-axis's window's the CENTER'S the) -----------
# THE Z-CENTER'S STANCE'S THE (the p1a9's the z50.05's the 0.05-m's the
# the crystal's face's the razor's the ROOT'S THE: the cell's the
# [x,x+1)'s convention's the the crystal's box's the 50..51's the = the
# center's 50.5's the, the shatter's sweep's the CENTERLINE'S the no's
# the HS's expansion's the the z's the the stance's exact's the needs'
# the): the route's the z's the 50.5/-50.5's the, the window's the
# 4.7-deg's the WIDE'S THE (the centerline's exact-box's the sim's)
g.hint(f, "射掉亮点")
f = walk_route(f, [(45.5, 3.5), (45.5, 50.5)])     # the T1's approach's
f = shatter_tower(f, YAW_E, 45.437, 50.5, 70.4)   # the T1's pin's the
                                                  # the window's 68.1-72.8's
# THE Z-CELL-CONVENTION'S THE (the [x,x+1)'s the): the T2/T3's crystal's
# cell's z = -50's the = the box's the z -50..-49's the = the center's
# -49.5's the (the p1a9's the -50.5's the the double's the sign's error's
# the — the T1/T4's the +50's cell's the the center's the 50.5's the
# the asymmetric's read's the)
f = walk_route(f, [(45.437, -49.5)])               # the T2's leg's
f = shatter_tower(f, YAW_E, 45.437, -49.5, 70.4)  # the T2's pin's the
f = walk_route(f, [(-44.5, -49.5)])                # the T3's leg's
f = shatter_tower(f, YAW_W, -44.834, -49.5, 72.8)  # the window's
                                                    # 70.8-74.7's the
                                                    # (the p1a9c's the
                                                    # 67.1's the the box's
                                                    # the 1-m's the WEST'S
                                                    # ERROR'S THE catch's
                                                    # the)
f = walk_route(f, [(-44.834, 50.5)])               # the T4's leg's
f = shatter_tower(f, YAW_W, -44.834, 50.5, 72.8)  # the window's
                                                    # 70.8-74.7's the
reanchor(-44.834, 50.5)                            # the nominal's the
seg_mark("s4c_tower_crystals")

# -- s4d the RETURN'S the RET'S (the p1a9d's the 3-leg's the 456-f's
#    IN-RANGE'S the STRETCH'S the the double's cloud's the 0.6-hp's the
#    gate-catch's the -> the 2-leg's the: the z50.5's row's (the OUT'S
#    RANGE'S the the whole's the, the 17.4-m's min's the distH's the) +
#    the x17's column's (the 62-f's the stretch's the the check's the
#    11-f's AFTER'S the the structurally's SAFE'S THE the +-40-f's the
#    drift's the belt's the), then the AIM'S the dragon's the +65-deg's
#    the the wide's window's 33-86's the — the ENTRY'S facing's the
#    -x's the = the cycle 1's the in-walk's the dir's the the no
#    auto-turn's the root's the) ---------------------------------------
f = walk_route(f, [(17.5, 50.5), (17.5, 0.5)])
a65 = math.radians(DRAGON_PITCH)
g.look_point(f + 10, 17.5 - 7.0 * math.cos(a65),
             54.62 + 7.0 * math.sin(a65), 0.5)
f = g._now() + 20
reanchor(*RET)
seg_mark("s4d_ret_aim")

# -- s5 the COMBAT'S THE ------------------------------------------------
# THE CHECK-GRID'S THE (the p1a7's the arrival's the MEASURE'S the):
# A1 = f3918 (the td<0.5's the latch's the, the crossing's f3792's the
# +126-f's the 14-b/s's approach's the — the p1a9's the PROBE'S THE
# re-confirms' the). The check's = A1+75+480k's (the breathCooldown's
# 8-s's the re-arm's the, the out-of-range's the UNBOUNDED'S perch's
# the). The cycle's the (the 1-arrow's the 480-f's the, the p1a's
# the 2-arrow's the 492-f's the ROUND-TRIP'S THE the REJECT'S THE
# = the over the 480's window's the):
#   C+72 spin 3-f's (facing -x's) / C+75+1 sprint's in's 131-f's the
#   (the 12-m's the RET->STANCE's the, the from-rest's table's the) /
#   C+250 the 96-f's full-draw's the (the 1.6-s's exact's power 1.0's
#   the = the 5-damage's the) / C+346 release's the (the 65-deg's
#   the flight's 10-14-f's the, the impact's ~C+360's the) / C+349
#   spin's the +x's the / C+350 sprint's out's 131-f's the (the RET's
#   the C+481's the, the coast's rest's the C+523's the) / the C+552
#   spin's the the NEXT'S cycle's the. The constraints' the: the
#   check's C's the + the growl-end's C+75's the the player's the
#   RET'S the the 16.64-m's the OUT'S RANGE'S the (the detectRadius's
#   16's the the seesPlayer's gate's the — the kDragonBreathRange's
#   20's the NEVER'S REACHED'S THE) = the ZERO'S growl's the ZERO'S
#   cloud's the (the hp 20's the RED-LINE'S the the STRUCTURAL'S
#   proof's the). The takeoff's the = the 11th's arrow's the impact's
#   the (the perchDamage's 55's the >50's the STRICT'S the).
A1 = 3934  # the p1a9d's the CLOUD-EVIDENCE'S THE (the check's the
           # 10728's the = A1+75+480x14's the the A1 = 3934's the,
           # the 3918's the td-interp's the 16-f's the EARLY'S THE)
C0 = A1 + 75  # 4009, the first check's
A4 = 35820  # the p1a13's MEASURE'S THE (the entered-perch's f35693's
            # the +127-f's the approach's the)
A3 = 23895  # the p1a12's MEASURE'S THE (the entered-perch's f23770's the
            # +125-f's the approach's the)
A2 = 16937  # the p1a11's MEASURE'S THE (the entered-perch's f16802's the
            # +135-f's the approach's the — the A+90's anchor's the
            # 60-f's shift's the the stream's phase's the the A2's the
            # 20490's the p1a10's STALE'S THE: the grid's the ANCHOR'S
            # the = the takeoff's the the = the A's pin's the the
            # self-referential's the the PROBE'S chain's the: each's
            # probe's the MEASURE'S THE its's own's build's the A's
            # for the next's round's the, the +-15-f's the the A+90's
            # the robust's belt's the ABSORBS'S THE)


def combat_cycles(A, n, offset=0):
    """The n's cycles' the anchored on A (the perch's ARRIVAL's the pin's
    the, the probe's the MEASURE'S the the +-15-f's the) + offset's
    cycles' the skip's (the round 1's the join's the C15's the the
    s4d's the arrival's the the grid's the mid's the). THE A+90'S
    ANCHOR'S THE (the check's A+75's the the +15-f's the — the arrival's
    the +-15-f's the MEASURE'S uncertainty's the the ABORBED'S THE: the
    player's the RET'S the at the check's frame's the (the W's press's
    the A+91's the the NEXT's frame's the), the growl's the only's fires'
    the if the check's caught's the in-range's the = the structurally's
    the no-growl's the no-cloud's the the belt's):
      anchor A+90+480k: in-walk W anchor+1..+131 (the STANCE's the
      rest's anchor+264) / +35 / draw 96 (the release's anchor+361) /
      spin 3 (the +x's) / out-walk W anchor+364..+495 (the RET's the
      rest's anchor+537) / spin 3 (the -x's) — the next's anchor's
      A+570+480k's the the 33-f's dwell's the (the at-rest's belt's
      the). THE CURSOR'S-DRIVEN'S THE (the p1a9's the C+349's the
      HARDCODED'S the out-walk's the mid-draw's the W's the + the spin's
      the mid's the 2-f's the W's OVERLAP'S THE the 60-deg's the BLIP'S
      THE the 0.08-m's the z-DRIFT'S THE the gate-catch's the root's
      the)."""
    H = rest_hold_sprint(12.0)  # 131, the 12-m's RET<->STANCE's the
    prev_end = g.cursor
    for k in range(n):
        anchor = A + 90 + 480 * (k + offset)
        dwell = anchor - prev_end
        assert 10 <= dwell <= 10000, \
            "the combat's dwell's %d's f's" % dwell
        g.at(anchor)
        prev_end = anchor
        f = g.walk_leg(anchor, STANCE[0], STANCE[1], sprint=True,
                       hold=H)          # W's anchor+1's the, the
                                         # STANCE's the the cursor's
                                         # anchor+140's the
        f += 35                         # the coast's the rest's margin's
        g.click(f, "right", hold=96)    # the release's anchor+361's the
        f = g._now()
        g.spin(f)                       # the +x's face's the (the
                                         # out-walk's the dir's the)
        f = g.walk_leg(g._now(), RET[0], RET[1], sprint=True, hold=H)
        g.spin(g._now())                # the -x's face's the (the NEXT's
                                         # cycle's the in-walk's the)
        reanchor(*RET)                  # the nominal's the
        prev_end = g._now()
    return prev_end


def meal(f):
    """The bread's the GAP'S meal's (the p1a9d's the HUNGER-0's the
    STARVE'S THE the 0.2-hp's 1200-f's the gate-catch's the fix's the
    — the decay's the the 36-s's the ALWAYS'S the (the no move's gate's
    the), the demo's the ~48-k-f's the 27-point's drain's the vs the
    20-point's start's the): the select's h2's the (the 1-based's
    3's the) + the 100-f's RMB's the 1.6-s's channel's the (the
    restore_hunger 5's the) + the select's h0's the (the bow's the
    the combat's the)."""
    g.select(f, 3)
    f += 30
    g.click(f, "right", hold=100)
    f = g._now() + 30
    g.select(f, 1)
    f += 30
    return f


if PROBE:
    # the p1a10's OBSERVATION'S (the rounds 1-2's the 22's arrows' the
    # real's the + the takeoffs' the + the GAP 2's the the A3's the
    # MEASURE'S the + the meals' the the hunger's VALIDATE'S the + the
    # the perch's the UNBOUNDED'S the the zero-cloud's the)
    g.hint(f, "满弓射龙")
    f = combat_cycles(A1, 11, offset=15)  # round 1's the C15..C25's
    f = meal(f + 250)                      # the gap 1's the meal's
    f = combat_cycles(A2, 11)              # round 2's the (the A2's
                                            # the p1a11's MEASURE'S THE
                                            # the 16937's the)
    f = meal(f + 250)                      # the gap 2's the meal's
    f = combat_cycles(A3, 11)              # round 3's the (the A3's
                                            # the p1a12's MEASURE'S THE
                                            # the 23895's the)
    f = meal(f + 250)                      # the gap 3's the meal's
    g.at(f + 25000)
    f = g._now()
    seg_mark("s5_rounds123_observe")
else:
    # the p1b's the AUTHORED'S combat's (the A1-A4's the p1a11-13's
    # the probes' the MEASURE'S THE, the A+90's the anchor's the the
    # +-15-f's the robust's belt's the) + s6/s7/s8's the -----------
    g.hint(f, "满弓射龙")
    f = combat_cycles(A1, 11, offset=15)
    f = meal(f + 250)
    f = combat_cycles(A2, 11)
    f = meal(f + 250)
    f = combat_cycles(A3, 11)
    f = meal(f + 250)
    f = combat_cycles(A4, 8)        # the KILL'S THE (the 8th's arrow's
                                      # the the 36.7-hp's the the 4.948's
                                      # 7.42's the ceil's the)
    seg_mark("s5_combat")

    # -- s6 the DEATH'S RITUAL'S THE + the XP's COLLECT'S THE ----------
    # the D's the kill's frame's the ≈ A4+90+480x7+372 = 39542's the
    # (the 8th's release's the 39531's the + the flight's 11's the):
    # the egg's the (0,54,0)'s the the D's the + the ascent's the 60-f's
    # fly's the + the 180-f's hover's the + the 23's orb's the 5-f's
    # cadence's the (the D+65..D+175's the, the kEndPerchPos's the
    # 0.5,56.5,0.5's the the FALL'S the to the floor's the 0.5,0.5's
    # the) + the wail's the D+300's the + the 240-f's removal's the
    D = A4 + 90 + 480 * 7 + 372
    g.hint(D + 300, "末影龙死了")
    # THE ORB'S COLLECT'S SWEEP'S THE (the p1a22's the SAVE'S THE the
    # GROUND TRUTH'S THE: the 23's orb's ALL AT the y53's FLOOR'S THE
    # (the 1b's FILL'S the obsidian's the top's the — the p1a18's the
    # hole's the y52/y50's the settle's the the NO-MORE'S THE) the the
    # x-band's the [-0.9,1.89]'s the + the z-band's the [-0.27,1.89]'s
    # the (the pop's the (0.855,0.49)'s the 2.5-m's the spherical's
    # the OFFSET'S THE the bounce's the the FLOOR'S height's the
    # FUNCTION'S THE — the p1a18's the y52's the band's the NOT
    # TRANSFERABLE'S THE the PITS 441's the landing-pin's the twin's
    # the) = the PORTAL'S zone's the INSIDE'S THE the dip's the
    # x-1..1's z-1..1's the the + the the x1/z1's EDGE'S the 0.89-m's
    # the overhang's the. The collect's the = the 1's dip's entry's
    # the (the x-0.9's the COLUMN'S THE the AABB's the -1.2..-0.6's
    # the the cell's the x-1's the FULL-IN'S THE the frame's the
    # (−1,53,-2)/(−1,53,-1)'s the step-up's the p1a20's the proven's
    # twin's the + the the (−1,53,0)'s portal's cell's the the
    # step-down's the the FEET'S y53's the the ARM'S THE) + the 1's
    # sweep's x-leg's the (-0.9,0.8)->(1.9,0.8)'s the 2.8-m's the (the
    # z0.8's row's the the cluster's the z-center's the: the orb's the
    # d's the <1.1-m's the all's the the 60-f's countdown's INSIDE'S
    # THE the pass's the + the rest's the pull's the the TRAVEL'S THE
    # the arm's +60-f's the the sweep's x~1.2's the at's the the
    # hard's orb's the (1.88,-0.27)'s the 1.04-m's the the 0.9-m's
    # the pull's the MARGIN'S THE the p1a23's the verify's the):
    g.look_point(f + 5, 0.5, 55.5, 0.5)  # the EGG'S + the arena's the
                                          # watch's (the wail's the
                                          # D+300's the the walk's the
                                          # OVERLAP'S THE)
    f = walk_route(f, [(RET[0], -3.0), (-0.9, -3.0)])
    g.look_point(f + 5, 0.5, 54.0, 0.8)  # the ORB'S + the portal's the
                                          # down's look's the (the
                                          # z-leg's the walk's dir's
                                          # the 20-deg's the twin's the
                                          # the sweep's the pre-turn's
                                          # the 90-deg's the the
                                          # CAMERA'S PAN'S THE into's
                                          # the sweep's the)
    g.hint(f, "回到主世界")
    f = g.walk_leg(f, -0.9, 0.8, y=53.0)  # the dip's ENTRY'S the (the
                                           # z-1.7's step-up's the +
                                           # the z-0.3's step-down's
                                           # the the ARM'S THE the
                                           # ~f55's the MEASURE'S THE
                                           # the p1a23's the re-pin's)
    f = g.walk_leg(f, 1.9, 0.8, y=53.0)  # the SWEEP'S the (the 2.8-m's
                                          # the in-zone's the pass's
                                          # the the travel's the arm's
                                          # +60-f's the the x~1.2's
                                          # the at's the)
    g.at(f + 120)                         # the travel's the + the
    f += 120                              # margin's the
    reanchor(0.5, 0.5, y=54.0)            # the OVERWORLD'S spawn's the
    g.yaw = math.pi                        # the travel's the pose's the
    g.pitch = 0.0                          # (the s8's look's the RE-
                                            # PIN'S THE the p1a23's the
                                            # measure's the)
    seg_mark("s7_return")

    # -- s8 the BOOKEND'S THE (the ⑨'s paradigm's: the P0's the view's
    #    the the LIT'S portal's the face's the) ------------------------
    g.hint(f, "末地之旅")
    g.look_point(f + 5, 6.5, 54.0 + 0.5, 6.5)
    f = g._now() + 30
    g.sweep_gradual(f, 240, 1.0)
    f += 240
    g.at(f + 60)
    seg_mark("s8_bookend")

# -- s6-s8 (the p1b+'s the, the ritual's the + the return's the + the
#    bookend's the) = the PROBE=0's the extension's the ---------------
g.at(f + 30)

tl = g.dump(os.path.join(HERE, "..", "..", "assets", "demos",
                         "guide_dragon_timeline.json"))
json.dump({"segments": SEGMENTS, "probe": PROBE},
          open(os.path.join(HERE, "guide_dragon_v2_segments.json"), "w"),
          indent=1)
print(f"probe={PROBE} | segments: {len(SEGMENTS)} | "
      f"total ~{int(g.cursor)} frames")
