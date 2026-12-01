#!/usr/bin/env python3
"""V3-26 hh_dropopen_land: micro-calibration of the dropped_open_land tier
(11-29 ruling A, the D2 south descent).

THE SHAPE: walk off the ring's south edge (row z = -4) on the FINISHED roof
(slab + band + ridge built, the lift intact, the windows dug) - the courtyard
is sealed at row 56, so the only roof -> ground descent is the 3-level south
drop onto the OPEN platform: no same-axis wall anywhere in the drift (that is
what distinguishes it from dropped/dropped_open, whose claims are
wall-pinned). The CLAIM is the drift landing itself, closed form
v_edge * sqrt(2h/g) from the true edge (the game keeps the run through the
fall): unpinned, the odometry family - the residual is the frame-quantised
v*dt, expected 0.02-0.04.

The world is the D2 teardown world exactly: T1 + T2 (windows dug) + the lift
+ the finished ring + the full slab + band + ridge. The bed (5,54,-6) is
absent here (it is 4 m from every landing column - the shape is unaffected).

Four shots, one per probe run (the one-shot discipline): the x = 3.5 / 4.5
/ 5.5 ring-row lines from the z = -3.7 node + the z = -3.5 start-variant
(further from the edge, slower entry velocity). Each run: face south
(yaw pi), a generous press hold through edge + fall + rest, then the
empty-hand tap (slot 8: inert). Per row: the measured landing vs the
closed-form claim (signed residual), the feet, and the three-row payload at
the landing column.

The result goes into hh_build.RESID['dropped_open_land'] WITH its n and
source; if max|signed| > 0.10 the run STOPS and reports (the landing is not
steady enough for a tier - the 11-29 ruling A).
"""
import json
import math
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import hh_geom as G                                       # noqa: E402
import hh_build as B                                      # noqa: E402
from demo_author import Guide                             # noqa: E402

WORK = '/tmp/opencode/hh5'
SCENE = 'hh_dropopen_land'
BIN = os.path.join(ROOT, 'build', 'bin', 'tokenmine')
CFG = os.path.join(WORK, 'config_probe.json')
TL = os.path.join(WORK, 'hh_dropopen_land_timeline.json')
DMO = TL.replace('.json', '.dmo')
LOG = TL.replace('.json', '.probe.log')

PAT = re.compile(
    r'hhaim f=(\d+) b=([LR-]{2}) panel=(\d) x=(-?\d+\.\d+) y=(-?\d+\.\d+) '
    r'z=(-?\d+\.\d+)')
POS = re.compile(r'hhpos f=(\d+) x=(-?\d+\.\d+) y=(-?\d+\.\d+) z=(-?\d+\.\d+)')

# the D2 teardown world (the bed absent - it is 4 m from every landing)
LIFT = [(1, 54, -6), (1, 55, -5)]
RING = set(B.ring_walk(G.RING, (4, 56, -4)))
EXTRA = (sorted(c for c in G.T2 if c not in G.WINDOWS) + LIFT
         + sorted(RING) + sorted(G.SLABS_OUTER) + [(4, 56, -6), (5, 56, -6)]
         + list(G.BAND) + list(G.RIDGE))

HOLD_FRAMES = 45                     # walk to the edge (~18-22 f) + the
                                     # 26-f fall (the hold ends in the air -
                                     # the key release does not touch the
                                     # horizontal velocity)


def model_solids():
    s = {(1, 54, -1)}
    s |= {(x, y, z) for x in range(*G.PLAT_X) for z in range(*G.PLAT_Z)
          for y in range(30, 54)}
    s |= G.T1 | set(EXTRA)
    return s


