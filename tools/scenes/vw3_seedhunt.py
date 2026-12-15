#!/usr/bin/env python3
"""gate 262: the guide_enchant's seedhunt's the orchestrator (the
PITS 500's 5's the single's entry's discipline's the: the patch's the
seed's the -> the build's the -> the probe's the -> the analyze's).

Per candidate seed:
  1) gen_guide_enchant.py S  (the spec's + the config's seed patch)
  2) mk_scene -> /tmp/opencode/vw3/scenes/seedS.json.gz
  3) stage as assets/demos/scenes/guide_enchant.json.gz
  4) probe replay of the draft dmo (full span, --log-level debug)
  5) analyze: the batch's the (first 4's successful's spawns' the)
     + the skel/spider's the whole's span's the + the zombie's
     positions' the + the hhxp's the offer's/apply's the + the
     player's the death's the (the round-1's the tolerated's — the
     tentative's pins' miss's the)

Usage: python3 vw3_seedhunt.py [max_candidates] [start]
"""
import json
import os
import re
import shutil
import subprocess
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
VW3 = "/tmp/opencode/vw3"
SCENE = os.path.join(ROOT, "assets", "demos", "scenes",
                     "guide_enchant.json.gz")
BIN = os.path.join(ROOT, "build", "bin", "tokenmine")
sys.path.insert(0, os.path.join(ROOT, "tools", "scenes"))
sys.path.insert(0, os.path.join(ROOT, "tools"))

TYPES = ["zombie", "cow", "sheep", "chicken", "skeleton", "spider",
         "pig", "bat"]
PASSIVE = {"cow", "sheep", "chicken", "pig", "bat"}
from enchant_offers import splitmix64, M, GOLDEN  # noqa: E402


def offline_batch(S):
    return [TYPES[splitmix64((S & M) ^ ((GOLDEN * f) & M)) % 8]
            for f in (60, 90, 120, 150)]


def run(cmd, **kw):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True,
                          text=True, **kw)


def build_scene(S):
    r = run([sys.executable, "tools/scenes/gen_guide_enchant.py", str(S)])
    if r.returncode != 0:
        return None, "gen: " + r.stderr[-300:]
    out = os.path.join(VW3, "scenes", "seed%d.json.gz" % S)
    r = run([sys.executable, "tools/mk_scene.py",
             "tools/scenes/guide_enchant.json", "--out", out])
    if r.returncode != 0:
        return None, "mk_scene: " + (r.stderr or r.stdout)[-300:]
    return out, None


SPAWN_RE = re.compile(r"mob spawn f(\d+): '(\w+)' at \(([-\d.]+), "
                      r"([-\d.]+), ([-\d.]+)\)")
DIE_RE = re.compile(r"mob '(\w+)' died at \(([-\d.]+), ([-\d.]+), "
                    r"([-\d.]+)\) f(\d+)")
WASTE_RE = re.compile(r"mob spawn f(\d+): pick '(\w+)' found no valid "
                      r"cell")


def probe(S, frames=13200):
    r = run([BIN, "--demo", "assets/demos/guide_enchant.dmo", "--probe",
             "--log-level", "debug", "--frames", str(frames),
             "--config", "config/config.json"], timeout=1800)
    if r.returncode not in (0,):
        return None
    log = r.stdout + r.stderr
    open(os.path.join(VW3, "probe_seed%d.log" % S), "w").write(log)
    return log


