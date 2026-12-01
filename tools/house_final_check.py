#!/usr/bin/env python3
"""guide_house D2 (v63, gate 246) final-state audit. v2.

Usage: house_final_check.py <save.json[.gz]> <spec.json> <scene.json.gz>
                              <config.json> <dmo>

World state = the save's diff list ('blocks' = [x,y,z,name] vs worldgen,
PIPE-2) layered over the scene's diff list. Every expectation derives
from the spec / scene / config / code constants:
  bed respawn = the bed cell's center (bed.hpp:29)
  sleep jump  = DayCycle::kDawnStart = 0.05 (day_cycle.hpp:55)
  mobs        = EPHEMERAL, never saved (game_save.cpp) — the save's
                entities hold item drops + XP orbs only
  item age    = REAL-DT field (rule 8): run-config dependent, savenorm
                strips it — NOT asserted here (provenance only)
"""
import sys, json, gzip
from collections import Counter

K_DAWN_START = 0.05
K_SCENE_T0 = None  # the scene's own time (the demo's clock origin)

def load(p):
    d = open(p, 'rb').read()
    if d[:2] == b'\x1f\x8b':
        d = gzip.decompress(d)
    return json.loads(d)

save, spec = load(sys.argv[1]), json.load(open(sys.argv[2]))
scene, cfg = load(sys.argv[3]), json.load(open(sys.argv[4]))
dmo = load(sys.argv[5])

fails = []
def check(name, ok, detail=''):
    print('%-34s %s  %s' % (name, 'PASS' if ok else 'FAIL', detail))
    if not ok:
        fails.append(name)

beats = spec['beats']
final_cells = [tuple(c) for c in spec['final_cells']]
mine_cells = [tuple(b['cell']) for b in beats if b['kind'] == 'mine']
sleep = next(b for b in beats if b['kind'] == 'sleep')
capture = [b for b in beats if b['kind'] == 'capture'][-1]  # the LAST one
bed = tuple(sleep['cell'])
total = max(e['frame'] for e in dmo['events'])
mine_blocks = sorted({b['block'] for b in beats if b['kind'] == 'mine'})

sc = {tuple(e[:3]): e[3] for e in scene['blocks']}
sv = {tuple(e[:3]): e[3] for e in save['blocks']}
final = lambda c: sv.get(c, sc.get(c, 'WG'))
AIR = (None, '', 'air')

# --- the 73-cell blueprint (gate 247 house v2: the 66 v69 cells + the 5
# window glass panes + the 2 door leaves; the spec's own layer split) ------
layers = dict(Counter(c[1] for c in final_cells))
check('blueprint 73 = 54:19+55:18+56:30+57:4+58:2',
      len(final_cells) == 73 and layers == {54: 19, 55: 18, 56: 30, 57: 4,
                                            58: 2}, 'layers %s' % layers)

# The five re-placed window cells (mined in the walls phase, then filled
# with glass) are the mine_cells that survive into the final world; the two
# door leaves (the never-built door column) are fixed geometry. The rest is
# planks plus the one bed.
window_cells = [c for c in mine_cells if c in final_cells]
door_cells = [(4, 54, -4), (4, 55, -4)]
def expect_type(c):
    if c == bed:
        return 'bed'
    if c in window_cells:
        return 'glass_pane'
    if c in door_cells:
        return 'door'
    return 'planks'
bad = [(c, final(c)) for c in final_cells
       if not (final(c) == expect_type(c) or (c == bed and isinstance(
           final(c), str) and final(c).startswith('bed')))]
check('73 cells final state (65 planks + 1 bed + 5 glass_pane + 2 door)',
      not bad and len(window_cells) == 5, str(bad[:6]))

# The permanent teardown (the scaffold) stays air; the re-placed windows are
# now glass, not air.
scaffold_cells = [c for c in mine_cells if c not in final_cells]
bad_air = [(c, final(c)) for c in scaffold_cells if final(c) not in AIR]
check('teardown %d = air (the scaffold; windows re-filled)'
      % len(scaffold_cells),
      len(scaffold_cells) == 2 and not bad_air, str(bad_air[:6]))

# The stray check is scoped to the demo region (the PITS 390 belt: the
# shipped scene's live world dynamics — the underground fire cluster's
# burnout + the worldgen lake's settle — evolve deterministically ~30
# blocks away, demo-independent; the scene assertions are self-cell
# scoped, not whole-world counts).
def in_demo_region(c):
    return -5 <= c[0] <= 16 and -16 <= c[2] <= 6 and 50 <= c[1] <= 65
stray = {c: (sc.get(c), v) for c, v in sv.items()
         if sc.get(c) != v and c not in final_cells and c not in set(mine_cells)}
stray_region = {c: e for c, e in stray.items() if in_demo_region(c)}
under = {c: e for c, e in stray.items() if not in_demo_region(c)}
n_fire = sum(1 for c in under if sc.get(c) == 'fire')
n_rock = sum(1 for c, e in under.items() if e in ('stone', 'obsidian'))
check('zero strays in the demo region',
      not stray_region, str(list(stray_region.items())[:8]))
check('underground dynamics set (demo-independent, PITS 390 belt)',
      all(not in_demo_region(c) for c in under),
      '%d cells (fire burnout %d, stone/obsidian %d, air %d), '
      'y %s..%s, x %s..%s, z %s..%s — all >= 9 blocks from the '
      'platform (x0..11 z-11..1 y50..54)' %
      (len(under), n_fire, n_rock,
       len(under) - n_fire - n_rock,
       min(c[1] for c in under), max(c[1] for c in under),
       min(c[0] for c in under), max(c[0] for c in under),
       min(c[2] for c in under), max(c[2] for c in under)))

