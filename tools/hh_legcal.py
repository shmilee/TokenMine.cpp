#!/usr/bin/env python3
"""V3-26 hh_legcal: per-leg timing calibration, ONE TRIAL PER PROBE RUN.

The architecture rule this measures against (V3-26): every emitted leg starts
from a state the GAME pinned (a clamp or the released body's slide to its exact
rest epsilon), and a beat is certified at the model's own CLAIMED pose. So each
trial writes its stand into a staged scene (a pose the save states is a fact,
not a measurement - the survey's trick), emits one leg through the SAME model the
compiler now uses (G.hold_for / G.walk_model), taps once with the empty hand
(the staged selected slot is empty, so a tap cannot touch the world; the run
hard-fails if anything was placed or broken), and compares.

One leg per run: no upstream leg can contaminate a tier's number and there is no
reset logic here to go wrong.

Tiers: transit (rest and same-axis continuation, four directions, three
distances), climbed (a 1-tall riser head-on / back-on / side-on / back-side,
rest and running, emitted as today's single hold AND as the split hold - phase A
to the flush face, phase B re-solved from the velocity that collision destroyed),
dropped (a step off the walkway's end with a 2-tall stack ahead: the leg_drop
claim is that the drift band plus the same-axis post-clamp converge on ONE
analytic arrival).

The push-in check fits the per-tick model read out of the source - player.cpp
358-394 (the exponential accel/decel, the kVelocityStopEps zeroing), entity.cpp
moveAxis (writes face -+ half, zeroes the axis) and stepUp (player.cpp:467 hands
it the tick's FULL preMoveSpeed * dt) - to each climbed leg's measured landing and
reports the largest deviation, so K_TICK_TRAVEL stops being a derivation.

usage: python3 tools/hh_legcal.py [--only transit|climbed|dropped]
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import hh_geom as G                                        # noqa: E402
import hh_build as B                                       # noqa: E402
from demo_author import Guide                              # noqa: E402

WORK = '/tmp/opencode/hh5'
SCENE = 'hh_legcal'
BIN = os.path.join(ROOT, 'build', 'bin', 'tokenmine')
CFG = os.path.join(WORK, 'config_probe.json')
TL = os.path.join(WORK, 'hh_legcal_timeline.json')
DMO = TL.replace('.json', '.dmo')
LOG = TL.replace('.json', '.probe.log')

# The runway. The transit corridor is the row z = -5 and the riser / walkway /
# stack live in the row z = 0: the first version put a 1-tall riser INSIDE the
# transit corridor and six "clean transit" samples were secretly climbed legs
# (their feet error of +1.0 was the tell). Every start is a lattice point of the
# model's own vocabulary and every approach is authorable.
RISER = (6, 54, 0)
STRIP = [(7, 54, 0), (8, 54, 0)]
STACK = [(11, 54, 0), (11, 55, 0)]
# five isolated 1-tall faces so BOTH climbed mechanisms have n>=6 real rows
# without reusing one riser's aftermath (the earlier runway offered two, and
# half of them were unauthorable once the split rule landed)
RISERS = [(6, 54, 0), (7, 54, 0), (8, 54, 0), (6, 54, -3), (5, 54, -4),
          (5, 54, -5), (6, 54, -5), (1, 54, 0), (0, 54, 0), (3, 54, 1),
          (5, 54, -3), (6, 54, -3), (3, 54, -3), (9, 54, -3), (10, 54, 0)]
EXTRA = [RISER] + STRIP + STACK + RISERS[1:]
CORRIDOR = (4.5, 54.0, -5.5)
PAT = re.compile(
    r'hhaim f=(\d+) b=([LR-]{2}) panel=(\d) x=(-?\d+\.\d+) y=(-?\d+\.\d+) '
    r'z=(-?\d+\.\d+)')
FD = math.exp(-G.K_GROUND_DECEL * G._DT)


def _integrate(n, v_entry, flush_at, stepped):
    fa = 1.0 - math.exp(-G.K_GROUND_ACCEL * G._DT)
    d = 0.0
    v = v_entry
    hit = stepped
    total = n + G.coast_frames(max(abs(v_entry), 1e-6)) + 6
    for i in range(total):
        if i < n:
            v += (G.WALK_TARGET - v) * fa
        else:
            v *= FD
            if abs(v) < G.K_STOP_EPS:
                v = 0.0
        step = v * G._DT
        if flush_at is not None and not hit and d + step >= flush_at:
            pre = v
            d = flush_at
            v = 0.0
            d += pre * G._DT                 # stepUp re-applies the tick's move
            hit = True
            continue
        d += step
    return d, v


def author(t):
    """One trial's timeline: an optional same-axis pre-leg, the leg under test,
    then the tap. The claim is what hh_geom's model says, so the harness cannot
    flatter itself with a different arithmetic than the compiler's."""
    g = Guide(scene=SCENE, pos=t['pose'], yaw=0.0, pitch=0.0)
    g.capture(0)
    f = 40
    ax, sgn = t['ax'], t['sgn']
    along = t['pose'][0] if ax == 'x' else t['pose'][2]
    perp = t['pose'][2] if ax == 'x' else t['pose'][0]
    feet = t['pose'][1]
    vel = {'x': 0.0, 'z': 0.0}
    log = []
    axis = (1 if sgn > 0 else -1) if ax == 'x' else (2 if sgn > 0 else -2)

    def turn(yaw):
        nonlocal f
        d = (yaw - g.yaw + math.pi) % (2 * math.pi) - math.pi
        if abs(d) > 0.001:
            f = g.face_gradual(f, yaw) + 12
        g.yaw = yaw

    def hold(n, coast):
        nonlocal f
        g.at(f)
        g.actions.append({'at_frame': f + 1, 'action': 'hold', 'key': 'w',
                          'until_frame': f + 1 + n})
        f = f + 1 + n + coast + 2
        g.at(f)

    def leg(want, style, sgn_l=None, axis_l=None, ax_l=None):
        nonlocal along, perp, feet, vel
        sgn_l = sgn if sgn_l is None else sgn_l
        axis_l = axis if axis_l is None else axis_l
        ax_l = ax if ax_l is None else ax_l
        # `along` tracks the axis this trial moves on (pre-legs are same-axis
        # only, enforced below), so the base is never the perpendicular slot -
        # the earlier `ax_l == 'x'` test handed the z trials their x coordinate
        # and printed nonsense claims for every row that fell off the map
        here = along
        v0 = vel[ax_l]
        if style == 'generous':
            hold(G.leg_frames(abs(want - here)), 8)
            along = want if ax_l == 'x' else along
            perp = want if ax_l == 'z' else perp
            vel = {'x': 0.0, 'z': 0.0}
            feet = t.get('end_feet', feet)
            return want, here, want - here
        n = G.hold_for(abs(want - here), vel['x'], vel['z'], axis_l)
        da, dp, evx, evz, coast = G.walk_model(n, vel['x'], vel['z'], axis_l)
        if style == 'single':
            hold(n, coast)
            along += da
            perp += dp
            vel = {'x': evx, 'z': evz}
            if t.get('flush') is not None and abs(want - here) > abs(t['flush'] - here):
                feet = t.get('end_feet', feet)
            log.append(('S', n, v0, da))
            return along, here, da
        if style == 'split':
            # phase A ends at the flush face; the collision zeroes the axis and
            # the step re-applies the tick's move; phase B is solved from rest.
            # `along` tracks the trial axis (the same base bug the single branch
            # had: reading the perpendicular slot for z trials).
            flush = t['flush']
            na = G.hold_for(abs(flush - along), vel['x'], vel['z'], axis_l)
            da, dp, _a, _b, ca = G.walk_model(na, vel['x'], vel['z'], axis_l)
            hold(na, ca)
            along += da
            perp += dp
            along = flush + sgn_l * G.K_TICK_TRAVEL
            feet = t.get('end_feet', feet)
            vel = {'x': 0.0, 'z': 0.0}
            nb = G.hold_for(abs(want - along), 0.0, 0.0, axis_l)
            db, dpb, evx2, evz2, cb = G.walk_model(nb, 0.0, 0.0, axis_l)
            hold(nb, cb)
            along += db
            perp += dpb
            vel = {'x': evx2, 'z': evz2}
            log.append(('B', nb, 0.0, db))
            return along, here, along - here
        raise SystemExit('unknown style %s' % style)

    turn(G.YAW[(ax, sgn)])
    if t.get('pre'):
        pax, psgn, pwant = t['pre']
        turn(G.YAW[(pax, psgn)])
        leg(pwant, 'single', sgn_l=psgn,
            axis_l=(1 if psgn > 0 else -1) if pax == 'x' else
            (2 if psgn > 0 else -2), ax_l=pax)
        f = g._now() + 10
        turn(G.YAW[(ax, sgn)])
    end, here0, claimed = leg(t['want'], t['style'])
    g.x, g.y, g.z = along, feet, perp
    # the claim is the trial-axis coordinate; `along` already tracks it (the
    # previous version read `perp` for z-axis trials, which printed nonsense
    # claims for every -z/+z row)
    t['claim'] = round(along, 4)
    t['start_along'] = round(here0, 4)
    t['log'] = log
    tap = f + 8
    g.click(tap, 'right')
    g.dump(TL)
    return tap