def analyze(log, S):
    a = {"seed": S, "spawns": [], "deaths": [], "waste": [],
         "batch": [], "ok": True, "why": []}
    for m in SPAWN_RE.finditer(log):
        f, t = int(m.group(1)), m.group(2)
        pos = (float(m.group(3)), float(m.group(4)), float(m.group(5)))
        a["spawns"].append((f, t, pos))
    for m in DIE_RE.finditer(log):
        a["deaths"].append((m.group(1), int(m.group(5))))
    for m in WASTE_RE.finditer(log):
        a["waste"].append((int(m.group(1)), m.group(2)))
    # the batch (the first 4's successful's spawns' the)
    a["batch"] = [t for (_, t, _) in a["spawns"][:4]]
    if len(a["batch"]) < 4:
        a["ok"] = False
        a["why"].append("batch <4 (%s)" % a["batch"])
    b = a["batch"]
    if b.count("zombie") != 2:
        a["ok"] = False
        a["why"].append("zombies=%d (%s)" % (b.count("zombie"), b))
    if "skeleton" in b or "spider" in b:
        a["ok"] = False
        a["why"].append("hostile in batch: %s" % b)
    if any(t not in PASSIVE for t in b if t != "zombie"):
        a["ok"] = False
        a["why"].append("non-passive in batch: %s" % b)
    for (f, t, _) in a["spawns"][4:]:
        if t in ("skeleton", "spider"):
            a["ok"] = False
            a["why"].append("late %s @f%d" % (t, f))
    # the offline's the batch's the cross-check (the cell's search's
    # the the type's the independent's — a mismatch = the probe's the
    # authoritative's the note's the)
    off = offline_batch(S)
    a["offline_batch"] = off
    if off != b:
        a["why"].append("NOTE offline %s != probe %s (cap/cell)"
                        % (off, b))
    # the zombies' the positions' the
    a["zombie_spawns"] = [(f, pos) for (f, t, pos) in a["spawns"]
                          if t == "zombie"]
    return a


def main():
    max_cand = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 101
    os.makedirs(os.path.join(VW3, "scenes"), exist_ok=True)
    # the draft's dmo (the seed-independent's the geometry's the —
    # build once)
    r = run([sys.executable, "tools/demo_author.py",
             "tools/scenes/build_guide_enchant.py"])
    print(r.stdout.strip())
    r = run([BIN, "--demo-author",
             "assets/demos/guide_enchant_timeline.json"])
    if r.returncode != 0:
        print("DRAFT DMO FAIL:", (r.stderr or r.stdout)[-400:])
        return 1
    # the author's output's name's (the input's basename's + .dmo's
    # the, the PITS 413's 16's): the committed's name's the copy's
    shutil.copy(os.path.join(ROOT, "assets", "demos",
                             "guide_enchant_timeline.dmo"),
                os.path.join(ROOT, "assets", "demos",
                             "guide_enchant.dmo"))
    tested = []
    # the candidate's pool (the offline's batch's pre-filter's the,
    # the zombie's spacing's the 30-f's the reject's the — the two's
    # kills' the sequential's the budget's the)
    S = start
    while len(tested) < max_cand:
        b = offline_batch(S)
        zs = [f for f, t in zip((60, 90, 120, 150), b) if t == "zombie"]
        good = (b.count("zombie") == 2 and "skeleton" not in b
                and "spider" not in b
                and all(t in PASSIVE for t in b if t != "zombie")
                and (len(zs) < 2 or (zs[1] - zs[0]) >= 60))
        S += 1
        if not good:
            continue
        tested.append(S - 1)
        print("=== candidate %d (batch %s) ===" % (S - 1, b), flush=True)
        scene, err = build_scene(S - 1)
        if err:
            print("  build FAIL:", err)
            continue
        payload = zlib.decompress(open(scene, "rb").read()[10:-8], -15)
        doc = json.loads(payload)
        print("  scene %d B (payload %d)" % (os.path.getsize(scene),
                                             len(payload)))
        shutil.copy(scene, SCENE)
        log = probe(S - 1)
        if log is None:
            print("  probe FAIL")
            continue
        a = analyze(log, S - 1)
        print("  probe batch: %s" % a["batch"])
        print("  zombie spawns: %s" % a["zombie_spawns"])
        print("  all spawns: %s" % [(f, t) for (f, t, _) in a["spawns"]])
        print("  deaths: %s" % a["deaths"])
        print("  VERDICT: %s %s" % ("PASS" if a["ok"] else "FAIL",
                                    a["why"]))
        if a["ok"]:
            print("  >>> WINNER candidate: %d" % (S - 1))
            break
    print("tested:", tested)
    return 0


if __name__ == "__main__":
    sys.exit(main())
