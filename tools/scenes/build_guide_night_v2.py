#!/usr/bin/env python3
# V3-24 批⑪: guide_night v2 (场景参考范式 + 全预置 + 短夜 150s — 用户
# 12-11 定案)。v1 (18301f 5:03, seed 7) → v2 (~4530f 1:15):
#   - 场景 v2 = 完整参考 (预置 table + 弓 + 箭 x4 + 火把 x4 — 全预置定案;
#     seed 7 保留 = spawn pin 逐位有效; fires remaining 钉 = 幂等)
#   - dmo 新面 = day_length 150 (夜 18000f→4050f, 「活到天亮」等待→结局)
#     + speed 6 + demo scene seed 采纳 (C++ 面, 用户 config seed 无关)
#   - demo 只做最后部分: kite → 4 箭 combat (核心) → 火把环 → 日出
#     bookend 回 P0
#
# The scene's spawn pin (seed 7, the frame-absolute roll's the twin's):
#   f60  sheep   (19.5,-18.5)  (the ambience's)
#   f90  chicken (16.5,-17.5)  (the ambience's)
#   f120 chicken (17.5,-17.5)  (the ambience's)
#   f150 zombie  (20.5,-17.5)  (the LONE hostile — the 4-arrow kill's)
# The day 150-s's the night = the t in [0.55, 1.0)'s the 4050-f's; the
# dawn = the f4050's t0.0's the; the demo's ends at t0.05 = the dawn
# ramp's (the kDawnStart 0.05's) the 4500-f's.
#
# The combat's the (the v1's PITS 419's mechanics' the twin's):
#   - the bow's flat range v^2/g = 11.25-m (the shoot 15-b/s's + g20's)
#   - the RELEASE's fire (the draw's the RMB press's the accumulate's,
#     the release's wasReleased's) — the aim's per the RELEASE's frame's
#   - the hold 100's (the 1.667-s's > the 1.6-s's cap's — the full
#     power's guaranteed's the v19's capture's twin's)
#   - the knockback's 4-b/s's + the 2.5-lift's — the zombie's path's
#     per-hit's the re-pin's (the hhmob's feed's the gate-251's probe's
#     the rebuild's the aim_from_log's the /tmp's lost-tool's twin's)
import math

from demo_author import Guide

g = Guide(scene="guide_night", pos=(19.5, 54, -13.0), yaw=0.0,
          pitch=-0.1, speed=6, day_length=150)

SEGMENTS = []


def seg_mark(name):
    SEGMENTS.append({"name": name, "f": int(g.cursor),
                     "pos": [g.x, g.z]})


YAW_W = math.pi / 2        # facing -X (west — toward the zombie's column)
YAW_E = -math.pi / 2       # facing +X
YAW_N = 0.0                # facing -Z (the zombie's spawn's direction)
YAW_S = math.pi            # facing +Z


def walk_to(f, px, pz, maxd=2.0):
    # the v1's twin's the 2-m chunk's (the _walk_hold_for's 11.16-m's
    # reachable domain's the 19-m leg's the reject's the remedy's)
    g.at(f)
    for _ in range(60):
        dx = px - g.x
        dz = pz - g.z
        if abs(dx) >= abs(dz):
            R, C = dx, dz
        else:
            R, C = dz, dx
        if abs(R) < 0.66:
            assert abs(C) < 0.15, (
                f"walk_to: transverse {C:.2f}m track=({g.x:.3f},{g.z:.3f})")
            return f
        R = R if abs(R) < 2.7 else 2.0 * (1 if R > 0 else -1)
        if abs(dx) >= abs(dz):
            f = g.walk_leg(f, g.x + R, g.z)
        else:
            f = g.walk_leg(f, g.x, g.z + R)
    raise AssertionError("walk_to: unbounded")

# -- s1 P0's still's full-view (the night's opens' the, the mobs' spawn's
#    in view's the: the sheep's f60's, the zombie's f150's the 4.6-m's
#    north-east's) ------------------------------------------------------
g.capture(0)
g.hint(30, "夜晚来了")
f = 90
seg_mark("s1_open")

# -- s2 kite E (the zombie's the 4.6-m's the south-east's the chase's the
#    start's the — the E's axis's the full's 3.5-b/s's the net's the away's
#    the v1's twin's the no-craft-stop's) --------------------------------
g.hint(150, "怪物来了")
f = walk_to(f, 38.5, -13.0)                    # the 19-m E's the column's
f = walk_to(f, 38.5, -14.0)                    # the 1-m S's the stand's
seg_mark("s2_combat_stand")

