#!/usr/bin/env python3
"""V3-26 hh_dropopen: micro-calibration of the dropped_open tier (11-29).

The tier's CLAIM is a wall-pinned point (walk off the ring-top row, fall
three levels onto OPEN ground, keep running, and be re-pinned by the
same-axis flush clamp - the landing is unpinned, so it never enters a
gate). The residual therefore measures the CLAIM ARRIVAL only.

The world is the v51 windows phase exactly: the committed guide_house
scene (platform + table) with T1 + T2 + the net-zero lift + the finished
ring staged in, nothing else (the slab/band/ridge come after the windows,
so the courtyard is open under the walkway).

Four shots, one per probe run (the one-shot discipline of hh_legcal):
  1-3  the x = 3.5 / 4.5 / 5.5 lines of the ring-top row (the node whose
       leading face is on the walkway's north line, z = -3.7)
  4    the start-variant on the x = 3.5 line (the cell-centre node
       z = -3.5, 0.2 m further from the edge: a slower entry into the fall)

Each run: a generous press hold (leg_frames - the compiler's own emission
for a drop_open leg), then an empty-hand tap (slot 8 selected: the tap
cannot touch the world; a placement/break line hard-fails the row). The
probe log carries a pose line per frame: the FIRST frame at feet <= 54.01
is the measured LANDING (checked against the model's drift band), and the
tap frame is the measured CLAIM ARRIVAL (the residual).

The result goes into hh_build.RESID['dropped_open'] WITH its n and source
(the 11-29 ruling: the number is measured, never pre-filled; until it is,
the tier stays None and every gate that reads it loud-fails).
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
SCENE = 'hh_dropopen'
BIN = os.path.join(ROOT, 'build', 'bin', 'tokenmine')
CFG = os.path.join(WORK, 'config_probe.json')
TL = os.path.join(WORK, 'hh_dropopen_timeline.json')
DMO = TL.replace('.json', '.dmo')
LOG = TL.replace('.json', '.probe.log')

# the post-ring world, exactly the compiler's ledger at the windows phase
LIFT = [(1, 54, -6), (1, 55, -5)]
RING = set(B.ring_walk(G.RING, (4, 56, -4)))
EXTRA = sorted(G.T2) + LIFT + sorted(RING)

PAT = re.compile(
    r'hhaim f=(\d+) b=([LR-]{2}) panel=(\d) x=(-?\d+\.\d+) y=(-?\d+\.\d+) '
    r'z=(-?\d+\.\d+)')
POS = re.compile(r'hhpos f=(\d+) x=(-?\d+\.\d+) y=(-?\d+\.\d+) z=(-?\d+\.\d+)')
SAMPLE_F = 15                    # the hhpos cadence
WALK_AFTER = SAMPLE_F * G.WALK / 60.0     # <= this far past the landing

DRIFT = G.WALK * math.sqrt(2.0 * 3.0 / G.G_GRAV)         # the 3-level cruise


def model_solids():
    s = {(1, 54, -1)}
    s |= {(x, y, z) for x in range(*G.PLAT_X) for z in range(*G.PLAT_Z)
          for y in range(30, 54)}
    s |= G.T1 | G.T2 | set(LIFT) | RING
    return s


def author(pose, dist):
    g = Guide(scene=SCENE, pos=pose, yaw=0.0, pitch=0.0)
    g.capture(0)
    f = 40
    n = G.leg_frames(dist)
    g.at(f)
    g.actions.append({'at_frame': f + 1, 'action': 'hold', 'key': 'w',
                      'until_frame': f + 1 + n})
    f = f + 1 + n + 8 + 2
    g.at(f)
    tap = f + 8
    g.click(tap, 'right')
    g.dump(TL)
    return tap


def run(t):
    for p in (DMO, LOG):
        if os.path.exists(p):
            os.remove(p)
    G.write_scene(SCENE, 'w', pose=(tuple(t['pose']), 0.0, 0.0), extra=EXTRA,
                  quiet=True, select=8)
    tap = author(t['pose'], t['dist'])
    subprocess.run([BIN, '--demo-author', TL], check=True, capture_output=True)
    with open(LOG, 'w') as fh:
        subprocess.run([BIN, '--demo', DMO, '--probe', '--config', CFG],
                       stdout=fh, stderr=subprocess.STDOUT, check=False)
    lines = open(LOG, encoding='utf-8', errors='replace').readlines()
    bad = [l for l in lines if 'Placed' in l or 'Place:' in l or 'Break' in l]
    if bad:
        raise SystemExit('CONTAMINATED (%s): %s' % (t['note'], bad[0][:120]))
    poses, rest = [], None
    for line in lines:
        mt = PAT.search(line)
        if not mt:
            continue
        f = int(mt.group(1))
        x, y, z = float(mt.group(4)), float(mt.group(5)), float(mt.group(6))
        poses.append((f, x, y, z))
        if f == tap:
            rest = (x, y, z)
    if rest is None:
        raise SystemExit('NO TAP POSE (%s)' % t['note'])
    # the LANDING, from the hhpos 15-f samples: the first ground sample sits
    # 0..15 f AFTER the real landing (the body keeps its run through the
    # fall and on to the clamp), so the landing's z is in
    # [z1, z1 + WALK_AFTER] - that interval must meet the model's band
    samples = []
    for line in lines:
        mt = POS.search(line)
        if mt:
            samples.append((int(mt.group(1)), float(mt.group(3)),
                            float(mt.group(4))))
    landing = None
    for j in range(1, len(samples)):
        f0, y0, z0 = samples[j - 1]
        f1, y1, z1 = samples[j]
        if y1 <= 54.01 and y0 > 54.01:
            landing = dict(f=f1, z1=z1, air_f=f0, air_z=z0,
                           in_band=(z1 <= t['band'][1]
                                    and z1 + WALK_AFTER >= t['band'][0])
                           and z1 >= t['flush'] - 1e-6)
            break
    t['measured'] = rest
    t['landing'] = landing
    return t


def main():
    sol = model_solids()
    rows = []
    for (i, x, z) in ((1, 3.5, -3.7), (2, 4.5, -3.7),
                      (3, 5.5, -3.7), (4, 3.5, -3.5)):
        pose = (x, 57.0, z)
        do = G.leg_drop_open(sol, pose, 'z', -1)
        if do is None:
            raise SystemExit('shot %d: no drop_open leg from %s - the model '
                             'and the harness disagree' % (i, pose))
        e = do['edge'][0]                       # the trial axis is z: the
                                                # edge tuple is (along, feet,
                                                # perp) = (z, 57, x)
        t = dict(note='x%.1f z%.1f' % (x, z), pose=pose, dist=do['dist'],
                 edge=e, flush=do['seat'][2], seat=do['seat'],
                 # the model's drift band in centre coordinates (the tier's
                 # own convention: edge + 0.3 .. edge + 0.3 + cruise drift)
                 band=(e - 0.3 - DRIFT, e - 0.3))
        run(t)
        ai = 2                                      # the trial axis is z
        t['signed'] = round(t['measured'][ai] - t['seat'][ai], 4)
        t['feet_err'] = round(t['measured'][1] - 54.0, 3)
        t['valid'] = abs(t['feet_err']) <= 0.001
        lg = t['landing']
        rows.append(t)
        print('shot%d %-12s edge %.2f band [%.2f, %.2f] landing sample %s%s '
              'claim %.2f meas %.3f signed %+6.3f feet %+.0f %s'
              % (i, t['note'], e, t['band'][0], t['band'][1],
                 None if lg is None
                 else 'f%d z=%.2f' % (lg['f'], lg['z1']),
                 '' if lg is None else (' IN' if lg['in_band'] else ' OUT!'),
                 t['seat'][ai], t['measured'][ai], t['signed'],
                 t['feet_err'], '' if t['valid'] else 'INVALID'))
    json.dump([{k: v for k, v in r.items() if k != 'pose'} | {'pose': list(r['pose'])}
              for r in rows],
              open(os.path.join(WORK, 'hh_dropopen_rows.json'), 'w'), indent=1)
    v = [r['signed'] for r in rows if r['valid']]
    if not v:
        raise SystemExit('NO VALID ROWS - RESID stays None')
    bad = [r['note'] for r in rows if r['landing'] is None
           or not r['landing']['in_band']]
    if bad:
        raise SystemExit('landing OUT of the model band (or unobserved): %s '
                         '- fix the integration (the 11-29 ruling), not the '
                         'tier' % bad)
    print('\nVALID n=%d  max|signed|=%.4f  landings all in band' %
          (len(v), max(abs(s) for s in v)))
    print('-> RESID[dropped_open] = %.4f (n=%d, tools/hh_dropopen.py, the '
          '3-level ring-top open form, the v51 windows phase world)' %
          (max(abs(s) for s in v), len(v)))


if __name__ == '__main__':
    sys.exit(main())