def landing_of(samples):
    """The EXACT-CONVENTION landing readout. The v57 parabola solver read the
    z from an air+coast MIXED slope (the first ground sample already coasts)
    and missed the landing frame's COMPLETED z move (the z move precedes the
    y landing): a ~0.10 m systematic south bias - v58 shot4 triple: solver
    -1.0900 / instrument -0.9836 / the game's own frame chain -0.9846. Now:
    the y samples pin the Euler tick index (tick k sinks g*dt^2*k, cumulative
    g*dt^2*k(k+1)/2 - the gravity tick BEFORE the y move, player.cpp:1053);
    the landing frame = first tick frame + k* - 1 (k* = the first tick with
    the cumulative >= h); the air velocity v_N is SOLVED from the two air z
    samples (the per-frame air-steer chain, K_AIR_STEER); the z is the exact
    air sum over the FULL frames from the last air sample to the landing
    frame."""
    air = [(f, y, z) for (f, _x, y, z) in samples if y > 54.01]
    ground = [f for (f, _x, y, _z) in samples if y <= 54.01]
    if len(air) < 2 or not ground:
        return None
    g2 = G.G_GRAV * G._DT * G._DT

    def ticks(y):
        return (-1.0 + math.sqrt(1.0 + 8.0 * (57.0 - y) / g2)) / 2.0
    (f1, y1, z1), (f2, y2, z2) = air[-2], air[-1]
    k1, k2 = ticks(y1), ticks(y2)
    # the Euler is exact in the game: the tick count must step by the sample
    # gap (a > 0.5 mismatch = the readout is garbage, fail loud)
    if abs((k2 - k1) - (f2 - f1)) > 0.5:
        raise SystemExit('landing instrument: the y samples are not on the '
                         'Euler fall (ticks %r %r, frames %d %d)'
                         % (k1, k2, f1, f2))
    t1 = f1 - k1                      # the first tick frame (= crossing)
    kstar = 1
    while g2 * kstar * (kstar + 1) / 2.0 < 57.0 - 54.0:
        kstar += 1
    f_land = t1 + kstar - 1           # the landing frame (its z move is in)
    if not (f2 <= f_land < min(ground)):
        raise SystemExit('landing instrument: the landing frame %s is not '
                         'between the air sample %d and the ground sample %s'
                         % (f_land, f2, min(ground)))
    # v_N from the air z pair: the move of frame f (f >= t1) runs at
    # W - (W - v_N) * r^(f - t1) (the crossing frame t1 uses v_N itself)
    r = math.exp(-G.K_AIR_STEER * G._DT)
    a, b = f1 - t1, f2 - 1 - t1
    s12 = r ** a * (1.0 - r ** (b - a + 1)) / (1.0 - r)
    wminus = ((b - a + 1) * G.WALK_TARGET - (z2 - z1) / G._DT) / s12
    v_n = G.WALK_TARGET - wminus
    c, e = f2 - t1, f_land - t1
    s23 = r ** c * (1.0 - r ** (e - c + 1)) / (1.0 - r)
    z_land = z2 + G._DT * ((e - c + 1) * G.WALK_TARGET - wminus * s23)
    return dict(f=f_land, z=round(z_land, 4), v_N=round(v_n, 4))


def claim_of(pose):
    """The claims: the (A) LEDGER DRIFT LANDING (the tier's quantity: the
    true edge from faces, integer walk frames to the crossing frame with its
    full frame move, then the integer-tick Euler fall at the per-frame
    air-steer chain - open_fall_ledger) and the REST claim = the emission's
    OWN forward simulation (hh_geom.integrate: the same true source the
    compiler's leg_plan runs - the leg keeps walking after the landing and
    coasts to the game's rest epsilon)."""
    sol = model_solids()
    d_edge, kind, _f, _bl = G.faces(sol, pose, 'z', 1)[0]
    assert kind == 'edge', 'the south walk must end on an edge, got %s' % kind
    # the (A) ledger: integer walk frames to the crossing frame (the FULL
    # frame move - the v57 substep interpolation's effect, now the game's
    # own frame arithmetic), then the integer-tick Euler fall with the
    # per-frame air-steer chain - open_fall_ledger, the same single source
    # as integrate's open-fall branch: the micro claims what ships
    v = 0.0
    d = 0.0
    fa = 1.0 - math.exp(-G.K_GROUND_ACCEL * G._DT)
    while d < d_edge:
        v += (G.WALK_TARGET - v) * fa
        d += v * G._DT
    _kstar, drift, _v_land = G.open_fall_ledger(pose[1] - 54.0, v)
    land_z = pose[2] + d + drift
    end, vel, last = G.integrate(sol, pose, (0.0, 0.0), 'z', 1, HOLD_FRAMES)
    # 'fall' = the leg carried the open fall and ended on the post-landing
    # coast (the DOL shape); 'rest' = no fall at all (wrong world)
    assert end is not None and last in ('rest', 'wall', 'fall'), \
        'the south walk must rest on the platform, got %s %s' % (last, end)
    assert abs(end[1] - 54.0) < 1e-6, 'the rest claim must be on the platform'
    return land_z, end, v


def author(pose):
    g = Guide(scene=SCENE, pos=pose, yaw=math.pi, pitch=0.0)
    g.capture(0)
    f = 40
    g.at(f)
    g.actions.append({'at_frame': f + 1, 'action': 'hold', 'key': 'w',
                      'until_frame': f + 1 + HOLD_FRAMES})
    # the tap must sit AFTER the coast to the game's exact rest epsilon
    # (ln(4.3/0.001)/(12/60) = 42 f from the cruise pace) - a mid-coast tap
    # measures travel, not the claim
    f = f + 1 + HOLD_FRAMES + G.coast_frames(G.WALK_TARGET) + 20
    g.at(f)
    tap = f + 8
    g.click(tap, 'right')
    g.dump(TL)
    return tap


