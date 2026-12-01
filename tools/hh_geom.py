#!/usr/bin/env python3
"""V3-26 hh_geom: the guide-builder's geometry library.

Three faces, one file (the CLI's live in hh_survey.py and
scenes/build_guide_house.py):

  THE BLUEPRINT        - the house's cell sets and the per-stage world (the
                         single source: the demo's ledger, the staged survey
                         scenes and the final save-journal check all read
                         these tables, so they cannot disagree).

  THE CLAMP-LEG MODEL  - `press()` answers "walk this way until stopped".
                         The game clamps a moving AABB FLUSH against the face
                         it hits (entity.cpp moveAxis: position = face -+
                         half, the axis's velocity zeroed, kFaceEps 1e-4) and
                         the overlap test is STRICT, so a leg that ends in a
                         collision has an ANALYTIC arrival independent of the
                         hold's length. Measured (the --probe run's hhaim
                         pose, 11-27): predicted vs actual = 1.4e-5 m.
                         This is the reason the inertia-mirror + PINS
                         feedback loop is gone: a stand is not integrated,
                         it is CRASHED INTO.

  THE RAYCAST PORT     - `dda()` is a port of mc::raycastBlock's
                         ddaFirstCell. It is a CANDIDATE GENERATOR only:
                         every aim it proposes is put to the GAME itself by
                         the survey (an empty-hand right-click changes
                         nothing while --probe prints the real hit), and the
                         agreement is reported as a calibration number
                         (measured: 288/288 exact on cell, normal, distance).
"""
import json
import math
import os
import sys
from bisect import bisect_left

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ------------------------------------------------------------------ the world
PLAT_X = (0, 12)          # the platform's x cells 0..11
PLAT_Z = (-11, 2)         # the platform's z cells -11..1
FEET0 = 54.0              # the platform's top face (the walk surface)
WIDTH = 0.6               # the player's AABB
HALF = WIDTH / 2.0
FLUSH = 0.5 - HALF        # a clamp's rest offset from the cell's CENTRE
EYE = 1.62                # the eye over the feet
REACH = 5.0               # kReach (game_interaction.cpp:22)
REACH_SAFE = 4.3          # the survey's budget (hits to 4.15 are live)
MARGIN = 0.15             # the face's inset (baritone's multipliers)
ANGLE_MIN = 0.20          # the incidence's cosine vs the face's normal

# ---------------------------------------------------------------- the blueprint
def _wall_courses():
    t1, t2 = set(), set()
    for x in range(2, 8):
        if x != 4:                       # the door's column (x4, double high)
            t1.add((x, 54, -4))
            t2.add((x, 55, -4))
        t1.add((x, 54, -8))
        t2.add((x, 55, -8))
    for z in (-5, -6, -7):
        t1.add((2, 54, z))
        t2.add((2, 55, z))
        t1.add((7, 54, z))
        t2.add((7, 55, z))
    return t1, t2


T1, T2 = _wall_courses()
RING = {(x, 56, z) for x in range(2, 8) for z in range(-8, -3)
        if x in (2, 7) or z in (-8, -4)}                 # 18
SLABS = [(x, 56, z) for x in range(3, 7) for z in (-7, -6, -5)]   # 12 floating
BAND = [(x, 57, -6) for x in (3, 4, 5, 6)]                # 4
RIDGE = [(4, 58, -6), (5, 58, -6)]                        # 2
TOWER = [(1, 54, -9), (1, 54, -8), (1, 55, -8)]           # the step (net 0)
WINDOWS = [(3, 55, -4), (5, 55, -4), (7, 55, -6), (2, 55, -6), (5, 55, -8)]
BED = (5, 54, -6)
TABLE = (1, 54, -1)
ROOF = sorted(RING) + sorted(SLABS) + BAND + RIDGE        # 36

# The world at each stage = everything built BEFORE that stage's targets.
SLABS_OUTER = sorted(c for c in SLABS
                     if c not in ((4, 56, -6), (5, 56, -6)))
STAGES = {
    'g': [],                                              # the bare platform
    'w': sorted(T1),
    'a': sorted(T1) + sorted(T2) + TOWER,
    # the tower's own stages: a block cannot be aimed at while it is already
    # there (the implied cell would be OCCUPIED - a silent refusal, the very
    # failure class the survey exists to catch)
    'a0': sorted(T1) + sorted(T2) + [(1, 54, -9), (1, 54, -8)],
    'b': sorted(T1) + sorted(T2) + TOWER + sorted(RING),
    'b2': sorted(T1) + sorted(T2) + TOWER + sorted(RING) + SLABS_OUTER,
    # the door's header (4,56,-4) has NO wall under it (the door gap): it is
    # the ring's one cell that must attach sideways, i.e. after its two
    # neighbours - the dependency the survey's wave 2 makes explicit
    'a2': sorted(T1) + sorted(T2) + TOWER
          + sorted(c for c in RING if c != (4, 56, -4)),
    'c': sorted(T1) + sorted(T2) + TOWER + sorted(RING) + sorted(SLABS),
    'd1': sorted(T1) + sorted(T2) + TOWER + sorted(RING) + sorted(SLABS) + BAND,
    'd': sorted(T1) + sorted(T2) + TOWER + sorted(RING) + sorted(SLABS) + BAND
         + RIDGE,
}
STAGE_TARGETS = {
    'g': sorted(T1),
    'w': sorted(T2),
    'a': TOWER + sorted(RING),
    'b': SLABS_OUTER,
    'b2': [(4, 56, -6), (5, 56, -6)],
    'c': BAND,
    'd1': RIDGE,
}
# the same cells split by the segment the demo tells (the survey's tags)
TAG_TARGETS = {
    't1': sorted(T1), 't2': sorted(T2),
    'tower1': [(1, 54, -9), (1, 54, -8)], 'tower2': [(1, 55, -8)],
    'ring': sorted(c for c in RING if c != (4, 56, -4)),
    'header': [(4, 56, -4)],
    'slab': SLABS_OUTER, 'slab2': [(4, 56, -6), (5, 56, -6)],
    'band': BAND, 'ridge': RIDGE,
}
TAG_STAGE = {'t1': 'g', 't2': 'w', 'tower1': 'w', 'tower2': 'a0',
             'ring': 'a', 'header': 'a2',
             'slab': 'b', 'slab2': 'b2', 'band': 'c', 'ridge': 'd1'}


def solids_of(stage, platform=True):
    s = set(STAGES[stage])
    if platform:
        s |= {(x, y, z) for x in range(*PLAT_X) for z in range(*PLAT_Z)
              for y in range(30, 54)}
    return s


def stage_targets(tag):
    return TAG_TARGETS[tag]


# --------------------------------------------------------- the clamp-leg model
def cols(v):
    """The cell columns the AABB spans around v (STRICT: a face resting on a
    boundary is not an overlap, hard rule 6).

    LABELLED EXAMPLES (11-28, the user's correction of a mislabel in my own
    report - the exact reasoning trap this family sets): the body's half width
    is 0.3, so cols(0.7) = (0,): its interval [0.4, 1.0] only TOUCHES column
    1's face at 1.0. cols(0.716) = (0, 1): it has crossed that face by 0.016.
    0.7 and 1.3 are the FLUSH lines (cell face +- HALF), 0.5 is the column
    CENTRE. Reading the labels one cell off makes a legal stand look impossible
    and the reverse; the values are pinned by negative_column_self_test().

    MEASURED (hh_legcal 11-28, 40 side-on climb rows): a body pressed against a
    riser's face DOES step up onto the touched column - 8 side-on rows (the body
    touching the riser's column with its back, climbing north/south past it)
    all lifted, while the 12 rows that modelled the touch as an overlap predicted
    no step at all. So a touch counts for the COLLISION and STEP-UP footprint,
    which is what faces()/press() walk, and the earlier comment about
    direction-dependent spans was wrong: the game's moveAxis tests the AABB
    against the swept cells regardless of which way it goes next."""
    lo = int(math.floor(v - HALF + 1e-6))
    hi = int(math.floor(v + HALF - 1e-6))
    return (lo,) if lo == hi else (lo, hi)


def cols_dir(v, sgn):
    """The columns the body overlaps WHILE TRAVELLING along another axis in
    direction `sgn`. The perpendicular coordinate is pinned for the whole leg,
    so the game tests the same cell set on every substep; but a flush stand's
    span touches the far cell's face, and a touch is not an overlap - the plain
    cols() set (which includes it) told a body pressed west against a wall that
    the cell north of its EAST face blocked its +z walk (beat 34's phantom
    wall, 11-28). Dropping the cell on the side the body is leaning away from
    reproduces the strict test the game actually runs."""
    lo = int(math.floor(v - HALF + 1e-6))
    hi = int(math.floor(v + HALF - 1e-6))
    if lo == hi:
        return (lo,)
    return (lo, hi) if sgn >= 0 else (hi, lo)


def cols_both(v):
    """The cells overlapped whichever way the body goes next - the set a stand
    may be judged by when the next leg's direction is still unknown."""
    return tuple(set(cols_dir(v, 1)) & set(cols_dir(v, -1)))


def support(solid, along, perp, feet, ax):
    """Any solid under the body (the game's onGround read)."""
    for a in cols(along):
        for p in cols(perp):
            c = (a, int(feet) - 1, p) if ax == 'x' else (p, int(feet) - 1, a)
            if c in solid:
                return True
    return False


def press(solid, x, z, feet, ax, sgn, limit=12.0, step=None):
    """Walk along (ax, sgn) until the AABB CLAMPS - one iteration per grid
    plane the leading edge crosses, which is exactly the game's collision
    granularity (moveAxis integrates past the face, finds the strict overlap,
    then WRITES the flush rest position `face -+ half` and zeroes the axis's
    velocity: the arrival is analytic, the hold's length cannot overshoot it).

      ('clamp', along, perp, feet, blocker, climbs)  the analytic seat
      ('edge',  ...)   the support is gone (a drop - the caller must bound)
      ('free',  ...)   nothing blocks within `limit`

    A 1-tall riser (the feet cell solid, the head cell air, the body flush)
    is a stepUp: the game lifts the body at the face and the next substep
    pushes it onto the riser's column (the v13 "climb push-in" mirror), the
    lifts ride in `climbs`."""
    perp = z if ax == 'x' else x
    start = x if ax == 'x' else z
    pos = start
    f = feet
    pcols = cols_dir(perp, sgn)   # see cols_dir: a flush touch is not a
    climbs = []
    c = int(math.floor(pos + sgn * HALF - sgn * 1e-9))
    prev_pos = None               # the previous arrival (the body whole in
                                  # one column there): the true-edge
                                  # refinement's reference (the 11-29 fix)
    for _ in range(160):
        cn = c + sgn
        plane = float(cn) if sgn > 0 else float(cn + 1)
        arrival = plane - sgn * HALF
        if abs(arrival - start) > limit:
            return ('free', arrival, perp, f, None, climbs)
        wall = climb = None
        for pc in pcols:
            c1 = (cn, int(f), pc) if ax == 'x' else (pc, int(f), cn)
            c2 = (cn, int(f) + 1, pc) if ax == 'x' else (pc, int(f) + 1, cn)
            if c1 in solid:
                if c2 in solid:
                    wall = c1
                    break
                climb = c1
            elif c2 in solid:
                # THE OVERHANG CASE (11-28, the user's measurement, and the
                # class the whole vertical scan had missed): an EMPTY foot cell
                # with a SOLID head cell is not passable - moveAxis blocks on
                # ANY overlap of the 1.8-tall AABB, and entity.cpp:564 stepUp
                # refuses it outright (it needs the foot row solid to be the
                # step, and both cells above the step free). So it is a plain
                # wall: no climb, no walk-through. The v11 lift is exactly a
                # two-tier cantilever against the wall's west face, so most of
                # our routes run on this terrain, and the earlier claims that
                # walked through it were made in a world the game cannot enter.
                wall = c2
                break
        if wall is not None:
            return ('clamp', arrival, perp, f, wall, climbs)
        if climb is not None:
            # THE GAME'S OWN STEP PRECONDITION (entity.cpp:564 stepUp, the
            # hard 1-block-step rule added in Phase 99): it lifts only when
            # `frontTop <= 1.0` AND the SAME column's cells at fy+1 and fy+2
            # are both free. Scanning one column only was the path that let a
            # 2-tall wall be climbed on paper: the model stepped over the
            # 1-tall column while the game, whose per-axis scan covers the
            # body's columns, was clamped by the 2-tall one.
            cb = ((climb[0], climb[1] + 1, climb[2]),
                  (climb[0], climb[1] + 2, climb[2]))
            if any(c in solid for c in cb):
                return ('clamp', arrival, perp, f, climb, climbs)
            # MEASURED, no longer a hypothesis: the post-step centre is the
            # flush face plus the tick's own move (moveAxis writes `face -+ half`
            # and zeroes the axis; entity.cpp stepUp then re-applies
            # preMoveSpeed * dt, which player.cpp:448 captures before the move).
            # hh_legcal 11-28, climbed-ship tier, 13 legs emitted through the
            # SHIPPING emitter: 11 reproduce the game to <= 0.001 m under this
            # law (the 2 outliers, 0.155/0.179, are a second hold AFTER the step
            # and are priced in RESID['climbed'], not the step itself). The old
            # `plane + 0.05` guess sat 0.22 m off, and solving the approach with
            # the slide included never stepped at all (8 rows, feet short by
            # exactly one level) because stepUp needs a held wish.
            pos = plane - sgn * (HALF - K_TICK_TRAVEL)
            f += 1.0
            climbs.append((round(pos, 3), f, climb))
            if not support(solid, pos, perp, f, ax):
                return ('edge', pos, perp, f, None, climbs)
            c = int(math.floor(pos + sgn * HALF - sgn * 1e-9))
            prev_pos = pos
            continue
        pos = arrival
        c = cn
        if not support(solid, pos, perp, f, ax):
            # THE TRUE EDGE (the 11-29 fix, the dropped_open tier's root):
            # support is tested only at ARRIVALS, where the body is whole in
            # ONE column, so a loss found at `pos` (column cn - sgn)
            # actually happened when the body LEFT the column it sat in at
            # the previous arrival (cn - 2*sgn) - its far face crossed that
            # column's travel-side plane. Claiming `pos` shifts the drift
            # band ~0.6 m the wrong way and over-tests landings the body
            # never makes (the v51 courtyard fall's band tail probed the
            # ring row at level 57 and refused a legal 3-level drop).
            if prev_pos is not None and support(solid, prev_pos, perp, f, ax):
                cprev = cn - 2 * sgn
                face = float(cprev) if sgn < 0 else float(cprev + 1)
                return ('edge', face + sgn * HALF, perp, f, None, climbs)
            return ('edge', pos, perp, f, None, climbs)
        prev_pos = pos
    return ('free', pos, perp, f, None, climbs)


