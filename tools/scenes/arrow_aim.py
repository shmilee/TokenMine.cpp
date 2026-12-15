#!/usr/bin/env python3
"""gate 262: the bow's shot's the aim's solver (the night v2's
night_aim's paradigm's rebuild's the — the /tmp's lost-tool's in-tree's
twin's). The arrow's flight's the (projectile.hpp's verbatim's):
  v = shoot_speed(15) x power(1.0's the full-draw's the hold-100's)
      along the aim's direction's (the eye's 55.62's from's the)
  p(t) = eye + v*t - (0, 10*t^2, 0)   (the gravity's 20-b/s^2's the
      MC's arrow's twin's — the drop's 10t^2's the night's doc's form's)
The zombie's the AABB's the (the model's width 0.6's the height 1.8's
the — the box's the feet's y's from's: [x-0.3, x+0.3] x [y, y+1.8]
x [z-0.3, z+0.3]'s the): the aim's target's the TORSO's center's
(y+0.9's the — the head's the 0.5's the box's the top's the, the
torso's the bigger's the hit's the surface's the).

USAGE (the probe's feed's the parse's the):
  python3 arrow_aim.py eye_x eye_y eye_z <hhmob.log> <zombie_name> \
      <fire_frame> <frames_between_shots>
  -> the per-shot's the look_point's the 3D's target's (x,y,z)'s the
     + the dist's the + the t_hit's the (the release's frame's the
     aim's the twin's — the shot's the RELEASE's the (the night's
     PITS 419's 2's the), the fire_frame's = the release's the)
"""
import math
import sys


def parse_hhmob(lines):
    """f -> {(name): (x,y,z)} (the 15-f's cadence's the, the last's
    seen's the per frame's the — a mob's the absent's a frame's the =
    the same's position's the carry's the, the 15-f's gap's the
    linear's interp's the caller's the)."""
    out = {}
    for ln in lines:
        if "hhmob f=" not in ln:
            continue
        try:
            f = int(ln.split("hhmob f=")[1].split()[0])
            rest = ln.split("'")
            name = rest[1]
            xs = ln.split(" x=")[1].split()[0]
            ys = ln.split(" y=")[1].split()[0]
            zs = ln.split(" z=")[1].split()[0]
            out.setdefault(f, {})[name] = (float(xs), float(ys), float(zs))
        except (IndexError, ValueError):
            continue
    return out


def mob_track(frames, name, f0, f1):
    """The (f, (x,y,z))'s points's the in [f0, f1]'s the (the 15-f's
    grid's the — the linear's interp's the between's the)."""
    pts = {f: p for f, d in frames.items() if name in d for p in [d[name]]}
    fs = sorted(pts)
    if not (f0 <= fs[-1] and f0 >= fs[0] - 30):
        raise SystemExit("mob_track: no data for %s near f%d..f%d (have %s)"
                         % (name, f0, f1, fs[:4]))
    out = []
    for f in range(f0, f1 + 1):
        a = max(fs[0], min(fs, f))
        b = min(fs[-1], max(fs, f))
        if a == b:
            out.append((f, pts[a]))
            continue
        i = fs.index(a)
        p0, p1 = pts[fs[i]], pts[fs[i + 1]]
        t = (f - a) / float(b - a) if b > a else 0.0
        out.append((f, tuple(p0[k] + (p1[k] - p0[k]) * t for k in range(3))))
    return out


