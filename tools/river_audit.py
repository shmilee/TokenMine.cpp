#!/usr/bin/env python3
"""Gate 250: the river v2's PROBE AUDIT (the --probe's the hhpos/hhaim's
trace's the feed — the game's the truth's vs the author's model's).

Usage: python3 tools/river_audit.py <log> <timeline.json>
Prints, per beat anchor (the click's frames + the leg's end's frames),
the GAME's measured's position's + the click's the hit's cell's.
"""
import json
import re
import sys

log = open(sys.argv[1]).read()
tl = json.load(open(sys.argv[2]))

# the hhpos trace (the 15-f's the grid's)
pos = {}
for m in re.finditer(r"hhpos f=(\d+) x=([\d.e+-]+) y=([\d.e+-]+) "
                     r"z=([\d.e+-]+) yaw=([\d.e+-]+) pitch=([\d.e+-]+)", log):
    f = int(m.group(1))
    pos[f] = (float(m.group(2)), float(m.group(3)), float(m.group(4)),
              float(m.group(5)), float(m.group(6)))

# the hhaim's the click's trace
aims = []
for m in re.finditer(
        r"hhaim f=(\d+) b=([LR-])([LR-]) panel=(\d+) x=([\d.e+-]+) "
        r"y=([\d.e+-]+) z=([\d.e+-]+) yaw=([\d.e+-]+) pitch=([\d.e+-]+) "
        r"hit=([^\s]+)", log):
    hit = m.group(10)
    cell = None
    if hit != "-":
        parts = hit.split()
        c = parts[0].split(",")
        cell = (int(c[0]), int(c[1]), int(c[2]), parts[1],
                float(parts[2][1:]))
    aims.append((int(m.group(1)), m.group(2) + m.group(3),
                 (float(m.group(5)), float(m.group(6)), float(m.group(7))),
                 cell))


def near(f):
    best = min(pos.keys(), key=lambda k: abs(k - f))
    if abs(best - f) > 20:
        return None
    return pos[best]


print("== the click's anchors (the frame's / the game's pos / the hit's) ==")
for f, btn, p, cell in aims:
    if f == 0:
        continue
    q = near(f)
    q = q if q else p
    print(f"  f{f} {btn} pos=({q[0]:.2f},{q[1]:.0f},{q[2]:.2f}) "
          f"hit={cell}")

print("== the beat's the frames' (the model's cursor's vs the game's) ==")
BEATS = {
    "s1_entry_end": None, "s2_channel_end": None, "s3_stepup_end": None,
    "s3_dig11": None, "s4_dig17_end": None, "s5_exit_end": None,
    "s5_pool_end": None, "s6_scoop1": None, "s7_pourW": None,
    "s8_watchW_end": None, "s9_scoop2": None, "s10_pourE": None,
    "s11_watchE_end": None, "s12_torch": None, "s13_swim_end": None,
    "s14_patrol_end": None, "s15_bookend": None,
}
# the beat frames from the timeline (the click's + the leg's end's)
acts = tl["actions"]
# the left clicks (the dig's chain) + the right clicks (the scoop/pour's)
lefts = [a["at_frame"] for a in acts if a["action"] == "mouse_down"
         and a["button"] == "left" and a["at_frame"] > 100]
rights = [a["at_frame"] for a in acts if a["action"] == "mouse_down"
          and a["button"] == "right"]
print(f"  left clicks: {lefts}")
print(f"  right clicks: {rights}")
for i, f in enumerate(lefts):
    q = near(f)
    print(f"  dig{i+1} f{f}: {q}")
for i, f in enumerate(rights):
    q = near(f)
    print(f"  right{i+1} f{f}: {q}")
# the last frame
lastf = max(a["at_frame"] for a in acts)
print(f"  last action f{lastf}: {near(lastf)}")
print(f"  trace max f: {max(pos.keys()) if pos else None}")