def dol_press_ok(solid, pose, vel, ax, sgn):
    """The DOL leg's start preconditions (the v66 B1 ruling): the ONE
    predicate the DOL leg is authorable from - consumed by leg_plan (it
    raises) and by the final_close picker (it skips unauthorable
    candidates before pricing - the sorting space IS the authorable
    space; the v65 specimen priced a source whose +z press climbs the
    y57 band and failed only at the emission). Returns (ok, why,
    (along_e, perp, feet)): a clean edge press (no climb on the run-up
    line, >= 0.2 m from the edge for the walk ledger, from rest - the
    open-fall ledger is calibrated from rest)."""
    kind, along_e, perp, feet, _bl, climbs = press(
        solid, pose[0], pose[2], pose[1], ax, sgn)
    if kind != 'edge' or climbs:
        return False, ('must start on a clean edge press (got %s, climbs '
                       '%s)' % (kind, climbs)), (along_e, perp, feet)
    cur_along = pose[0] if ax == 'x' else pose[2]
    d_edge = (along_e - cur_along) * sgn
    if d_edge < 0.2:
        return False, ('starts %.2f m from the edge - too close for the '
                       'walk ledger' % d_edge), (along_e, perp, feet)
    va0 = vel[0] if ax == 'x' else vel[1]
    if abs(va0) > 0.01:
        return False, ('starts moving (v %.3f) - the ledger is calibrated '
                       'from rest' % va0), (along_e, perp, feet)
    return True, '', (along_e, perp, feet)


YAW = {('z', -1): 0.0, ('x', -1): math.pi / 2, ('z', 1): math.pi,
       ('x', 1): -math.pi / 2}          # yaw 0 = -Z, + = left (the hard rule)
WALK = 4.3                               # blocks/s (the walkSpeed's default)
WALK_TARGET = WALK                       # the same number in the physics pair
K_GROUND_ACCEL = 8.0                     # kGroundAccelRate (player.hpp:746)
_DT = 1.0 / 60.0                         # the demo's fixed sim step
# The distance one sim tick carries at that pace. entity.cpp stepUp re-applies
# the WHOLE tick's move along the stepped axis (player.cpp:448 captures
# preMoveSpeed * dt before moveAxis runs), so this is how far past the flush face
# a stepped body ends up. MEASURED at 11-28 (hh_legcal climbed-ship, 13 legs
# through the shipping emitter, 11 within 0.001 m) and load-bearing in press().
K_TICK_TRAVEL = WALK / 60.0              # 0.0717 blocks at the demo's 1/60 dt


def hold_for(d, vx, vz, axis):
    """The held frames for a leg that must LAND `d` metres away, solved against
    `walk_model` (hold + the complete slide to rest). Loud on failure like the
    library's solve - the caller takes another seat, it never pads the hold.
    The reachable band starts at ~0.30 m (the 8-frame floor plus its slide) and
    the frame granularity is ~0.07 m at cruise, so the tolerance is half that.
    """
    best, err = None, None
    for n in range(8, 200):
        got = walk_model(n, vx, vz, axis)[0]
        e = abs(got) - d
        if err is None or abs(e) < abs(err):
            best, err = n, e
    if abs(err) > 0.04:
        raise AssertionError('%.3f m along axis %s from entry (%.3f, %.3f) is '
                             'not reachable within 0.04 (nearest %d f = %.3f m)'
                             % (d, axis, vx, vz, best, abs(walk_model(best, vx,
                                                                       vz,
                                                                       axis)[0])))
    return best


def faces(solids, pose, ax, sgn, limit=12.0):
    """The event list along one axis from a pose, as (travelled distance, kind,
    feet after, blocker cell), kind in
      'wall'  both body rows solid  -> moveAxis writes the flush position and
              zeroes the axis; while the key is held the body stays pinned there
      'step'  one row solid and the lift fits -> stepUp raises one level and
              re-applies that tick's move (see integrate)
      'edge'  the support runs out -> a fall, which no leg may end on
    Distances are measured along the direction of travel from the start."""
    along = pose[0] if ax == 'x' else pose[2]
    perp = pose[2] if ax == 'x' else pose[0]
    f = pose[1]
    out = []
    pos = along
    c = int(math.floor(pos + sgn * HALF - sgn * 1e-9))
    prev_pos = None               # the press() true-edge twin (the 11-29 fix)
    for _ in range(160):
        cn = c + sgn
        plane = float(cn) if sgn > 0 else float(cn + 1)
        arrival = plane - sgn * HALF          # the flush rest position
        if abs(arrival - along) > limit:
            break
        wall = step = None
        for pc in cols_dir(perp, sgn):
            c1 = (cn, int(f), pc) if ax == 'x' else (pc, int(f), cn)
            c2 = (cn, int(f) + 1, pc) if ax == 'x' else (pc, int(f) + 1, cn)
            if c1 in solids:
                if c2 in solids:
                    wall = c1
                    break
                step = c1
            elif c2 in solids:
                wall = c2          # the overhang case, the press() twin
                break
        if wall is not None:
            out.append((abs(arrival - along), 'wall', f, wall))
            return out
        if step is not None:
            # stepUp's precondition, the press() twin (entity.cpp:564): the
            # stepped column must be a TRUE 1-block step with two free cells
            # above it, else the game clamps and this leg never lifts.
            cb = ((step[0], step[1] + 1, step[2]), (step[0], step[1] + 2,
                                                    step[2]))
            if any(c in solids for c in cb):
                out.append((abs(arrival - along), 'wall', f, step))
                return out
            out.append((abs(arrival - along), 'step', f + 1.0, step))
            pos = arrival
            f += 1.0
            c = cn
            prev_pos = pos
            continue
        pos = arrival
        c = cn
        if not support(solids, pos, perp, f, ax):
            # THE TRUE EDGE (the press() twin, the 11-29 fix): the loss found
            # at `pos` (the body whole in column cn - sgn) actually happened
            # when the body left the previous arrival's column (cn - 2*sgn) -
            # the event's distance must be the real fall start, or the leg's
            # closed-form drift is measured from the wrong point.
            if prev_pos is not None and support(solids, prev_pos, perp, f, ax):
                cprev = cn - 2 * sgn
                face = float(cprev) if sgn < 0 else float(cprev + 1)
                out.append((abs(face + sgn * HALF - along), 'edge', f, None))
                return out
            out.append((abs(arrival - along), 'edge', f, None))
            return out
        prev_pos = pos
    return out


def held_travel(n, v_entry, axis):
    """The distance covered during n HELD frames only (no slide): the quantity a
    leg that ends at a face must be solved against, because the collision eats
    the slide."""
    s = 1.0 if axis > 0 else -1.0
    fa = 1.0 - math.exp(-K_GROUND_ACCEL * _DT)
    v = v_entry * s
    d = 0.0
    for _ in range(n):
        v += (WALK_TARGET - v) * fa
        d += v * _DT
    return s * d


def hold_for_contact(d, vx, vz, axis):
    """The held frames to REACH a face (the solve excludes the slide, which the
    collision absorbs). Loud on failure, same 0.04 band as hold_for."""
    v = vx if axis in (1, -1) else vz
    best, err = None, None
    for n in range(1, 240):
        e = abs(held_travel(n, v, axis)) - d
        if err is None or abs(e) < abs(err):
            best, err = n, e
    if abs(err) > 0.04:
        raise AssertionError('%.3f m to the face along axis %s from entry '
                             '%.3f is not reachable within 0.04 (nearest %d f)'
                             % (d, axis, v, best))
    return best


def hold_to_press(d, vx, vz, axis):
    """The held frames to PRESS against a face: the smallest n whose held travel
    passes the face by a whole tick's move. The nearest-solve version is not
    enough - stepUp only fires while the wish is held (entity.cpp gates on
    `|wish| > kStepUpMinWish`), so a leg that reaches the face during its
    released slide stops there at the LOWER level with no step at all (measured:
    eight such rows, each one short of the perch by exactly one level)."""
    v = vx if axis in (1, -1) else vz
    target = d + K_TICK_TRAVEL
    for n in range(1, 240):
        if abs(held_travel(n, v, axis)) >= target:
            return n
    raise AssertionError('%s m to the face along axis %s is out of reach'
                         % (d, axis))


def open_fall_ledger(h, v):
    """(A) the integer-frame open fall (the 11-29 ruling A, item 2 - the game
    tick order, one source for integrate's open-fall branch and the micro's
    claim): the smallest k with the Euler cumulative g*dt^2*k(k+1)/2 >= h
    (the gravity tick BEFORE the y move - player.cpp:1053; the crossing frame
    is tick 1), and the drift of airborne frames 2..k at the per-frame
    air-steer chain (K_AIR_STEER - the game keeps steering toward the held
    wish through the fall, player.cpp:365; the landing frame's z move
    completes before its y landing, so all k-1 air moves count).
    Returns (k, drift, v_land): the airborne frame count, the drift after
    the crossing frame, the velocity of the landing frame's z move (the
    post-landing ground resume starts from it)."""
    g2 = G_GRAV * _DT * _DT
    k = 1
    while g2 * k * (k + 1) / 2.0 < h - 1e-12:
        k += 1
    m = k - 1                                   # the air-steer frames
    if m <= 0:
        return k, 0.0, v
    r = math.exp(-K_AIR_STEER * _DT)
    drift = _DT * (m * v + (WALK_TARGET - v) *
                   (m - r * (1.0 - r ** m) / (1.0 - r)))
    v_land = v + (WALK_TARGET - v) * (1.0 - r ** m)
    return k, drift, v_land


