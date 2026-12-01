#!/usr/bin/env python3
"""V3-26 hh_build: compile the guide_house timeline from measured facts.

Every beat is derived, none is hand-written:

  WHAT to build   - the blueprint (hh_geom), in dependency order (a cell is
                    only placed once its support cell is on the ledger)
  WHERE to stand  - a seat reached by clamp legs (hh_geom.plan_route): the
                    game clamps an AABB flush against a face
                    (`position = face -+ half`), so the arrival is analytic
                    and independent of the hold's length - measured residual
                    1.4e-5 m
  HOW to aim      - a GAME-CONFIRMED candidate from the survey store (an
                    empty-hand probe said: from this stand, this point hits
                    that support on that face) with a certified belt (the
                    stands may drift that far with the direction frozen;
                    measured: the whole store is at the 0.2 m probe ceiling)
  WHAT MUST BE    - a spec.json beat, checked after the next --probe run by
                    hh_audit.py: the pose, the hit cell, the normal, the
                    implied cell, the undeclared clicks, the final cell set

usage: python3 tools/hh_build.py [--dry] [--out PATH]
"""
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import hh_geom as G                                       # noqa: E402
from demo_author import Guide, _walk_dd, _walk_hold_for       # noqa: E402

WORK = '/tmp/opencode/hh5'
TIMELINE = os.path.join(ROOT, 'assets', 'demos', 'guide_house_timeline.json')

# The beat's stand must be wrong by less than its certified belt, and the
# belt is the ONLY thing that makes an odometry leg safe: an axis the route
# ends on with a CLAMP is analytic (the game wrote the coordinate), one it
# ends on with a TRANSIT carries the walk model's residual (measured: a few
# cm per leg, PITS 417/436), so that regime needs the wider belt.
# The floors are the measured residuals of this build's own probe run, not
# guesses: a clamp's arrival is analytic (1.4e-5), the transit solve landed
# within 0.09 m (beats 1-37 of the first v14 probe), a route that stepUpped
# landed 0.23 m off (beat 38 - the rim climb is the loosest leg there is).
# MEASURED against the corrected leg model (hold + the COMPLETE slide to the
# game's rest epsilon, the settle derived from that model, the claim = the
# at-rest pose). Source: tools/hh_legcal.py, one trial per --probe run on a
# staged scene whose pose the save states, 11-28. Only rows whose feet level
# matched the claim are counted (a feet error means the trial left the modelled
# platform - the committed scene's real terrain continues there, the map does
# not, and those rows are invalid, not data).
#   fixed     0.0000  n=10  clamp legs: the collision writes the coordinate.
#   odometry  0.0000  n=24  transit legs, four directions x three distances x
#                    {from rest, same-axis continuation}: the game reproduces the
#                    model to under 1e-4 m once the truncated tail is put back.
#                    The two classes that used to sit here (-0.040 from rest,
#                    +0.068 after a counter-run) were ONE mechanism: the model
#                    stopped summing the slide at 9 frames while the game needs
#                    ln(4.3/0.001)/(12/60) = 42, so it both under-claimed the
#                    leg's own travel and over-credited the next leg's entry
#                    velocity. No LEG_CAL term, no loosened gate: the fix is in
#                    walk_model / hold_for / hold's settle, and the slide gate
#                    reopened by itself (3 x 0.0000 = 0).
#                    END-TO-END OBSERVATION (not a threshold change): the shipped
#                    37-beat compile (11-28, /tmp/opencode/hh5/v20.probe.log,
#                    aggregated per beat's pinned axis from its own state) leaves
#                    a max loose-axis residual of 0.0008 m over 69 axis-samples -
#                    3x the gate's allowance would have to be 0.0024 to be
#                    exceeded. The tier stays at the measured single-leg figure.
#   climbed_end   0.0005  n=10 (6 rest + 4 run)  a riser met by hold_to_press
#                    where the leg ENDS on the step (no second hold): the
#                    shipping emitter, hh_legcal 11-28 (--only climbed-). Sample
#                    rows, claim vs measured: 5.818/5.818, 4.182/4.182,
#                    8.796/8.796, -3.180/-3.180, -5.204/-5.204, -1.821/-1.821,
#                    5.821/5.821 (run), -5.180/-5.180 (run). Worst |.| = 0.0005.
#   climbed_coast   0.0005  n=9 (5 rest + 4 run)  the step followed by a SECOND
#                    hold on top of the riser: 6.670/6.670, 5.301/5.301,
#                    6.688/6.688, -0.688/-0.688, -0.688/-0.688, plus the run
#                    entries 6.673/6.673, 6.713/6.713, -0.688/-0.688 (worst
#                    +0.0005). THE 0.155/0.179 OUTLIERS ARE GONE: they were the
#                    pre-measurement `plane + 0.05` post-step constant, not a
#                    property of the second hold - so the two mechanisms are NOT
#                    one tier's mixture any more and neither number is averaged.
#                    Coast needs a >= 2-cell-deep riser: the only standable feet
#                    -56 coordinate past a 1x1 riser is its own head cell.
#   (climbed, single hold 0.3871 n=6 - one continuous hold across the riser; NOT
#                    the shipping emission, kept as history: the step zeroes the
#                    axis velocity and a single hold cannot see it.)
#                    padded.
#   dropped   0.0000  n=6   a step off the walkway's end into a same-axis clamp:
#                    every row landed on the post-clamp's analytic arrival
#                    (10.700 claimed, 10.700 measured), feet exact - so
#                    leg_drop's three-probe drift band plus the convergence
#                    requirement IS the mechanism, and a descent may fix the axis
#                    it fell along. The check itself stays unrelaxed.
RESID = {'fixed': 0.0000, 'odometry': 0.0000,
         'climbed_end': 0.0005, 'climbed_coast': 0.0005, 'dropped': 0.0000,
         # MEASURED 11-29 (tools/hh_dropopen.py, n=4: the x = 3.5 / 4.5 / 5.5
         # ring-top lines from the z = -3.7 node + the z = -3.5 start-variant,
         # the v51 windows-phase world staged - T1 + T2 + lift + ring, the
         # courtyard open under the walkway): the claim is the post-landing
         # same-axis CLAMP point (the landing is unpinned and never enters a
         # gate), and every one of the four arrivals landed on the wall's
         # analytic flush coordinate to the printed 1e-3 (max|signed| =
         # 0.0000, feet error 0.000, every landing sample in the model band).
         # Same mechanism as the dropped tier: the collision writes the
         # coordinate, the fall only delivers the body to the wall.
         'dropped_open': 0.0000,
         # MEASURED 11-29 (tools/hh_inplace.py, n=4: the 2-level shape x2 -
         # the S2 class, a floating cell at row 55 - and the 3-level shape
         # x2, a floating cell at row 56): the body stands at REST on the
         # block, breaks it mid-hold (bare hands, the planks' own 3.0 s
         # break), and falls IN PLACE - zero horizontal velocity, zero drift
         # (every row's hhpos x/z invariant to 0.0000), the game's landing
         # writes the rest position exactly (meas == claim to the printed
         # 1e-3 on all four, feet exact). The claim is the column directly
         # below (the clamp family, not odometry). The D-order's final beat
         # (S2 self-dig from the S2 top, 2 levels to the platform) is this
         # shape. The mine() claim transition that consumes this tier lands
         # with the D-order wiring (the round it was measured for stalled at
         # the preceding stand's route - see the 11-29 fourth-ruling gap).
         'fall_inplace': 0.0000,
         # MEASURED 11-29 (tools/hh_dropopen_land.py, n=4: the x = 3.5 / 4.5
         # / 5.5 ring-row lines from the z = -3.7 node + the z = -3.5
         # start-variant, the FINISHED-roof world - slab + band + ridge built,
         # windows dug, lift intact; the D2 south drop, the only roof -> ground
         # descent once the courtyard is sealed at row 56): the OPEN-landing
         # 3-level drop - no same-axis wall anywhere in the fall (that is what
         # distinguishes it from dropped/dropped_open, whose claims are
         # wall-pinned). The (A) integer-frame ledger (the game's tick order:
         # the crossing frame moves in full, the 26-frame Euler fall with the
         # gravity tick before the move and the per-frame air-steer, the
         # post-landing hold/coast from the same walk_model source) is frame-
         # EXACT on the landing (max|signed_land| = 0.0000 over the four
         # shots, the landing read off the game's own y Euler ticks and the
         # solved air velocity) and within 0.0122 on the REST claim (the
         # quantity the gates eat: shots 1-3 land ON the release frame, 0.0122
         # north; shot 4 lands 2 frames before it, 0.0001) - the claim is the
         # rest, unpinned: the odometry family, the worst tier.
         'dropped_open_land': 0.0122}
#   dropped 0.000  n=6  CONFIRMED on the game (hh_legcal 11-28, six step-off
#                    legs from three stands x rest/counter-run, the walkway's
#                    end into the 2-tall stack's clamp): every one landed on the
#                    post-clamp's analytic arrival to the millimetre, feet error
#                    0.000. The earlier 3.216 was a contaminated stand (its own
#                    perpendicular residual had switched the body's columns),
#                    not the mechanism - so a descent MAY fix the axis it fell
#                    along, provided the drift band and the same-axis clamp
#                    converge, which is what leg_drop checks and what stays
#                    unrelaxed.
# The odometry figure is NOT noise-shaped: 21 clean legs read -0.017..-0.040
# (+0.038..+0.040 seen from the other direction) from rest starts and
# +0.002..+0.069 after a counter-run, essentially INDEPENDENT of the leg's
# length (1.2 m and 5.0 m legs land the same 0.040 short of the claim) - a
# per-leg systematic, which is what a sourced LEG_CAL term (or one more turn/
# settle accounting fix in _walk_dd) should absorb before the threshold moves.
# Until then the honest max stays 0.076 and 3 x it = 0.228, and the compiler
# says so out loud: the run stalls at beat 1 rather than certify on a number it
# has not earned.
BELT_MIN = 0.06          # SUPERSEDED (11-28, the user's ruling): the belt floor
                         # is now derived from the same measurements as the
                         # slide floor. Kept only as the historical value and
                         # for `belt()`'s ladder, whose FINEST rung is 0.03.
# The only absolute constant the belt gate keeps. It is not a physics number:
# `belt()` returns a rung of a discrete ladder (radii 0.03..0.60, the frozen
# direction's sweep), so anything below its finest rung cannot be EXPRESSED by
# the gate at all. 0.01 therefore does no gating work; it exists so that a tier
# measuring exactly 0.0000 (fixed / odometry / dropped) cannot make the floor
# vanish into float noise (`belt >= 0` would admit a 0.00 answer, which the
# ladder uses to mean "the ray leaves the support cell immediately").
BELT_SANITY = 0.01


def belt_floor(state):
    # ONE RULE for both gates (11-28, the user's ruling): a belt is admissible
    # when it covers 3x the measured arrival error of the tier that pinned each
    # axis. The old absolute BELT_MIN = 0.06 was set back when the residuals
    # WERE that order (climbed 0.3871, single hold); with the mechanisms now
    # measured apart (fixed 0 / odometry 0 / climbed_end 0.0005 n=10 /
    # climbed_coast 0.0005 n=9 / dropped 0) the same rule gives 0.015, so
    # keeping 0.06 would be a second, unmeasured floor - which is what this
    # project refuses. Note it is NOT what blocked the rim: the store and the
    # current frozen-direction model both score the wall's-top aims at 0.12-0.35
    # (measured below), above either floor.
    return max(BELT_SANITY, 3.0 * RESID[state['x']], 3.0 * RESID[state['z']])


def belt_floor_old(state):
    """The pre-ruling floor, kept only so the before/after count can be printed
    from the SAME candidate pool (HH_BELT_COMPARE). Not used by any gate."""
    return max(BELT_MIN, 3.0 * RESID[state['x']], 3.0 * RESID[state['z']])
# The dig's hold: the game's own formula is kBreakBaseSeconds x hardness /
# breakSpeed (item.hpp:480) with bare hands at breakSpeed 1.0
# (game_interaction.cpp:2784) and kBreakBaseSeconds = 1.5 (item.hpp:450). The
# margin is the release slack (the break fires the frame progress passes the
# duration; the surplus frames would start on the next block the ray finds).
BREAK_BASE_SECONDS = 1.5
DIG_MARGIN = 0.5
HARDNESS_CACHE = {}
SLIDE_MIN = G.SLIDE_MIN  # the material floor, defined with the geometry it guards


def slide_floor(state, ax):
    # THE SEAT SIDE ONLY: how far the body may be from where the stand's
    # footprint stops being the one the route was planned on, given the
    # uncertainty of the leg that PINNED this axis. Crossing stability is a
    # different quantity and is priced on the leg side (hh_geom.reach applies
    # the material slide test to every intermediate arrival, and leg_plan
    # refuses a leg whose own forward simulation changes the corridor), so a
    # tier that measures zero must not be floored to SLIDE_MIN here - that
    # conflation is what banned every knife-edge stand of beat 34 including the
    # ones the game lands to 0.001 m.
    return 3.0 * RESID[state[ax]]


LIFT_PENALTY = 3.0       # a seat on another feet level is the last resort
DEGREE_REWARD = 0.5      # per way out of a stand (the trap-avoidance price)
# The route SEARCH budget (a compute cap, not a correctness gate - every leg
# on a route already passed its own measured-tier gate). CALIBRATION CASE
# (v60 beat 81, the s1dig approach): ring top -> DOL south drop -> ground ->
# the two-rise ladder -> S2 top = 27.0 (S1top 23.35 + the last rise's
# 1.0 dist + 0.65 pen + 2.0 LIFT_COST) - the cap must be >= that value plus
# margin. 26.0 (the old default) refused the relaxation of a fully
# certified 27.0-cost route (a silent budget-on-measure filter, loud only
# because the aim search had no other seat); 30.0 covers it with margin.
MAX_COST_ROUTE = 30.0
POOL_SEATS = 1200         # legacy diagnostic arm's pool cap only (the modern
                          # pool is the uncapped reachable set, the 11-29
                          # completion of R7)
# THE LEGACY ARM (HH_LEGACY=1): the v37-era compile - the nine-point seat
# family, the unqualified graph, the ray-length top-N aim pool. It is the
# 42-beat baseline this session restores before re-implementing R6/R7 on the
# widened vocabulary; a diagnostic arm, the default (no env) is the modern
# pipeline.
LEGACY = os.environ.get('HH_LEGACY') == '1'
# RETIRED (the 11-29 ruling, third R6 manifestation): the per-tier sample
# budget on the selection path was itself a silent filter - it sampled the
# six cheapest seats of each tier before the exit invariant ran, and cheap
# closed pockets crowded out the viable seats. Kept only for offline
# diagnosis (the hh5 diag scripts); choose() no longer calls it.
Q_PER_TIER = 6