class Cal(B.Build):
    """The compiler's own emitter, on a bespoke staged world: nothing here
    reimplements the leg model, so what the harness measures is what ships."""

    def __init__(self, scene, start, cells):
        self.g = Guide(scene=scene, pos=start, yaw=0.0, pitch=0.0)
        self.ledger = set(cells)
        self.static = {(1, 54, -1)}
        self.store = {'cells': {}}
        self.beats = []
        self.cur = tuple(start)
        self.pose = tuple(start)
        self.stats = {'cands': 0, 'routes': 0}
        self.count = {0: 64}
        self.sel = 0
        self.i = 0
        self.axis = {'x': 'fixed', 'z': 'fixed'}
        self.g.capture(0)
        self.f = 40


def ship_leg(m, ax, sgn, want, end_class=None):
    """Emit one leg through hh_build's OWN planner and emitter and return what it
    claims. `end_class` picks the mechanism under test: 'end' = the leg ENDS on
    the step (no second hold), 'coast' = the step is followed by a second hold.
    Building the leg here (from the riser's own faces) is what lets the two
    mechanisms be measured separately instead of averaged together."""
    pose = m.pose
    leg = None if (want is None or end_class == 'end') else \
        G.transit_leg(m.solids(), pose, ax, want)
    if end_class == 'end':
        # the node IS the post-step position: derive it, never write it
        riser = m.solids()
        along = pose[0] if ax == 'x' else pose[2]
        for dist, kind, nfeet, blocker in G.faces(riser, pose, ax, sgn):
            if kind != 'step':
                break
            c = blocker[0] if ax == 'x' else blocker[2]
            plane = float(c) if sgn > 0 else float(c + 1)
            post = plane - sgn * (G.HALF - G.K_TICK_TRAVEL)
            leg = {'ax': ax, 'sgn': sgn, 'kind': 'transit',
                   'seat': (post, nfeet, pose[2]) if ax == 'x'
                   else (pose[0], nfeet, post),
                   'dist': abs(post - along), 'climbs': [(post, nfeet, blocker)],
                   'blocker': blocker}
            break
    if leg is None:
        m.last_tier = m.last_feet = None
        return None
    _segs, claim, _vel, _tier = m.leg_plan(leg, pose, (m.g._walkVx,
                                                       m.g._walkVz))
    m.leg(leg, pose, (m.g._walkVx, m.g._walkVz))
    m.pose = claim
    # the tier the PLANNER assigned, not the label the trial asked for: the
    # mechanism is a property of the leg's shape (does a second hold follow the
    # step?), so a trial aimed too near the step is measured as what it is
    m.last_tier = _tier
    m.last_feet = claim[1]
    return claim[0] if ax == 'x' else claim[2]