def integrate(solids, pose, vel, ax, sgn, frames):
    """Forward-simulate `frames` HELD frames plus the released slide, honouring
    the event list. This is the same arithmetic the emitter's claim is built
    from, run forward over the actual frame count, so a leg is admissible only
    when the pose it CLAIMS is the pose this says the game will REACH (the
    architecture rule: no generous hold is trusted until its stop is simulated).
    Returns (arrival pose, exit velocity, last event); the pose is None when the
    leg would walk off the support."""
    axis = ((1 if sgn > 0 else -1) if ax == 'x'
            else (2 if sgn > 0 else -2))
    along = pose[0] if ax == 'x' else pose[2]
    perp = pose[2] if ax == 'x' else pose[0]
    feet = pose[1]
    ev = faces(solids, pose, ax, sgn)
    fa = 1.0 - math.exp(-K_GROUND_ACCEL * _DT)
    fd = math.exp(-K_GROUND_DECEL * _DT)
    v = vel[0] if ax == 'x' else vel[1]
    vp = vel[1] if ax == 'x' else vel[0]
    d = 0.0
    last = 'rest'
    vi = 0
    fell = False                          # one fall per leg, ever
    air = 0                               # in-air frames left (the closed-form
                                          # fall's time, the key still held)
    settle = coast_frames(max(abs(v), 1e-6)) + 2
    for i in range(frames + settle + 200):
        held = i < frames
        if air > 0:
            # in the air: no ground accel/decel, no axis travel (the drift was
            # accounted for closed-form at the fall); the hold clock still runs
            air -= 1
            continue
        if held:
            v += (WALK_TARGET - v) * fa
            vp *= (1.0 - fa)
        else:
            v *= fd
            vp *= fd
            if abs(v) < K_STOP_EPS:
                v = 0.0
            if abs(vp) < K_STOP_EPS:
                vp = 0.0
            if v == 0.0 and vp == 0.0 and i >= frames + settle:
                break
        step = v * _DT
        if vi < len(ev) and d + step >= ev[vi][0]:
            dist, kind, nfeet, _blocker = ev[vi]
            if kind == 'wall':
                d, v, last = dist, 0.0, 'wall'   # pinned; later frames re-pin
                continue
            if kind == 'step':
                pre = v
                d = dist + pre * _DT             # moveAxis flush, then stepUp's
                v = 0.0                          # re-applied tick; no velocity
                feet = nfeet
                last = 'step'
                vi += 1
                continue
            # THE OPEN FALL - (A) the integer-frame ledger (the 11-29 ruling
            # A: ONLY THIS BRANCH - the wall/step kinds above and every other
            # tier's claim are zero-touched). The support runs out; the body
            # keeps its run through the fall; the claim is composed of three
            # phases mirroring the game's tick order:
            # 1. the crossing frame moves in FULL (moveAxis x/z precedes the
            #    y resolve - entity.cpp:448-452): the body ends the frame
            #    delta past the edge at the frame's own v. That frame
            #    quantization is exactly what the v57 substep interpolation
            #    approximated - it is subsumed here (the second-order term is
            #    kept, not fudged: the arithmetic is now the game's own).
            d += step
            if fell:
                last = 'edge'
                break
            pos_e = along + sgn * d
            x_e, z_e = (pos_e, perp) if ax == 'x' else (perp, pos_e)
            lf = land_feet(solids, x_e, z_e, feet, ax)
            ok = lf is not None and 0.5 <= feet - lf <= DROP_MAX
            if ok:
                # 2. the fall = integer Euler ticks: the gravity tick lands in
                #    integrate() BEFORE the y moveAxis (player.cpp:1053), so
                #    tick k (the k-th airborne frame) sinks g*dt^2*k and the
                #    cumulative is g*dt^2*k(k+1)/2; the crossing frame is
                #    tick 1. The airborne frames keep steering at
                #    kAirSteerRate toward the held wish (player.cpp:365,
                #    player.hpp:748); the landing frame's z move completes
                #    before its y landing, so the drift = the air-steer chain
                #    over frames 2..k*. open_fall_ledger is the single source
                #    (the micro claims what the model claims).
                kstar, drift, v_land = open_fall_ledger(feet - lf, v)
                # the LEADING-EDGE sweep of the fall (the body's front face,
                # centre +- HALF on the travel side): from the crossing frame
                # end to the frame-quantized landing - the same true source
                # leg_drop_open scans
                lead0 = pos_e + sgn * HALF
                lead1 = pos_e + sgn * (HALF + drift)
                wf = _wall_face_in(solids, ax, sgn, lead0, lead1, perp,
                                   int(lf), int(feet) + 1)
                if wf is not None:
                    # WALL TRUNCATION (the dropped_open tier): the body clamps
                    # mid-fall and slides the face down to the ground - the
                    # landing IS the flush point (analytic), its level read in
                    # the FLUSH column, not the edge column's
                    pos_n = wf - sgn * HALF
                    x_n, z_n = (pos_n, perp) if ax == 'x' else (perp, pos_n)
                    lf2 = land_feet(solids, x_n, z_n, feet, ax)
                    if lf2 is None or not (0.5 <= feet - lf2 <= DROP_MAX):
                        ok = False
                    else:
                        lf = lf2
                        kstar, drift, v_land = open_fall_ledger(feet - lf, v)
                else:
                    # the drift fixed point: the landing column's level can
                    # differ from the edge column's (a fall onto a lower
                    # bench); the drift is always measured FROM THE CROSSING
                    # FRAME END, and the tick count re-reads with the level
                    pos_n = pos_e
                    for _ in range(8):
                        h = feet - lf
                        if not (0.5 <= h <= DROP_MAX):
                            ok = False
                            break
                        kstar, drift, v_land = open_fall_ledger(h, v)
                        pos_new = pos_e + sgn * drift
                        if abs(pos_new - pos_n) < 1e-9:
                            pos_n = pos_new
                            break
                        pos_n = pos_new
                        x_n, z_n = (pos_n, perp) if ax == 'x' else (perp, pos_n)
                        lf2 = land_feet(solids, x_n, z_n, feet, ax)
                        if lf2 is not None and lf2 != lf:
                            lf = lf2
            if not ok:
                last = 'edge'
                break
            x_l, z_l = (pos_n, perp) if ax == 'x' else (perp, pos_n)
            if not seat_ok(solids, (round(x_l, 3), lf, round(z_l, 3))):
                d, last = dist, 'edge'
                break
            fell = True
            feet = lf
            d += (pos_n - pos_e) * sgn
            # the re-scanned events are in the LANDING pose's frame; the loop
            # measures d from the leg's start - offset them back. faces()
            # wants (x, feet, z): for ax='z' the along/perp pair is (z, x),
            # so the tuple must be rebuilt per axis (a swap there scans the
            # wrong axis on phantom coordinates)
            landed = along + sgn * d
            rescan = ((landed, feet, perp) if ax == 'x' else (perp, feet,
                                                              landed))
            ev = [(ed + d, k, nf, bl)
                  for (ed, k, nf, bl) in faces(solids, rescan, ax, sgn)]
            vi = 0
            # 3. post-landing: the loop resumes at the frame AFTER the
            #    landing (the onGround set by the landing's y clamp restarts
            #    the ground exponential from v_land) and runs the EXISTING
            #    hold/coast bookkeeping - the same source as walk_model, no
            #    second coast. Airborne frames after the crossing = k*-1
            #    (the crossing frame's own tick is already consumed).
            air = kstar - 1
            v = v_land
            last = 'fall'
            continue
        d += step
    if last == 'edge':
        return None, None, 'edge'
    along += sgn * d
    x, z = (along, perp) if ax == 'x' else (perp, along)
    ex, ep = (v, vp) if ax == 'x' else (vp, v)
    return (round(x, 3), feet, round(z, 3)), (ex, ep), last
    """The hold's frames for a leg of `dist`: the cruise bound + a generous
    margin. A clamp absorbs the excess (the arrival cannot overshoot), so the
    length is only a LOWER bound - the whole point of the seat model.
    CLAMP/DROP LEGS ONLY: a leg that ends in free ground must use the precise
    solve plus its full slide (see walk_model)."""
    return int(math.ceil(max(dist, 0.0) / WALK * 60)) + 45


# The game's own ground-slide numbers (player.cpp:740-753, the ENT-7 branch at
# 358-394): released on the ground, v *= exp(-kGroundDecelRate * dt) every frame
# and the velocity is zeroed EXACTLY once |v| < kVelocityStopEps. From the
# 4.3 b/s cruise that is ln(4.3/0.001)/(12/60) = 42 frames, NOT the 9 that
# demo_author's _WALK_COAST sums, and the missing tail integrates to 0.053 m -
# the distance-independent bias the legs carried (hh_legcal 11-28: predicted
# 0.0403 for the 16 frames that elapsed before the pose was read, measured
# 0.037..0.040 over twelve legs, |error| <= 0.003).
K_GROUND_DECEL = 12.0
K_STOP_EPS = 0.001
# The smallest material slide margin any loose axis may take. Not a threshold on
# the walk's error (RESID does that, and a tier can legitimately measure 0.000):
# the leg graph's nodes are defined by which columns the body spans, so a stand
# whose own footprint can flip into a different payload within a centimetre is
# unusable regardless of how good the model is (measured 11-28: a 0.015 m offset
# at a knife-edge node moved the footprint into a wall cell and dead-ended the
# route; a 0.011 m offset did the same at the tower).
SLIDE_MIN = 0.06
# Half the band a leg may be ENTERED at. Not a gate on the walk's error (RESID
# prices that): it is the leg side's crossing test, and its size is the hold
# solve's own loud band (hold_for refuses anything worse than 0.04 m), rounded
# up to 0.05 to cover one frame's travel at the cruise pace.
CLAIM_BAND = 0.05


def coast_frames(v):
    """How many frames the game takes to reach its exact-rest state."""
    v = abs(v)
    if v <= K_STOP_EPS:
        return 0
    return int(math.ceil(math.log(v / K_STOP_EPS) / (K_GROUND_DECEL * _DT)))


def leg_frames(dist):
    """The hold's frames for a leg that ENDS IN A COLLISION: the cruise bound
    plus a generous margin, because the wall writes the rest position and
    absorbs the surplus - the arrival cannot overshoot it, so the length is only
    a LOWER bound (the whole point of the seat model). A leg over free ground
    must instead be solved and forward-simulated (hold_for / integrate): an
    unverified surplus hold there stops wherever the slide happens to end."""
    return int(math.ceil(max(dist, 0.0) / WALK * 60)) + 45


def walk_model(n, vx, vz, axis):
    """The leg's claimed landing: `n` held frames plus the COMPLETE slide to
    rest (the game keeps moving after the release; a leg's pose is only pinned
    when it stops). Same exponential pair the source uses, integrated until the
    velocity is below the epsilon it zeroes at.
    Returns (along delta, perpendicular delta, exit vx, exit vz, coast frames)."""
    s = 1.0 if axis > 0 else -1.0
    fa = 1.0 - math.exp(-K_GROUND_ACCEL * _DT)
    fd = math.exp(-K_GROUND_DECEL * _DT)
    if axis in (1, -1):
        va, vp = vx * s, vz
    else:
        va, vp = vz * s, vx
    da = dp = 0.0
    for _ in range(n):
        va += (WALK_TARGET - va) * fa
        vp *= (1.0 - fa)
        da += va * _DT
        dp += vp * _DT
    k = coast_frames(va * s)
    for _ in range(k):
        va *= fd
        if abs(va) < K_STOP_EPS:
            va = 0.0
        vp *= fd
        if abs(vp) < K_STOP_EPS:
            vp = 0.0
        da += va * _DT
        dp += vp * _DT
    if axis in (1, -1):
        return s * da, dp, s * va, vp, k
    return s * da, dp, vp, s * va, k


# ------------------------------------------------------------- the raycast port
def dda(solids, origin, direction, maxd=REACH):
    """mc::raycastBlock's ddaFirstCell (whole-cell test, the first non-air
    cell AFTER the origin's, the crossed plane's normal pointing back at the
    ray, the `<=` axis order x,y,z). CANDIDATE GENERATION ONLY - the survey
    asks the game."""
    ox, oy, oz = origin
    dx, dy, dz = direction
    x, y, z = math.floor(ox), math.floor(oy), math.floor(oz)
    sx = 1 if dx > 0 else (-1 if dx < 0 else 0)
    sy = 1 if dy > 0 else (-1 if dy < 0 else 0)
    sz = 1 if dz > 0 else (-1 if dz < 0 else 0)
    inf = float('inf')
    tdx = abs(1.0 / dx) if sx else inf
    tdy = abs(1.0 / dy) if sy else inf
    tdz = abs(1.0 / dz) if sz else inf
    tmx = ((x + 1 - ox) / dx) if sx > 0 else ((x - ox) / dx) if sx < 0 else inf
    tmy = ((y + 1 - oy) / dy) if sy > 0 else ((y - oy) / dy) if sy < 0 else inf
    tmz = ((z + 1 - oz) / dz) if sz > 0 else ((z - oz) / dz) if sz < 0 else inf
    t = 0.0
    for _ in range(4096):
        if tmx <= tmy and tmx <= tmz:
            x += sx; t = tmx; tmx += tdx; axis = 0
        elif tmy <= tmz:
            y += sy; t = tmy; tmy += tdy; axis = 1
        else:
            z += sz; t = tmz; tmz += tdz; axis = 2
        if t > maxd:
            return None
        if (x, y, z) in solids:
            n = [0.0, 0.0, 0.0]
            n[axis] = -1.0 if [dx, dy, dz][axis] > 0 else 1.0
            return (x, y, z), tuple(n), t
    return None


FACE_N = {'+X': (1, 0, 0), '-X': (-1, 0, 0), '+Y': (0, 1, 0),
          '-Y': (0, -1, 0), '+Z': (0, 0, 1), '-Z': (0, 0, -1)}


def face_samples(C, name, n_grid=5):
    """The points strictly inside the face SHARED by C and its support
    S = C - n: the plane is C's boundary on the -n side (n=+X -> x=cx), the
    two in-plane coordinates over the cell's span inset by MARGIN (never an
    edge, never a corner - the ties have no defined winner)."""
    n = FACE_N[name]
    ax = 0 if n[0] else (1 if n[1] else 2)
    sgn = [v for v in n if v][0]
    base = [float(C[0]), float(C[1]), float(C[2])]
    step = (1.0 - 2.0 * MARGIN) / (n_grid - 1) if n_grid > 1 else 0.0
    others = [a for a in (0, 1, 2) if a != ax]
    out = []
    for i in range(n_grid):
        for j in range(n_grid):
            p = [base[0] + 0.5, base[1] + 0.5, base[2] + 0.5]
            p[ax] = base[ax] if sgn > 0 else base[ax] + 1.0
            p[others[0]] = base[others[0]] + MARGIN + i * step
            p[others[1]] = base[others[1]] + MARGIN + j * step
            out.append((round(p[0], 4), round(p[1], 4), round(p[2], 4)))
    return out