def solve_shot(eye, target, v_speed=15.0, g_half=10.0):
    """The pitch's the solve's the: the horizontal's dir's the
    fixed's the (toward the target's xz's the), the y's the
    intersect's the target's y's the (the torso's center's).
    Returns (aim_3d, dist_h, t_hit) or None (the no-solution's the)."""
    dx = target[0] - eye[0]
    dz = target[2] - eye[2]
    dh = math.hypot(dx, dz)
    if dh < 0.05:
        return None
    ux, uz = dx / dh, dz / dh
    dy0 = target[1] - eye[1]

    def y_at(theta, t):
        return eye[1] + v_speed * math.sin(theta) * t \
            - g_half * t * t

    # the t_hit's the (the horizontal's the closed's form's:
    # dh = v*cos(t)*t_h -> t_h^2 + (dh/(v*cos)) ... iterate on theta)
    theta = 0.0
    for _ in range(60):
        t_h = dh / max(1e-6, v_speed * math.cos(theta))
        err = y_at(theta, t_h) - target[1]
        # the derivative's the numeric's (the 0.01-rad's step's)
        d = 0.01
        t2 = dh / max(1e-6, v_speed * math.cos(theta + d))
        der = (y_at(theta + d, t2) - target[1]) - err
        if abs(der) < 1e-9:
            break
        theta -= err / der
        if abs(theta) > 1.4:
            return None
    t_h = dh / max(1e-6, v_speed * math.cos(theta))
    if t_h <= 0 or t_h > 2.0:
        return None
    ax = eye[0] + ux * v_speed * math.cos(theta) * t_h
    az = eye[2] + uz * v_speed * math.cos(theta) * t_h
    ay = y_at(theta, t_h)
    return (ax, ay, az), dh, t_h


def main():
    if len(sys.argv) != 9:
        print(__doc__)
        return 2
    eye = tuple(float(v) for v in sys.argv[1:4])
    log = sys.argv[4]
    zname = sys.argv[5]
    fire = int(sys.argv[6])       # the FIRST shot's the release's frame
    gap = int(sys.argv[7])        # the inter-shot's frames (the
                                  # hold-100's + 30's + 25's aim's the
                                  # = 155's the night's twin's)
    torso = float(sys.argv[8])    # the aim's y's (the zombie's the
                                  # feet's + 0.9's the)
    frames = parse_hhmob(open(log))
    shots = []
    for i in range(4):
        f_rel = fire + i * gap
        # the target's the PREDICTED's (the release's frame's the
        # aim's the twin's — the night's the PITS 419's 2's): the
        # position's the f_rel's the (the track's the interp's the)
        # + the velocity's the lead's (the 0.15*s's the the shot's
        # time's the fraction's — the night's the lead's table's the
        # 7-m's +1.85's the / 5.6-m's +1.0's the / 4.3-m's +0.65's
        # the / 2.5-m's +0.25's the the linear's fit's the ~0.26*m
        # per's meter's the):
        tr = mob_track(frames, zname, max(60, f_rel - 90), f_rel + 30)
        at = {f: p for f, p in tr}
        p = at[f_rel]
        # the velocity's the (the 30-f's the last's step's the)
        f_a = f_rel - 30
        v = ((p[0] - at[f_a][0]) / max(1, f_rel - f_a),
             (p[2] - at[f_a][2]) / max(1, f_rel - f_a))
        dh = math.hypot(p[0] - eye[0], p[2] - eye[2])
        # the lead's the (the night v2's table's the linear's fit's
        # the ~0.26-m's per's meter's the — the shot's flight's time's
        # the the zombie's the closes's the):
        lead = 0.26 * dh
        t_norm = math.hypot(v[0], v[1])
        if t_norm > 1e-6:
            l = min(lead, t_norm * 1.2)
            target = (p[0] + v[0] / t_norm * l, torso,
                      p[2] + v[1] / t_norm * l)
        else:
            target = (p[0], torso, p[2])
        r = solve_shot(eye, target)
        if r is None:
            shots.append(None)
            continue
        aim, d_h, t_h = r
        shots.append((aim, d_h, t_h, p))
    for i, s in enumerate(shots):
        if s is None:
            print("shot%d: NO SOLUTION (release f%d)" % (i, fire + i * gap))
        else:
            (ax, ay, az), d_h, t_h, p = s
            print("shot%d: release f%d  zombie=(%.2f,%.1f,%.2f) "
                  "dist=%.2f t=%.3f  aim=(%.3f,%.3f,%.3f)"
                  % (i, fire + i * gap, p[0], p[1], p[2], d_h, t_h,
                     ax, ay, az))
    return 0


if __name__ == "__main__":
    sys.exit(main())