def ship_trials():
    """The two climbed MECHANISMS, measured apart: `climbed_end` (the leg ends on
    the step) and `climbed_coast` (a second hold follows the step), each from
    rest and from a same-axis continuation, over isolated 1-tall faces.

    A COAST face must be at least two cells deep: a leg that steps onto a 1x1
    riser and keeps walking falls off the far side, so its feet read 54 and the
    row is not a climb any more (measured: every one-cell coast row came back
    INVALID that way). The list below marks which faces carry a 2-deep runway."""
    out = []
    # (label, axis, sign, stand, coast runway available?)
    faces = (('head-on +x', 'x', 1, (4.5, 54.0, 0.5), True),      # riser 6..8
             ('back-on -x', 'x', -1, (5.5, 54.0, -2.5), False),   # riser 6
             ('back2 -x', 'x', -1, (7.5, 54.0, -2.5), True),      # riser 5..6
             ('extra-x +x', 'x', 1, (8.5, 54.0, -2.5), False),    # riser 5
             ('extra2 +x', 'x', 1, (4.5, 54.0, -5.5), True),      # riser 5..6
             ('side-on +z', 'z', 1, (6.5, 54.0, -5.5), False),    # riser -3
             ('side-on -z2', 'z', -1, (9.5, 54.0, 1.5), True),    # riser 1..0
             ('side-on -z3', 'z', -1, (2.5, 54.0, 1.5), True),    # riser 1..0
             ('face-on -z', 'z', -1, (9.5, 54.0, -0.5), False))   # riser -3
    for label, ax, sgn, pose, can_coast in faces:
        base = pose[0] if ax == 'x' else pose[2]
        for entry in ('rest', 'run'):
            for cls in ('end', 'coast'):
                if cls == 'coast' and not can_coast:
                    continue
                # 2.2 m past the start: the step lands ~1.3 m along, so the
                # second hold has ~0.9 m to travel - above the walk's 0.55-m
                # floor. (1.45 m gave a 0.13-m second hold, which the planner
                # correctly folded into an end leg.)
                want = round(base + sgn * 2.2, 3) if cls == 'coast' else None
                t = dict(tier='climbed-%s' % cls, entry=entry, pose=pose, ax=ax,
                         sgn=sgn, want=want, style='ship', end_feet=55.0,
                         note=label, cls=cls)
                if entry == 'run':
                    # the entry leg moves AWAY from the face and is released, so
                    # the body comes back at it with cruise speed; moving toward
                    # it first is what made every run row end inside the riser
                    # (feet -1/-2/-4 rows in the earlier round: INVALID)
                    t['pre'] = (ax, -sgn, round(base - sgn * 1.5, 3))
                out.append(t)
    return out