def aim_angles(eye, pt):
    """The game's look convention (yaw 0 = -Z, + = left; pitch + = up), the
    same atan2 pair demo_author's look_* emits -> the angles are directly
    emissible as mouse deltas."""
    dx, dy, dz = pt[0] - eye[0], pt[1] - eye[1], pt[2] - eye[2]
    L = math.sqrt(dx * dx + dy * dy + dz * dz)
    yaw = math.atan2(-dx, -dz)
    pitch = math.atan2(dy, math.hypot(dx, dz))
    return yaw, max(-1.5, min(1.5, pitch)), (dx / L, dy / L, dz / L), L


def body_overlap(C, seat):
    """canPlaceAt's player test (the strict per-axis overlap): a target that
    touches the body is REFUSED SILENTLY - the rejection class that ate
    hours, now a hard filter."""
    px, feet, pz = seat[0], seat[1], seat[2]
    cx, cy, cz = C
    return (px - HALF < cx + 1 and px + HALF > cx and
            feet < cy + 1 and feet + 1.8 > cy and
            pz - HALF < cz + 1 and pz + HALF > cz)


def seat_ok(solids, seat):
    """Can the body stand here? Free at feet and head, some support under it -
    and INSIDE the modelled platform: the committed scene is a 12x13 patch of
    a generated world, so past its rim the game still has ground the model has
    never seen (the probe's 8 m / y=49 class). A stand whose body overhangs the
    rim is therefore not a stand the router may claim."""
    px, feet, pz = seat[0], seat[1], seat[2]
    if not in_platform(px, pz):
        return False
    cells = [(c, int(feet), d) for c in cols(px) for d in cols(pz)]
    for c in cells:
        if c in solids or (c[0], c[1] + 1, c[2]) in solids:
            return False
    return any((c[0], int(feet) - 1, c[2]) in solids for c in cells)


# The smallest overlap a stand may keep with a column that BLOCKS it (the
# user's ruling, 11-28). Not a fitted threshold, not a gate on the walk's error:
# a FLOOR under the numerics. A blocking column overlapped by 0.016 (the 0.716
# line: the body crossed the face of x=1 by sixteen millimetres) is blocked or
# not by an epsilon comparison, so whether a route exists at all hangs on a 1e-6
# tie-break - the "one ledger edit away from flying apart" class this project
# refuses. 0.05 sits one notch BELOW one tick's travel at the demo pace
# (K_TICK_TRAVEL = 0.0717), i.e. under the smallest displacement the physics can
# express, so no legal stand is decided by sub-tick arithmetic.
RAZOR_MIN_OVERLAP = 0.05
# The same floor the aim gate uses (hh_build.BELT_SANITY): the finest rung the
# belt/margin ladders can express, i.e. "no measurable margin at all".
BELT_FLOOR = 0.01


def razor_depth(solids, seat):
    """How deep the stand PENETRATES a blocking column below the epsilon
    floor - the one collision state a stand must not hold: a STRICT overlap
    in (0, RAZOR_MIN_OVERLAP). Returns that worst depth, or 0.0 when there is
    no sub-floor penetration (LEGAL).

    PINNED EXAMPLES (both measured in this world, the 11-29 ruling):
      0.716-CLASS (penetrated): the body crossed the face of x=1 by 0.016 m -
      sixteen millimetres INTO the column: blocked or not is decided by an
      epsilon comparison, so a ledger edit moves the whole route. Returns
      0.016 -> the seat is refused.
      6.7-CLASS (flush): a drop-clamp's analytic landing sits with the body's
      face EXACTLY on the cell's face (strict overlap 0.0): the game WROTE
      that coordinate (residual 0.0000) - the safest family there is, the
      sliver line (6.7,54,*) every descent in this house lands on. Returns
      0.0 -> LEGAL. The pre-ruling definition scored flush 0.0 and the filter
      read `0.0 < 0.05` = banned - which sealed that line and disconnected
      746 legal ring seats from the builder.
    A merely TOUCHED column (overlap 0) is not penetrated; a column overlapped
    by >= 0.05 is MATERIAL (the corridor is decided by centimetres, not by an
    epsilon) and is not penalised. As before, only the feet+1 / feet+2 rows
    count (the support row under the feet is solid by definition on any stand).
    WHY THE FLOOR IS 0.05 (the user's ruling, 11-28): one notch BELOW one
    tick's travel at the demo pace (K_TICK_TRAVEL = 0.0717) - a floor under
    the numerics, not a fitted threshold; no measured tier enters it."""
    worst = 0.0
    for ax in ('x', 'z'):
        along = _along(seat, ax)
        perp = seat[2 if ax == 'x' else 0]
        lo, hi = along - HALF, along + HALF

        def blocks(c):
            # the rows a moveAxis scan on this axis tests: the feet row and the
            # head row (seat[1] + 1 and + 2, the 1.8-tall AABB). The support row
            # under the feet is SOLID BY DEFINITION on any stand and must not
            # count, or every legal stand would read as razor-thin.
            for pc in cols(perp):
                cx, cz = (c, pc) if ax == 'x' else (pc, c)
                for dy in (1, 2):
                    if (cx, int(seat[1]) + dy, cz) in solids:
                        return True
            return False

        for c in range(int(math.floor(lo)) - 1, int(math.floor(hi)) + 2):
            if not blocks(c):
                continue
            d = min(hi, c + 1.0) - max(lo, float(c))     # strict overlap width
            if 0 < d < RAZOR_MIN_OVERLAP:
                worst = d if worst == 0.0 else min(worst, d)
    return worst


def seat_lattice(solids, feet_levels=(54.0, 55.0, 56.0, 57.0, 58.0),
                 xr=range(-1, 12), zr=range(-12, 3), boundary=True):
    """The standable lattice, three families by DESCENDING exactness: the
    cell CENTRE (the rule's seat), the single-axis FLUSH point (one axis
    collision-exact), the CORNER (both axes flush = analytic regardless of
    every hold's length). `boundary` selects the offset family: False = the
    nine legacy points (centre + flush + corner, the v37-era 1404-node
    lattice the 42-beat baseline compiled on), True = the family extended
    with the cell-face lines (centre +- HALF) and the half-cell points
    (centre +- 0.5) - the 11-28 widening, 1404 -> 6960, whose routes the
    out-edge launch gate qualifies (a widened vocabulary is a GENERATION
    change; every node still runs the razor floor, the slide/belt tiers and
    leg_plan's forward simulation)."""
    fam = ((-FLUSH, 0.0, FLUSH) if not boundary
           else (-FLUSH, -0.5, -HALF, 0.0, HALF, 0.5, FLUSH))
    out = []
    for feet in feet_levels:
        for cx in xr:
            for cz in zr:
                base = (cx + 0.5, feet, cz + 0.5)
                for dx in fam:
                    for dz in fam:
                        s = (round(base[0] + dx, 3), feet, round(base[2] + dz, 3))
                        if seat_ok(solids, s):
                            out.append(s)
    return out


def flush_side(solids, seat, ax, sgn):
    """Is the body at `seat` FLUSH against a wall face on this side? The cell
    beyond the leading edge must be solid at BOTH body levels (a 1-tall riser
    is a stepUp, not a rest)."""
    along = seat[0] if ax == 'x' else seat[2]
    perp = seat[2] if ax == 'x' else seat[0]
    c = int(math.floor(along + sgn * HALF + sgn * 1e-6))
    for pc in cols_dir(perp, sgn):
        c1 = (c, int(seat[1]), pc) if ax == 'x' else (pc, int(seat[1]), c)
        c2 = (c, int(seat[1]) + 1, pc) if ax == 'x' else (pc, int(seat[1]) + 1, c)
        if c1 not in solids or c2 not in solids:
            return False
    return True


def seat_exactness(solids, seat):
    """GEOMETRIC exactness: the number of axes with a real wall face to press
    against (the numeric 0.3/0.7 test admitted seats with nothing beside
    them - unreachable seats the router then silently failed to reach)."""
    return sum(1 for ax in ('x', 'z')
               if flush_side(solids, seat, ax, 1) or
               flush_side(solids, seat, ax, -1))


def exact_seats(solids, **kw):
    """The seats a press-leg can land on EXACTLY on BOTH axes: the plan's
    stands. Every aim compiled from one of these uses the pose the game will
    actually be in."""
    return [s for s in seat_lattice(solids, **kw)
            if seat_exactness(solids, s) == 2]


# ------------------------------------------------------------ the seat router
def leg_to(solids, cur, ax, sgn):
    """One press-leg from the exact seat `cur` along (ax, sgn). Returns the
    leg's record when the walk ENDS IN A CLAMP (the arrival is then analytic
    and the invariant "the last two legs clamped both axes" holds), else
    None (a free run or a walk off the support = never a terminal leg)."""
    kind, along, perp, feet, blocker, climbs = press(solids, cur[0], cur[2],
                                                     cur[1], ax, sgn)
    if kind != 'clamp' or not climbs_ok(solids, climbs, cur[1], feet):
        return None
    x, z = (along, perp) if ax == 'x' else (perp, along)
    if abs(x - cur[0]) < 1e-6 and abs(z - cur[2]) < 1e-6:
        return None                      # no movement (already flush)
    if seat_exactness(solids, (x, feet, z)) != 2:
        return None                      # one axis stayed unclamped
    return {'ax': ax, 'sgn': sgn, 'seat': (x, feet, z), 'dist': abs(along -
            (cur[0] if ax == 'x' else cur[2])), 'climbs': climbs,
            'blocker': blocker}


def climbs_ok(solids, climbs, feet_from, feet_to):
    """A leg may lift at most one level per climb event and never more than
    two levels in total (the game's stepUp is one riser at a time)."""
    if feet_to < feet_from - 0.01:
        return False
    return feet_to - feet_from <= 2.01


def clamp_from(solids, cur, ax, want, tol=1e-6):
    """The press leg along `ax` that lands EXACTLY on `want` (either
    direction), or None."""
    for sgn in (1, -1):
        kind, along, perp, feet, blocker, climbs = press(solids, cur[0],
                                                         cur[2], cur[1], ax, sgn)
        if kind == 'clamp' and abs(along - want) <= tol:
            x, z = (along, perp) if ax == 'x' else (perp, along)
            return {'ax': ax, 'sgn': sgn, 'kind': 'clamp',
                    'seat': (x, feet, z), 'dist': abs(along - cur[0 if ax == 'x' else 2]),
                    'climbs': climbs, 'blocker': blocker}
    return None


def transit_leg(solids, cur, ax, want, tol=0.12):
    """A coarse leg along `ax` to `want`, allowed only when the walk gets
    there BEFORE anything clamps it or the support runs out. Transit legs
    exist to reach a clamp's line; their own residual is covered by the aim's
    certified belt (never by hoping the odometry is right)."""
    sgn = 1 if want >= cur[0 if ax == 'x' else 2] else -1
    cur_along = cur[0] if ax == 'x' else cur[2]
    dist = abs(want - cur_along)
    if dist < 0.06:
        return None
    kind, along, perp, feet, blocker, climbs = press(solids, cur[0], cur[2],
                                                     cur[1], ax, sgn,
                                                     limit=dist + tol)
    travelled = abs(along - cur_along)
    if kind in ('clamp', 'edge') and travelled < dist - tol:
        return None                      # the obstacle is BEFORE the target
    x, z = (want, cur[2]) if ax == 'x' else (cur[0], want)
    if not seat_ok(solids, (x, feet, z)):
        return None
    return {'ax': ax, 'sgn': sgn, 'kind': 'transit', 'seat': (x, feet, z),
            'dist': dist, 'climbs': climbs, 'blocker': None}


# ------------------------------------------------- the seat router (v14 graph)
#
# The router searches a GRAPH whose nodes are the standable lattice points and
# whose edges are the three kinds of leg the physics actually offers:
#
#   clamp    walk until a wall stops the body  -> the arrival is ANALYTIC
#            (`position = face -+ half`), the hold's length is irrelevant
#   transit  walk to a coordinate nothing blocks on the way -> odometry: the
#            hold is the precise inertia solve and the residual is covered by
#            the beat's certified belt (never by hoping the model is right)
#   drop     walk off the support's edge, fall, land on the column's support
#            top + 1, and be RE-FIXED on the same axis by the next clamp (a
#            fall carries ~0.3-1.1 m of drift, so a drop may never be the leg
#            that fixes a coordinate - the rule that killed v13)
#
# Level changes are legs too: `press` reports a 1-tall riser as a stepUp, so a
# climb rides inside the clamp/transit edge and a descent is its own edge.

TRANSIT_STEP = 4.0        # how far a transit edge may reach along its axis (a
                          # long straight hop beats a chain: one model draw,
                          # one turn, and the belt covers the residual either
                          # way)
TRANSIT_MIN = 0.55        # and how near: the walk's 0.39-m floor (measured)
                          # plus the drift a previous leg's residual carries