def quota_by_tier(seats_price_sorted):
    """RETIRED from the selection path (the 11-29 ruling): kept for offline
    diagnosis only. See the Q_PER_TIER note above for why it was a silent
    filter in practice."""
    out, per = [], {}
    for s in seats_price_sorted:
        t = int(s[1])
        if per.get(t, 0) >= Q_PER_TIER:
            continue
        per[t] = per.get(t, 0) + 1
        out.append(s)
    return out


# The 11-28 fallback ruling (approved before this session): the boundary
# family enters seat_lattice ONLY in the phases after windows. The whole
# ground-floor house (t1/t2) and the window digs are built from feet-54
# stands on the v37-era nine-point family - the widened vocabulary there only
# cost depth (the nearest-to-target boundary seats are the wall-top ones, and
# pricing climbs onto them) and time (Dijkstra over 5x the nodes), and it
# buys nothing until the lift, whose double-climb line IS a cell-face node.
# the D2 order's phases: the bed chain works from the wall top (the
# boundary), the S1/S2 digs stand on the lift line and the ring top (the
# boundary)
BOUNDARY_PHASES = ('lift', 'ring', 'slab', 'band', 'ridge',
                   'bed', 's1dig', 's2dig')
# HH_BOUNDARY_MODE (11-29): 'off' = Arm A, the nine-point family in EVERY
# phase (the v37 vocabulary; the 42-beat restore gate); 'fallback' = the
# approved phase scope above (the default); 'on' = the generic arm (boundary
# family everywhere - measured ~70 s/beat on the open platform and a depth
# failure, kept only as the A/B diagnostic).
BOUNDARY_MODE = os.environ.get('HH_BOUNDARY_MODE', 'fallback')


def boundary_on(phase):
    if LEGACY or BOUNDARY_MODE == 'off':
        return False
    if BOUNDARY_MODE == 'on':
        return True
    return phase in BOUNDARY_PHASES


import pickle                                                    # noqa: E402
import time                                                      # noqa: E402
TIMING = os.environ.get('HH_TIMING') == '1'
# The reach() graph, memoised across runs by ledger state (11-29 item 4): a
# placed cell is ONE new graph, and a compile that walks the same ledger
# prefix (Arm A -> the fallback scope) re-reads its graphs instead of paying
# for them twice.
REACH_CACHE = os.path.join(WORK, 'reach_cache.pkl')

def ring_walk(cells, header):
    """The ring as a PERIMETER WALK (a 1-wide course cannot be laid from an
    arbitrary order: each cell the course fills removes the stand the next one
    needs, so the builder walks the wall's top and codes one cell ahead).
    Deterministic: start at the south-west corner, go straight on where the
    course continues, turn only when it does not. The door's header - the one
    cell with no wall under it - is inserted at the first point where a
    side neighbour of it is already laid, i.e. the earliest legal beat."""
    rest = [tuple(c) for c in cells if tuple(c) != header]
    by_row = {}
    for c in rest:
        by_row.setdefault((c[0], c[2]), c)
    start = min(rest, key=lambda c: (c[2], c[0]))          # the south row, west end
    order, cur = [start], start
    left = set(rest) - {start}
    while left:
        ahead = (cur[0], cur[1], cur[2] + 1)               # north, the wall's run
        nxt = None
        for cand in ((cur[0] + 1, cur[1], cur[2]), ahead):
            if cand in left:
                nxt = cand
                break
        if nxt is None:
            nxt = min(left, key=lambda c: (abs(c[0] - cur[0])
                                           + abs(c[2] - cur[2]), c))
        order.append(nxt)
        left.discard(nxt)
        cur = nxt
    out = []
    for i, c in enumerate(order):
        out.append(c)
        if header and header not in out and i + 1 < len(order):
            laid = set(out)
            if ((header[0] + 1, header[1], header[2]) in laid
                    or (header[0] - 1, header[1], header[2]) in laid):
                out.append(header)
    if header and header not in out:
        out.append(header)
    return out


# the build order (the dependency: each cell's support is on the ledger by
# then); the survey's tags align with these phases
BED_CELL = (5, 54, -6)          # the bed's cell (inside the courtyard)
BED_MARKER = ('bed', BED_CELL)  # the phase's 3 markers = the chain's 3 beats
TABLE_CELL = (1, 54, -1)        # the scene's crafting table (the static)
T0 = 0.75                       # the scene's time (the committed guide_house)
DAY_FRAMES = 600 * 60           # the day_length 600 s (the game's default)

PHASES = [
    ('t1', sorted(G.T1)),
    ('t2', sorted(G.T2)),
    # the bed chain's three beats (craft / place / sleep) - the 11-29 D2
    # order: after t2, inside the night window (the sleep's LOUD assert:
    # t in [0.5,1.0) at the emit frame; the fallback is after t1)
    ('bed', [BED_MARKER, BED_MARKER, BED_MARKER]),
    # 11-29 REDESIGN RULING (FIRST) - SUPERSEDED by the second ruling below:
    # the windows were cut LAST (after the ridge, before the teardown). The wall-top walkway (feet 56, standing on t2) is what the
    # ring/slab/band/ridge are built from, and the five window holes slice it
    # into mutually unreachable segments: (6.3,56,-7.3) dies on the window
    # (5,55,-8)'s 2-level fall whose drift lands inside the t2 (the drop's
    # drift-end probe refuses it - physical fact, measured v45-v47: the 746-
    # 1028 legal-ray seats sat physically unreachable from every occupied
    # perch). With the holes cut last, the walkway is continuous and solid for
    # the whole roof; the windows are then dug from the GROUND outside the
    # finished walls (their outward faces stay exposed), and the old rationale
    # ("build the roof and you cannot get back down to a ground stand") is
    # voided by the exit invariant + the measured dropped tier (0.0000).
    # The 11-28 original: "the window cuts come out BEFORE the lift is built -
    # the walls exist, the builder is still on the ground, so no 'get back
    # down from the roof' transit is needed and the side faces are aimable;
    # the phase list (not the blueprint) is what moves."
    # 11-29 REDESIGN (second ruling, supersedes the windows-last order of the
    # first): the windows sit BETWEEN the ring and the slab. The first
    # ordering (windows after the ridge) sealed the courtyard under the slab
    # floor + band - the finished roof is a closed crown with NO descent
    # (measured v50: the south open-platform fall has no same-axis clamp, the
    # courtyard fall is blocked mid-air by the band and the slab is the
    # courtyard's own floor) - so the window digs had zero reachable seats.
    # Correctness core (documented per the 11-29 ruling): BEFORE EVERY
    # enclosing layer is placed, a VERIFIED descent path must exist (this
    # round: the dropped_open wall-truncated 3-level fall, roof-top row
    # z=-4 line -> courtyard, t1 row z=-8 truncates the drift at 2.0 < 2.16,
    # flush landing = the claim - micro-measured, tools/hh_dropopen.py).
    # History: the 11-28 original cut windows BEFORE the lift ("the walls
    # exist, the builder is still on the ground"); that order broke the ring
    # walkway ((5,55,-8)'s 2-level fall drift lands inside the t2 - the
    # drift-end probe refuses it, physical fact, measured v45-v48: 746-1028
    # legal-ray seats physically unreachable); the first 11-29 redesign
    # (windows last) built the whole roof but sealed the descent. The order
    # must keep the builder in a world state that still has a way down.
    # 11-28 (the user's ruling, kept): the lift takes v11's GAME-APPROVED shape
    # - the two-cell "block catch" S1 (1,54,-6) then S2 (1,55,-5), both placed
    # from the ground (tools/scenes/build_guide_house.py C1/C2, the gate-224-
    # PASS artifact). S1 sits in the INTERIOR column x=1, where the wall offers
    # a real face to press against, so a hold's whole-frame landing error is
    # ABSORBED BY THE CLAMP instead of flipping the body's columns. Only the
    # cell shape is borrowed, never v11's coordinates or frames.
    # 11-29 THIRD RULING (the user's order, supersedes the second):
    # windows -> band -> ridge -> S2 dig -> S1 dig -> slab LAST. S2 is dug
    # while S1 is still in place (S2 alone is a 2-tier cantilever nobody can
    # stand on from the ground - the lift is 1+1, and the roof-top stand that
    # digs S2 needs the lift line reachable); S1 is dug second from the
    # ground (the lift is gone, but nothing left needs it); the slab 12
    # closes LAST, placed from the indoor ground after the S1 dig (door
    # entry, feet-54 仰蒙 - the v52-beat-60-71 demonstrated shape), and the
    # builder ends indoors. The v52 stall that forced this: with the slab
    # under the roof the finished crown had NO descent (the courtyard sealed
    # at row 56, the table is a step not a wall, the west/south/east edges
    # have no clamp) and S1's side faces are top-face-shadowed from any eye
    # >= 55.62, so the last dig was unreachable.
    # 11-29 D2 HAMMER (the section-24 order, supersedes the old list): slab
    # BEFORE band (the band cell (3,57,-6)'s support (3,56,-6) is a slab
    # cell - the v53 beat-60 stall's root), the teardown splits into S1 dig
    # (from the S2 top, +Y face L 2.79) then S2 dig (from the ring top,
    # +Y face L 3.87 - the only live face), both AFTER the DOL south
    # descent #1 (the only roof -> ground route once the courtyard is
    # sealed at row 56); the demo ENDS with the DOL south drop #2
    # (final_close, a walk not an aim beat) - the spire kept (30+4+2), the
    # crown zero-stray, the builder back on the ground.
    ('lift', [(1, 54, -6), (1, 55, -5)]),
    ('ring', ring_walk(G.RING, (4, 56, -4))),
    ('windows', [('dig', c) for c in G.WINDOWS]),
    # Gate 247 house v2 (the user's ask: the windows and the door get their
    # leaves instead of staying open holes). The five glass panes go INTO the
    # five window holes just dug, placed from the ring (feet 57) - the builder
    # stays on the roof the whole phase (the trace proved it: every glass seat
    # is feet 57), so it slots between the windows and the slab with no
    # side-crossing. The panes sit in the wall at y55 and do not touch the roof
    # walkway (feet 57 on the ring at y56).
    ('glass', list(G.WINDOWS)),
    ('slab', sorted(G.SLABS_OUTER) + [(4, 56, -6), (5, 56, -6)]),
    ('band', G.BAND),
    ('ridge', G.RIDGE),
    ('s1dig', [('dig', (1, 54, -6))]),
    ('s2dig', [('dig', (1, 55, -5))]),
    # The door's two leaves go LAST (bottom-then-top), after the lift teardown.
    # Placing them earlier strands the builder: the bottom leaf (4,54,-4) is
    # aimed from the platform's south side (the drop_open_land from the ring
    # lands at z~-0.5), and once BOTH solid leaves seal the 2-tall gap the
    # builder cannot cross the wall back to the lift (north side) to climb to
    # the ring seats the slab/band/ridge need - the v71-compile stall at the
    # first slab beat. Last, the builder is already descending to the platform
    # for the final capture (same south side, z~-0.5), so the door placement
    # and the capture share one side of the wall and the sealed entrance never
    # traps the builder.
    ('door', [(4, 54, -4), (4, 55, -4)]),
]
# The phase's place() item (gate 247 house v2: the glass panes and the door
# leaves are pre-staged scene items, the planks default covers the rest).
PHASE_ITEM = {'glass': 'glass_pane', 'door': 'door'}
# The standard final pose (the v69 final-capture seat): the hero shot on the
# platform, south of the house. Gate 247 house v2: when the builder is already
# on the platform (the door placement's drop_open_land did the descent), the
# final close walks to the nearest reachable node to this pose instead of
# searching for a crown DOL descent.
CAPTURE_TARGET = (2.797, 54.0, -0.522)
# The piece's total WORLD beats (capture does not count): the exit invariant's
# one exemption is the LAST of these - the closing pose never has to leave.
TOTAL_BEATS = sum(len(cells) for _t, cells in PHASES)