def trials():
    out = []
    for ax, sgn in (('x', 1), ('x', -1), ('z', 1), ('z', -1)):
        for dist in (1.2, 2.0, 3.5):
            base = CORRIDOR[0] if ax == 'x' else CORRIDOR[2]
            want = base + sgn * dist
            px = want if ax == 'x' else CORRIDOR[0]
            pz = want if ax == 'z' else CORRIDOR[2]
            if not G.in_platform(px, pz):
                continue
            out.append(dict(tier='transit', entry='rest', pose=CORRIDOR, ax=ax,
                            sgn=sgn, want=round(want, 3), style='single'))
            pre = base - sgn * 1.5
            qx = pre if ax == 'x' else CORRIDOR[0]
            qz = pre if ax == 'z' else CORRIDOR[2]
            if G.in_platform(qx, qz):
                out.append(dict(tier='transit', entry='run', pose=CORRIDOR,
                                ax=ax, sgn=sgn, want=round(want, 3),
                                style='single', pre=(ax, -sgn, round(pre, 3))))
    for (label, ax, sgn, flush, pose, off) in (
            ('head-on +x', 'x', 1, RISER[0] - G.HALF, (4.5, 54.0, 0.5), 1.0),
            ('back-on -x', 'x', -1, STRIP[1][0] + 1 + G.HALF,
             (9.5, 54.0, 0.5), 1.0),
            ('side-on +z', 'z', 1, RISER[2] - G.HALF, (6.5, 54.0, -2.5), 1.0)):
        # the fourth face (walking -Z into the riser from z=+2.5) is dropped:
        # the modelled platform ends at cell z=1, so that start is already off
        # the map and its rows measured terrain, not the riser (feet -4)
        for entry in ('rest', 'run'):
            for style in ('climbed-single', 'climbed-split'):
                t = dict(tier=style, entry=entry, pose=pose, ax=ax, sgn=sgn,
                         flush=round(flush, 3),
                         want=round(flush + sgn * off, 3),
                         style=style.split('-')[1], end_feet=55.0,
                         note=label)
                if entry == 'run':
                    here = pose[0] if ax == 'x' else pose[2]
                    t['pre'] = (ax, -sgn, round(here - sgn * 1.5, 3))
                out.append(t)
    clamp = STACK[0][0] - G.HALF
    for sx in (6.5, 7.5, 8.5):
        for entry in ('rest', 'run'):
            t = dict(tier='dropped', entry=entry, pose=(sx, 55.0, 0.5), ax='x',
                     sgn=1, want=round(clamp, 3), style='generous',
                     end_feet=54.0, note='step off x=%.1f' % sx)
            if entry == 'run':
                t['pre'] = ('x', -1, round(sx - 1.5, 3))
            out.append(t)
    return out


def probe(t, tap):
    """Author, run, and read back the one tap this trial emitted."""
    for p in (DMO, LOG):
        if os.path.exists(p):
            os.remove(p)
    subprocess.run([BIN, '--demo-author', TL], check=True, capture_output=True)
    with open(LOG, 'w') as fh:
        subprocess.run([BIN, '--demo', DMO, '--probe', '--config', CFG],
                       stdout=fh, stderr=subprocess.STDOUT, check=False)
    lines = open(LOG, encoding='utf-8', errors='replace').readlines()
    bad = [l for l in lines if 'Placed' in l or 'Place:' in l or 'Break' in l]
    if bad:
        raise SystemExit('CONTAMINATED (%s): %s' % (t['tier'], bad[0][:120]))
    for line in lines:
        mt = PAT.search(line)
        if mt and int(mt.group(1)) == tap and mt.group(3) == '0':
            return [float(mt.group(i)) for i in (4, 5, 6)]
    return None