DROP_MAX = 3.0            # the deepest safe fall: the game damages ABOVE its
G_GRAV = 32.0             # the game's gravity (player.cpp) - the drop band's
K_AIR_STEER = 2.0         # kAirSteerRate (player.hpp:748) - the per-frame steer
                          # toward the held wish while airborne (player.cpp:365)
                          # own constant, now shared with integrate's fall
DROP_OPEN_CLAMP_MAX = 3.0 # the 11-29 ruling (dropped_open): the post-landing
                          # same-axis clamp must be at most this far; beyond
                          # it the drift is too far to pin, the leg is refused
                          # fall_damage_offset (3.0f, the gate is strict), so a
                          # 3.0-block step down costs no health (player.cpp:499)
COST_CLAMP = 0.30         # a per-leg price: analytic legs are the cheap ones
COST_TRANSIT = 0.65
COST_DROP = 1.20
LIFT_COST = 2.0           # per level climbed or descended


def _along(p, ax):
    return p[0] if ax == 'x' else p[2]


def _at(p, ax, val, feet=None):
    x, z = (val, p[2]) if ax == 'x' else (p[0], val)
    return (round(x, 3), p[1] if feet is None else feet, round(z, 3))


def leg_clamp(solids, cur, ax, sgn, limit=12.0):
    """The analytic leg along (ax, sgn): press until a wall clamps the body.
    The arrival needs no precision from the hold - that is the whole seat
    model (measured residual 1.4e-5 m)."""
    kind, along, perp, feet, blocker, climbs = press(solids, cur[0], cur[2],
                                                     cur[1], ax, sgn,
                                                     limit=limit)
    if kind != 'clamp' or not climbs_ok(solids, climbs, cur[1], feet):
        return None
    seat = _at(cur, ax, round(along, 3), feet)
    if seat == cur or not seat_ok(solids, seat):
        return None
    return {'ax': ax, 'sgn': sgn, 'kind': 'clamp', 'seat': seat,
            'dist': round(abs(along - _along(cur, ax)), 4), 'climbs': climbs,
            'blocker': blocker}


def land_feet(solids, x, z, from_feet, ax):
    """The feet a body falling at (x, z) comes to rest on: the column's
    support top + 1, straight down from `from_feet` (the game's landing).
    support() already enumerates every column the 0.6-wide body spans, so ONE
    call is the correct test - but its first two arguments are
    (WALK-AXIS coordinate, other coordinate): for ax='z' the x and z must be
    SWAPPED before the call. A call that keeps (x, z) under ax='z' asks about
    a transposed column (z read as x) and answers 'nothing under the feet'
    everywhere in this world (latent since the tier was born; found 11-29
    when the dropped_open roof-top -> courtyard fall needed it)."""
    if ax == 'z':
        x, z = z, x
    for f in range(int(from_feet), int(from_feet) - 9, -1):
        if support(solids, x, z, float(f), ax):
            return float(f)
    return None


def in_platform(x, z):
    """Every column the body spans, on the committed scene's platform? Outside
    that box the REAL generated world carries on BELOW the modelled floor (the
    model's platform is a box, the game's is a terrain), so a landing there is
    a hole in the map, not a stand - the probe's y=49, drift 8 m beat class."""
    return (all(PLAT_X[0] <= c <= PLAT_X[1] - 1 for c in cols(x)) and
            all(PLAT_Z[0] <= c <= PLAT_Z[1] - 1 for c in cols(z)))


def drop_check(solids, cur, ax, sgn):
    """Returns (leg_or_None, why). The `why` is the face the beat report
    prints when a route does not exist: a silent None is how v13 lost hours."""
    kind, along, perp, feet, blocker, climbs = press(solids, cur[0], cur[2],
                                                     cur[1], ax, sgn)
    if kind != 'edge':
        return None, 'not-an-edge(%s)' % kind
    if not climbs_ok(solids, climbs, cur[1], feet):
        return None, 'bad-climb-count'
    if abs(feet - cur[1]) > 0.01:
        return None, 'climbed-then-fell'
    # The drift a fall carries is not a guess: the feet touch after
    # t = sqrt(2h/g) at the game's g = 32 and the body keeps the run's
    # 4.3 b/s, so h = 1/2/3 blocks drift 1.08/1.52/1.86 m. The band probes the
    # edge's flush side and that far end: generous by a rounding, not by a
    # factor of three (a 5 m probe rejected every legal descent in a 12x13
    # world - a blind spot dressed up as a safety margin).
    def probe(off):
        a = along + sgn * off
        x, z = (a, perp) if ax == 'x' else (perp, a)
        if not in_platform(x, z):
            return None, 'landing-off-platform at d=%.1f' % off
        lf = land_feet(solids, x, z, feet, ax)
        if lf is None:
            return None, 'landing-unsupported at d=%.1f' % off
        if feet - lf > DROP_MAX:
            return None, 'drop of %.0f levels (max %.0f)' % (feet - lf, DROP_MAX)
        if feet - lf < 0.5:
            return None, 'no drop at all at d=%.1f' % off
        if not seat_ok(solids, (round(x, 3), lf, round(z, 3))):
            return None, 'body does not fit at the landing d=%.1f' % off
        return (x, lf, z), 'ok'
    ends = []
    for off in (0.3,):
        e, why = probe(off)
        if e is None:
            return None, why
        ends.append(e)
    for off in (4.3 * math.sqrt(2.0 * (feet - ends[0][1]) / 32.0) + 0.3,):
        e, why = probe(off)
        if e is None:
            return None, why
        ends.append(e)
    if any(e[1] != ends[0][1] for e in ends):
        return None, 'the drift band straddles two levels'
    cl = [leg_clamp(solids, (round(e[0], 3), e[1], round(e[2], 3)), ax, sgn)
          for e in ends]
    if any(c is None for c in cl):
        return None, 'no clamp after the landing (the drift would fix the axis)'
    if any(c['seat'] != cl[0]['seat'] for c in cl):
        return None, 'the band clamps to different arrivals'
    seat = cl[0]['seat']
    return {'ax': ax, 'sgn': sgn, 'kind': 'drop', 'seat': seat,
            'dist': round(abs(seat[0 if ax == 'x' else 2] - _along(cur, ax)),
                          4), 'climbs': [], 'blocker': None,
            'edge': (round(along, 3), feet, round(perp, 3))}, 'ok'


def leg_drop(solids, cur, ax, sgn):
    """Step off the support's edge, land LOWER inside the platform, and be
    re-fixed by the corridor's next clamp ON THE SAME AXIS (a fall carries
    0.3-1.9 m of drift, so a drop may never be the leg that fixes a
    coordinate); see drop_check for the face of every rejection."""
    return drop_check(solids, cur, ax, sgn)[0]


def _wall_face_in(solids, ax, sgn, lead0, lead1, perp, r0, r1):
    """The first same-axis wall face the body's LEADING edge (its centre +-
    HALF on the travel side) passes through from `lead0` to `lead1` (in
    passage order) that holds a solid at any row r0..r1 (the rows the body
    passes through the fall): the mid-fall clamp of the dropped_open tier.
    For sgn > 0 the face at v = c belongs to column c (the cell's up-side
    face); for sgn < 0 the face at v = c belongs to column c - 1 (the cell's
    down-side face). None when the whole sweep is open."""
    if sgn > 0:
        fs = range(int(math.floor(lead0)) + 1, int(math.floor(lead1)) + 1)
        col_of = lambda f: int(f)
    else:
        fs = range(int(math.ceil(lead0)) - 1, int(math.ceil(lead1)) - 1, -1)
        col_of = lambda f: int(f) - 1
    for f in fs:
        c = col_of(f)
        for pc in cols(perp):
            cx, cz = (c, pc) if ax == 'x' else (pc, c)
            if any((cx, r, cz) in solids for r in range(r0, r1 + 1)):
                return float(f)
    return None


def leg_drop_open(solids, cur, ax, sgn):
    """THE OPEN DROP (the 11-29 dropped_open tier): step off the support and
    fall; the same-axis wall may sit INSIDE the drift range (it clamps the
    body mid-fall - the roof-top -> courtyard shape, wall offset 2.0 < drift
    2.16 - and the landing IS the flush clamp point) or beyond it (open
    landing, then a same-axis clamp at most DROP_OPEN_CLAMP_MAX past the
    band). In both forms the CLAIM is a wall-pinned point and the landing's
    free coordinate never enters a gate. The tier's residual measures the
    claim arrival only (micro 11-29, tools/hh_dropopen.py, n=4).

    The band is the dropped tier's own drift formula (0.3 .. 0.3 + v*sqrt
    (2h/g) at the WALK cruise; the rest-start lands shorter - the band
    conservely covers it, micro-confirmed), truncated at the wall face when
    the wall is inside it. EVERY grid position of the surviving band must be
    in-platform, on ONE landing level, and seat_ok (three-row payload, head
    clear). One fall per leg (integrate's `fell` flag)."""
    kind, along, perp, feet, _bl, climbs = press(solids, cur[0], cur[2],
                                                 cur[1], ax, sgn)
    if kind != 'edge' or climbs:
        return None
    off0 = 0.3
    a = along + sgn * off0
    x0, z0 = (a, perp) if ax == 'x' else (perp, a)
    lf = land_feet(solids, x0, z0, feet, ax)
    if lf is None or not (0.5 <= feet - lf <= DROP_MAX):
        return None
    drift = WALK * math.sqrt(2.0 * (feet - lf) / G_GRAV)
    b = along + sgn * (off0 + drift)
    # the leading-edge sweep of the fall: the edge position (centre at the
    # support's end) to the full-drift landing - the same true source
    # integrate's fall branch scans
    lead0 = along + sgn * HALF
    lead1 = along + sgn * (HALF + drift)
    wall_face = _wall_face_in(solids, ax, sgn, lead0, lead1, perp, int(lf),
                              int(feet) + 1)
    if wall_face is not None:
        p = wall_face - sgn * HALF
        x, z = (p, perp) if ax == 'x' else (perp, p)
        if not in_platform(x, z):
            return None
        if not seat_ok(solids, (round(x, 3), lf, round(z, 3))):
            return None
        # the wall must hold the body AT REST (feet or head row), not only
        # mid-air - and it must be a WALL at the landing level, faces's own
        # classification: BOTH the feet row and the head row solid. A 1-tall
        # block (the scene's crafting table) is a STEP, and the post-landing
        # re-scan lifts the body onto it, off the claimed flush (the beat-79
        # specimen: the z+ ring-top drop "clamped" on the table, stepped up,
        # and left the claim).
        c = int(wall_face) if sgn > 0 else int(wall_face) - 1
        held = False
        for pc in cols(perp):
            cx, cz = (c, pc) if ax == 'x' else (pc, c)
            if (cx, int(lf), cz) in solids and (cx, int(lf) + 1, cz) in solids:
                held = True
        if not held:
            return None
        return {'ax': ax, 'sgn': sgn, 'kind': 'drop_open',
                'seat': _at(cur, ax, round(p, 3), lf),
                'dist': abs(p - _along(cur, ax)), 'climbs': [], 'blocker': None,
                'edge': (round(along, 3), feet, round(perp, 3))}
    # OPEN: no wall in the drift range - the whole band must be standable,
    # then the next same-axis clamp (from BOTH band ends, one claim) pins it
    lo, hi = min(a, b), max(a, b)
    offs = {off0, off0 + drift}
    for k in range(int(math.floor(lo - HALF)) + 1, int(math.ceil(hi + HALF)) + 1):
        for p in (k - HALF, k + HALF):
            if lo - 1e-9 <= p <= hi + 1e-9:
                offs.add(abs(p - along))
    for off in sorted(offs):
        p = along + sgn * off
        x, z = (p, perp) if ax == 'x' else (perp, p)
        if not in_platform(x, z):
            return None
        if land_feet(solids, x, z, feet, ax) != lf:
            return None                     # the band straddles two levels
        if not seat_ok(solids, (round(x, 3), lf, round(z, 3))):
            return None
    clamps = []
    for p in (a, b):
        x, z = (p, perp) if ax == 'x' else (perp, p)
        c = leg_clamp(solids, (round(x, 3), lf, round(z, 3)), ax, sgn)
        if c is None or c['dist'] > DROP_OPEN_CLAMP_MAX:
            return None
        clamps.append(c)
    if clamps[0]['seat'] != clamps[1]['seat']:
        return None                         # the band must pin ONE claim
    return {'ax': ax, 'sgn': sgn, 'kind': 'drop_open', 'seat': clamps[0]['seat'],
            'dist': abs(clamps[0]['seat'][0 if ax == 'x' else 2]
                       - cur[0 if ax == 'x' else 2]),
            'climbs': [], 'blocker': None,
            'edge': (round(along, 3), feet, round(perp, 3))}


# the single-slot node index for leg_drop_open_land's (level, perp) lookup
# (v60): None until the first world builds it; replaced whenever `nodes`'
# identity changes (a new world's reach_region_data returns a new set).
_DOL_NODE_INDEX = None


