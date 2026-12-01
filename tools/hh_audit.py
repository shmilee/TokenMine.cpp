#!/usr/bin/env python3
"""V3-26 hh_audit: judge a build demo against its DECLARED spec, on game
truth only - no pixels.

Input:
  spec  - the build script's per-beat declarations (the frame of every world
          click, the seat it stands on, the support cell + face it aims at,
          the cell the block must land in, the certified tolerance).
  log   - the same timeline's --probe run: `hhaim` lines = the game's own
          targetBlock() at each button edge, with the exact pose.

The verdict per beat is one of
  OK        pose within the tolerance AND the game's hit == the declared
            support/face (the implied cell == the target)
  POSE      the stand drifted (the walk's problem, localized to one beat)
  AIM       the stand is right but the ray lands elsewhere (the geometry's
            problem - a stale survey, a missing support, a silent refusal)
  MISSING   the click never happened (the beat upstream derailed)
plus the STRAY set: clicks in the log that the spec does not declare.

usage: hh_audit.py <spec.json> <probe.log> <save.json[.gz]> <total_frames>

The sleep beat (the v65 ruling) is judged on its EFFECT, not on the pose
alone - the pose is always true for a sleep (the v63 blind spot: the
bed's sleep no-oped and the pose-only audit waved it through):
  (1) the probe log carries `Slept at the bed (<the spec's bed cell>)`
      (the game's own completion line, game_interaction.cpp)
  (2) the save's respawn == the bed cell's center (the bed.hpp rule)
  (3) the save's time == the post-sleep dawn value (kDawnStart 0.05 +
      the post-sleep drift), NOT the no-sleep linear trajectory (the
      jump and the no-sleep line differ by 0.14 of the day, far more
      than the night window's remainder)
any one of the three missing = the sleep beat FAILS.
"""
import gzip
import json
import math
import re
import sys

K_DAWN_START = 0.05   # day_cycle.hpp:55 (the sleep's jump target)
T0 = 0.75             # the committed guide_house scene's time of day
DAY_FRAMES = 36000.0  # the 600 s day

PAT = re.compile(
    r'hhaim f=(?P<f>\d+) b=(?P<b>[LR-]{2}) panel=(?P<panel>\d) '
    r'x=(?P<x>-?\d+\.\d+) y=(?P<y>-?\d+\.\d+) z=(?P<z>-?\d+\.\d+) '
    r'yaw=(?P<yaw>-?\d+\.\d+) pitch=(?P<pitch>-?\d+\.\d+) hit='
    r'(?:(?P<hx>-?\d+),(?P<hy>-?\d+),(?P<hz>-?\d+) '
    r'n(?P<nx>-?\d)(?P<ny>-?\d)(?P<nz>-?\d) d(?P<d>-?\d+\.\d+)|-)')