def run(t):
    for p in (DMO, LOG):
        if os.path.exists(p):
            os.remove(p)
    G.write_scene(SCENE, 'g', pose=(tuple(t['pose']), math.pi, 0.0),
                  extra=EXTRA, quiet=True, select=8)
    tap = author(t['pose'])
    subprocess.run([BIN, '--demo-author', TL], check=True, capture_output=True)
    with open(LOG, 'w') as fh:
        subprocess.run([BIN, '--demo', DMO, '--probe', '--config', CFG],
                       stdout=fh, stderr=subprocess.STDOUT, check=False)
    lines = open(LOG, encoding='utf-8', errors='replace').readlines()
    bad = [l for l in lines if 'Placed' in l or 'Place:' in l]
    if bad:
        raise SystemExit('CONTAMINATED (%s): %s' % (t['note'], bad[0][:120]))
    rest, samples = None, []
    for line in lines:
        mt = POS.search(line)
        if mt:
            samples.append((int(mt.group(1)), float(mt.group(2)),
                            float(mt.group(3)), float(mt.group(4))))
            continue
        mt = PAT.search(line)
        if mt and int(mt.group(1)) == tap:
            rest = (float(mt.group(4)), float(mt.group(5)), float(mt.group(6)))
    if rest is None:
        raise SystemExit('NO TAP POSE (%s)' % t['note'])
    t['measured'] = rest
    t['samples'] = samples
    return t


def main():
    rows = []
    for (i, x, z) in ((1, 3.5, -3.7), (2, 4.5, -3.7), (3, 5.5, -3.7),
                      (4, 3.5, -3.5)):
        pose = (x, 57.0, z)
        land_z_model, rest, v_edge = claim_of(pose)
        t = dict(note='x%.1f z%.1f' % (x, z), pose=pose,
                 land_z_model=round(land_z_model, 4), rest=rest,
                 v_edge=round(v_edge, 3))
        run(t)
        # the MEASURED landing: the exact-convention instrument (the y
        # Euler-tick fit + the solved air velocity + the full-frame z sum -
        # the v57 parabola solver's ~0.10 m mixed-slope bias is gone)
        t['landing'] = landing_of(t['samples'])
        t['signed_land'] = (round(t['landing']['z'] - land_z_model, 4)
                            if t['landing'] else None)
        t['signed_rest_z'] = round(t['measured'][2] - rest[2], 4)
        t['signed_rest_x'] = round(t['measured'][0] - rest[0], 4)
        t['feet_err'] = round(t['measured'][1] - 54.0, 3)
        # the three-row payload at the REST column (where the next beat
        # stands - the landing column is 1-2 m behind it on the platform)
        sol = model_solids()
        px, pz = rest[0], rest[2]
        payload = [any((cx, 54 + dy, cz) in sol
                       for cx in G.cols(px) for cz in G.cols(pz))
                   for dy in (0, 1, 2)]
        t['payload'] = payload
        t['valid'] = (abs(t['feet_err']) <= 0.001 and not any(payload)
                      and G.in_platform(px, pz) and t['landing'] is not None)
        rows.append(t)
        lg = t['landing']
        print('shot%d %-12s v_edge %.2f claim_land z=%.3f meas_land f%s '
              'z=%.3f signed_land %+6.3f | rest claim z=%.3f meas z=%.3f '
              'signed_rest %+6.3f feet %+.0f payload %s %s'
              % (i, t['note'], v_edge, land_z_model,
                 lg['f'] if lg else '-', lg['z'] if lg else 0.0,
                 t['signed_land'] if t['signed_land'] is not None else 9.9,
                 rest[2], t['measured'][2], t['signed_rest_z'],
                 t['feet_err'], payload,
                 '' if t['valid'] else 'INVALID'))
    json.dump([{k: v for k, v in r.items() if k not in ('pose',)}
               | {'pose': list(r['pose'])} for r in rows],
              open(os.path.join(WORK, 'hh_dropopen_land_rows.json'), 'w'),
              indent=1)
    v = [abs(r['signed_land']) for r in rows if r['valid']]
    if not v:
        raise SystemExit('NO VALID ROWS - RESID stays None')
    if max(v) > 0.10:
        raise SystemExit('max|signed_land| = %.4f > 0.10 - the landing is '
                         'not steady enough for a tier (ruling A): STOP '
                         'and report, do not wire it' % max(v))
    print('\nVALID n=%d  max|signed_land|=%.4f (rest residuals: %s)'
          % (len(v), max(v),
             [r['signed_rest_z'] for r in rows if r['valid']]))
    print('-> RESID[dropped_open_land] = %.4f (n=%d, tools/hh_dropopen_land'
          '.py, the D2 south drop, finished-roof world, closed-form '
          'drift-landing claim)' % (max(v), len(v)))


if __name__ == '__main__':
    sys.exit(main())