class Build:
    def __init__(self):
        self.g = Guide(scene='guide_house', pos=(0.5, 54, -2.5), yaw=-1.0,
                       pitch=-0.1)
        self.ledger = set()                      # the cells the demo placed
        self.static = {(1, 54, -1)}              # the scene's own blocks
        self.store = G.load_store()
        self.beats = []
        self.cur = (0.5, 54.0, -2.5)             # the ROUTER's stand: a lattice
        # node, because the leg graph's vocabulary is lattice nodes
        # self.pose = the model's own CLAIMED pose (usually a few cm off the
        # node: the hold's whole-frame granularity). The aim is derived, priced
        # and declared at the claim, never at the node (hh_legcal: the game
        # answers to the claim within 0.018 m, to the node within 0.061 m).
        self.pose = (0.5, 54.0, -2.5)
        # the scene's own pose is a FACT (the save writes it), so both axes
        # start analytic; a transit leg makes its axis merely modelled until a
        # clamp re-writes it
        self.axis = {'x': 'fixed', 'z': 'fixed'}
        self.stats = {'cands': 0, 'routes': 0}
        # the phase currently compiling (main's loop sets it): the BOUNDARY
        # family of the seat lattice is scoped to the phases AFTER windows
        # (the 11-28 fallback ruling - a candidate-GENERATION scope, not a
        # gate): t1/t2/windows run on the v37-era nine-point family (the whole
        # ground-floor house is built from feet-54 stands, as the game-approved
        # v37 path did), and the widened vocabulary enters only where the lift
        # / wall-top routes actually need the cell-face and half-cell nodes.
        self.phase = 't1'
        # the reach() memo (ledger state -> the graph): loaded from disk so a
        # later run reusing the same ledger prefix does not recompute it
        self.reach_cache = {}
        if os.path.exists(REACH_CACHE):
            try:
                self.reach_cache = pickle.load(open(REACH_CACHE, 'rb'))
            except Exception:
                self.reach_cache = {}
        # the committed guide_house scene's inventory: slot 0 planks 64,
        # slot 1 wool 3 (the bed's WWW row), slot 2 planks 19 - 83 planks,
        # 3 wool (the v56 re-read of the scene; 83 >= 72 + 3 the build +
        # bed consume, so the scene is zero-surgery). Gate 247 house v2
        # (the user's ask: install the windows and the door): slot 3
        # glass_pane 5 (the five window panes), slot 4 door 2 (the door's
        # two leaves) - pre-staged by the scene surgery, the planks 83 and
        # the wool 3 untouched (the bed recipe's arithmetic holds).
        self.count = {0: 64, 1: 3, 2: 19, 3: 5, 4: 2}
        self._bed_step_n = 0             # the bed chain's step pointer
        self.dol_log = []                # (phase, (segs, claim)) per DOL leg
        self.cert_cut = None             # the first inserted beat's index
        self.sel = 0
        self.i = 0
        self.g.capture(0)
        # the capture's own click is a declared beat (the audit's STRAY face
        # must be reserved for clicks the spec really does not account for)
        self.beats.append({'beat': 'capture', 'frame': 0, 'kind': 'capture',
                           'seat': [0.5, 54.0, -2.5], 'tol': 0.05})
        self.f = 30

    # -- the world model ----------------------------------------------------
    def solids(self):
        return (self.static | self.ledger
                | {(x, y, z) for x in range(*G.PLAT_X) for z in range(*G.PLAT_Z)
                   for y in range(30, 54)})

    def world_maps(self, boundary):
        """The razor-filtered seat list + the reach() graph for the CURRENT
        world, memoised on the ledger state: a placed cell is one new graph,
        and nothing else recomputes. The key carries the boundary flag and the
        launch-gate state, so a vocabulary change can never read a foreign
        graph. (11-29 item 4: the ~70 s/beat Dijkstra of the 11-28 generic
        arm was paid repeatedly for the same world prefix.)"""
        # the trailing 8 = the gate-semantics version (11-29): razor is
        # sub-floor-penetration only, can_launch is per-axis slide only,
        # the pool is the uncapped reachable set (R7), the dropped_open
        # tier is live (land_feet's ax='z' transposition + the true-edge
        # fix - z-axis drops can exist in a graph now, and the edge
        # position moved), world_maps carries reach_region_data's 6-tuple
        # (the exit invariant's true forward-region test reads lat + nodes
        # off it), and the drop_open wall-truncation's held check is
        # faces's WALL classification (feet AND head row - a 1-tall block
        # like the scene's table is a step, not a clamp)
        # ... and the trailing 9 = the dropped_open_land tier is live
        # (leg_drop_open_land's open-landing descent edges - the D2 south
        # drop; a v8-keyed graph lacks them). The key carries the cap too
        # (a 26-cap graph's prev set is not a 30-cap graph's - reading a
        # foreign-cap cache would silently resurrect the beat-81 stall).
        key = (tuple(sorted(self.ledger)), self.cur, boundary, not LEGACY, 9,
               MAX_COST_ROUTE)
        hit = self.reach_cache.get(key)
        if hit is not None:
            return hit
        t0 = time.time()
        sol = self.solids()
        seats = G.seat_lattice(sol, boundary=boundary)
        # THE RAZOR FLOOR (the user's ruling, 11-28; the 11-29 semantics
        # restore): a stand that PENETRATES a blocking column by less than
        # RAZOR_MIN_OVERLAP (0 < overlap < 0.05, the 0.716 class) is not a
        # candidate at all - its corridor is decided by an epsilon. A FLUSH
        # stand (overlap 0, the 6.7 class, where clamps land analytically) is
        # the safest family and stays. Dropped from GENERATION, reported by
        # name below.
        thin = {s for s in seats if G.razor_depth(sol, s) > 0.0}
        self.thin = thin
        # (the slide part of the seat filter is GONE, per the user's ruling: a
        # zero-margin stand stays a legal ENDPOINT - the eligibility now lives
        # on the graph's out-edges, hh_geom.reach/can_launch)
        seats = [s for s in seats if s not in thin]
        maps = G.reach_region_data(sol, self.cur, seats,
                                   max_cost=MAX_COST_ROUTE,
                                   launch_gate=not LEGACY)
        dt = time.time() - t0
        out = (maps, seats, thin)
        self.reach_cache[key] = out
        try:
            pickle.dump(self.reach_cache, open(REACH_CACHE, 'wb'))
        except Exception:
            pass
        if TIMING:
            print('  world %d: lattice+razor+reach %.1fs (cache %d)'
                  % (self.i, dt, len(self.reach_cache)), file=sys.stderr)
        return out

    # -- the movement face ---------------------------------------------------
    def goto(self, seat):
        """The clamp-leg route to a seat, each leg a smooth turn + a generous
        hold (the clamp absorbs the surplus) + the settle."""
        legs = G.plan_route(self.solids(), self.cur, seat)
        if legs is None:
            raise SystemExit('beat %d: no clamp route from (%.2f,%.1f,%.2f) to '
                             'the seat (%.2f,%.1f,%.2f) - pick another seat '
                             '(the compiler refuses to guess a walk)'
                             % (self.i, self.cur[0], self.cur[1], self.cur[2],
                                seat[0], seat[1], seat[2]))
        self.walk_route(legs)
        return self.f

    def flush_face(self, leg, climb):
        """The face the body is stopped AT just before the step lifts it, read
        off the blocker cell (not off press's post-step estimate): moving along
        `ax` with sign `sgn`, the plane met is cell c (up-axis) or c+1
        (down-axis), and the body rests half a body away from it."""
        ax, sgn = leg['ax'], leg['sgn']
        c = climb[2][0] if ax == 'x' else climb[2][2]
        plane = float(c) if sgn > 0 else float(c + 1)
        return plane - sgn * G.HALF

    def leg_plan(self, leg, pose, vel, tol=0.05):
        """The held-frame plan for one route leg, and where it leaves the body:
        (segments, arrival pose, exit velocity); segments are ('hold', frames,
        settle) or ('press', frames) for a leg that ends against a wall.

        EVERY CLAIM IS FORWARD-SIMULATED. Each segment's frames are run through
        hh_geom.integrate (the same accel/decel exponentials, the flush clamp
        that zeroes the axis, the stepUp that lifts and re-applies the tick's
        move, the slide to the game's exact-rest epsilon) and the pose the leg
        claims is what that simulation says the game will REACH - never a
        geometric ideal the hold happens to be named after. A leg whose
        simulation disagrees with the route's node, or that would walk off the
        support, raises: the caller takes another seat. That is rule B of the
        architecture note (a generous hold is not trusted until its stop is
        simulated) and rule A's climb case in one mechanism.

        CLIMB LEGS: a leg that meets a 1-tall riser is solved to the flush face
        with `hold_for_contact` (the collision eats the slide, so solving with
        it would under-run the face). If the route's node is essentially the
        post-step position, no second hold is emitted - the leg ENDS on the
        step, which is the only way a one-cell-wide perch is reachable at all
        (the walk cannot express a stop within ~0.42 m of the face). Otherwise a
        second hold is solved from rest at the post-step pose."""
        ax, sgn, seat = leg['ax'], leg['sgn'], leg['seat']
        axis = ((1 if sgn > 0 else -1) if ax == 'x'
                else (2 if sgn > 0 else -2))
        segs = []
        if leg['kind'] == 'drop_open_land':
            # THE DOL LEG (the 11-29 dropped_open_land tier): the open-
            # landing descent. The claim is the REST after the landing + the
            # post-landing travel (unpinned - the odometry family, the worst
            # tier). The (A) integer-frame ledger (hh_geom.open_fall_ledger,
            # the same true source as integrate's open-fall branch) gives the
            # landing exactly; the post-landing rest grid = walk_model from
            # the landing velocity (the same source the emission resumes
            # with). The hold is SOLVED by forward-sim - the architecture
            # rule: no generous hold is trusted until its stop is simulated.
            sol = self.solids()
            # THE SHARED PREDICATE (the v66 B1 ruling): the final_close
            # picker prices candidates through this same function - one
            # press precondition, two consumers, no second set.
            ok, why, (along_e, perp_e, feet_e) = G.dol_press_ok(
                sol, pose, vel, ax, sgn)
            if not ok:
                raise AssertionError('the DOL leg ' + why)
            cur_along = pose[0] if ax == 'x' else pose[2]
            d_edge = (along_e - cur_along) * sgn
            fa = 1.0 - math.exp(-G.K_GROUND_ACCEL * G._DT)
            v = 0.0
            d = 0.0
            n_cross = 0
            while d < d_edge:
                v += (G.WALK_TARGET - v) * fa
                d += v * G._DT
                n_cross += 1
            pos_e = cur_along + sgn * d     # the crossing frame end
            x_e = pos_e if ax == 'x' else perp_e
            z_e = perp_e if ax == 'x' else pos_e
            lf = G.land_feet(sol, x_e, z_e, feet_e, ax)
            if lf is None or not (0.5 <= feet_e - lf <= G.DROP_MAX):
                raise AssertionError('the DOL leg has no legal landing (%s)'
                                     % lf)
            kstar, drift, v_land = G.open_fall_ledger(feet_e - lf, v)
            land_along = pos_e + sgn * drift
            x_l = land_along if ax == 'x' else perp_e
            z_l = perp_e if ax == 'x' else land_along
            if not G.in_platform(x_l, z_l) or not G.seat_ok(
                    sol, (round(x_l, 3), lf, round(z_l, 3))):
                raise AssertionError('the DOL landing is not a stand (%s)'
                                     % (land_along,))
            want = seat[0] if ax == 'x' else seat[2]
            vx = (sgn * v_land) if ax == 'x' else 0.0
            vz = (sgn * v_land) if ax == 'z' else 0.0
            n_post = None
            for np_ in range(0, 40):
                da, _dp, _va, _vp, _k = G.walk_model(np_, vx, vz, axis)
                if abs(land_along + da - want) <= G.CLAIM_BAND:
                    n_post = np_
                    break
            if n_post is None:
                raise AssertionError('the DOL rest grid does not reach the '
                                     'seat %s (landing at %.3f)'
                                     % (seat, land_along))
            n = n_cross + kstar - 1 + n_post
            end, vel2, ev = G.integrate(sol, pose, vel, ax, sgn, n)
            if end is None or ev not in ('fall', 'rest'):
                raise AssertionError('the DOL forward-sim did not rest '
                                     '(ev %s at %s)' % (ev, end))
            got = end[0] if ax == 'x' else end[2]
            if abs(got - want) > G.CLAIM_BAND + 1e-3:
                raise AssertionError('the DOL claim %.4f misses the seat '
                                     '%.4f by %.4f' % (got, want,
                                                       abs(got - want)))
            segs.append(('hold', n, G.coast_frames(v_land)))
            return (segs, end, vel2, 'dropped_open_land')
        if leg['kind'] != 'transit':
            want = seat[0] if ax == 'x' else seat[2]
            n = G.leg_frames(max(abs(want - (pose[0] if ax == 'x' else
                                             pose[2])), leg['dist']))
            end, _v, ev = G.integrate(self.solids(), pose, vel, ax, sgn, n)
            if end is None or ev != 'wall' or max(abs(a - b) for a, b in
                                                  zip(end, seat)) > 1e-3:
                raise AssertionError('the generous hold to %s does not stop at '
                                     'the wall (%s at %s)' % (seat, ev, end))
            segs.append(('press', n))
            return (segs, (seat[0], seat[1], seat[2]), (0.0, 0.0),
                     {'drop': 'dropped',
                      'drop_open': 'dropped_open'}.get(leg['kind'], 'fixed'))
        pose_now, vel_now = pose, vel
        stepped = False
        for climb in leg['climbs']:
            flush = self.flush_face(leg, climb)
            here = pose_now[0] if ax == 'x' else pose_now[2]
            n = G.hold_to_press(abs(flush - here), vel_now[0], vel_now[1], axis)
            segs.append(('hold', n, G.coast_frames(G.WALK_TARGET)))
            pose_now, vel_now, ev = G.integrate(self.solids(), pose_now,
                                                vel_now, ax, sgn, n)
            if pose_now is None or pose_now[1] != climb[1]:
                raise AssertionError('the climb leg to %s did not lift (feet %s, '
                                     'wanted %s, event %s)'
                                     % (seat, None if pose_now is None else
                                        pose_now[1], climb[1], ev))
            stepped = True
        want = seat[0] if ax == 'x' else seat[2]
        here = pose_now[0] if ax == 'x' else pose_now[2]
        # THE LEVEL CONTRACT (loud, never adjusted): a transit changes the
        # body's level exactly once per riser it meets - no more, no less. The
        # first beat-38 fix broke this: the graph offered a node at feet 55
        # reached by a 3.2 m transit carrying ZERO risers (the body would be
        # inside the scaffold cell, not on top of it), the model certified the
        # route, and the game simply never climbed - 12 beats came back POSE.
        # Refusing here makes the compiler look for a route that steps.
        if abs(seat[1] - (pose[1] + len(leg['climbs']))) > 1e-6:
            raise AssertionError('the leg to %s carries %d riser(s) so it ends '
                                 'at feet %.0f, but the node is at feet %.0f - '
                                 'the node level and the climb count disagree'
                                 % (seat, len(leg['climbs']),
                                    pose[1] + len(leg['climbs']), seat[1]))
        if stepped and abs(want - here) < G.TRANSIT_MIN:
            # the leg ENDS on the step: a different mechanism, a different
            # measured tier (see RESID)
            return segs, pose_now, vel_now, 'climbed_end'
        n = G.hold_for(abs(want - here), vel_now[0], vel_now[1], axis)
        segs.append(('hold', n, G.coast_frames(G.WALK_TARGET)))
        end, ev2, ev = G.integrate(self.solids(), pose_now, vel_now, ax, sgn, n)
        if end is None:
            raise AssertionError('the leg to %s walks off the support' % (seat,))
        if max(abs(a - b) for a, b in zip(end, seat)) > 0.05:
            raise AssertionError('the leg claims %s but its own simulation '
                                 'stops at %s' % (str(seat), str(end)))
        return segs, end, ev2, ('climbed_coast' if stepped else 'odometry')

    def walk_route(self, legs):
        """Emit a whole route, threading the pose and velocity through every leg
        (each leg's plan is solved from where the PREVIOUS leg actually left the
        body - the emission and predict_track run the same sequence, which is
        what makes the claim the thing being audited)."""
        pose, vel = self.pose, (0.0, 0.0)
        for leg in legs:
            pose, vel = self.leg(self.re_solve(leg, pose, vel), pose, vel)
        self.cur, self.pose = legs[-1]['seat'] if legs else self.cur, pose
        g = self.g
        g.x, g.y, g.z = pose
        g._walkVx, g._walkVz = vel
        if legs:
            self.cur = legs[-1]['seat']
        return self.f

    def leg(self, leg, pose=None, vel=None):
        """The authoring face of one route leg: a smooth turn, then exactly the
        segments leg_plan chose. Returns the (pose, velocity) it leaves behind."""
        g = self.g
        pose = self.pose if pose is None else pose
        vel = (g._walkVx, g._walkVz) if vel is None else vel
        ax, sgn = leg['ax'], leg['sgn']
        yaw = G.YAW[(ax, sgn)]
        dyaw = (yaw - g.yaw + math.pi) % (2 * math.pi) - math.pi
        if abs(dyaw) > 0.001:
            self.f = g.face_gradual(self.f, yaw) + 12
        here = pose[0] if ax == 'x' else pose[2]
        if leg['kind'] == 'transit':
            d = (leg['seat'][0 if ax == 'x' else 2] - here) * sgn
            if d < -0.15:
                raise SystemExit('beat %d: a transit leg overshot its line by '
                                 '%.2f m - the walk model and the leg graph '
                                 'disagree' % (self.i, abs(d)))
        try:
            segs, pose, vel, _tier = self.leg_plan(leg, pose, vel)
        except AssertionError as e:
            raise SystemExit('beat %d: the seat %s is not authorable from the '
                             'claimed pose (%s) - the compiler refuses to pad '
                             'a hold' % (self.i, leg['seat'], str(e)[:80]))
        if _tier == 'dropped_open_land':
            self.dol_log.append((self.phase, (segs, pose)))
        for seg in segs:
            if seg[0] == 'press':
                self.hold(seg[1])
            else:
                self.hold(seg[1], seg[2])
        g.x, g.y, g.z = pose
        g._walkVx, g._walkVz = vel
        return pose, vel

    def re_solve(self, leg, pose, vel):
        """Re-derive a leg from the pose the PREVIOUS leg actually left the body
        at, instead of the lattice node the graph planned from.

        WHY THIS EXISTS (beat 34's root cause, measured 11-28): a hold can only
        be expressed in whole frames, so the claim of a transit lands up to the
        0.04 m solve band away from its node - and at a stand whose perpendicular
        sits 0.015 m off a cell boundary, that shift changes WHICH COLUMNS the
        body spans, so the next leg runs into a wall the graph never saw. The
        graph is right about the route and wrong about the pose; this fixes the
        pose with the graph's own vocabulary (transit_leg / leg_clamp), never by
        touching a threshold. If the route's target is genuinely unreachable from
        where the body really is, this returns None and the seat is refused - the
        compiler then looks for a stand whose whole claim chain composes."""
        if leg['kind'] != 'transit':
            return leg
        ax, sgn = leg['ax'], leg['sgn']
        want = leg['seat'][0 if ax == 'x' else 2]
        t = G.transit_leg(self.solids(), pose, ax, want)
        if t is None:
            return leg
        # the node STAYS the node: only the corridor (which columns the body
        # spans on the way) is re-derived from the real pose. leg_plan then
        # forward-simulates and refuses if the node is not actually reachable.
        return dict(t, seat=leg['seat'])

    def predict_track(self, legs):
        """The claim: the pose the model says the game will be AT REST in after
        `legs`, plus the per-axis tier that says how much the game may disagree -
        computed by the same leg_plan the emission uses. None when a leg is not
        authorable from the claimed pose (the caller takes another seat, it does
        not guess a hold)."""
        pose, vel = self.pose, (0.0, 0.0)
        state = dict(self.axis)
        RANK = ['fixed', 'odometry', 'climbed_end', 'climbed_coast',
                'dropped', 'dropped_open', 'fall_inplace',
                'dropped_open_land']
        # THE TIER RULE (the 11-29 ruling A, item 2 - a rule, not a
        # threshold): a stand's tier per axis is the WORST tier on the chain
        # since the last PINNED state on that axis. A pin (a clamp writes the
        # coordinate: fixed; a step writes it: climbed_end / climbed_coast; a
        # drop's post-landing same-axis clamp: dropped / dropped_open, all
        # 0.0000-0.0005 measured) RESETS the axis to its own tier. An
        # unpinned leg (a transit's odometry claim, the dropped_open_land
        # drift landing) carries the chain worst forward - the claim of every
        # stand reached through non-collision legs since the landing inherits
        # that landing's error, and the belt/slide gates charge 3 x RESID of
        # the inherited tier. fall_inplace writes only the vertical (the
        # horizontal coordinates are untouched): the axes keep whatever they
        # had. (The pre-ruling code was a monotone per-axis max with NO reset
        # - a clamp after a loose leg could never restore the axis.)
        PIN_TIERS = {'fixed', 'climbed_end', 'climbed_coast', 'dropped',
                     'dropped_open'}
        try:
            for leg in legs:
                _segs, pose, vel, tier = self.leg_plan(self.re_solve(leg, pose,
                                                                     vel),
                                                       pose, vel)
                if tier == 'fall_inplace':
                    continue
                if tier in PIN_TIERS:
                    state[leg['ax']] = tier
                else:
                    state[leg['ax']] = max(state[leg['ax']], tier,
                                           key=RANK.index)
        except AssertionError:
            return None, None
        return pose, state

    def hold(self, n, coast=8, key='w'):
        """`n` held frames then `coast` frames of silence. A leg that ends in a
        collision passes 8 (the wall stopped the body, there is no slide left to
        wait out); a leg over free ground passes what walk_model says the slide
        needs (42 from the cruise pace) so that the pose the beat is certified
        at is the state the game actually came to rest in."""
        g = self.g
        g.at(self.f)
        g.actions.append({'at_frame': self.f + 1, 'action': 'hold', 'key': key,
                          'until_frame': self.f + 1 + n})
        self.f = self.f + 1 + n + coast + 2
        g.at(self.f)
        return self.f

    # -- the aim face ---------------------------------------------------------
    def aim_at(self, pt, cell, label):
        """A smooth action-tier turn onto the confirmed face point, then the
        click. The beat's declared truth rides into the spec."""
        g = self.g
        landed = g.look_point(self.f, *pt)
        self.f = landed + 25
        g.click(self.f, 'right')
        self.beats.append({'beat': label, 'frame': self.f, 'kind': 'place',
                           'cell': list(cell)})
        self.f = g._now() + 20
        return self.f

    def planks(self):
        # A dig leaves the hand empty on purpose (bare hands = breakSpeed 1.0),
        # so the placement's supply check must be able to PICK a loaded slot
        # again rather than index the ledger with None.
        if self.sel is None or self.count[self.sel] <= 0:
            nxt = next((i for i in (0, 2) if self.count.get(i, 0) > 0), None)
            if nxt is None:
                raise SystemExit('out of planks at beat %d' % self.i)
            self.g.select(self.f, nxt + 1)
            self.f += 30
            self.sel = nxt
        self.count[self.sel] -= 1

    # The non-plank supply's slot map (1-based hotbar key = slot index + 1).
    # The bed (slot 1) is the craft's product - one use, the count is exact.
    # Gate 247 house v2: the glass pane (slot 3, five window panes) and the
    # door (slot 4, two leaves) are pre-staged scene items. Each has one
    # slot, and the wrong slot means the supply order is broken, not a
    # reroute - the planks' twin (pick a loaded slot) does not apply.
    ITEM_SLOT = {'bed': 1, 'glass_pane': 3, 'door': 4}

    def select_item(self, name):
        slot = self.ITEM_SLOT.get(name)
        if slot is None:
            raise SystemExit('no supply model for item %s' % name)
        if self.count.get(slot, 0) <= 0:
            raise SystemExit('beat %d: %s is not in slot %d (the supply '
                             'order is wrong)' % (self.i, name, slot))
        if self.sel != slot:
            self.g.select(self.f, slot + 1)   # 1-based: slot 1 = the '2'
            self.f += 30
        self.sel = slot
        self.count[slot] -= 1

    def place(self, C, hint=None, item='planks'):
        """Candidates come from the port on the LIVE ledger (the survey
        proved the port and the game agree on 600/600 taps, cell + normal +
        distance); each one is re-priced by its certified belt and by the
        clamp-route to its stand. Nothing is chosen because a table said so
        for a world that no longer matches."""
        C = tuple(C)
        self.i += 1
        if C in self.solids():
            raise SystemExit('beat %d: %s is already on the ledger' % (self.i, C))
        if hint:
            self.g.hint(self.f, hint)
            self.f += 40
        boundary = boundary_on(self.phase)
        maps, seats, thin = self.world_maps(boundary)
        cost_map, prev, degree, hubs, lat, nodes = maps
        # 11-28 (the user's ruling): the graph runs BEFORE the aim search. The
        # Dijkstra is cheap (with the out-edge eligibility cached); `solve_cell`
        # is not (face samples x dda, per seat). Handing it the whole 6960-node
        # lattice was both the 18-minute compile and the depth regression: the
        # global cut by ray length kept only the stands NEAREST the block, which
        # are the ones no route reaches.
        t0 = time.time()
        if LEGACY:
            # the v37 arm: the aim pool is the ray-length top-N over every seat
            # (the pre-R6 selection - the diagnostic that showed the pool, not
            # the graph, was the silent filter)
            cands = G.solve_cell(C, self.solids(), seats)[:POOL_SEATS]
        else:
            # R7 (the 11-29 completion): the pool IS the reachable set,
            # uncapped - cost never filters, it only orders the choice. A
            # top-N over any single metric is a silent filter (R6): the
            # ray-length cut did it in v38-40, the route-cost cap did it in
            # v48 (the open pre-window world reached 4669 nodes; the cap's
            # 1200 kept only cost <= 7.7 and left the whole feet-56 t2-top
            # family - 551 seats, 25 legal rays each, cost >= 17.5 - outside
            # the pool, so ring #1 had cands = 0).
            pool = [s for s in seats if s in prev or s == self.cur]
            cands = G.solve_cell(C, self.solids(), pool, per_seat=4)
        if TIMING:
            print('  beat %d: solve %.1fs (seats %d cands %d)'
                  % (self.i, time.time() - t0, len(seats), len(cands)),
                  file=sys.stderr)
        self.stats['razor'] = self.stats.get('razor', 0) + len(thin)
        self.stats['cands'] += len(cands)
        if not cands:
            raise SystemExit('beat %d: %s has NO candidate aim on the current '
                             'ledger (its support cell is missing - check the '
                             'phase order)' % (self.i, C))
        by_seat = {}
        for (L, seat, name, pt, yaw, pitch) in cands:
            by_seat.setdefault(tuple(seat), []).append((L, name, pt, yaw, pitch))

        def price(s):
            # a level change is already priced inside the route (LIFT_COST per
            # level); LIFT_PENALTY adds the strategic weight: a stand on
            # another level is the last resort. DEGREE_REWARD buys ESCAPABILITY
            # - a 1-wide perch with one way out (and no legal drop) is how v14
            # beat 39 trapped its own builder, so the graph's out-edge count is
            # part of the price, not an afterthought.
            return (cost_map[s] + LIFT_PENALTY * abs(s[1] - self.cur[1])
                    - DEGREE_REWARD * min(degree.get(s, 0), 4)
                    - 0.4 * G.seat_exactness(self.solids(), s))
        reach_seats = sorted((s for s in by_seat if s in prev),
                             key=lambda s: (price(s), s))
        if os.environ.get('HH_DUMP_REACH') == str(self.i):
            for n in sorted(prev, key=lambda q: (-q[1], q[0], q[2])):
                print('  reach (%.2f,%.0f,%.2f) cost %.2f%s'
                      % (n[0], n[1], n[2], cost_map[n],
                         '  <- CAND' if n in by_seat else ''), file=sys.stderr)
            print('  candidates not reached:', file=sys.stderr)
            for s in sorted(by_seat, key=lambda q: (-q[1], q[0], q[2]))[:60]:
                if s not in prev:
                    print('    (%.2f,%.0f,%.2f)' % s, file=sys.stderr)
        if not reach_seats:
            hi = sorted(prev, key=lambda n: -n[1])[:8]
            raise SystemExit('beat %d: %s - %d candidate aims on %d seats, NONE '
                             'reachable by the walk model from (%.2f,%.1f,%.2f)'
                             '; the walk model reaches %d nodes, its highest: %s'
                             % (self.i, C, len(cands), len(by_seat),
                                self.cur[0], self.cur[1], self.cur[2], len(prev),
                                ['(%.1f,%.0f,%.1f)' % n for n in hi]))
        t0 = time.time()
        best = self.choose(cands, by_seat, cost_map, prev, degree, reach_seats,
                           C, hubs, lat=lat, nodes=nodes)
        if TIMING:
            print('  beat %d: choose %.1fs (reach_seats %d)'
                  % (self.i, time.time() - t0, len(reach_seats)), file=sys.stderr)
        _, seat, name, pt, yaw, pitch, L, belt, legs, state, node = best
        self.axis = state
        if os.environ.get('HH_TRACE'):
            print('  b%-3d %-14s from (%.2f,%.0f,%.2f) -> seat (%.2f,%.0f,%.2f)'
                  ' ex%d belt %.2f cost %.2f reach %d legs %s'
                  % (self.i, str(C), self.cur[0], self.cur[1], self.cur[2],
                     seat[0], seat[1], seat[2],
                     G.seat_exactness(self.solids(), seat), belt, best[0],
                     len(prev),
                     [(l['ax'], l['sgn'], l['kind'], round(l['dist'], 2))
                      for l in legs]), flush=True)
        self.walk_route(legs)
        # the router keeps walking in the lattice's vocabulary; the beat is
        # certified (and audited) at the model's claimed pose
        self.cur, self.pose = node, seat
        if item == 'planks':
            self.planks()
        else:
            self.select_item(item)
        g = self.g
        dyaw = (yaw - g.yaw + math.pi) % (2 * math.pi) - math.pi
        landed = g._gradual_aim(self.f, dyaw, pitch - g.pitch, 2.0, 0.15, 0.6)
        g.yaw = (g.yaw + dyaw + math.pi) % (2 * math.pi) - math.pi
        g.pitch = pitch
        self.f = landed
        self.ledger.add(C)
        self.beats.append({'beat': 'p%02d-%s' % (self.i, f'{C[0]},{C[1]},{C[2]}'),
                           'frame': landed + 25, 'kind': 'place', 'cell': list(C),
                           'support': [C[0] - G.FACE_N[name][0],
                                       C[1] - G.FACE_N[name][1],
                                       C[2] - G.FACE_N[name][2]],
                           'face': list(G.FACE_N[name]), 'seat': list(seat),
                           'tol': belt, 'belt': belt,
                           'axis': state,
                           'point': list(pt), 'confirmed':
                           bool(G.solutions(C, self.store))})
        g.click(landed + 25, 'right')
        self.f = g._now() + 22
        return self.f

    def block_hardness(self, name):
        """The DATA (assets/data/blocks/<name>.json), never a constant: the
        game's hold length is `kBreakBaseSeconds x hardness / breakSpeed`
        (item.hpp:480, game_interaction.cpp:729) and the dismantle digs with
        bare hands (breakSpeed 1.0, game_interaction.cpp:2784)."""
        return HARDNESS_CACHE.setdefault(
            name, json.load(open(os.path.join(
                '/home/shmilee/project/TokenMine.cpp/assets/data/blocks',
                name + '.json'))).get('properties', {}).get('hardness', 0.0))

    def mine(self, C, block='planks', hint=None):
        """A DIG beat: the dismantle's twin of `place`, same gates.
        The candidate is a point INSIDE the target cell's own exposed face (the
        face whose outward neighbour is air): the game's requirement is the
        mirror of a placement - `targetBlock()` must return the TARGET, not a
        support, so `support_of` says "the hit cell is the cell itself". The
        hold is the data-driven break time plus the release margin the guide
        demos have always used, and the surplus is harmless: breakBlock runs
        the moment progress passes the duration and the cell is air after
        that, so a longer hold simply starts digging the next block the ray
        finds - which is why the margin is small and the click is bounded."""
        C = tuple(C)
        self.i += 1
        if C not in self.ledger:
            raise SystemExit('beat %d: %s is not on the ledger - nothing to dig '
                             '(the dismantle order is wrong)' % (self.i, C))
        if hint:
            self.g.hint(self.f, hint)
            self.f += 40
        boundary = boundary_on(self.phase)
        maps, seats, _thin = self.world_maps(boundary)
        cost_map, prev, degree, hubs, lat, nodes = maps
        sol = self.solids()
        t0 = time.time()
        if LEGACY:
            cands = G.solve_cell(C, sol, seats, hit_target=C)[:POOL_SEATS]
        else:
            # the uncapped reachable pool (the 11-29 completion of R7, see
            # place()); cost never filters, it only orders the choice
            pool = [q for q in seats if q in prev or q == self.cur]
            cands = G.solve_cell(C, sol, pool, per_seat=4, hit_target=C)
        if TIMING:
            print('  beat %d: solve %.1fs (seats %d cands %d)'
                  % (self.i, time.time() - t0, len(seats), len(cands)),
                  file=sys.stderr)
        self.stats['cands'] += len(cands)
        if not cands:
            raise SystemExit('beat %d: %s has no candidate aim at its own '
                             'exposed face from any stand on the lattice'
                             % (self.i, C))
        by_seat = {}
        for (L, seat, name, pt, yaw, pitch) in cands:
            by_seat.setdefault(tuple(seat), []).append((L, name, pt, yaw, pitch))
        reach_seats = sorted((s for s in by_seat if s in prev),
                             key=lambda s: (cost_map[s], s))
        if not reach_seats:
            raise SystemExit('beat %d: %s - %d candidate aims, none reachable '
                             'by the walk model from (%.2f,%.1f,%.2f)'
                             % (self.i, C, len(cands), self.cur[0], self.cur[1],
                                self.cur[2]))
        best = self.choose(cands, by_seat, cost_map, prev, degree, reach_seats,
                           C, hubs, support_of=lambda cell, n: cell,
                           lat=lat, nodes=nodes)
        _, seat, name, pt, yaw, pitch, L, belt, legs, state, node = best
        self.axis = state
        if os.environ.get('HH_TRACE'):
            print('  b%-3d DIG %-12s from (%.2f,%.0f,%.2f) -> seat (%.2f,%.0f,'
                  '%.2f) belt %.2f cost %.2f legs %s'
                  % (self.i, str(C), self.cur[0], self.cur[1], self.cur[2],
                     seat[0], seat[1], seat[2], belt, best[0],
                     [(l['ax'], l['sgn'], l['kind'], round(l['dist'], 2))
                      for l in legs]), flush=True)
        self.walk_route(legs)
        self.cur, self.pose = node, seat
        g = self.g
        dyaw = (yaw - g.yaw + math.pi) % (2 * math.pi) - math.pi
        landed = g._gradual_aim(self.f, dyaw, pitch - g.pitch, 2.0, 0.15, 0.6)
        g.yaw = (g.yaw + dyaw + math.pi) % (2 * math.pi) - math.pi
        g.pitch = pitch
        self.f = landed
        # bare hands (breakSpeed 1.0): the hotbar's tool must stay untouched,
        # and the dig is the LAST phase, so nothing downstream can be harmed
        if self.sel is not None:
            g.select(self.f, 9)                   # the empty slot
            self.f += 30
            self.sel = None
        seconds = BREAK_BASE_SECONDS * self.block_hardness(block) + DIG_MARGIN
        frames = int(round(seconds * 60))
        g.mine(landed + 25, seconds)
        self.beats.append({'beat': 'm%02d-%s' % (self.i, f'{C[0]},{C[1]},{C[2]}'),
                           'frame': landed + 25, 'kind': 'mine', 'cell': list(C),
                           'support': list(C), 'face': list(G.FACE_N[name]),
                           'seat': list(seat), 'tol': belt, 'belt': belt,
                           'axis': state, 'point': list(pt),
                           'hold_frames': frames, 'block': block})
        self.ledger.discard(C)
        self.f = landed + 25 + frames + 22
        return self.f

    def choose(self, cands, by_seat, cost_map, prev, degree, reach_seats, C,
               hubs, support_of=None, lat=None, nodes=None):
        """THE beat gate, shared by the build and the dismantle: a candidate is
        admissible only when (a) the walk can be authored to its stand and the
        route's own forward simulation agrees with the pose it claims, (b) every
        LOOSE axis of that pose has a material slide margin at least 3x the tier
        that pinned it, and (c) the frozen-direction belt covers the same
        error, per axis. `support_of` says which cell the ray must hit: the
        block under a new one (the place default) or the block itself (a dig).
        Loud on failure, with the reason for every stand it tried."""
        def price(s):
            # a level change is already priced inside the route (LIFT_COST per
            # level); LIFT_PENALTY adds the strategic weight: a stand on
            # another level is the last resort. DEGREE_REWARD buys ESCAPABILITY
            # - a 1-wide perch with one way out (and no legal drop) is how v14
            # beat 39 trapped its own builder, so the graph's out-edge count is
            # part of the price, not an afterthought.
            return (cost_map[s] + LIFT_PENALTY * abs(s[1] - self.cur[1])
                    - DEGREE_REWARD * min(degree.get(s, 0), 4)
                    - 0.4 * G.seat_exactness(self.solids(), s))
        best = None
        rejected = []                        # the failure report's face
        # THE EXIT INVARIANT, TRUE FORWARD REGION (the 11-29 second-ruling
        # fix): a seat is a TRAP when NO two-axis launch hub is reachable
        # from it by walking the graph's FULL out-adjacency (hh_geom.
        # region_has_hub - the same edges the routes use). The old
        # tree-subtree test read the shortest-path-tree children, which
        # flagged every flush-wall drop claim as a trap: the claim's own
        # axis margin is zero by construction and its tree siblings route
        # via their own drops, so the subtree was the seat alone - while
        # the true region (the courtyard / the platform) held hubs two
        # legs away. v46's straddle pocket is still caught: its true
        # forward region IS the 6-node closure, hubs zero.
        # NO SEAT-LEVEL BUDGET ON THE SELECTION PATH (the 11-29 ruling, after
        # the third R6 manifestation): the per-tier sample quota sampled the
        # six cheapest seats of each tier BEFORE the exit invariant ran - and
        # the cheap end of the feet-57 tier was exactly six closed-pocket
        # traps, so the viable ring-top seats (rank #7+, (4.8,57,-7.5) price
        # 8.60) never got a hearing. Every candidate seat now runs the full
        # criterion chain; the iteration is price-ascending with an EXACT
        # early exit below (an identity, not a budget - it provably cannot
        # change the winner). Diversity is the price's job (LIFT_PENALTY and
        # friends), never a hidden sample.
        reach_seats = sorted(reach_seats, key=lambda s: (price(s), s))
        # final cost = price - 2.0*belt + 0.25*L, with belt <= the ladder's
        # 0.60 top and L >= solve_cell's 0.55 floor  =>  cost >= price - 1.0625
        EARLY_EXIT_SLACK = 2.0 * 0.60 - 0.25 * 0.55
        for s in reach_seats:
            if best is not None and best[0] <= price(s) - EARLY_EXIT_SLACK:
                break
            # THE EXIT INVARIANT (the 11-29 ruling): the seat the builder
            # occupies after this beat must not be a trap - no two-axis
            # launch hub anywhere in its forward reachable region (the only
            # exemption: the piece's final beat, the closing pose). A seat
            # whose region is a closed pocket lets every NEXT beat's route
            # die in predict_track's honest re-simulation - v46's beat 45
            # (12 x unauthorable from the door straddle) is the specimen.
            if self.i != TOTAL_BEATS and not G.region_has_hub(
                    self.solids(), s, hubs, lat, nodes,
                    launch_gate=not LEGACY):
                rejected.append(('trap: closed region', s, 'any'))
                continue
            legs = G.route_of(prev, s, self.cur)
            # PER-AXIS tier + the claim, both from leg_plan (one source): a
            # clamp WROTE that coordinate (0.000); a leg that ENDS on a step
            # wrote it too (climbed_end, 0.0005 at n=10); a leg that stepped and
            # then kept coasting measures the same (climbed_coast, 0.0005 at
            # n=9); a plain transit carries the walk's error; a drop's
            # post-clamp writes nothing. predict_track folds the tiers and
            # refuses (None) any route whose simulation contradicts its claim.
            pose, state = self.predict_track(legs)
            if pose is None:
                # AN HONEST REFUSAL, NOT A BUG TO FIX (the 11-29 note): a
                # route whose leg breaks the LEVEL CONTRACT (v46's sliver x6:
                # "carries 0 riser(s) so it ends at feet 55, but the node is at
                # feet 56") is a walk the model cannot emit - leg_plan's
                # loud-fail is doing its job. The stand itself is clear of the
                # razor floor (sub-floor penetration only): thin seats never
                # enter the aim pool, so a refused stand here is not one the
                # belt could certify.
                rejected.append(('unauthorable', s, 'any'))
                continue
            # THE SPAN CONTRACT (the 11-29 second-ruling fix - re_solve's
            # docstring root cause made into a SEAT gate): the graph's edges
            # exist at the NODE's body span; a claim a few cm off the node
            # whose span differs (it crossed a boundary line) runs the NEXT
            # beat's first leg through a corridor the graph never saw. The
            # specimen (beat 72 stall): the slab2 #2 claim x = 4.285 crossed
            # the 4.0 line into the T1 column's 0.015 slice, and every door-
            # crossing route from the next beat died on the ring corner above
            # the dug window (3,55,-4) - all 2904 candidate seats unauthorable
            # through one shared first leg. A flush claim (a clamp wrote the
            # coordinate ONTO the boundary line, cols strict-touch = the node's
            # own span) passes - the flush family stays the safest. Rejecting
            # here makes the compiler take a stand whose claim chain composes,
            # instead of burning the whole pool on the shared dead first leg.
            if any(G.cols(pose[0 if a == 'x' else 2])
                   != G.cols(s[0 if a == 'x' else 2]) for a in ('x', 'z')):
                rejected.append(('span flip', s, 'any'))
                continue
            need = (belt_floor_old(state) if os.environ.get('HH_BELT_OLD')
                    else belt_floor(state))
            # THE SEAT SIDE, per axis: the arrival uncertainty of the leg that
            # pinned it. 0.015 m of margin is enough when the pinning leg ended
            # in a collision or a step (<= 0.003 m measured) and not enough when
            # the body coasted in - the two used to be one gate, which is what
            # banned every knife-edge stand of beat 34 including the ones the
            # game hits to a thousandth. Crossing stability is a different
            # quantity and lives on the leg side (leg_plan / integrate refuse a
            # leg whose simulation changes the corridor).
            loose = [ax for ax in ('x', 'z') if state[ax] != 'fixed']
            slid = {ax: G.slide_margin(self.solids(), pose, ax) for ax in loose}
            if any(slid[ax] < slide_floor(state, ax) for ax in loose):
                rejected.append(('slide %s' % ','.join(
                    '%s%.2f<%.2f' % (a, slid[a], slide_floor(state, a))
                    for a in loose), s, 'any'))
                continue
            for (L, name, pt, _y0, _p0) in by_seat[s]:
                yaw, pitch, _d, _ll = G.aim_angles((pose[0], pose[1] + G.EYE,
                                                    pose[2]), pt)
                n = G.FACE_N[name]
                sup = support_of(C, n) if support_of else (C[0] - n[0],
                                                           C[1] - n[1],
                                                           C[2] - n[2])
                belt = G.belt(pose, pt, sup, n, self.solids())
                if belt < need:
                    rejected.append(('belt %.2f<%.2f' % (belt, need), s, name))
                    continue
                # the per-axis gate: the tier is per axis, so the coverage test
                # has to be too (an aim across a face is forgiving along the
                # face and tight down it - charging the worst tier to both
                # coordinates is what banned the tower's own bootstrapping)
                bx, bz = G.belt_axes(pose, pt, sup, n, self.solids())
                if bx < slide_floor(state, 'x') or bz < slide_floor(state, 'z'):
                    rejected.append(('axisbelt x%.2f/z%.2f<%.2f/%.2f'
                                     % (bx, bz, slide_floor(state, 'x'),
                                        slide_floor(state, 'z')), s, name))
                    continue
                cost = price(s) - 2.0 * belt + 0.25 * L
                if best is None or cost < best[0]:
                    best = (cost, pose, name, pt, yaw, pitch, L, belt, legs,
                            state, s)
        if best is None:
            why = os.environ.get('HH_DEBUG_BEAT') == str(self.i)
            print('beat %d: %s - %d candidate aims but none with a certified '
                  'belt for its walk regime AND a route from (%.2f,%.1f,%.2f)%s'
                  % (self.i, C, len(cands), self.cur[0], self.cur[1],
                     self.cur[2], ':' if why else ':'), file=sys.stderr)
            if why:
                self.dump_rejects(rejected)
                print('   the stand has no way out:', file=sys.stderr)
                for line in G.start_diag(self.solids(), self.cur):
                    print('     ' + line, file=sys.stderr)
            raise SystemExit(1)
        if os.environ.get('HH_DEBUG_BEAT') == str(self.i):
            print('beat %d: %s chosen cost %.2f from (%.2f,%.0f,%.2f); '
                  'rejected:' % (self.i, C, best[0], self.cur[0], self.cur[1],
                                 self.cur[2]), file=sys.stderr)
            self.dump_rejects(rejected)
        return best

    def dump_rejects(self, rejected):
        """The failure report: one line per DISTINCT (reason, seat) - a beat
        that cannot compile says WHY for every candidate, never a bare count."""
        seen = set()
        for (r, s, name) in rejected:
            key = (r, s)
            if key in seen:
                continue
            seen.add(key)
            print('   %-10s (%.2f,%.0f,%.2f) %s'
                  % (r, s[0], s[1], s[2], name), file=sys.stderr)

    def dwell(self, frames):
        self.g.at(self.f + frames)
        self.f = self.g._now()
        return self.f

    # -- the whole build ------------------------------------------------------
    def bed_step(self):
        """One beat of the bed chain (the 11-29 D2 order): the phase's three
        markers advance craft -> place -> sleep. The sleep's LOUD
        night-window assert is at its emit frame (t in [0.5,1.0): the scene
        starts at t0 0.75, the day is 36000 frames - over the window = the
        chain moves after t1, reported with the chosen t)."""
        step = self._bed_step_n
        self._bed_step_n += 1
        g = self.g
        if step == 0:
            self.i += 1
            # CRAFT: a stand with a legal ray on the table ITSELF (the
            # mine's hit_target form - the interaction's targetBlock must be
            # the table), the RMB open, then the 12 clicks: 3 wool into the
            # grid's middle row (g3,g4,g5), 3 planks into the bottom row
            # (g6,g7,g8) - the bed's shaped pattern (top row empty), one
            # click one recipe, the bed into h1 (the wool's emptied slot)
            boundary = boundary_on(self.phase)
            maps, seats, _thin = self.world_maps(boundary)
            cost_map, prev, degree, hubs, lat, nodes = maps
            pool = [q for q in seats if q in prev or q == self.cur]
            cands = G.solve_cell(TABLE_CELL, self.solids(), pool, per_seat=4,
                                 hit_target=TABLE_CELL)
            if not cands:
                raise SystemExit('beat %d: the table %s has no open stand on '
                                 'the current ledger' % (self.i, TABLE_CELL))
            by_seat = {}
            for (L, seat, name, pt, yaw, pitch) in cands:
                by_seat.setdefault(tuple(seat), []).append(
                    (L, name, pt, yaw, pitch))
            reach_seats = sorted((s for s in by_seat if s in prev),
                                 key=lambda s: (cost_map[s], s))
            if not reach_seats:
                raise SystemExit('beat %d: the table stand is unreachable '
                                 'from (%.2f,%.1f,%.2f)'
                                 % (self.i, self.cur[0], self.cur[1],
                                    self.cur[2]))
            best = self.choose(cands, by_seat, cost_map, prev, degree,
                               reach_seats, TABLE_CELL, hubs,
                               support_of=lambda cell, n: cell, lat=lat,
                               nodes=nodes)
            _, seat, name, pt, yaw, pitch, L, belt, legs, state, node = best
            self.axis = state
            self.walk_route(legs)
            self.cur, self.pose = node, seat
            dyaw = (yaw - g.yaw + math.pi) % (2 * math.pi) - math.pi
            landed = g._gradual_aim(self.f, dyaw, pitch - g.pitch, 2.0, 0.15,
                                    0.6)
            g.yaw = (g.yaw + dyaw + math.pi) % (2 * math.pi) - math.pi
            g.pitch = pitch
            f_open = landed + 25
            g.click(f_open, 'right')
            self.f = g._now() + 20
            f = self.f + 5
            g.select(f, 2)                     # the food demo's key face
            f += 30
            f_first = f + 5
            for (slot, btn) in (('h1', 'left'),      # take the wool x3
                                ('g3', 'right'), ('g4', 'right'),
                                ('g5', 'right'),
                                ('h0', 'left'),      # take the planks x64
                                ('g6', 'right'), ('g7', 'right'),
                                ('g8', 'right'),
                                ('h0', 'left'),      # the 61 back
                                ('out', 'left'),     # one click one recipe
                                ('h1', 'left')):     # the bed into h1
                g.panel(f, 'table', slot, btn)
                f += 25
            g.tap(f, 'e', 6)                     # the panel close
            self.f = g._now() + 30
            self.count[0] -= 3                   # the planks' WWW-free PPP
            self.count[1] = 1                    # wool consumed, bed in h1
            # the beat is declared at the table-open's WORLD click (the
            # audit consumes it as an 'open': pose checked, the hit
            # informational) - the 12 panel clicks are panel != 0 (not
            # audited) and the E close is a key, not a click, so nothing
            # else of this beat may read as a stray tap
            self.beats.append({'beat': 'b%02d-craft' % self.i,
                               'frame': f_open, 'kind': 'open',
                               'cell': list(TABLE_CELL), 'seat': list(seat),
                               'tol': belt})
        elif step == 1:
            # PLACE: the full place machinery with the bed's supply
            self.place(BED_CELL, item='bed')
        elif step == 2:
            self.i += 1
            # SLEEP: the v66 re-anchor (the user's ruling, one spot). The
            # v64 specimen inherited the PLACE pose (4.69,54,-2.49) -
            # OUTSIDE the house - and aimed the bed's center blind: the
            # game's aim ray leaves from the EYE (feet + EYE, the UX-8g
            # targetBlock twin) and crossed the wall at x 5.09, 0.09 m
            # east of the 1-wide door gap, hitting the T2 cell beside it
            # (the game's own hhaim: f5739 hit=5,55,-4 n00-1 d1.26) - the
            # RMB's placement target was occupied, the click a silent
            # no-op, the night never skipped (save respawn + time proved
            # it, the v64 final-state audit). v65's seat (4.5,54,-3.5)
            # verified cleanly (25 cm margin) but its 1 m walk re-cascaded
            # 37 claim residuals through b38-b82 + flipped the b44 stand.
            # THE v68 seat = (4.5,54,-4.5) = the door MIDDLE (the user's
            # ruling B): gate b (the feet -> bed-center 3.0 rule, bed.hpp
            # kSleepMaxDistance, aim-independent - the v67 red: the place
            # claim 3.157 refused by the game while the ray hit the bed)
            # d 1.50 margin 1.50, and the eye is INSIDE the courtyard -
            # the ray never crosses the door planes (the clearance gate
            # vacuous, no 5 cm class dependency). The cost = the 2.0 m
            # walk through the 1-wide gap (body 0.6, 0.2 m per side) =
            # the v65 cascade family (accepted as the intended change).
            # THE EYE-LOS VERIFICATION (the v65 blind-spot gate, kept):
            # the compiler's own dda from the eye at the CLAIM pose must
            # return the bed cell within the reach budget, or the compile
            # fails loudly. (The solve_cell family - place/craft/dig -
            # is already eye-origin: hh_geom solve_cell's `eye = seat +
            # EYE` and its `dda(solids, eye, d)` line - the sleep's
            # missing test WAS the hole.)
            SLEEP_SEAT = (4.5, 54.0, -4.5)
            boundary = boundary_on(self.phase)
            maps, _seats, _thin = self.world_maps(boundary)
            cost_map, prev, degree, hubs, lat, nodes = maps
            sol = self.solids()
            walked = False
            if all(abs(self.cur[i] - SLEEP_SEAT[i]) < 0.25 for i in range(3)):
                # standing on the place node (the belt claim is the node +
                # its residual - the game stands where b36 left it, the
                # v63 bit-identical pose)
                pass
            elif SLEEP_SEAT in prev:
                legs = G.route_of(prev, SLEEP_SEAT, self.cur)
                # THE CORRIDOR LEG CERTIFICATION PRINT (the v68 ruling):
                # the 1-wide door walk (body 0.6 in the 1.0 gap, 0.2 m
                # per side) - each leg is certified by leg_plan's
                # wall-stop assert (1e-3 m) inside walk_route; the leg
                # list + the claim residual are the record.
                print('SLEEP WALK: legs %s (1-wide door corridor, body '
                      '0.6, 0.2 m per side; each leg certified by '
                      'leg_plan wall-stop 1e-3 inside walk_route)' % legs,
                      file=sys.stderr)
                self.walk_route(legs)
                walked = True
                print('SLEEP WALK: claim %s (residual to the node %s = '
                      '%.3f m)' %
                      (tuple(round(v, 3) for v in self.pose),
                       tuple(round(self.pose[i] - SLEEP_SEAT[i], 3)
                             for i in range(3)),
                       max(abs(self.pose[i] - SLEEP_SEAT[i])
                           for i in range(3))),
                      file=sys.stderr)
            else:
                raise SystemExit('beat %d: the sleep seat %s is neither the '
                                 'current stand nor a graph node on the '
                                 'current ledger' % (self.i, SLEEP_SEAT))
            # THE GATED INTERACTION FORM (the v67 ruling, Option A clean):
            # the sleep is a normal gated interaction beat - the seat is
            # the place node (the walk empty), the aim candidates are the
            # bed's hittable faces' face_samples (the generator's own
            # grid, no hand-picked coordinate), the gate = the eye-origin
            # DDA hit == the bed (any face) + the door clearance loud
            # assert (>= 0.02 m - the v66 recomputation: the slab-center
            # aim crosses the wall 9.8 cm PAST the gap's east edge, the
            # center cell aim 0.3 cm on the boundary; the passing points
            # are the grid's western members) + the belt. The compiler
            # ranks the passers by ray length (the solve_cell twin). The
            # v66 compile refusal = this gate working: the bad aim is
            # loudly rejected, not a silent blind spot.
            DOOR_X0, DOOR_X1 = 4.0, 5.0      # the gap's column (the door x4)
            DOOR_Y0, DOOR_Y1 = 54.0, 56.0    # the 2-high gap (t1+t2 door)
            CLEAR_MIN = 0.02                 # the v66 loud floor
            BELT_MIN = 0.03                  # the belt ladder's first rung
            eye = (self.pose[0], self.pose[1] + G.EYE, self.pose[2])
            cands = []
            for name in G.FACE_N:
                nrm = G.FACE_N[name]
                if (BED_CELL[0] + nrm[0], BED_CELL[1] + nrm[1],
                        BED_CELL[2] + nrm[2]) in sol:
                    continue                 # the outward neighbour solid
                for pt in G.face_samples(BED_CELL, name):
                    _yaw, _pitch, d, L = G.aim_angles(eye, pt)
                    if L < 0.55 or L > G.REACH_SAFE:
                        cands.append((pt, name, None, L, None, None,
                                      'reach %.2f' % L))
                        continue
                    h = G.dda(sol, eye, d)
                    if h is None or h[0] != BED_CELL:
                        cands.append((pt, name, h and h[0], L, None, None,
                                      'hit %s' % ((h and h[0]),)))
                        continue
                    # THE SLAB-AWARE HIT (the v67 gate completion): the
                    # compiler's dda is the CELL mirror - for the bed's
                    # slab shape (the cell's lower half, y up to BED+0.5)
                    # a cell hit ABOVE the slab top is a game MISS (the
                    # game's partial-aware slab ray passes over it), and
                    # the L ranking then picks the mirror-only point
                    # (the specimen: (5.0,54.9,-5.5), the cell hit at L
                    # 3.12 but the ray's lowest y 54.9 > the slab top
                    # 54.5). The game's truth: the ray must cross the
                    # slab BOX with depth >= 0.02 (a graze is no hit).
                    box0 = (float(BED_CELL[0]), float(BED_CELL[1]),
                            float(BED_CELL[2]))
                    box1 = (box0[0] + 1.0, box0[1] + 0.5, box0[2] + 1.0)
                    t_in, t_out = -1e9, 1e9
                    slab_miss = False
                    for ax_ in range(3):
                        if abs(d[ax_]) < 1e-9:
                            if eye[ax_] < box0[ax_] - 1e-9 or \
                                    eye[ax_] > box1[ax_] + 1e-9:
                                slab_miss = True
                                break
                            continue
                        ta = (box0[ax_] - eye[ax_]) / d[ax_]
                        tb = (box1[ax_] - eye[ax_]) / d[ax_]
                        t_in = max(t_in, min(ta, tb))
                        t_out = min(t_out, max(ta, tb))
                    if slab_miss or t_out - t_in < 0.02 or t_in > L:
                        cands.append((pt, name, h[0], L, None, None,
                                      'slab (cell mirror over-hits above '
                                      'the slab top)'))
                        continue
                    # the door clearance: the min margin over the ray's
                    # crossings of both wall planes (z -3.0 / -4.0) -
                    # VACUOUS (no crossing) when the eye is already
                    # inside the courtyard (the v68 door-middle seat:
                    # the DDA + slab-box gates carry the safety then)
                    clearance, x_cross = None, None
                    rejected = None
                    for zplane in (-3.0, -4.0):
                        tz = (zplane - eye[2]) / d[2]
                        if tz <= 0.0:
                            continue
                        if tz >= L:
                            rejected = ('the door plane z=%.1f is beyond '
                                        'the aim point - the house '
                                        'geometry changed' % zplane)
                            break
                        xc = eye[0] + d[0] * tz
                        yc = eye[1] + d[1] * tz
                        m = min(xc - DOOR_X0, DOOR_X1 - xc,
                                yc - DOOR_Y0, DOOR_Y1 - yc)
                        if clearance is None or m < clearance:
                            clearance, x_cross = m, xc
                    if rejected is not None:
                        cands.append((pt, name, h[0], L, clearance,
                                      x_cross, rejected))
                        continue
                    if clearance is not None and clearance < CLEAR_MIN:
                        cands.append((pt, name, h[0], L, clearance,
                                      x_cross,
                                      'clearance %.3f (< %.2f)' %
                                      (clearance, CLEAR_MIN)))
                        continue
                    belt = G.belt(self.pose, pt, BED_CELL, h[1], sol)
                    if belt < BELT_MIN:
                        cands.append((pt, name, h[0], L, clearance,
                                      x_cross, 'belt %.3f' % belt))
                        continue
                    cands.append((pt, name, h[0], h[1], L, clearance,
                                  x_cross, belt))
            # THE SELF-TEST PRINT (the v67 ruling): the full candidate
            # distribution (every sample point's door-crossing x and
            # clearance), then the pick
            for c in cands:
                if len(c) == 7:
                    pt, name, hit, L, clr, xc, why = c
                    print('  SLEEP CND %-3s pt (%.3f,%.1f,%.3f) L %.3f '
                          'clr %s xc %s -> REJECT %s' %
                          (name, pt[0], pt[1], pt[2], L,
                           '-' if clr is None else '%.3f' % clr,
                           '-' if xc is None else '%.3f' % xc, why),
                          file=sys.stderr)
                else:
                    pt, name, hit, hitn, L, clr, xc, belt = c
                    print('  SLEEP CND %-3s pt (%.3f,%.1f,%.3f) hit %s '
                          'n%s L %.3f clr %s xc %s belt %.3f -> PASS' %
                          (name, pt[0], pt[1], pt[2], hit,
                           ''.join(str(v) for v in hitn), L,
                           'VACUOUS' if clr is None else '%.3f' % clr,
                           '-' if xc is None else '%.3f' % xc, belt),
                          file=sys.stderr)
            passing = [c for c in cands if len(c) == 8]
            if not passing:
                raise SystemExit('beat %d: no face_samples candidate passes '
                                 'the sleep gate (hit==bed + clearance '
                                 '>= %.2f + belt >= %.2f) - the '
                                 'distribution is printed above; rule the '
                                 'sampling density, do not hand-pin a '
                                 'point' % (self.i, CLEAR_MIN, BELT_MIN))
            passing.sort(key=lambda c: c[4])
            pt, name, hit, hitn, L, clearance, x_cross, belt = passing[0]
            # THE GATE b MIRROR (the v67 red, loud at compile): bed.hpp
            # kSleepMaxDistance 3.0 - the FEET -> bed-cell-center rule,
            # aim-independent. The v67 specimen: the ray hit the bed at
            # d 2.97 and the game still refused (the feet 3.157 > 3.0).
            GATE_B = 3.0
            db = math.dist(self.pose,
                           (BED_CELL[0] + 0.5, BED_CELL[1] + 0.5,
                            BED_CELL[2] + 0.5))
            if db > GATE_B:
                raise SystemExit('beat %d: the sleep gate b (feet -> bed '
                                 'center %.3f > %.1f) - the seat is out '
                                 'of the sleep distance' %
                                 (self.i, db, GATE_B))
            print('SLEEP: pinned seat %s (stand %s, walk %s) | claim %s '
                  '| pick %-3s %s (hit %s n%s) L %.3f | door clearance '
                  '%s | gate b feet->bed %.3f (limit 3.0, margin %.2f) | '
                  'belt %.3f | %d/%d candidates pass' %
                  (SLEEP_SEAT, tuple(round(v, 2) for v in self.cur),
                   'empty' if not walked else 'routed',
                   tuple(round(v, 2) for v in self.pose), name, pt, hit,
                   ''.join(str(v) for v in hitn), L,
                   'VACUOUS (eye inside, no door crossing)'
                   if clearance is None else
                   ('%.4f m (x_cross %.3f, floor %.2f)' %
                    (clearance, x_cross, CLEAR_MIN)),
                   db, GATE_B - db, belt, len(passing), len(cands)),
                  file=sys.stderr)
            f = self.f + 5
            landed = g.look_point(f, pt[0], pt[1], pt[2])
            self.f = landed + 25
            t_sleep = T0 + self.f / float(DAY_FRAMES)
            if not (0.5 <= t_sleep < 1.0):
                raise SystemExit('beat %d: the sleep emits at t=%.4f outside '
                                 'the night window [0.5,1.0) - the bed chain '
                                 'does not fit after t2 (move it after t1 '
                                 'and report the chosen t)' % (self.i,
                                                               t_sleep))
            g.click(self.f, 'right')
            self.beats.append({'beat': 'b%02d-sleep' % self.i,
                               'frame': self.f, 'kind': 'sleep',
                               'cell': list(BED_CELL),
                               'seat': list(self.pose), 'tol': 0.05,
                               'pinned_seat': list(SLEEP_SEAT),
                               'point': list(pt),
                               'face': list(hitn),
                               't': round(t_sleep, 4)})
            self.f = g._now() + 240
            # THE OUT-AND-BACK (the v69 ruling C1): after the sleep, walk
            # back to the v63 b37 claim (the v63 spec's recorded value -
            # the exact thing, the ruling: no approximation) so b38-b82
            # start from the v63 stand and the zero-cascade certificate
            # (run) inherits the v63 game evidence for the whole suffix.
            # The return = the corridor's south twin (the same 0.2 m per
            # side, every leg certified by leg_plan inside walk_route) +
            # the x round trip: the final x micro (0.19 m) is
            # INEXPRESSIBLE - hold_for's 8-frame floor moves ~0.30 m, so
            # the last leg must be a >= 0.30 m x leg (out 0.8, back to
            # the v63 claim x). The landing = the hold_for band (+/- 0.04
            # m, the library's own tolerance) - the frame granularity
            # (0.0717 m) makes a sub-mm landing unexpressible by a walk
            # hold; the certificate is therefore the per-beat v63 belt
            # (a stand shift within the certified aim margin inherits the
            # v63 game evidence).
            v63doc = json.load(open(os.path.join(
                'opencode-sessions', 'hh5_v63', 'spec.json')))
            v63sleep = next(bb for bb in v63doc['beats']
                            if bb['kind'] == 'sleep')
            RET = (v63sleep['seat'][0], v63sleep['seat'][1],
                   v63sleep['seat'][2])
            px, py, pz = self.pose
            d1 = RET[2] - pz
            if abs(d1) < 0.30:
                raise SystemExit('beat %d: the return corridor leg (%.3f '
                                 'm) is under the hold_for 0.30 m floor '
                                 '- the seat moved' % (self.i, d1))
            print('SLEEP RETURN: leg 1 z %+.3f m (the corridor south '
                  'twin, 0.2 m per side; certified by leg_plan inside '
                  'walk_route)' % d1, file=sys.stderr)
            self.walk_route([{'ax': 'z', 'sgn': 1 if d1 >= 0 else -1,
                              'kind': 'transit', 'seat': (px, py, RET[2]),
                              'dist': abs(d1), 'climbs': [],
                              'blocker': None}])
            px, py, pz = self.pose
            x_out = px + 0.8
            d3 = x_out - RET[0]
            if d3 < 0.30:
                raise SystemExit('beat %d: the return x-back leg (%.3f m) '
                                 'is under the hold_for 0.30 m floor - '
                                 'the seat moved' % (self.i, d3))
            print('SLEEP RETURN: leg 2 x +0.800 m | leg 3 x %+.3f m (the '
                  'round trip: the 0.19 m micro is under the floor)' %
                  d3, file=sys.stderr)
            self.walk_route([
                {'ax': 'x', 'sgn': 1, 'kind': 'transit',
                 'seat': (x_out, py, pz), 'dist': 0.8, 'climbs': [],
                 'blocker': None},
                {'ax': 'x', 'sgn': -1, 'kind': 'transit',
                 'seat': (RET[0], py, pz), 'dist': d3, 'climbs': [],
                 'blocker': None},
            ])
            resid = max(abs(self.pose[i] - RET[i]) for i in range(3))
            print('SLEEP RETURN: claim %s vs the v63 b37 claim %s '
                  '(residual %.4f m, the hold_for band 0.04)' %
                  (tuple(round(v, 4) for v in self.pose),
                   tuple(round(v, 4) for v in RET), resid),
                  file=sys.stderr)
            if resid > 0.05:
                raise SystemExit('beat %d: the sleep return walk landed '
                                 '%.4f m from the v63 b37 claim (the '
                                 'hold_for band is 0.04) - the certificate '
                                 'cannot hold' % (self.i, resid))
            # the b38 phase's Dijkstra root = the v63 root NODE (the
            # leg-seat, not the claim - the graph's own vocabulary: the
            # node stays the node, the pose carries the residual)
            self.cur = (4.7, 54.0, -2.5)
            if max(abs(self.cur[i] - self.pose[i]) for i in range(3)) > 0.05:
                raise SystemExit('beat %d: the return claim %s is not in '
                                 'the node/claim class of the v63 root '
                                 '%s' % (self.i, self.pose, self.cur))
        else:
            raise SystemExit('the bed phase carries %d markers, the chain is '
                             'three beats' % (step + 1))

    def final_close(self):
        """The D2 final close (the 11-29 section-24 order): from the S2-dig
        stand (the ring top), the DOL south drop #2 to the platform rest =
        the FINAL POSE (the demo ends on the ground, the spire kept, the
        crown zero-stray). A walk, not an aim beat - no world click, no
        ledger change."""
        boundary = boundary_on(self.phase)
        maps, seats, _thin = self.world_maps(boundary)
        cost_map, prev, degree, hubs, lat, nodes = maps
        sol = self.solids()
        # Gate 247 house v2: the door is placed LAST (after the lift teardown),
        # and its bottom leaf's drop_open_land already brought the builder down
        # to the platform. With no crown source reachable from the platform
        # (the lift is dug, the door sealed), the DOL-descent search is the
        # wrong shape - just walk to the nearest reachable node to the
        # standard final pose and capture. (The v69 on-crown path is untouched:
        # it only reaches here with the builder on the platform.)
        if self.cur[1] < 56.5:
            best = None
            for n in prev:
                if n[1] > 55.0:
                    continue                 # platform nodes only (feet ~54)
                d = (n[0] - CAPTURE_TARGET[0]) ** 2 + \
                    (n[2] - CAPTURE_TARGET[2]) ** 2
                if best is None or d < best[0]:
                    best = (d, n)
            if best is None:
                raise SystemExit('final_close (the on-platform arm): no '
                                 'reachable platform node near %s'
                                 % (CAPTURE_TARGET,))
            cs = best[1]
            legs = G.route_of(prev, cs, self.cur)
            print('FINAL CLOSE (on-platform arm): the door descent is done - '
                  'walk to the standard pose %s from (%.2f,%.1f,%.2f)'
                  % (cs, self.cur[0], self.cur[1], self.cur[2]),
                  file=sys.stderr)
            self.walk_route(legs)
            self.cur = cs
            g = self.g
            g.capture(self.f)
            self.beats.append({'beat': 'final-capture', 'frame': self.f,
                               'kind': 'capture', 'seat': list(self.pose)})
            self.f = g._now() + 300
            return
        # The section-24 final pose is the SOUTH drop (ax='z', sgn=+1, away
        # from the house) - the measured micro shape itself (the x 3.5/4.5/
        # 5.5 columns; the x 2.2 column's fall is physically clipped by the
        # scene's table (1,54,-1) - the sweep and the landing payload both
        # refuse it, correctly). The target is a DOL seat whose SHORTEST
        # route really ends on that DOL leg (the prev map's own last edge -
        # the v62 picker priced cost(n)+cost(s) independently, and a corner
        # DOL whose route ends on a ground transit is a different descent).
        def rest_grid(node):
            # the leg_drop_open_land's own arithmetic, re-run for the interior
            # test (same source: press, the (A) ledger, walk_model)
            kind, along_e, _perp, feet_e, _bl, climbs = G.press(
                sol, node[0], node[2], node[1], 'z', 1)
            if kind != 'edge' or climbs:
                return None
            d_edge = along_e - node[2]
            if d_edge < 0.2:
                return None
            v = 0.0
            d = 0.0
            fa = 1.0 - math.exp(-G.K_GROUND_ACCEL * G._DT)
            while d < d_edge:
                v += (G.WALK_TARGET - v) * fa
                d += v * G._DT
            lf = G.land_feet(sol, node[0], node[2] + d, feet_e, 'z')
            if lf is None or not (0.5 <= feet_e - lf <= G.DROP_MAX):
                return None
            _k, drift, v_land = G.open_fall_ledger(feet_e - lf, v)
            land = node[2] + d + drift
            return [land + G.walk_model(np_, 0.0, v_land, 2)[0]
                    for np_ in range(0, 31)]
        # THE INTERIOR TEST (the v63 ruling, one spot): the cliff member
        # (n_post = 0 - landing + the bare coast minimum) must not be the
        # seat's only grid match: leg_plan re-solves the DOL from the CLAIM
        # pose (off the graph node by the transit residual) and the minimum
        # rest shifts with it, so a seat matched only at the cliff becomes
        # physically unreachable (the v62 specimen: (2.8,57,-3.5) ->
        # (2.8,54,-0.7): node rest0 -0.66 in-band at 0.04, the claim's
        # rest0 -0.59, the seat 0.11 north of the minimum rest).
        target = None
        for n in prev:
            if n[1] < 56.5:          # crown sources only (the roof descent)
                continue
            for dol in G.leg_drop_open_land(sol, n, 'z', 1, nodes):
                s = dol['seat']
                p = prev.get(s)
                if p is None or p[0] != n or \
                        p[1]['kind'] != 'drop_open_land':
                    continue         # the shortest route to s is not this DOL
                grid = rest_grid(n)
                if grid is None:
                    continue
                interior = [np_ for np_ in range(1, len(grid))
                            if abs(grid[np_] - s[2]) <= G.CLAIM_BAND]
                if not interior:
                    continue         # the cliff-only match (n_post = 0)
                # THE AUTHORABILITY GATE (the v66 B1 ruling, the v68
                # input fix): the picker must price the leg from the
                # CLAIM pose (leg_plan's own input - the ruling's words),
                # not the bare node. The v65/v68 specimen: the source
                # (2.7,57,-6.5) is press-clean AT the node (the body's
                # east edge x3.0 face-flush with the band's west face,
                # the strict inequality) but the approach's coast
                # residual (the last leg is the +x transit 2.0 -> 2.7)
                # pushes the claim any distance east and the body
                # straddles the band column (3,57,-6): the run-up then
                # climbs it (stepUp 1.0, the cells above free) and
                # leg_plan's same predicate refuses at the emission.
                # The claim = the node + the residual (measured <= 0.2
                # m, the belt scale) - the worst case is checked at
                # RESID_WORST along the approach axis AND the
                # perpendicular, all four signs through the ONE shared
                # predicate (no second set).
                RESID_WORST = 0.15
                legs_s = G.route_of(prev, s, self.cur)
                ap = legs_s[-2] if len(legs_s) >= 2 else None
                checks = [(0.0, 0.0)]
                if ap is not None:
                    axi, sgni = ap['ax'], ap['sgn']
                    if axi == 'x':
                        checks += [(RESID_WORST * sgni, 0.0),
                                   (-RESID_WORST * sgni, 0.0),
                                   (0.0, RESID_WORST),
                                   (0.0, -RESID_WORST)]
                    else:
                        checks += [(0.0, RESID_WORST * sgni),
                                   (0.0, -RESID_WORST * sgni),
                                   (RESID_WORST, 0.0),
                                   (-RESID_WORST, 0.0)]
                ok = True
                for ox, oz in checks:
                    ok, _why, _pp = G.dol_press_ok(
                        sol, (n[0] + ox, n[1], n[2] + oz),
                        (0.0, 0.0), 'z', 1)
                    if not ok:
                        break
                if not ok:
                    continue         # unauthorable from the claim family
                price = cost_map[s]
                if target is None or price < target[0]:
                    target = (price, s, n, min(interior), grid[0], grid[
                        min(interior)], legs_s)
        if target is None:
            raise SystemExit('the final close has no south DOL descent with '
                             'an interior rest-grid target reachable from '
                             '(%.2f,%.1f,%.2f)'
                             % (self.cur[0], self.cur[1], self.cur[2]))
        price, s, n, np_, grid0, grid_np, legs = target
        if np_ < 1:
            raise SystemExit('the final close interior assert failed: '
                             'n_post %d for target %s' % (np_, s))
        # THE SELF-TEST PRINT (the v63 ruling): node / rest0 / n_post / price
        print('FINAL CLOSE: DOL source %s -> target %s | rest0 %.4f | '
              'grid[n_post=%d] %.4f | price %.2f'
              % (n, s, grid0, np_, grid_np, price), file=sys.stderr)
        self.walk_route(legs)
        self.cur, self.pose = target[1], self.pose
        g = self.g
        g.capture(self.f)
        self.beats.append({'beat': 'final-capture', 'frame': self.f,
                           'kind': 'capture', 'seat': list(self.pose)})
        self.f = g._now() + 300

    def run(self, final=True):
        """The spec. `final_cells` is the LEDGER (the audit's authority); for a
        full compile that must equal the phase list, and the line printed after
        it is the human-facing difference against the blueprint plus
        scaffolding, so a partial build can never read as "missing 0"."""
        # the planned digs remove their cells from the final world - the
        # expected ledger is the placed set MINUS the dug set (the §24
        # teardown: S1/S2 + the 5 windows; a full compile must end with
        # exactly this, a partial one carries its own shortfall in `undug`)
        dug = {tuple(c[1]) for _t, cells in PHASES for c in cells
               if isinstance(c, tuple) and c and c[0] == 'dig'}
        # Gate 247 house v2: a flat set difference cannot express
        # PLACE -> DIG -> RE-PLACE (the five window cells: built in the t2
        # course, dug in the windows phase, re-placed as glass). The intended
        # final world is decided by each cell's LAST operation in phase order
        # (place -> present, dig -> absent); with no re-place that reduces to
        # the old `places - dug` exactly. Computed independently of the live
        # ledger so the check below still has teeth (a place() that adds a
        # different cell than declared would surface here).
        last_op = {}
        for _t, cells in PHASES:
            for c in cells:
                if isinstance(c, tuple) and c and c[0] == 'dig':
                    last_op[c[1]] = 'dig'
                elif isinstance(c, tuple) and c and c[0] == 'bed':
                    continue
                else:
                    last_op[c] = 'place'
        want = {c for c, op in last_op.items() if op == 'place'}
        want.add(BED_CELL)       # the bed's three markers place ONE cell
        got = {tuple(c) for c in self.ledger}       # additions
        if final and want != got:
            raise SystemExit('the ledger and the phase list disagree: %d vs %d '
                             '(missing %s extra %s) - final_cells would be a '
                             'claim about the wrong world'
                             % (len(want - got), len(got - want),
                                sorted(want - got)[:6], sorted(got - want)[:6]))
        # final_cells IS this set: the blueprint's cells plus the net-zero
        # backrest, minus nothing - the dismantle and window phases are not
        # implemented here, so a run that stops early can never report
        # "missing 0" against the full blueprint (the audit reads this list, and
        # a partial build carries a partial list: the口径 follows the build).
        # final_cells IS the ledger at the end of the compile - the audit's
        # authority for extra/missing (a partial build therefore reports its own
        # world, and never a false "missing 0" against a blueprint it did not
        # reach). The line below is the human-facing difference against the
        # blueprint plus the scaffolding set, so a shortfall is visible in the
        # log instead of hidden in the口径.
        blueprint = {tuple(c) for _t, cells in PHASES for c in cells
                     if c and c[0] not in ('dig', 'bed')}
        blueprint.add(BED_CELL)
        print('ledger vs blueprint(+scaffolding): %d built, %d not built %s'
              % (len(got), len(blueprint - got), sorted(blueprint - got)[:8]))
        if os.environ.get('HH_MARGIN'):
            for s in (eval(os.environ['HH_MARGIN']),):
                print('  seat %s slide margins: x %.2f  z %.2f  (the ladder tops '
                      'out at 0.60 = "at least")'
                      % (s, G.slide_margin(self.solids(), s, 'x'),
                         G.slide_margin(self.solids(), s, 'z')))
                for ax in ('x', 'z'):
                    for b in (-0.6, 0.0, 0.6):
                        v = s[0 if ax == 'x' else 2] + b
                        cs = G.cols(v)
                        os_ = G.cols(s[2 if ax == 'x' else 0])
                        pay = tuple(any((cx, int(s[1]) + dy, cz) in
                                        self.solids()
                                        for cx, cz in [(c, o) if ax == 'x' else
                                                       (o, c) for c in cs
                                                       for o in os_])
                                    for dy in (0, 1, -1, -2))
                        print('    %s %+0.1f -> cols %s payload %s'
                              % (ax, b, list(cs), pay))
        # THE FINAL JUDGEMENT, per the user's ruling: the audit compares against
        # the world the GAME will hold when the timeline ends, which is the
        # ledger plus the cells a STALLED compile never got to dig out. Without
        # this a partial build reports "missing N" for cells that are absent in
        # the game and present in the ledger - a口径 artefact, not a finding.
        planned_digs = {tuple(c[1]) for _t, cells in PHASES for c in cells
                        if c and c[0] == 'dig'}
        emitted_digs = {tuple(b['cell']) for b in self.beats
                        if b['kind'] == 'mine'}
        undug = planned_digs - emitted_digs - got
        # THE ZERO-CASCADE CERTIFICATE (the v69 ruling): every suffix
        # beat (b38-b82 + the final capture) declares a claim within the
        # v63 beat's BELT (the certified stand error the frozen aim
        # absorbs) of the v63 spec's recorded claim. The ruling's 1e-6
        # bit form is unexpressible by a walk hold (the frame
        # granularity 0.0717 m; hold_for's landing band +/- 0.04 m -
        # documented at the return walk); the belt form is the semantic
        # gate: a stand shift within the certified margin inherits the
        # v63 game evidence (v63 probe 84/84 OK) - the p41 step-up
        # branch cliff (the 0.02 start offset that flipped the clamp
        # event, measured v68) sits at 0.2 m, far outside every suffix
        # belt (0.06-0.35). Any diff over the belt = the compile refuses
        # and prints the first divergent beat.
        v63doc = json.load(open(os.path.join(
            'opencode-sessions', 'hh5_v63', 'spec.json')))
        v63beats = {bb['beat']: bb for bb in v63doc['beats']}
        # Gate 247 house v2 certificate scope: the glass/door insertion
        # changes the WORLD at the first inserted beat (cert_cut), so only the
        # beats strictly BEFORE it inherit the v63 world + pose and stay in the
        # zero-cascade certificate (their names are unchanged - nothing is
        # inserted before them). Everything from cert_cut onward - the 7 new
        # leaves, the shifted slab..teardown suffix (renumbered +7, so its
        # names collide with v63's but its world/pose no longer match), and the
        # final capture - is in the changed world; the PROBE is the final judge
        # there, and the exclusion list is printed LOUDLY per the ruling.
        cut = self.cert_cut
        if cut is None:
            # No inserted phase (the v69 shape): the whole suffix is certified.
            cut = 10**9
        checked = 0
        maxd = 0.0
        excluded = []
        for bb in self.beats:
            name = bb['beat']
            is_final = name == 'final-capture'
            if not (is_final or (len(name) >= 3 and name[1:3].isdigit())):
                continue                 # the unindexed beats (capture...)
            idx = 100 if is_final else int(name[1:3])
            if idx >= cut:
                excluded.append((name, bb.get('cell'), idx))
                continue
            if idx < 38 or bb['kind'] == 'sleep':
                continue
            ref = v63beats.get(name)
            if ref is None:
                raise SystemExit('the zero-cascade certificate: %s has no '
                                 'v63 counterpart' % name)
            tol = ref.get('tol', 0.05)
            dv = [bb['seat'][i] - ref['seat'][i] for i in range(3)]
            md = max(abs(v) for v in dv)
            if md > tol:
                raise SystemExit('the zero-cascade certificate FAILED at '
                                 'the first divergent beat %s: v71 claim '
                                 '%s vs v63 %s (max axis diff %.4f > the '
                                 'v63 belt %.2f) - the prefix does not '
                                 'inherit the v63 game evidence' %
                                 (name, bb['seat'], ref['seat'], md, tol))
            maxd = max(maxd, md)
            checked += 1
        print('ZERO-CASCADE CERTIFICATE: %d/%d beats (idx 38..%d, the '
              'pre-insertion world) within the v63 belts (max axis diff '
              '%.4f m) - the prefix inherits the v63 game evidence'
              % (checked, checked, cut - 1, maxd), file=sys.stderr)
        print('ZERO-CASCADE EXCLUDED: %d beats from idx %d (the changed '
              'world: glass/door inserted) - the probe is the final judge'
              % (len(excluded), cut), file=sys.stderr)
        for name, cell, idx in excluded:
            print('  excluded idx%-3d %-16s cell=%s' % (idx, name, cell),
                  file=sys.stderr)
        doc = {'beats': self.beats,
               'final_cells': [list(c) for c in sorted(got | undug)],
               'scene_statics': [[1, 54, -1]]}
        return doc