def leg_drop_open_land(solids, cur, ax, sgn, nodes, max_post=30):
    """THE OPEN-LAND DROP (the 11-29 dropped_open_land tier, the D2 south
    descent): step off the support and land OPEN - no same-axis wall anywhere
    in the fall (a wall makes it leg_drop_open's wall-pinned tier instead,
    whose claim is the analytic flush point). The body keeps the run through
    the fall and coasts to a REST on the lower level: the claim is the rest
    itself, unpinned - the odometry family, the worst tier (RESID 0.0122,
    n=4, tools/hh_dropopen_land.py, the D2 south drop, the finished-roof
    world).

    The (A) integer-frame ledger (open_fall_ledger - the game's tick order:
    the crossing frame moves in full, the Euler fall with the gravity tick
    before the move and the per-frame air-steer) makes the landing exact; the
    post-landing rest grid = walk_model from the landing velocity (the same
    source integrate resumes with: the held frames' ground exponential, then
    the complete slide to the game's exact-rest epsilon). One edge per ground
    seat node the rest grid reaches within CLAIM_BAND - the leg_plan
    re-solves and forward-sims the actual hold (the graph only prunes).
    Returns the list (the only multi-edge leg - adjacent appends them all)."""
    kind, along, perp, feet, _bl, climbs = press(solids, cur[0], cur[2],
                                                 cur[1], ax, sgn)
    if kind != 'edge' or climbs:
        return []
    cur_along = _along(cur, ax)
    d_edge = (along - cur_along) * sgn
    if d_edge < 0.2:
        return []
    # the crossing frame: the integer walk from rest - the frame whose FULL
    # move first carries the body past the edge (entity.cpp:448-452: the z
    # move precedes the y resolve)
    fa = 1.0 - math.exp(-K_GROUND_ACCEL * _DT)
    v = 0.0
    d = 0.0
    while d < d_edge:
        v += (WALK_TARGET - v) * fa
        d += v * _DT
    pos_e = cur_along + sgn * d               # the crossing frame end
    x_e, z_e = (pos_e, perp) if ax == 'x' else (perp, pos_e)
    lf = land_feet(solids, x_e, z_e, feet, ax)
    if lf is None or not (0.5 <= feet - lf <= DROP_MAX):
        return []
    # (v60 index fix, ONE place, zero semantic change): the full
    # `for q in nodes` scan made adjacent() O(nodes^2) (~2e8 iters). The DOL
    # body keeps `perp` invariant and lands on level `lf`, so ONLY nodes
    # with (level, perp) == (lf, perp) can ever match. Index the node set
    # ONCE per world (a single-slot memo on the set's IDENTITY - every
    # leg_drop_open_land call within a world shares the same `nodes`
    # object) and look up the bucket. The candidate set is the same
    # membership test in the same iteration order, so the emitted edges are
    # byte-identical to the scan (the smoke must match v59 bit-for-bit).
    # (v61 early-out, same spot, same proof): the bucket lookup precedes the
    # 31x walk_model rest grid - without it the grid ran on EVERY
    # press=='edge' direction (the platform is 12x13 m < the 2x12 m press
    # limit, so ~25k directions per world x ~22k grid ops = ~36 s/world on
    # top of the v53 baseline 7-9 s). No bucket = no edge, whatever the
    # grid says.
    global _DOL_NODE_INDEX
    if _DOL_NODE_INDEX is None or _DOL_NODE_INDEX[0] is not nodes:
        idx = {}
        for q in nodes:
            # two views: for ax='x' the perp is z (q[2]); for ax='z' it is
            # x (q[0])
            idx.setdefault((q[1], 'x', q[2]), []).append(q)
            idx.setdefault((q[1], 'z', q[0]), []).append(q)
        _DOL_NODE_INDEX = (nodes, idx)
    _idx_nodes, node_idx = _DOL_NODE_INDEX
    bucket = node_idx.get((lf, ax, perp))
    if not bucket:
        return []
    kstar, drift, v_land = open_fall_ledger(feet - lf, v)
    # a wall in the fall is the dropped_open tier's territory (wall-pinned
    # claim) - this leg is the OPEN form only
    if _wall_face_in(solids, ax, sgn, pos_e + sgn * HALF,
                     pos_e + sgn * (HALF + drift), perp, int(lf),
                     int(feet) + 1) is not None:
        return []
    land_along = pos_e + sgn * drift
    x_l, z_l = (land_along, perp) if ax == 'x' else (perp, land_along)
    if not in_platform(x_l, z_l):
        return []
    if not seat_ok(solids, (round(x_l, 3), lf, round(z_l, 3))):
        return []
    # the post-landing rest grid (walk_model from the landing velocity)
    axis = (1 if sgn > 0 else -1) if ax == 'x' else (2 if sgn > 0 else -2)
    vx = (sgn * v_land) if ax == 'x' else 0.0
    vz = (sgn * v_land) if ax == 'z' else 0.0
    rests = []
    for n_post in range(0, max_post + 1):
        da, _dp, _va, _vp, _k = walk_model(n_post, vx, vz, axis)
        rests.append(land_along + da)
    lo, hi = rests[0] - CLAIM_BAND, rests[-1] + CLAIM_BAND
    out = []
    for q in bucket:
        q_along = _along(q, ax)
        if not (lo <= q_along <= hi):
            continue
        best = min(abs(r - q_along) for r in rests)
        if best <= CLAIM_BAND:
            out.append({'ax': ax, 'sgn': sgn, 'kind': 'drop_open_land',
                        'seat': q, 'dist': abs(q_along - cur_along),
                        'climbs': [], 'blocker': None,
                        'edge': (round(along, 3), feet, round(perp, 3))})
    return out


def start_diag(solids, start):
    """Why a stand has no way out: one line per direction, with the press's own
    verdict and, for a step-down, the drop check's reason."""
    out = []
    for ax in ('x', 'z'):
        for sgn in (1, -1):
            kind, along, perp, feet, blocker, climbs = press(solids, start[0],
                                                             start[2], start[1],
                                                             ax, sgn)
            if kind == 'clamp':
                leg = leg_clamp(solids, start, ax, sgn)
                out.append('%s%s: clamp at %.2f%s' % (ax, '+' if sgn > 0 else '-',
                                                      along,
                                                      '' if leg else ' (REJECTED: '
                                                      'not a standable node)'))
            elif kind == 'edge':
                _leg, why = drop_check(solids, start, ax, sgn)
                out.append('%s%s: edge at %.2f (feet %.0f) -> drop %s'
                           % (ax, '+' if sgn > 0 else '-', along, feet, why))
            else:
                out.append('%s%s: %s to %.2f (no collision inside the limit)'
                           % (ax, '+' if sgn > 0 else '-', kind, along))
    return out


def column_margin(seat):
    """The distance from the nearest of the body's two AABB edges to a cell
    PLANE, per axis: 0.2 at a cell CENTRE, 0.0 at a FLUSH point (the lattice's
    +/-0.2 offsets put an edge exactly ON a boundary - which is precisely why a
    clamp can write those coordinates and nothing else can).

    A stand reached by an UNCLAMPED leg may be a few cm off, and at a flush
    point even 0.19 m silently changes which columns the body spans: the
    corridor, the clamp and a drop's landing all switch. Measured (the hh_micro
    probe): the model's drop ended at x=6.70 (the body over one column), the
    game walked to x=9.92 (its straddling body kept the wall-top's support two
    blocks longer). So a loose axis may only end on a seat with margin."""
    out = []
    for v in (seat[0], seat[2]):
        lo, hi = v - HALF, v + HALF
        d = min(abs(t - round(t)) for t in (lo, hi))
        out.append(round(d, 4))
    return out                           # [the x axis's, the z axis's]


def slide_margin(solids, seat, ax, ladder=(0.06, 0.12, 0.20, 0.35, 0.60)):
    """How far the body may slide on `ax` before the WORLD it stands in
    changes - measured materially, and at the EXACT distance, not at sampled
    offsets.

    The footprint's COLLISION PAYLOAD is all the game ever consumes: is any
    spanned cell solid at the feet row (the overlap and canPlaceAt test), at
    the head row, and is there support at the row below (onGround) or two below
    (a neighbour whose top is one higher would step the body up). Crossing into
    an air column with the same payload is not a change in the world, and the
    first version of this gate compared the SET OF COLUMN NUMBERS - which
    scored the open platform's middle at 0.20 and any step into a neighbour at
    0.00, banning beat 1 of the build for a slide that changes nothing.

    The sampling version that replaced it was still blind in a way that cost
    beat 34 (11-28): it only probed v±0.06..., so a stand whose span boundary
    sits exactly ON a grid line - x=4.7 spans columns 4..5 with the edge of 5
    at +0.0 - read as a luxurious 0.60 while a 0.015 m slide really did change
    which cells the game tests (and a wall appeared out of nowhere). Now the
    distance to the nearest span-changing grid line is computed exactly and
    then the payload is compared, so 0.60 still means "at least".
    Returns the largest ladder step at or below that distance."""
    v = _along(seat, ax)
    perp = seat[2] if ax == 'x' else seat[0]
    f = int(seat[1])

    def payload(cs):
        os_ = cols(perp)          # strict overlap, the game's own footprint
        cells = [((c, o) if ax == 'x' else (o, c)) for c in cs for o in os_]
        return tuple(any((cx, f + dy, cz) in solids for cx, cz in cells)
                     for dy in (0, 1, -1, -2))
    lo, hi = v - HALF, v + HALF
    base = payload(cols(v))

    def dist(side):
        d = 0.61
        k = math.ceil((lo if side > 0 else -hi) - 1e-9)
        for _ in range(6):                    # only the first crossing matters
            g = k if side > 0 else -k         # the grid line being crossed
            past = (g - (hi if side > 0 else lo)) * side
            if past >= d:
                break
            # the payload JUST PAST the line, not ON it: the game's overlap
            # test is a strict inequality, so a span that merely touches a
            # cell's face does not include it - evaluating cols() at the exact
            # line would read a change where there is none (and vice versa)
            if payload(cols(v + side * (past + 1e-6))) != base:
                d = min(d, past)
                break
            k += 1
        return d
    m = min(dist(1.0), dist(-1.0), 0.6)
    best = 0.0
    for b in ladder:
        if b <= m + 1e-9:
            best = b
    return best


def nodes_of(solids, seats=None):
    """The router's node set: every standable lattice point, deduped (the
    lattice's own offsets collide across neighbouring cells)."""
    lat = seats if seats is not None else seat_lattice(solids)
    return sorted(set(tuple(s) for s in lat))


def adjacent(solids, n, lat, nodes, launch_gate=True, is_start=False):
    """The FULL out-adjacency of one node: every (nxt, leg, penalty) the leg
    vocabulary offers from n (clamp / drop / dropped_open / transit, the
    level contract enforced). The SINGLE SOURCE for both consumers - the
    Dijkstra expansion and the exit invariant's true forward-region DFS
    (the 11-29 second-ruling fix): the old region test read the shortest-
    PATH-TREE subtrees, which flagged every flush-wall drop claim as a trap
    (the claim's own axis margin is zero by construction, and its tree
    siblings route via their own drops, so the subtree is the seat alone)."""
    out = []
    for ax in ('x', 'z'):
        if launch_gate and not is_start \
                and slide_margin(solids, n, ax) < BELT_FLOOR:
            continue
        vals = lat[ax]
        here = _along(n, ax)
        i0 = bisect_left(vals, here)
        for sgn in (1, -1):
            cl = leg_clamp(solids, n, ax, sgn)
            if cl is not None:
                out.append((cl['seat'], cl, COST_CLAMP))
            dr = leg_drop(solids, n, ax, sgn)
            if dr is not None:
                out.append((dr['seat'], dr, COST_DROP))
            else:
                do = leg_drop_open(solids, n, ax, sgn)
                if do is not None:
                    out.append((do['seat'], do, COST_DROP))
                # THE OPEN-LAND DROP (the 11-29 dropped_open_land tier, the
                # D2 south descent): the open-landing form - no wall in the
                # fall, the claim is the post-landing REST (unpinned, the
                # worst tier). Multi-edge (one per reachable ground node).
                for dol in leg_drop_open_land(solids, n, ax, sgn, nodes):
                    out.append((dol['seat'], dol, COST_DROP))
            seq = vals[i0 + 1:] if sgn > 0 else reversed(vals[:i0])
            for v in seq:
                if abs(v - here) > TRANSIT_STEP:
                    break
                # the walk's own floor: the inertia model cannot express a
                # step under ~0.4 m (the 8-f hold's landing), so a short
                # adjustment must come from a clamp, never from a hope
                if abs(v - here) < TRANSIT_MIN:
                    continue
                t = transit_leg(solids, n, ax, v)
                if t is not None:
                    # THE LEVEL CONTRACT at the edge, not only at emission
                    # (see leg_plan; the beat-38 root cause).
                    if abs(t['seat'][1] - (n[1] + len(t['climbs']))) > 1e-6:
                        t = None
                if t is not None and t['seat'] in nodes | {n}:
                    # Crossing materiality is NOT priced here (11-28, the
                    # user's seat/leg split): it is priced where it is spent
                    # (leg_plan's forward simulation).
                    out.append((t['seat'], t, COST_TRANSIT))
    return out


