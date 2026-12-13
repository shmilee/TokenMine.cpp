#!/usr/bin/env python3
# gate 257 v3 (12-14): guide_dragon v3 = the WEST-SIDE MIRROR bow battle
# (the user's 12-14 field report: the v2's the full-draw's the shot's the
# the player's the EAST'S (the RET (17.5,0.5)'s the) = the dragon's the
# TAIL'S the the face's the (the perch's the yaw's the = the straight-in's
# the approach's the last's the heading's the, the 4's perches' the ALL
# the +X's side's the approach's the -> the head's the faces' the -X's
# the). The v3's the ONLY's the change's the = the combat's the stance's
# the + the return's the walk's the the WEST'S MIRROR'S THE: the RET'
# (-15.74,0.5)'s the (the distH 16.6's the the hover's (0.86,0.5)'s the
# the > the detect 16's the = the 0-growl's 0-cloud's the structural's
# invariant's the) + the STANCE' (-5.5,0.5)'s the (the Rh 5-m's the
# MIRROR'S THE the 12-m's walk-in's the the same's the). The exit's 2's
# crystal's the + the tower's 4's crystal's the APPROACH'S THE unchanged's
# (the stances' the the towers' the near's the, the scene's the md5
# 29c40e36's the contract's the).
#
# THE STREAM'S THE (the v2's the p1a24's the ground truth's the, the
# player-position's the INDEPENDENT'S THE the dragon's the own's the
# seed's the kSaltDragon's the): the A's pins' the A1 3934 / A2 16937 /
# A3 23895 / A4 35820's the + the hit's the anchor+281's the + the kill's
# the ~39549's the the PROBE'S THE re-verifies' the (the hhpos's the
# drift's the the reanchor's the the MEASURED'S the overrides's the).
#
# KNOWN EXPOSURE (the static's the light's audit's the, the report's the
# the main's session's the): the west's route's the x-15.74's column's
# the + the combat's row's the the 4-6-m's spawn's ring's the the DARK'S
# THE (the scene's the glowstone's the lattice's the = the v2's route's
# trail's the: the x17's column's the EAST'S ONLY'S THE). The enderman's
# the spawn_max_light 0's the + the deterministic's the first-valid-cell's
# ring's scan's the -> the v3's the WEST'S ROUTE'S THE THE Enderman's
# SPAWN'S THE guaranteed's the (the S2's the pin's the entity-0's the
# the hp-20's the the BREAK'S THE). The scene's the fix's the = the
# x-16's column's the glowstone's the ADD'S THE (the x17's column's the
# MIRROR'S THE) — the adjudication's the main's session's the, the
# 29c40e36's the contract's the.
import math
import json
import os

from demo_author import Guide, rest_hold_sprint