def main():
    out = TIMELINE
    if '--out' in sys.argv:
        out = sys.argv[sys.argv.index('--out') + 1]
    b = Build()
    partial = '--until-stall' in sys.argv
    stalled = None
    for tag, cells in PHASES:
        b.phase = tag
        # Gate 247 house v2: the first inserted phase's first beat is the
        # zero-cascade certificate's cut (the beats before it inherit the v63
        # world + pose; the beats from it on are in the changed world). Cut by
        # PHASE, not by cell - the window cells are also placed in the t2 wall
        # course (before the glass), so a cell match would cut too early.
        if tag in PHASE_ITEM and b.cert_cut is None:
            b.cert_cut = b.i + 1
        for C in cells:
            try:
                if isinstance(C, tuple) and C and C[0] == 'dig':
                    b.mine(C[1])
                elif isinstance(C, tuple) and C and C[0] == 'bed':
                    b.bed_step()
                else:
                    b.place(C, item=PHASE_ITEM.get(tag, 'planks'))
            except SystemExit as e:
                if not partial:
                    raise
                stalled = (tag, C, str(e)[:200])
                break
        if stalled:
            break
    if stalled:
        print('STALL at %s %s: %s' % stalled)
    else:
        # the phase stays 's2dig' (the boundary graph - the builder is on
        # the roof; the world is the post-S2-dig one, a fresh ledger key)
        b.final_close()
    doc = b.run(final=stalled is None)
    if not stalled:
        # THE SELF-TEST (the 11-29 D2 line): the S1/S2 dig's seats + faces,
        # the bed chain's three t values, the two DOL legs' claims + the
        # following beat's tier per the propagation rule, the final pose
        print('SELF-TEST:')
        for bb in b.beats:
            if bb['kind'] == 'mine':
                print('  DIG  %-15s seat (%.2f,%.0f,%.2f) face %s'
                      % (str(bb['cell']), bb['seat'][0], bb['seat'][1],
                         bb['seat'][2], bb['face']))
            elif bb['kind'] == 'open':
                print('  TABLE f%-7d t=%.4f seat (%.2f,%.0f,%.2f)'
                      % (bb['frame'], T0 + bb['frame'] / float(DAY_FRAMES),
                         bb['seat'][0], bb['seat'][1], bb['seat'][2]))
            elif bb['kind'] == 'open':
                print('  CRAFT f%-7d t=%.4f (the table open + 12 clicks)'
                      % (bb['frame'], T0 + bb['frame'] / float(DAY_FRAMES)))
            elif bb['kind'] == 'place' and bb['cell'] == [5, 54, -6]:
                print('  BED   f%-7d t=%.4f seat (%.2f,%.0f,%.2f)'
                      % (bb['frame'], T0 + bb['frame'] / float(DAY_FRAMES),
                         bb['seat'][0], bb['seat'][1], bb['seat'][2]))
            elif bb['kind'] == 'sleep':
                print('  SLEEP f%-7d t=%.4f' % (bb['frame'], bb['t']))
            elif bb['kind'] == 'place':
                pass
        for tag, (segs, pose) in b.dol_log:
            print('  DOL %-7s %2d frames -> claim (%.3f,%.1f,%.3f) tier '
                  'dropped_open_land (the following beat inherits it on the '
                  'non-collision chain: see its axis)'
                  % (tag, sum(s[1] for s in segs if s[0] == 'hold'),
                     pose[0], pose[1], pose[2]))
        for bb in b.beats:
            if bb['kind'] in ('mine',) and bb['cell'] in ((1, 54, -6),
                                                          (1, 55, -5)):
                print('  axis after %s: %s' % (str(bb['cell']), bb['axis']))
        print('  FINAL POSE (%.3f,%.1f,%.3f) on the ground'
              % (b.pose[0], b.pose[1], b.pose[2]))
    json.dump(doc, open(os.path.join(WORK, 'spec.json'), 'w'), indent=1)
    path = b.g.dump(out)
    print('beats %d | ledger %d cells | ends at (%.2f,%.1f,%.2f)'
          % (len(b.beats), len(b.ledger), b.pose[0], b.pose[1], b.pose[2]))
    print('spec -> %s/spec.json' % WORK)
    return path


if __name__ == '__main__':
    main()