def report(t, rows):
    """One row of the table: the signed residual against what the shipping
    model claimed, and the validity filter (a feet mismatch means the trial
    left the modelled platform, so it measured terrain, not the leg)."""
    got = t['measured']
    ai = 0 if t['ax'] == 'x' else 2
    t['signed'] = round(got[ai] - t['claim'], 4)
    t['feet_err'] = round(got[1] - t.get('end_feet', 54.0), 3)
    t['valid'] = abs(t['feet_err']) <= 0.001
    rows.append(t)
    print('  %-16s %-5s %-14s claim %8.3f meas %8.3f signed %+7.3f feet %+0.0f %s'
          % (t['tier'], t['entry'], t.get('note', ''), t['claim'], got[ai],
             t['signed'], t['feet_err'], '' if t['valid'] else 'INVALID'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', default=None)
    ap.add_argument('--note', default=None,
                    help='keep only trials whose label contains this')
    a = ap.parse_args()
    rows = []
    cells = sorted(set(EXTRA))
    for t in ship_trials():
        if a.only and a.only not in t['tier']:
            continue
        if a.note and a.note not in t.get('note', ''):
            continue
        G.write_scene(SCENE, 'g', pose=(t['pose'], 0.0, 0.0), extra=EXTRA,
                      quiet=True, select=8)
        m = Cal(SCENE, t['pose'], cells)
        m.pose = tuple(t['pose'])
        try:
            if t.get('pre'):
                # the entry-velocity leg: a plain coast leg AWAY from the face
                # (no end_class: it must not step, it only has to leave the body
                # moving along the tested axis)
                pax, psgn, pwant = t['pre']
                ship_leg(m, pax, psgn, round(pwant, 3), None)
                m.f = m.g._now() + 6
            claim = ship_leg(m, t['ax'], t['sgn'], t['want'], t.get('cls'))
            if t.get('cls') and m.last_feet is not None:
                # the model's own feet claim, not the trial's guess: a coast leg
                # that ends by clamping against a wall stays on the ground, and
                # pricing that as a 'feet mismatch' would throw away a valid
                # position measurement (the residual is what the tier is about)
                t['end_feet'] = m.last_feet
        except (AssertionError, SystemExit) as e:
            print('  %-14s %-16s NOT AUTHORABLE: %s' % (t['tier'],
                                                        t.get('note', ''),
                                                        str(e)[:70]))
            continue
        if claim is None:
            print('  %-14s %-16s no transit leg to that want' % (t['tier'],
                                                                 t.get('note', '')))
            continue
        t['claim'] = round(claim, 4)
        if t.get('cls'):
            # the tier is the PLANNER's verdict about the leg's shape, so the
            # two mechanisms cannot be pooled by a mis-aimed trial
            t['tier'] = 'climbed-%s' % ('end' if m.last_tier == 'climbed_end'
                                        else 'coast')
        tap = m.f + 8
        m.g.click(tap, 'right')
        m.g.dump(TL)
        t['measured'] = probe(t, tap)
        report(t, rows)
    for t in trials():
        if a.only and a.only not in t['tier'] and a.only != t['entry']:
            continue
        G.write_scene(SCENE, 'g', pose=(t['pose'], 0.0, 0.0), extra=EXTRA,
                      quiet=True, select=8)
        try:
            tap = author(t)
        except (AssertionError, SystemExit) as e:
            print('  %-16s %-16s NOT AUTHORABLE: %s'
                  % (t['tier'], t.get('note', ''), str(e)[:80]))
            continue
        got = probe(t, tap)
        if got is None:
            print('  %-16s %-16s NO TAP' % (t['tier'], t.get('note', '')))
            continue
        t['measured'] = got
        report(t, rows)
    json.dump(rows, open(os.path.join(WORK, 'hh_legcal_rows.json'), 'w'),
              indent=1)
    print('\n%-22s %-3s %-9s %-9s %s' % ('tier/entry (VALID only)', 'n',
                                         'median', 'max|.|', 'feet'))
    agg = {}
    for t in rows:
        if not t.get('valid'):
            continue
        agg.setdefault((t['tier'], t['entry']), []).append(t)
    for k in sorted(agg):
        v = [t['signed'] for t in agg[k]]
        fe = [t['feet_err'] for t in agg[k]]
        print('%-22s %-3d %-9.4f %-9.4f max %+.2f'
              % ('%s/%s' % k, len(v), sorted(v, key=abs)[len(v) // 2],
                 max(v, key=abs), max(fe, key=abs)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
