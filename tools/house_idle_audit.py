#!/usr/bin/env python3
"""Idle audit: consecutive byte-identical screenshots (>180 sim-f of
no-input/no-world-change = FAIL, the 4.0 pre-release re-shoot discipline)."""
import sys, hashlib, os

d = sys.argv[1]
STEP = int(sys.argv[2]) if len(sys.argv) > 2 else 30
shots = sorted(os.listdir(d))
prev = None
span = 0
maxspan, maxat = 0, 0
bad = []
for i, name in enumerate(shots):
    h = hashlib.md5(open(os.path.join(d, name), 'rb').read()).hexdigest()
    if prev is not None and h == prev:
        span += 1
    else:
        if span * STEP > 180:
            bad.append((shots[i - span - 1], shots[i - 1], span * STEP))
        if span * STEP > maxspan:
            maxspan, maxat = span * STEP, i
        span = 0
    prev = h
if span * STEP > 180:
    bad.append((shots[len(shots) - span - 1], shots[-1], span * STEP))
print('shots:', len(shots), 'max idle span: %df at shot %d' % (maxspan, maxat))
for b in bad:
    print('FAIL idle %df: %s .. %s' % (b[2], b[0], b[1]))
print('PASS' if not bad else 'FAIL')
