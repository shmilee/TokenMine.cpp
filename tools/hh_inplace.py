#!/usr/bin/env python3
"""V3-26 hh_inplace: micro-calibration of the fall_inplace tier (11-29 D).

THE SHAPE: the body stands at rest on a block and that block is BROKEN
(mid-hold, the dig's own ray) - zero horizontal velocity, so the fall is
IN PLACE: no drift band, no clamp, the claim is the column directly
below (the game's landing writes the rest position - the clamp family,
not the odometry family). The D-order's final beat is exactly this: the
builder stands on the S2 top (1.5,56,-4.5) and breaks the S2 it stands
on; S1 is gone, so the body drops 2 levels onto the platform at
(1.5,54,-4.5).

Four shots, one per probe run (the hh_legcal one-shot discipline):
  1-2  the 2-level shape (a floating cell at row 55, the S2 class)
  3-4  the 3-level shape (a floating cell at row 56)

Each run: the staged pose ON the floating cell (yaw 0, pitch -88.8 deg:
a near-vertical ray onto the cell's top face - the face the stand sits
on, so the dig removes the stand's own support), a bare-hand hold
(0.8 s = the planks' 0.3 s break + the compile's 0.5 s margin; slot 8
empty selected, so the tap is inert and the hand's breakSpeed is the
bare-hand 1.0), then the tap. The probe log's 15-f hhpos samples give
the fall trajectory (x/z MUST stay invariant - that is the tier's
defining property, checked per row) and the tap frame gives the CLAIM
ARRIVAL (the residual).

The result goes into hh_build.RESID['fall_inplace'] WITH its n and
source (the 11-29 ruling: measured, never pre-filled; until it is, the
tier stays None and every gate that reads it loud-fails).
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

WORK = '/tmp/opencode/hh5'
SCENE = 'hh_inplace'
BIN = os.path.join(ROOT, 'build', 'bin', 'tokenmine')
CFG = os.path.join(WORK, 'config_probe.json')
TL = os.path.join(WORK, 'hh_inplace_timeline.json')
DMO = TL.replace('.json', '.dmo')
LOG = TL.replace('.json', '.probe.log')

PAT = re.compile(
    r'hhaim f=(\d+) b=([LR-]{2}) panel=(\d) x=(-?\d+\.\d+) y=(-?\d+\.\d+) '
    r'z=(-?\d+\.\d+)')
POS = re.compile(r'hhpos f=(\d+) x=(-?\d+\.\d+) y=(-?\d+\.\d+) z=(-?\d+\.\d+)')
# the planks' own data (assets/data/blocks/planks.json: hardness 2.0) and the
# game's formula (item.hpp:480, kBreakBaseSeconds 1.5, bare hands 1.0) plus
# the compile's release margin (hh_build.DIG_MARGIN) - a 0.8 s hold breaks
# nothing at hardness 2.0 (the first micro run's tell: the valid-pose shots
# never fell, the invalid-pose shot fell at f0 having never stood on its cell)
PLANKS_HARDNESS = json.load(open(os.path.join(
    ROOT, 'assets', 'data', 'blocks', 'planks.json'))
    ).get('properties', {}).get('hardness', 0.0)
HOLD_SECONDS = 1.5 * PLANKS_HARDNESS + 0.5
PITCH = -1.55                     # -88.8 deg: near-vertical, inside the clamp


def author(pose, cell):
    from demo_author import Guide
    g = Guide(scene=SCENE, pos=pose, yaw=0.0, pitch=PITCH)
    g.capture(0)
    f = 40
    g.mine(f, HOLD_SECONDS)
    tap = f + int(round(HOLD_SECONDS * 60)) + 8
    g.click(tap, 'right')
    g.dump(TL)
    return tap


def run(t):
    for p in (DMO, LOG):
        if os.path.exists(p):
            os.remove(p)
    G.write_scene(SCENE, 'g', pose=(tuple(t['pose']), 0.0, PITCH),
                  extra=[t['cell']], quiet=True, select=8)
    tap = author(t['pose'], t['cell'])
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
            rest = (float(mt.group(4)), float(mt.group(5)),
                    float(mt.group(6)))
    if rest is None:
        raise SystemExit('NO TAP POSE (%s)' % t['note'])
    # the IN-PLACE check: x/z invariant across every sampled frame (the
    # tier's defining property - any horizontal travel is a mechanism
    # failure, not data)
    x0 = samples[0][1]
    z0 = samples[0][3]
    drift = max(max(abs(x - x0) for _f, x, _y, z in samples),
                max(abs(z - z0) for _f, _x, _y, z in samples))
    t['drift'] = drift
    t['measured'] = rest
    return t


def main():
    rows = []
    for (i, (cell, pose)) in enumerate((
            ((5, 55, -2), (5.5, 56.0, -1.5)),
            ((9, 55, -2), (9.5, 56.0, -1.5)),
            ((7, 56, 0), (7.5, 57.0, 0.5)),
            ((4, 56, -8), (4.5, 57.0, -7.5))), 1):
        t = dict(note='%d-level (%s)' % (pose[1] - 54.0, cell), pose=pose,
                 cell=cell, claim=(pose[0], 54.0, pose[2]))
        run(t)
        t['signed_x'] = round(t['measured'][0] - t['claim'][0], 4)
        t['signed_z'] = round(t['measured'][2] - t['claim'][2], 4)
        t['feet_err'] = round(t['measured'][1] - 54.0, 3)
        t['valid'] = abs(t['feet_err']) <= 0.001 and t['drift'] <= 0.001
        rows.append(t)
        print('shot%d %-14s claim (%.1f, 54, %.1f) meas (%.3f, %.3f, %.3f) '
              'sx %+.3f sz %+.3f drift %.4f %s'
              % (i, t['note'], t['claim'][0], t['claim'][2],
                 t['measured'][0], t['measured'][1], t['measured'][2],
                 t['signed_x'], t['signed_z'], t['drift'],
                 '' if t['valid'] else 'INVALID'))
    json.dump([{k: v for k, v in r.items() if k != 'pose'}
               | {'pose': list(r['pose'])} for r in rows],
              open(os.path.join(WORK, 'hh_inplace_rows.json'), 'w'), indent=1)
    v = [max(abs(r['signed_x']), abs(r['signed_z'])) for r in rows
         if r['valid']]
    if not v:
        raise SystemExit('NO VALID ROWS - RESID stays None')
    print('\nVALID n=%d  max|signed|=%.4f  (in-place: drift <= 0.001 on '
          'every row)' % (len(v), max(v)))
    print('-> RESID[fall_inplace] = %.4f (n=%d, tools/hh_inplace.py, the '
          'broken-support in-place fall, 2/3-level shapes)' %
          (max(v), len(v)))


if __name__ == '__main__':
    sys.exit(main())