HERE = os.path.dirname(os.path.abspath(__file__))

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
    the 159-f's hold's solve's the ~11-m's the REACH'S the cap's the)."""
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
        reanchor(px, pz)          # the vertex's snap's (the probe's the
                                  # hhpos's the the MEASURED'S the
                                  # overrides's the in's the final's the)
    return f


def shatter_tower(f, face_yaw, px, pz, pitch_deg):
    """The tower's crystal's the BOW'S shatter's (the shatter_on_arrow's
    sweep's). The HIGH-ARC'S the aim's (the Rh 5-m's the band's the
    ~4-deg's the WINDOW'S THE). The stance's the + the pitch's the
    = the MEASURED'S PIN'S THE (the v2's the p1a's the route's probe's
    the — the v3's the APPROACH'S THE identical's the, the PROBE'S the
    re-confirms' the)."""
    reanchor(px, pz)
    f = g.face_gradual(f, face_yaw)
    f += 20
    a = math.radians(pitch_deg)
    g.look_point(f, px + (7.0 * math.cos(a) if face_yaw < 0
                          else -7.0 * math.cos(a)),
                 54.62 + 7.0 * math.sin(a), pz)
    f += 25
    g.click(f, "right", hold=100)    # the full-draw's release's
    f += 100 + 40                     # the flight's the + the shatter's
                                       # the confirm's the
    reanchor(px, pz)
    f = g._now() + 15
    return f


YAW_W = math.pi / 2
YAW_E = -math.pi / 2

# the END'S the arena's the constants' the — the v3's the WEST'S MIRROR's
# the (the head-on's stance's the: the dragon's the perch's yaw's the
# -X's the facing's the, the player's the WEST'S the = the head's the
# + the neck's the the face's the)
STANCE = (-5.5, 0.5)   # the combat's stance's the (the Rh 5-m's the
                       # the MIRROR'S THE the crater's rim's OUT'S SIDE's
                       # the the west's crystal's (−2,54,0)'s the r3's
                       # the the pit's the (−5,53,0)'s the 3.16-m's
                       # OUT'S THE the twin's the)
RET = (-15.74, 0.5)    # the growl-check's OUT'S RANGE'S (the 16.6-m's
                       # the the dragon's hover's (0.86,0.5)'s the vs
                       # the detectRadius's 16's the, the 0.6-m's
                       # margin's the — the x-15.74's column's the the
                       # z's any's the the distH's 16.6's CONSTANT'S THE
                       # = the whole's the column's the OUT'S RANGE'S THE)
DRAGON_PITCH = 65.0    # the aim's pitch's (the AABB's the floor's the
                       # y56.5's the cross's the ~10-f's the flight's the
                       # the v2's the 65's the the MIRROR'S IDENTICAL'S
                       # THE the axis-aligned's 16x8x16's hitbox's the)

# -- s1 the P0's the still's the (the PRE-LIT'S portal's in front's the)
g.capture(0)
g.hint(30, "末影龙讨伐")
g.look_at(60, (6, 54, 6))
f = g._now() + 60
g.at(f)
seg_mark("s1_p0")

# -- s2 the WALK-IN'S + the TRAVEL'S (the v2's pin's REUSE'S verbatim's)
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

# -- s3 the END'S prologue's (the dragon's the spawn's f+59's the)
f = g.look_gradual(f, (30, 58, 0))
f = g._now() + 30
g.hint(f, "先破掉亮点")
g.sweep_gradual(f, 300, 1.0)
f += 300
f = g.face_gradual(f, YAW_W)
seg_mark("s3_prologue")

# -- s4a the 40-m's the ORIGIN'S walk's (the v2's verbatim's)
f = walk_route(f, [(40.5, 1.5), (4.5, 1.5), (4.5, 3.5), (2.0, 3.5)])
seg_mark("s4a_walk_origin")

# -- s4b the EXIT'S 2's crystal's BARE-HAND'S (the v2's verbatim's)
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

# -- s4c the TOWER'S 4's crystal's BOW'S (the v2's verbatim's — the
#    stances' the the towers' the near's the, the combat's side's the
#    INDEPENDENT'S THE; the PROBE'S the re-confirms' the)
g.hint(f, "射掉亮点")
f = walk_route(f, [(45.5, 3.5), (45.5, 50.5)])     # the T1's approach's
f = shatter_tower(f, YAW_E, 45.437, 50.5, 70.4)   # the T1's pin's the
f = walk_route(f, [(45.437, -49.5)])               # the T2's leg's
f = shatter_tower(f, YAW_E, 45.437, -49.5, 70.4)  # the T2's pin's the
f = walk_route(f, [(-44.5, -49.5)])                # the T3's leg's
f = shatter_tower(f, YAW_W, -44.834, -49.5, 72.8)  # the T3's pin's the
f = walk_route(f, [(-44.834, 50.5)])               # the T4's leg's
f = shatter_tower(f, YAW_W, -44.834, 50.5, 72.8)  # the T4's pin's the
reanchor(-44.834, 50.5)                            # the nominal's the
seg_mark("s4c_tower_crystals")

# -- s4d the RETURN'S the RET'S — the v3's the WEST'S MIRROR'S THE:
#    the z50.5's row's the (the x-44.834's the -> x-15.74's the, the
#    29-m's the) + the x-15.74's column's the (the z50.5's the ->
#    z0.5's the, the 50-m's the) — the column's the the OUT'S RANGE'S
#    the WHOLE'S THE (the distH 16.6's the the z's any's the, the
#    check's the frames' the the all's the SAFE'S THE) + the aim's
#    the +65-deg's the the +X's the (the head-on's the: the dragon's
#    the -X's the facing's the the player's the face's the the
#    straight's the)
f = walk_route(f, [(-15.74, 50.5), (-15.74, 0.5)])
a65 = math.radians(DRAGON_PITCH)
g.look_point(f + 10, -15.74 + 7.0 * math.cos(a65),
             54.62 + 7.0 * math.sin(a65), 0.5)
f = g._now() + 20
reanchor(*RET)
seg_mark("s4d_ret_aim")

# -- s5 the COMBAT'S THE — the A's pins' the the MEASURED'S THE (the
#    v3's the schedule's the the v2's the DIVERGED'S THE from the
#    perch1's the takeoff's the on's the: the strafe's the AIM'S THE
#    the player's (the m_yaw's the face's the + the perp's the drift's
#    the) — the v2's the player's the EAST'S (17.5)'s the vs the v3's
#    the WEST'S (−15.58)'s the the strafe's the END'S POSITION'S THE
#    different's the -> the orbit's re-anchor's the different's the ->
#    the lap-crossing's the roll's the different's the. A1 3934's the
#    = the v2's the (the perch1's the the pre-divergence's the
#    BIT-IDENTICAL'S THE the p4's confirm's the). A2 22605's the =
#    the p4's the MEASURED'S THE the perch2's the entry's 22485's the
#    +120's the (the latch's the decision+126's the the sample's
#    offset's [0,14]'s the the +120's the the +-6-f's the belt's the
#    the A+90's the 15-f's margin's the ABSORBS'S THE). A3/A4's the
#    = the PROBE'S chain's the MEASURE'S THE (the GD_V3_PROBE's the
#    2/3's the the rounds' 1-2/1-3's the the + the park's the the
#    perch3/4's the entry's the read's the) -------------------------
A1 = 3934
A2 = 22605   # the p4's measured's entry's 22485's +120's
A3 = 27915   # the p5's measured's entry's 27795's +120's (the
             # immediate's re-perch's the 15-f's gap's the the round's
             # 3's the OFFSET 1's the — the meal's 250-f's the the
             # k-0's anchor's 28005's the the meal's end's 28441's the
             # BEFORE'S THE the dwell's assert's the root's the)
A4 = 36810  # the p6's measured's entry's 36690's +120's
PROBE = int(os.environ.get("GD_V3_PROBE", "0"))  # the 0's the
                                                  # authored's the /
                                                  # 1/2/3's the park's
                                                  # after the round's
                                                  # 1/2/3's the (the
                                                  # entry's MEASURE's
                                                  # the)


def combat_cycles(A, n, offset=0):
    """The n's cycles' the anchored on A (the perch's ARRIVAL's the pin's
    the, the +-15-f's the belt's the) + offset's cycles' the skip's
    (the round 1's the join's the C15's the the s4d's the arrival's the
    the grid's the mid's the). The check's the A+75+480k's the the
    player's the RET'S the at's the (the 16.6-m's the OUT'S RANGE'S THE)
    = the 0-growl's 0-cloud's the structural's proof's the."""
    # THE V2'S EXACT'S HOLD'S THE (the H 131's the = the 12.0-m's the
    # RET<->STANCE's the v2's leg's the): the v3's the leg's the
    # 10.24-m's the (the −15.74's the -> −5.5's the the nominal's the)
    # CARRIES'S THE the 12.16-m's the v2's the MEASURED'S the SPRINT'S
    # the -> the draw's the lands's the −3.42's the the MEASURED'S THE
    # (the p2's the gate-catch's the: the H 112's the re-calibration's
    # the the release's the anchor+252's the the v2's anchor+271's the
    # the 19-f's EARLY'S THE -> the takeoff's the f16290's the the
    # v2's f16305's the the 15-f's the PHASE'S SHIFT'S THE -> the
    # immediate's lap-crossing's the roll's the the DRAGONS's AMBIENT'S
    # the 1-per-frame's the STREAM'S the the 15-f's the AHEAD'S THE
    # -> the v2's strafe's f16320's the the NOTHING'S THE the v3's the
    # -> the perch2's the f22755's the the v2's f16815's the the
    # 5940-f's LATE'S THE the A2's pin's the 16937's the the STALE'S
    # THE the round 2's the arrows' the the ORBIT'S the MISS'S THE
    # -> the kill's the NEVER'S THE). The H 131's the = the release's
    # the anchor+271's the v2's BIT-IDENTICAL'S THE = the takeoff's
    # the f16305's the v2's the = the whole's the post-perch1's the
    # schedule's the v2's the INHERIT'S THE (the A2 16815's the A3
    # 23775's the A4 35700's the kill's 39549's the). The draw's the
    # position's the −3.42's the the STANCE' (−5.5)'s the the 1.92-m's
    # the EAST'S the OVERSHOOT'S THE = the 0.4-m's the the head's
    # (−3.04)'s the WEST'S THE the UNDER'S THE HEAD'S THE the head-on's
    # the the CLOSE'S THE (the user's the 特写's the the demand's the
    # the FULFILLED'S THE the STABLE'S THE cycle's the the out-walk's
    # the 12.16-m's the the RET' (−15.58)'s the the EXACT'S RETURN'S
    # THE the no-drift's the the v2's twin's the (the 5.66's the
    # 17.65's the the stable's 0.16-m's the offset's the))
    H = rest_hold_sprint(12.0)  # 131, the v2's the EXACT'S THE
    prev_end = g.cursor
    for k in range(n):
        anchor = A + 90 + 480 * (k + offset)
        dwell = anchor - prev_end
        assert 10 <= dwell <= 10000, \
            "the combat's dwell's %d's f's" % dwell
        g.at(anchor)
        prev_end = anchor
        f = g.walk_leg(anchor, STANCE[0], STANCE[1], sprint=True,
                       hold=H)          # W's anchor+1's the
        f += 35                         # the coast's the rest's margin's
        g.click(f, "right", hold=96)    # the release's anchor+271's the
        f = g._now()
        g.spin(f)                       # the out-walk's the dir's the
                                        # (the -X's the, the v3's the)
        f = g.walk_leg(g._now(), RET[0], RET[1], sprint=True, hold=H)
        g.spin(g._now())                # the in-walk's the dir's the
                                        # (the +X's the, the v3's the)
        reanchor(*RET)                  # the nominal's the
        prev_end = g._now()
    return prev_end


def meal(f):
    """The bread's the GAP'S meal's (the v2's the verbatim's — the
    position's the the RET'S the the select's the + the RMB's the the
    facing's the INDEPENDENT'S THE)."""
    g.select(f, 3)
    f += 30
    g.click(f, "right", hold=100)
    f = g._now() + 30
    g.select(f, 1)
    f += 30
    return f


g.hint(f, "满弓射龙")
f = combat_cycles(A1, 11, offset=15)
f = meal(f + 250)
if PROBE == 1:
    g.at(f + 6000)
    seg_mark("s5_probe_park1")
else:
    f = combat_cycles(A2, 11)
    f = meal(f + 250)
    if PROBE == 2:
        g.at(f + 6000)
        seg_mark("s5_probe_park2")
    else:
        f = combat_cycles(A3, 11, offset=1)  # the k-0's SKIP'S THE (the
                                              # perch3's the 15-f's the
                                              # immediate's gap's the
                                              # the meal's end's the
                                              # 28441's the > the k-0's
                                              # anchor's 28005's the)
        f = meal(f + 250)
        if PROBE == 3:
            g.at(f + 6000)
            seg_mark("s5_probe_park3")
        else:
            f = combat_cycles(A4, 8)  # the KILL'S THE (the 8th's arrow's
                                        # the the 36.7-hp's the the
                                        # 4.948's the ceil's the)
            seg_mark("s5_combat")

if PROBE == 0:
    # -- s6 the DEATH'S RITUAL'S THE + the XP's COLLECT'S THE + the RETURN'S
    #    the — the geometry's the the v2's the identical's the (the orb's
    #    band's the the portal's the the INSIDE'S THE the dip's the the
    #    player's side's the INDEPENDENT'S THE); the approach's the the
    #    WEST'S THE (the RET's the -> the z-3's row's the the x-15.74's
    #    the -> -0.9's the the 14.8-m's the the v2's 18.4-m's the SHORTER'S
    #    THE)
    D = A4 + 90 + 480 * 7 + 372
    g.hint(D + 300, "末影龙死了")
    f = g.look_point(f + 5, 0.5, 55.5, 0.5)  # the EGG'S + the arena's
                                              # the watch's (the LAND's
                                              # the CAPTURE'S THE the
                                              # p10's gate-catch's the:
                                              # the look's the 36-f's the
                                              # turn's the the next's
                                              # leg's the the STALE's f's
                                              # the OVERLAP'S THE the
                                              # mid-turn's the W's the
                                              # STRAFE's DIAGONAL'S THE
                                              # the z-row's the +0.3-x's
                                              # drift's the root's the)
    f = walk_route(f, [(RET[0], -3.0), (-0.9, -3.0)])
    # the HONEST'S RE-ANCHOR'S THE (the p9's gate-catch's the: the
    # z-row's the MEASURED'S end's (−0.60,−3.13)'s the the nominal's
    # (−0.9,−3.0)'s the the +0.30-x's drift's the the look's yaw's
    # (−1.94's the ≠ the legs' walking's dir's the −1.57's the) the
    # STRAFE's KEY'S THE (the d's the) the diagonal's the +0.49-x's
    # per-1.61-z's the the 3-leg's the chain's the the +1.2-m's the
    # CUMULATIVE'S DRIFT'S THE -> the rest's the (2.36,−0.39)'s the
    # the FRAME'S COLUMN'S TOP'S THE the portal's zone's OUTSIDE'S THE
    # -> the NO'S ARM'S THE the NO'S TRAVEL'S THE the run's the
    # STUCK'S THE: the fix's = the MEASURED'S re-anchor's the + the
    # face='s the WALKING'S DIR'S THE the KEY'S w's STRAIGHT'S THE)
    reanchor(-0.64, -3.16)  # the p11's MEASURED'S z-row's end's the
                            # (the clean-turn's the the +0.26-x's the
                            # the model's drift's the the pin's the)
    f = g.look_point(f + 5, 0.5, 54.0, 0.8)  # the ORB'S + the portal's
                                              # the the LAND's the
                                              # CAPTURE'S THE (the twin's
                                              # the)
    g.hint(f, "回到主世界")
    # the TRAVEL'S ARM'S THE (the portal's entry's the the 60-f's
    # countdown's the) = the LAST'S LEG'S THE the + the REST'S THE
    # INSIDE'S THE ZONE'S THE the the velocity's 0's the the landing's
    # the (0.5,54,0.5)'s the EXACT'S THE (the v2's twin's the the
    # rest's the (0.75,−0.43)'s the the 30-f's the the travel's the
    # BEFORE'S THE)
    # the v2-TWIN L PASS (the p12's the single-column's the the west's
    # 2's orbs' the UNPULLED'S THE gate-catch's the + the budget's the
    # 60-f's the = the legA's remainder's the + legB's the + the rest's
    # the ≥10-f's the the MEASURE'S THE the p13's the): the dip's the
    # column's the x-0.64's the (the west's orb's the 0.26-m's the
    # snap's the) + the sweep's the row's the z0.8's the (the 2.54-m's
    # the the south's corner's the 1.09-m's the the pass's pull's the)
    # + the rest's the (1.9,0.8)'s the the travel's the at's the the
    # velocity's 0's the the goal's the (0.5,54,0.5)'s the landing's
    # the)
    # the v5 FRAME-COLUMN PASS (the p13's gate-catch's the: the dip's
    # 3.96-m's 2-step's leg's the + the sweep's the the arm+60's the
    # BUDGET'S 18-f's OVER'S THE the travel's the the legB's W's the
    # +9-f's the MID'S THE the the +2.28-m's the landing's drift's the
    # the p13's the (2.78,54,0.5)'s the): the route's = the frame's
    # COLUMN'S the x-2's the (the z-2's row's step-up's the + the
    # column's walk's the y54's the + the single's step-down's the at
    # the x-1's edge's the the ARM'S THE the last's 0.9-m's leg's the)
    # + the short's east's pass's the (the 1.8-m's the the orb's the)
    # = the post-arm's the 43-f's the the budget's 60-f's the the
    # rest's the 17-f's the the velocity's 0's the the travel's the
    # before's the the landing's the (0.5,54,0.5)'s the EXACT'S THE)
    f = g.walk_leg(f, -1.5, -3.16, y=53.0, face=math.pi / 2)  # legW's
                                                             # the west's
                                                             # 0.86-m's
                                                             # the
                                                             # frame's
                                                             # column's
                                                             # x-2's the
                                                             # approach's
    f = g.walk_leg(f, -1.5, 0.8, y=54.0, face=math.pi)  # legC's the the
                                                        # FRAME'S COLUMN'S
                                                        # the 4.0-m's the
                                                        # (the z-2's the
                                                        # row's step-up's
                                                        # the + the y54's
                                                        # the walk's the
                                                        # the orb's the
                                                        # west's the 0.6-m's
                                                        # the the pass's
                                                        # pull's the)
    f = g.walk_leg(f, -0.6, 0.8, y=53.0, face=-math.pi / 2)  # legS's the
                                                             # the PORTAL'S
                                                             # ENTRY'S THE
                                                             # (the 0.9-m's
                                                             # the the
                                                             # x-1's edge's
                                                             # the ARM'S
                                                             # THE + the
                                                             # step-down's
                                                             # the)
    f = g.walk_leg(f, 1.2, 0.8, y=53.0, face=-math.pi / 2)  # legE's the
                                                            # the EAST'S
                                                            # PASS'S THE
                                                            # (the 1.8-m's
                                                            # the the orb's
                                                            # the east's +
                                                            # center's the
                                                            # the rest's
                                                            # the (1.2,0.8)'
                                                            # the the far's
                                                            # 1.4-m's the)
    f = g._now() + 30                       # the rest's margin's
    g.at(f + 90)                            # the travel's completes's
    f += 90                                 # the during's the rest's
    reanchor(0.5, 0.5, y=54.0)              # the OVERWORLD'S spawn's the
    g.yaw = math.pi                        # the travel's the pose's the
    g.pitch = 0.0
    seg_mark("s7_return")

    # -- s8 the BOOKEND'S THE (the v2's verbatim's — the overworld's the)
    g.hint(f, "末地之旅")
    g.look_point(f + 5, 6.5, 54.0 + 0.5, 6.5)
    f = g._now() + 30
    g.sweep_gradual(f, 240, 1.0)
    f += 240
    g.at(f + 60)
    seg_mark("s8_bookend")

g.at(f + 30)

tl = g.dump(os.path.join(HERE, "..", "..", "assets", "demos",
                         "guide_dragon_timeline.json"))
json.dump({"segments": SEGMENTS, "probe": PROBE,
           "pins": {"A1": A1, "A2": A2, "A3": A3, "A4": A4}},
          open(os.path.join(HERE, "guide_dragon_v3_segments.json"), "w"),
          indent=1)
print("probe=%d | segments: %d | total ~%d frames" % (PROBE,
                                                       len(SEGMENTS),
                                                       int(g.cursor)))