def reach_region_data(solids, start, seats=None, max_cost=26.0,
                      launch_gate=True, search_radius=8.0):
    """reach() plus the two search internals the TRUE forward-region test
    (the exit invariant, the 11-29 second-ruling fix) needs: the along-
    coordinate lattices and the node set. Returns (cost, prev, degree, hubs,
    lat, nodes)."""
    import heapq
    nodes = set(nodes_of(solids, seats))
    nodes.discard(start)
    # OUT-EDGE ELIGIBILITY (the 11-29 ruling restores section 19's TEXT):
    #   a node with no slide margin on an axis may be a route's ENDPOINT on that
    #   axis but never its STARTING point on it. The condition is the per-axis
    #   slide margin ONLY:
    #   slide_margin(n, ax) >= max(0.01, 3x RESID[tier]) - the worst measured
    #   tier's 3x is 0.0015, so the edge-level floor is BELT_FLOOR = 0.01; the
    #   per-tier sharpening is applied where the tier is pinned (hh_build's
    #   aim gate). The axis-independent razor term that had been added here was
    #   OUT OF SCOPE (razor has been ENDPOINT/aim-seat eligibility since its
    #   approval) and it sealed the sliver line (6.7,54,*) where drop-clamps
    #   land analytically - flush = overlap 0 = the safest family, not an
    #   epsilon state. Standing on a column-flip line is safe when the beat
    #   ends there - the builder arrives and stops, and the aim is certified
    #   by the belt; it is unsafe as a LAUNCH pad along the axis whose margin
    #   vanished. CACHED: one entry per (node, axis).
    lat = {'x': sorted({n[0] for n in nodes} | {start[0]}),
           'z': sorted({n[2] for n in nodes} | {start[2]})}
    cost = {start: 0.0}
    prev = {start: None}
    degree = {}                            # how escapable a stand is
    pq = [(0.0, start)]
    elig = {}

    def can_launch(n, ax):
        key = (n, ax)
        v = elig.get(key)
        if v is None:
            v = slide_margin(solids, n, ax) >= BELT_FLOOR
            elig[key] = v
        return v

    while pq:
        c0, cur = heapq.heappop(pq)
        if c0 > cost.get(cur, 1e9) + 1e-9:
            continue
        # THE SEARCH-SCOPE BALL: a reached node beyond the radius stays a
        # route TARGET (in cost/prev, relaxable from a ball node's long leg)
        # but is never expanded - its out-edges would only lead farther from
        # the builder, and the next beat's aim seats sit local to the cell
        # just placed, which is local to the builder.
        if (abs(cur[0] - start[0]) ** 2 + abs(cur[2] - start[2]) ** 2
                > search_radius * search_radius):
            continue
        edges = adjacent(solids, cur, lat, nodes, launch_gate,
                         cur == start)
        for nxt, leg, pen in edges:
            if nxt == cur:
                continue
            lift = nxt[1] - cur[1]
            c = c0 + leg['dist'] + pen + LIFT_COST * abs(lift)
            if c > max_cost or c >= cost.get(nxt, 1e9) - 1e-9:
                continue
            cost[nxt] = c
            prev[nxt] = (cur, leg)
            heapq.heappush(pq, (c, nxt))
        degree[cur] = len(edges)           # how many ways OUT of this stand
    # THE EXIT INVARIANT (the 11-29 ruling): a seat the builder occupies must
    # not be a trap - a seat whose FORWARD reachable region contains no
    # two-axis launch hub (a node can_launch-eligible on BOTH axes, the same
    # per-axis slide condition the edges use - no new constant). The degree
    # count alone was proven insufficient (measured 11-29): v46's straddle
    # (4.0,55,-4.2) carried FIVE out-edges, yet its forward region was exactly
    # the 6-node closed door-pocket {straddle, (4.0,55,-3.5), four degree-0
    # line nodes} with ZERO hubs inside - while any legitimate v46 seat's
    # region held 137 hubs over 459 nodes. The pocket's 2-cycle
    # (straddle <-> -3.5, mutually supporting edges) is why peeling
    # degree-0 nodes never removed it: only the region test sees the
    # closure.
    hubs = {n for n in cost
            if can_launch(n, 'x') and can_launch(n, 'z')}
    return cost, prev, degree, hubs, lat, nodes


def reach(solids, start, seats=None, max_cost=26.0, launch_gate=True,
          search_radius=8.0):
    """Dijkstra over the lattice from `start`. Returns (cost, prev, degree,
    hubs). `launch_gate` selects the out-edge eligibility (the 11-28 ruling):
    False = the v37-era graph (every node launches on every axis - the
    42-beat baseline's reach), True = a zero-slide-margin node may END a route
    but never START a leg along that axis. `search_radius` (the 11-29
    performance ruling, second priority): Dijkstra EXPANDS only nodes within
    the radius of the start; endpoint-eligible seats beyond it stay in the
    node set as route TARGETS (one long leg - a clamp press, a drop landing -
    may enter them) but are never expanded. A SEARCH-SPACE reduction, not a
    gate: the aim pool, the belt, the slide floors and the level contract all
    run exactly as before on what the search reaches; the hubs are computed
    for every reached node (can_launch needs no expansion). Measured 11-29:
    ~42 s/beat unbounded (5000-node expansion on the open platform) vs the
    8 m ball (700-node expansion)."""
    return reach_region_data(solids, start, seats, max_cost, launch_gate,
                             search_radius)[:4]


def region_has_hub(solids, s, hubs, lat, nodes, launch_gate=True):
    """The EXIT INVARIANT's forward-region test, TRUE region (the 11-29
    second-ruling fix): is any two-axis launch hub reachable from `s` by
    walking the graph's FULL out-adjacency (adjacent - the same edges the
    routes use), stopping at the first hub? The old tree-subtree
    approximation flagged every flush-wall drop claim as a trap: the claim's
    own axis margin is zero by construction, and the shortest-path tree
    routes the neighbouring seats via their own drops, so the subtree was
    the seat alone - while the true region (the courtyard, the platform)
    held hubs two legs away. v46's straddle pocket is still caught: its
    true forward region IS the 6-node closure, hubs zero."""
    seen, stack = {s}, [s]
    while stack:
        n = stack.pop()
        if n in hubs:
            return True
        for m, _leg, _pen in adjacent(solids, n, lat, nodes, launch_gate,
                                      False):
            if m not in seen:
                seen.add(m)
                stack.append(m)
    return False


def route_of(prev, dest, start):
    """The leg list to `dest` out of a reach() map, or None."""
    if dest != start and dest not in prev:
        return None
    legs = []
    cur = dest
    while cur != start:
        p, leg = prev[cur]
        legs.append(leg)
        cur = p
    return legs[::-1]




def plan_route(solids, cur, dest, maps=None):
    """The legs from `cur` to `dest`, or None (the caller takes another seat -
    never a hand-written approach). `maps` is a reach() map to reuse; without
    it the search runs on the spot."""
    cost, prev, _deg, _trap = (maps if maps is not None
                               else reach(solids, cur))
    return route_of(prev, dest, cur)


def route(solids, start, dest, max_cost=40.0):
    """The clamp-leg route between two exact seats (Dijkstra over the seat
    graph; the edges are the analytic presses). The cost = the metres walked
    + a turn penalty + a climb penalty - so a long slide along a wall beats
    two climbs, and the route is deterministic."""
    import heapq
    s0 = (start[0], start[1], start[2])
    if s0 == dest:
        return []
    pq = [(0.0, s0, ())]
    best = {s0: 0.0}
    while pq:
        cost, cur, path = heapq.heappop(pq)
        if cost > best.get(cur, 1e9) + 1e-9:
            continue
        if cur == dest:
            return list(path)
        for ax in ('x', 'z'):
            for sgn in (1, -1):
                leg = leg_to(solids, cur, ax, sgn)
                if leg is None:
                    continue
                nxt = leg['seat']
                turn = 0.6 if path and path[-1]['ax'] != ax else 0.0
                lift = 2.0 * (nxt[1] - cur[1])
                c = cost + leg['dist'] + turn + lift
                if c > max_cost:
                    continue
                if c < best.get(nxt, 1e9) - 1e-9:
                    best[nxt] = c
                    heapq.heappush(pq, (c, nxt, path + (leg,)))
    return None                          # unreachable by clamps alone


def press_legs_of(solids, cur, dest):
    """The route as a list of (ax, sgn, arrival) legs, or None."""
    r = route(solids, cur, dest)
    return r


def tolerance(seat, pt, support_cell, normal, solids,
              radii=(0.02, 0.05, 0.10, 0.20, 0.35, 0.60)):
    """How far the STAND may be wrong and the aim still place the block in
    the target cell.

    The honest model: the mouse deltas are authored once, so a mis-measured
    seat does NOT re-aim - the ray's DIRECTION stays frozen while the eye
    moves. The belt therefore jitters the eye on all three axes with the
    direction fixed and asks the port (calibrated against the game) whether
    the hit is still (support_cell, normal). The result is a CERTIFIED
    tolerance carried into the audit: "did it work" is never a pixel call.
    """
    eye = (seat[0], seat[1] + EYE, seat[2])
    _, _, d, L = aim_angles(eye, pt)
    S, n = tuple(support_cell), tuple(normal)
    if L <= 0:
        return 0.0
    best = 0.0
    for r in radii:
        ok = True
        for jx in (-r, 0.0, r):
            for jy in (-r, 0.0, r):
                for jz in (-r, 0.0, r):
                    h = dda(solids, (eye[0] + jx, eye[1] + jy, eye[2] + jz), d)
                    if h is None or h[0] != S or h[1] != n:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if not ok:
            break
        best = r
    return best


def belt(seat, pt, support_cell, normal, solids,
         radii=(0.03, 0.06, 0.12, 0.20, 0.35, 0.60)):
    """The candidate's ROBUSTNESS: the largest stand error (metres, on either
    horizontal axis) that still lands the ray on the declared support and face
    WITH THE RAY'S DIRECTION FROZEN, plus a 0.002 rad twist as the proxy for
    the mouse delta's quantization.

    The freeze is the whole point: the mouse deltas are AUTHORED once from the
    declared stand, so a stand that ends up 8 cm away does NOT re-aim - the ray
    slides across the face and the block lands in the neighbour. (The first
    version of this function recomputed the direction from the jittered eye,
    which models an adaptive aim the demo cannot have: it certified a corner
    point at 0.6 m and the probe showed the true figure was under 0.08 m.)
    The vertical is NOT jittered: the feet level is a fact the collision
    writes (an integer support top), the horizontals are the odometry's.

    A seat reached by an unclamped leg carries a few cm of residual, so the
    compiler prefers the wide belts - the tolerance is a MEASURED property of
    the beat, not a hope."""
    eye = (seat[0], seat[1] + EYE, seat[2])
    _, _, d0, L = aim_angles(eye, pt)
    S, n = tuple(support_cell), tuple(normal)
    if L <= 0:
        return 0.0
    best = 0.0
    for r in radii:
        ok = True
        for jx in (-r, 0.0, r):
            for jz in (-r, 0.0, r):
                if jx == 0.0 and jz == 0.0:
                    continue
                e2 = (eye[0] + jx, eye[1], eye[2] + jz)
                for tw in (-0.002, 0.0, 0.002):
                    c, s = math.cos(tw), math.sin(tw)
                    h = dda(solids, e2, (d0[0] * c + d0[2] * s, d0[1],
                                         -d0[0] * s + d0[2] * c))
                    if h is None or h[0] != S or h[1] != n:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if not ok:
            break
        best = r
    return best


def belt_axes(seat, pt, support_cell, normal, solids,
              radii=(0.03, 0.06, 0.12, 0.20, 0.35, 0.60)):
    """The same frozen-direction sweep as belt(), but PER AXIS: how far the
    stand may slide along x alone, and along z alone. An aim is usually
    forgiving across the face and tight along it, and the walk's tiers are
    per-axis too (a clamp fixed one coordinate, a step-up left the other) - so
    the honest gate compares them axis by axis instead of charging the widest
    requirement to both. Returns (x, z) ladder values."""
    eye = (seat[0], seat[1] + EYE, seat[2])
    _, _, d0, L = aim_angles(eye, pt)
    S, n = tuple(support_cell), tuple(normal)
    if L <= 0:
        return (0.0, 0.0)
    out = []
    for axis in (0, 2):
        best = 0.0
        for r in radii:
            ok = True
            for j in (-r, r):
                e2 = list(eye)
                e2[axis] += j
                h = dda(solids, tuple(e2), d0)
                if h is None or h[0] != S or h[1] != n:
                    ok = False
                    break
            if not ok:
                break
            best = r
        out.append(best)
    return (out[0], out[1])