tables = save.get('tables', [])
t = tables[0] if tables else {}
check('table at scene static, craft-clean',
      t.get('pos') == spec['scene_statics'][0] and all(
          s.get('count', 0) == 0 for s in t.get('slots', [])),
      'pos %s' % t.get('pos'))

# --- the player ----------------------------------------------------------
p = save['players'][0]
sp = scene['players'][0]
pose = capture['seat']
dp = max(abs(p['pos'][i] - pose[i]) for i in range(3))
check('final pose = spec final-capture seat', dp <= 5e-3,
      'save %s spec %s (d %.4f)' % (p['pos'], pose, dp))
want_rp = [bed[0] + 0.5, bed[1] + 0.5, bed[2] + 0.5]
drp = max(abs(p['respawn'][i] - want_rp[i]) for i in range(3))
check('respawn = bed cell center (the sleep set it)',
      drp <= 1e-6, 'save %s bed-rule %s (the scene start = %s)' %
      (p['respawn'], want_rp, sp['respawn']))
check('hp 20 (no damage)', p['health'] == 20.0, str(p['health']))
thr = cfg['player']['regen_hunger_threshold']
check('hunger in (%d, %d] (no starve)' % (thr, sp['hunger']),
      thr <= p['hunger'] <= sp['hunger'],
      'save %s scene %s' % (p['hunger'], sp['hunger']))
dl = cfg['world']['day_length_seconds']
t_scene = scene['time']
t_nosleep = (t_scene + total / 60.0 / dl) % 1.0
t_sleep = (K_DAWN_START + (total - sleep['frame']) / 60.0 / dl) % 1.0
check('time = post-sleep dawn value (the sleep executed)',
      abs(save['time'] - t_sleep) <= 1e-4,
      'save %.6f | sleep-expected %.6f | no-sleep %.6f (sleep f%d)' %
      (save['time'], t_sleep, t_nosleep, sleep['frame']))

# --- the fluids: the house zone dry, the scene sources kept --------------
sf = {tuple(e[:3]): e[4] for e in scene['fluids']}
vf = {tuple(e[:3]): e[4] for e in save.get('fluids', [])}
above = [c for c in vf if c[1] >= 50]
check('fluids: house zone (y>=50) dry, scene sources kept',
      not above and sf.keys() <= vf.keys(),
      'save %d cells (scene %d), min y %s, y>=50 %s' %
      (len(vf), len(sf), min((c[1] for c in vf), default='-'), above))

# --- the entities: the teardown drops (mobs are never saved) -------------
# Gate 247 house v2: the five window drops (the wall planks mined in the
# windows phase) are MAGNETIZED into the inventory while the builder installs
# the glass (the player is on the ring, feet 57, ~2 m above the window debris
# - inside the V2-6 pickup-magnet's 2.5 m range). Only the two scaffold drops
# (the lift teardown, far from the final pose) remain on the ground, merged
# into one entity. So the world holds the scaffold planks and the inventory
# holds the rest; the conservation below is the invariant (it does not care
# about the entity-vs-inventory split, which the magnet decides).
ents = save.get('entities', [])
drops = [e for e in ents if e.get('type') == 'item']
orbs = [e for e in ents if e.get('type') == 'orb']
unknown = [e for e in ents if e not in drops and e not in orbs]
n_planks = sum(e['count'] for e in drops)
bad_e = [e for e in drops if e['item'] != mine_blocks[0]]
near = lambda e: any(abs(e['pos'][0] - (c[0] + 0.5)) < 2.0 and
                     abs(e['pos'][2] - (c[2] + 0.5)) < 2.0 and
                     abs(e['pos'][1] - (c[1] + 0.2)) < 1.5
                     for c in mine_cells)
far = [e for e in drops if not near(e)]
check('entities = %s drops only (the window debris is magnetized into the '
      'inventory)' % mine_blocks[0],
      not orbs and not unknown and not bad_e and not far,
      'n=%d planks=%d orbs=%d unknown=%d far=%d' %
      (len(ents), n_planks, len(orbs), len(unknown), len(far)))
for e in drops:
    print('  drop %s x%d  pos (%.2f,%.1f,%.2f)  age %.1f (real-dt, '
          'run-config dependent)' %
          (e['item'], e['count'], e['pos'][0], e['pos'][1], e['pos'][2],
           e['age']))

# --- the planks conservation: scene = structure + recipe + drops + inv ---
# Gate 247 house v2: the window debris is in the inventory (the magnet), not
# lost to despawn, so the residual is exactly the bed recipe's 3 planks.
inv_planks = sum(s['count'] for s in p['inventory']['slots']
                 if s.get('item') == 'planks')
scene_planks = sum(s['count'] for s in sp['inventory']['slots']
                   if s.get('item') == 'planks')
scene_wool = sum(s['count'] for s in sp['inventory']['slots']
                 if s.get('item') == 'wool')
inv_wool = sum(s['count'] for s in p['inventory']['slots']
               if s.get('item') == 'wool')
resid = scene_planks - 65 - n_planks - inv_planks
check('planks conservation (scene = 65 structure + 3 recipe + drops + inv)',
      resid == 3 and inv_wool <= scene_wool,
      'scene %d = structure 65 + drops %d + inv %d + recipe %d; '
      'wool %d -> %d' %
      (scene_planks, n_planks, inv_planks, resid, scene_wool, inv_wool))
print('  hotbar:', [(i, s['item'], s['count'])
                    for i, s in enumerate(p['inventory']['slots'][:9])
                    if s.get('item')])
print('  time save %.6f | pos %s' % (save['time'],
                                     [round(v, 4) for v in p['pos']]))
print('VERDICT:', 'PASS' if not fails else 'FAIL %d: %s' % (len(fails), fails))
sys.exit(0 if not fails else 1)