# -- s3 combat (the 4 arrows' the full-draw's the — the zombie's the
#    approach's the, the volley's starts at ~10-m's the, the pins' the
#    v1's starting's the hhmob's re-pin's the target's) ------------------
g.at(f + 60)
f += 60                                # the settle's
f = g.face_gradual(f, YAW_W)                    # face the approach's line
g.at(f + 450)
f += 450                                       # the wait (the zombie's in
                                              # ~12-m's -> 8.5-m's, the
                                              # world's motion's = content)
g.hint(f, "射箭")
for (ax, ay, az) in ((34.96, 55.2, -14.55), (36.94, 55.2, -14.28),
                     (36.94, 55.2, -14.28), (36.94, 55.2, -14.28)):
    f = g.look_point(f, ax, ay, az)
    f += 25
    g.click(f, "right", hold=100)
    f += 100 + 30
g.at(f + 150)
f += 150                                       # the death's confirm's
seg_mark("s3_kill")

# -- s4 walk S to the SE (the zombie's dead's, the safe's the) -----------
f = walk_to(f, 38.5, -2.5)
seg_mark("s4_se")

# -- s5 torch ring x4 (the v1's cells' the (26,-13)/(19,-13)/(13,-13)/
#    (19,-19)'s the, the stand's 2.5-m's south's the v1's twin's, the
#    WALK first's PLACE after's the PITS 419's 6's) ----------------------
f = walk_to(f, 19.5, -10.5)
g.select(f, 3)          # the torch's the h2's (the 1-based's)
f += 30
g.hint(f, "火把照亮黑夜")
for (cx, cz) in ((26, -13), (19, -13), (13, -13), (19, -19)):
    if (cx, cz) == (26, -13):
        f = walk_to(f, 26.5, -10.5)
    elif (cx, cz) == (19, -13):
        f = walk_to(f, 19.5, -10.5)
    elif (cx, cz) == (13, -13):
        f = walk_to(f, 13.5, -10.5)
    else:
        f = walk_to(f, 13.5, -16.5)
        f = walk_to(f, 19.5, -16.5)
    # the top-face-center's aim (y54.0's the river's torch's twin's the
    # PITS 487's 6's — the y53.5's the stand-drift's the 1-cm's cell's
    # edge's the z+1's the round-3's catch's): the crossing's the aim's
    # point's verbatim's (stand-independent's)
    f = g.look_point(f, cx + 0.5, 54.0, cz + 0.5)
    f += 20
    g.click(f, "right", hold=4)
    f += 25
g.at(f + 30)
f += 30
seg_mark("s6_torches")

# -- s6 the night's sweep (the torch's ring's the view's the — the single
#    240-f's the v1's 5-sweeps' 95-s's the cut's the) --------------------
g.sweep_gradual(f, 240, 1.6)
f += 240
seg_mark("s7_sweep")
# the hint's holds until the next's (the m_demoHint's the render's face's
# — the final's frame's the sunrise's the "活到天亮's" the payoff's the
# hint's the v1's the sweep's last's the carry's the catch's)
g.hint(f, "活到天亮")

# -- s7 bookend (walk S back to P0 + face E + the dawn's the still's —
#    the final's frame's the P0's viewpoint's the sunrise's the, the
#    t0.05's the dawn ramp's the v1's twin's) -----------------------------
f = walk_to(f, 19.5, -13.0)
f += 30
f = g.face_gradual(f, YAW_E)
f += 40
# the horizon's level (the torch's aim's pitch's -0.828's the carry's
# the round-3's catch's the final's frame's the ground's stare's): the
# sunrise's view (the t0.05's ramp's the f4500's in's the light's
# rise's = the visible's payoff's)
f = g.look_point(f, 79.5, 53.5, -13.0)
f += 30
g.at(4800)
f = 4800  # the dawn's
seg_mark("s8_dawn")

import os
import json

tl = g.dump(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "..", "..", "assets", "demos",
                         "guide_night_timeline.json"))
json.dump({"segments": SEGMENTS},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "guide_night_segments.json"), "w"), indent=1)
print(f"guide_night v2: {int(g.cursor)}f "
      f"({int(g.cursor)//60}:{int(g.cursor)%60:02d})")
for s in SEGMENTS:
    print(f"  {s['name']} @f{s['f']} pos={s['pos']}")