def solve_cell(C, solids, seats, exclude=(), per_seat=None, hit_target=None):
    """The mirror's ranked candidates for placing C (the survey confirms).
    `per_seat` keeps only the that-many best points of each stand: the raw
    ranking by ray length collapses onto the two or three seats nearest the
    target, and it is REACHABILITY that decides a beat, so the pool needs
    breadth, not just the shortest rays.
    `hit_target` (a dig): the ray must land ON that cell itself instead of on
    the support under a new block - the placement contract with its argument
    swapped, because the game's one question is always "which cell did I hit"."""
    C = tuple(C)
    digging = hit_target is not None
    if (C in solids) != digging:
        return []                       # a placement wants its cell free, a dig
                                        # wants it occupied (and vice versa)
    res = []
    for name, n in FACE_N.items():
        S = (C[0] - n[0], C[1] - n[1], C[2] - n[2])
        if digging:
            # the target itself is the cell the ray must return; the face's
            # outward neighbour must be air, or the aim point would be inside
            # another block and the game would hit THAT first
            S = C
            if (C[0] + n[0], C[1] + n[1], C[2] + n[2]) in solids:
                continue
        elif S not in solids:
            continue
        ax = 0 if n[0] else (1 if n[1] else 2)
        others = [a for a in (0, 1, 2) if a != ax]
        pts = face_samples(C, name)
        if digging:
            # THE EXPOSED-FACE PLANE (the v62 fix, ONE spot - the beat-81
            # specimen): face_samples' plane is the -n side (the face shared
            # with the support - the placement convention). For a dig the
            # exposed face is the +n side: the frozen direction aimed at the
            # bottom-plane pt is steeper than the face needs - the S2top ->
            # S1 +Y specimen left 0.079 m of clearance over the S2 top edge
            # (0.5 m aimed at the true plane), the belt ladder's 0.03 first
            # rung read 0.00, and the double-cert seat was silently refused
            # (all 2633 candidates, beat 81). Negative faces (-X/-Y/-Z) are
            # untouched - their exposed plane IS the -n side (the windows'
            # digs are all negative faces; the 1-80 regression rests on it).
            pts = [(p[0] + n[0], p[1] + n[1], p[2] + n[2]) for p in pts]
        for seat in seats:
            if body_overlap(C, seat) or seat in exclude:
                continue
            eye = (seat[0], seat[1] + EYE, seat[2])
            for pt in pts:
                yaw, pitch, d, L = aim_angles(eye, pt)
                if L < 0.55 or L > REACH_SAFE:
                    continue
                if -sum(a * b for a, b in zip(d, n)) < ANGLE_MIN:
                    continue
                h = dda(solids, eye, d)
                if hit_target is None:
                    if h is None or h[0] != S or h[1] != n:
                        continue
                elif h is None or h[0] != hit_target:
                    continue
                # the point's off-centreness within the face (the margin a
                # frozen direction has before the hit slides to a neighbour)
                cen = max(abs(pt[others[0]] - (C[others[0]] + 0.5)),
                          abs(pt[others[1]] - (C[others[1]] + 0.5)))
                res.append((L, seat, name, pt, yaw, pitch, cen))
    res.sort(key=lambda t: t[0])
    if per_seat:
        # Within one stand the FACE'S CENTRE is the generous aim: a frozen
        # direction slides the hit by exactly the stand's error, so the
        # margin is the point's distance to the face's own edge. Ranking a
        # stand's points by ray length alone would keep its nearest CORNER -
        # the worst aim there is.
        by = {}
        for t in res:
            by.setdefault(tuple(t[1]), []).append(t)
        kept = []
        for lst in by.values():
            kept.extend(sorted(lst, key=lambda t: (t[6], t[0]))[:per_seat])
        res = sorted(kept, key=lambda t: t[0])
    return [(L, seat, name, pt, yaw, pitch)
            for (L, seat, name, pt, yaw, pitch, _cen) in res]


# --------------------------------------------------------------- the store face
WORK = '/tmp/opencode/hh5'
STORE = os.path.join(WORK, 'confirmed.json')


def load_store():
    if os.path.exists(STORE):
        return json.load(open(STORE))
    return {'cells': {}, 'calib': {'taps': 0, 'agree': 0}}


def solutions(C, store=None):
    """The GAME-CONFIRMED solutions for placing C. Empty = not surveyed (or
    nothing confirmed) - the caller re-surveys, it never guesses."""
    store = store or load_store()
    return store.get('cells', {}).get(str(tuple(C)), {}).get('solutions', [])


def pick(C, near=None, store=None, tried=()):
    """The cheapest confirmed solution: the shortest walk from `near`, then
    the shortest ray (the aim's own robustness proxy)."""
    sols = [s for s in solutions(C, store) if tuple(s['seat']) not in tried]
    if not sols:
        return None

    def cost(s):
        px, py, pz = s['seat']
        walk = 0.0 if near is None else (abs(px - near[0]) + abs(pz - near[2])
                                         + 4.0 * abs(py - near[1]))
        # a clamp-exact stand first, then the certified tolerance, then the
        # walk, then the ray's length (a short ray is a forgiving geometry)
        return (-seat_exactness(s['seat']), -s.get('tol', 0.0), walk, s['d'])
    return min(sols, key=cost)


# ------------------------------------------------------------- the staged scenes
def _base_scene():
    """The committed guide_house scene (the platform + the table + the
    inventory): the staged survey scenes ride IT (the platform is the scene's
    own surgery, never a fresh worldgen)."""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import mk_scene
    path = os.path.join(ROOT, 'assets', 'demos', 'scenes',
                        'guide_house.json.gz')
    return mk_scene.load_save(path), mk_scene


def stage_doc(doc, stage, pose=None, extra=()):
    """The staged world = the committed scene with the stage's cells
    REPLACED in the journal (the platform's columns are pre-listed as `air`,
    so a staged cell is an in-place replace - a same-cell duplicate is the
    PITS 413 load reject)."""
    want = {c: 'planks' for c in STAGES[stage]}
    want.update({tuple(c): 'planks' for c in extra})
    seen = set()
    blk = []
    for e in doc['blocks']:
        c = (e[0], e[1], e[2])
        if c in want:
            blk.append([e[0], e[1], e[2], want[c]])
            seen.add(c)
        else:
            blk.append(e)
    for c in sorted(set(want) - seen):
        blk.append([c[0], c[1], c[2], want[c]])
    doc['blocks'] = blk
    if pose:
        p = doc['players'][0]
        p['pos'] = [pose[0][0], pose[0][1], pose[0][2]]
        p['yaw'] = pose[1]
        p['pitch'] = pose[2]
        p['velocity'] = [0.0, 0.0, 0.0]
    return doc, sorted(set(want) - seen)


def write_scene(name, stage, pose=None, extra=(), quiet=False, select=None):
    doc, mk = _base_scene()
    doc, added = stage_doc(doc, stage, pose, extra)
    if select is not None:
        # the survey's taps must be INERT: an empty selected slot makes
        # placeBlock return on the empty stack (no world change, no sound,
        # no log) while --probe still prints the game's real hit. A survey
        # that places as it goes measures its own pollution (the 48%
        # "disagreement" that was really the ceiling rising under the taps).
        doc['players'][0]['inventory']['selected'] = select
    payload = json.dumps(doc, sort_keys=True, separators=(',', ':'),
                         ensure_ascii=False).encode('utf-8')
    out = os.path.join(ROOT, 'assets', 'demos', 'scenes', name + '.json.gz')
    with open(out, 'wb') as f:
        f.write(mk.gzip_pin(payload))
    if not quiet:
        print('%s: %d staged cells (%d new), %d B'
              % (name, len(STAGES[stage]) + len(added), len(added),
                 os.path.getsize(out)))
    return out


def write_survey_run(tag, by_seat, stage):
    """One staged scene + one timeline per seat: the player is PLACED at the
    seat (the pose is then a fact, not a measurement target), the empty hand
    taps every candidate aim. The build's walk is surveyed separately (the
    micro experiment) - the two error classes stay separate."""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    from demo_author import Guide
    out = []
    for i, (seat, items) in enumerate(sorted(by_seat.items())):
        scene = 'hhs_%s_%02d' % (tag, i)
        write_scene(scene, stage, pose=(seat, 0.0, 0.0), quiet=True,
                    select=8)
        g = Guide(scene=scene, pos=(seat[0], seat[1], seat[2]), yaw=0.0,
                  pitch=0.0)
        g.capture(0)
        f = 40
        spec = []
        for (C, name, pt, yaw, pitch, L) in items:
            g.look_rel(f, yaw - g.yaw, pitch - g.pitch)
            g.click(f + 12, 'right')
            spec.append({'tap_frame': f + 12, 'cell': list(C), 'face': name,
                         'point': list(pt), 'seat': list(seat),
                         'mirror_d': L,
                         'mirror_hit': [C[0] - FACE_N[name][0],
                                         C[1] - FACE_N[name][1],
                                         C[2] - FACE_N[name][2]]})
            f += 34
        tp = os.path.join(WORK, 'survey_%s_%02d_timeline.json' % (tag, i))
        g.dump(tp)
        out.append({'tag': tag, 'i': i, 'scene': scene, 'seat': list(seat),
                    'timeline': tp, 'taps': spec})
    json.dump({'runs': out}, open(os.path.join(WORK, 'survey_%s.json' % tag), 'w'))
    return out


def negative_column_self_test():
    """THE NEGATIVE-COLUMN PIN (PITS 409's family, re-committed by the user on
    11-28 after I mis-centred cell -6 as -6.5): a column `c` is centred at
    `c + 0.5`, for negatives too, and the lattice builds seats exactly that way.
    Getting it wrong does not crash - it silently reports "no support under the
    stand" for every scaffold cell west/north of the origin, which is what made
    v11's cantilever lift look unstandable."""
    for c in list(range(-10, 0)) + list(range(0, 8)):
        ctr = c + 0.5
        assert cols(ctr) == (c,), (
            'the centre of column %d is %.1f and must span exactly that column, '
            'got %s' % (c, ctr, cols(ctr)))
    # the lattice really does carry those centres (a family the seat router can
    # pick; the ±FLUSH offsets are the clamp-exact neighbours of the same cells)
    plat = {(x, y, z) for x in range(*PLAT_X) for z in range(*PLAT_Z)
            for y in range(30, 54)}      # a world WITH support: the platform
    lat = {(round(q[0], 3), q[1], round(q[2], 3))
           for q in seat_lattice(plat, feet_levels=(54.0,))}
    # (the platform's own x extent starts at column 0: the pin walks the z axis,
    # where the negative columns of the house actually live)
    for c in (-6, -5, -1, 0):
        assert (2.5, 54.0, round(c + 0.5, 3)) in lat, (
            'seat_lattice must offer the centre of column %d (z)' % c)
    return True


def self_test():
    """The one regression the game itself dictated (11-28, the user's probe):
    the shipping ledger's lift against the west wall face, walked north from the
    ground stand - `moveAxis` clamps the body flush on S2's +Z face (plane -4.0)
    while the pre-fix model walked THROUGH the cantilevered block and reported an
    edge. Numbers are the game's (hhpos at beat p37's click), never adjusted."""
    sol = set(T1) | set(T2) | {(1, 54, -6), (1, 55, -5)} | {
        (x, y, z) for x in range(*PLAT_X) for z in range(*PLAT_Z)
        for y in range(30, 54)}
    kind, along, _perp, feet, _bl, _cl = press(sol, 1.515, -2.5, 54.0, 'z', -1)
    assert kind == 'clamp' and abs(along + 3.700) < 1e-6, (
        'the overhang block (1,55,-5) must clamp at z=-3.700, the measured '
        'game rest, got (%s, %.3f)' % (kind, along))
    # the v11 lift, standably so (the user's measurement, the same day): the
    # cantilever's TOP is a legal stand because its own column is the support
    # cell under the body, and a south-to-north press recognises BOTH tiers as
    # steps in one scan.
    platf = {(x, y, z) for x in range(*PLAT_X) for z in range(*PLAT_Z)
                 for y in range(30, 54)}
    lift = set(T1) | set(T2) | {(1, 54, -6), (1, 55, -5)} | platf
    assert seat_ok(lift, (1.5, 55.0, -5.5)), 'S1 top (col -6) must be standable'
    assert seat_ok(lift, (1.5, 56.0, -4.5)), 'S2 top (col -5) must be standable'
    # the two-tier step-up chain, read on the body line that actually meets it:
    # x=0.8 (the body spans columns 0..1, so the S1/S2 cells in column x=1 ARE
    # its foot-row risers) walking north from the south ground.
    k, al, _pe, _fe, _bl, cl = press(lift, 0.8, -10.7, 54.0, 'z', 1)
    assert k == 'edge' and len(cl) == 2 and cl[-1][1] == 56.0, (
        'walking north into the lift must step TWICE (feet 56) and then run off '
        'the top, got (%s, %s)' % (k, cl))
    assert seat_ok(lift, (1.5, 56.0, -4.0)), 'the v11 way-point must be standable'
    assert cl[0][2] == (1, 54, -6) and cl[1][2] == (1, 55, -5), (
        'the chain must be exactly the v11 lift cells, got %s' % ([c[2] for c in
                                                                   cl],))
    ev = faces(sol, (1.515, 54.0, -2.5), 'z', -1)
    assert ev and ev[-1][1] == 'wall' and abs(ev[-1][0] - 1.200) < 1e-6, (
        'faces() must agree with press() on the same scan, got %s' % (ev[-1:],))
    return True


negative_column_self_test()
self_test()