def main():
    spec = json.load(open(sys.argv[1]))
    log = sys.argv[2]
    logtext = open(log, encoding='utf-8', errors='replace').read()
    taps = []
    for line in logtext.splitlines():
        m = PAT.search(line)
        if m and 'panel' in m.groupdict() and m.group('panel') == '0':
            taps.append(m)
    by_frame = {int(m.group('f')): m for m in taps}
    used = set()

    world = set()          # the cells the SPEC claims are placed
    scene = set(tuple(c) for c in spec.get('scene_statics', []))
    # Gate 247 house v2: last-operation-wins, not sets. A set of placed + a
    # set of mined cannot express PLACE -> DIG -> RE-PLACE (the five window
    # cells: built in t2, dug, re-placed as glass) - the set read them as
    # "placed & mined" and, now that they are in the 73-cell final world,
    # flagged them missing. The beats run in order, so the last edit to each
    # cell decides its end state (place -> present, mine -> air).
    last_op = {}
    bad = 0
    rows = []
    for b in spec['beats']:
        if b['kind'] == 'panel':
            continue
        m = by_frame.get(b['frame'])
        if m is None:
            near = [k for k in by_frame if abs(k - b['frame']) <= 3]
            m = by_frame[near[0]] if near else None
            if m is None:
                rows.append(('MISSING', b['beat'], b['frame'], '', ''))
                bad += 1
                continue
        used.add(int(m.group('f')))
        px, py, pz = (float(m.group(k)) for k in ('x', 'y', 'z'))
        seat = b['seat']
        # THE LEVEL JUDGEMENT, separate from drift (11-28, the user's ruling):
        # the feet plane is a QUANTUM, not a continuous coordinate - a step-up
        # moves it exactly 1.0 - so it is compared by exact integer equality and
        # a mismatch is its own verdict. Folding it into the horizontal tolerance
        # is what let "declared a stand at feet 54, the game stands at 55" read
        # as a 1.002 m drift and be waved through by a wide tol.
        if abs(py - seat[1]) > 1e-6 or int(round(py)) != int(round(seat[1])):
            rows.append(('LEVEL', b['beat'], b['frame'],
                         'feet %.3f vs the node %d' % (py, round(seat[1])),
                         'at (%.3f,%.3f,%.3f)' % (px, py, pz)))
            bad += 1
            continue
        dp = max(abs(px - seat[0]), abs(pz - seat[2]))
        tol = b.get('tol', 0.05)
        if dp > max(tol, 0.05):
            rows.append(('POSE', b['beat'], b['frame'],
                         'drift %.3f > %.2f' % (dp, tol),
                         'at (%.3f,%.2f,%.3f)' % (px, py, pz)))
            bad += 1
            continue
        if m.group('hx') is None:
            # only the aim beats need a target; the capture click (the pointer
            # lock, no aim of its own) legitimately has none
            if b['kind'] in ('place', 'mine'):
                rows.append(('AIM', b['beat'], b['frame'], 'NO-HIT',
                             'aim %s' % b.get('point', '')))
                bad += 1
                continue
            rows.append(('OK', b['beat'], b['frame'], 'pose %.3f' % dp, 'no hit'))
            continue
        hit = (int(m.group('hx')), int(m.group('hy')), int(m.group('hz')))
        nrm = (int(m.group('nx')), int(m.group('ny')), int(m.group('nz')))
        if b['kind'] == 'place':
            # (the v63 kind guard: the support/face fields exist only on the
            # world-edit beats - the open/sleep/capture kinds judge on the
            # pose alone, the hit stays informational)
            want = tuple(b['support'])
            wn = tuple(b['face'])
            cell = tuple(b['cell'])
            implied = (hit[0] + nrm[0], hit[1] + nrm[1], hit[2] + nrm[2])
            if hit != want or nrm != wn or implied != cell:
                rows.append(('AIM', b['beat'], b['frame'],
                             'hit %s n%s -> %s' % (hit, nrm, implied),
                             'want %s n%s -> %s' % (want, wn, cell)))
                # the click DID happen: the block went somewhere, and the
                # final set must show the pollution, not just the miss
                last_op[implied] = 'place'
                bad += 1
                continue
            last_op[cell] = 'place'
        elif b['kind'] == 'mine':
            cell = tuple(b['cell'])
            if hit != cell:
                rows.append(('AIM', b['beat'], b['frame'],
                             'mining %s' % (hit,), 'want %s' % (cell,)))
                bad += 1
                continue
            last_op[cell] = 'mine'
        else:
            rows.append(('OK', b['beat'], b['frame'], 'pose %.3f' % dp,
                         'no hit' if m.group('hx') is None
                         else 'hit %s' % (hit,)))
            continue
        rows.append(('OK', b['beat'], b['frame'], 'pose %.3f' % dp,
                     'd=%s' % m.group('d')))

    stray = sorted(k for k in by_frame if k not in used)
    # THE SLEEP EFFECT ASSERTIONS (the v65 ruling): pose-only was the
    # blind spot; all three faces must hold or the sleep beat FAILS.
    for b in spec['beats']:
        if b['kind'] != 'sleep':
            continue
        if len(sys.argv) < 5:
            rows.append(('SLEEP', b['beat'], b['frame'],
                         'the save + total_frames args are missing',
                         'the effect assertions cannot run'))
            bad += 1
            continue
        bed = tuple(b['cell'])
        total = int(sys.argv[4])
        sd = open(sys.argv[3], 'rb').read()
        if sd[:2] == b'\x1f\x8b':
            sd = gzip.decompress(sd)
        save = json.loads(sd)
        p = save['players'][0]
        want_rp = [bed[0] + 0.5, bed[1] + 0.5, bed[2] + 0.5]
        ok_rp = all(abs(p['respawn'][i] - want_rp[i]) < 1e-6
                    for i in range(3))
        t_nosleep = (T0 + total / DAY_FRAMES) % 1.0
        t_sleep = (K_DAWN_START + (total - b['frame']) / DAY_FRAMES) % 1.0
        ok_time = abs(save['time'] - t_sleep) <= 1e-4 and \
            abs(save['time'] - t_nosleep) >= 0.05
        ok_line = re.search(r'Slept at the bed \(%d, %d, %d\)' % bed,
                            logtext) is not None
        for tag, ok, got, want in (
                ('SLEPT-LINE', ok_line,
                 'present' if ok_line else 'absent',
                 'Slept at the bed (%d, %d, %d)' % bed),
                ('SLEEP-RESPAWN', ok_rp, str(p['respawn']), str(want_rp)),
                ('SLEEP-TIME', ok_time,
                 'save %.6f' % save['time'],
                 'sleep %.6f (no-sleep would be %.6f)' %
                 (t_sleep, t_nosleep))):
            if not ok:
                rows.append((tag, b['beat'], b['frame'], got, want))
                bad += 1

    want_final = set(tuple(c) for c in spec['final_cells'])
    present = {c for c, op in last_op.items() if op == 'place'}
    # A cell is missing when the spec claims it in the final world but the
    # game's last edit to it was not a place (the planned net-zero teardown -
    # the §24 lift S1/S2 - ends mined and is NOT in the final world, so it is
    # correctly absent from `present` and never read as a shortfall; the v63
    # re-placed windows end `place`, so they are present).
    missing = sorted((want_final - present - scene))
    extra = sorted((present - want_final - scene))

    for r in rows:
        if r[0] != 'OK' or '-v' in sys.argv:
            print('  %-8s %-16s f=%-6d %-28s %s' % r)
    ok = sum(1 for r in rows if r[0] == 'OK')
    print('beats %d | ok %d | bad %d | undeclared clicks %d'
          % (len(spec['beats']), ok, bad, len(stray)))
    if stray:
        print('  stray click frames:', stray[:20])
    print('FINAL: missing %d  extra %d' % (len(missing), len(extra)))
    if missing:
        print('  missing', missing[:24])
    if extra:
        print('  extra  ', extra[:24])
    print('VERDICT:', 'PASS' if bad == 0 and not missing and not extra
          and not stray else 'FAIL')
    return 0 if bad == 0 and not missing and not extra and not stray else 1


if __name__ == '__main__':
    sys.exit(main())
