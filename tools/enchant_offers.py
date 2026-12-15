#!/usr/bin/env python3
"""gate 262: the enchant's offer's roll's the python mirror (the
enchanting.cpp's generateOffers's verbatim's twin — the seedhunt's
OFFLINE pre-filter's the + the probe's cross-check's the oracle's
validator's). Pure's the integer's the (the -O3's double-fusion's
red line's twin's: every's the value's the int's the, the C++'s
trunc-toward-zero's division's the mirror's the).

USAGE:
  python3 tools/enchant_offers.py offers <seed> <tx> <ty> <tz> <B>
      [--cls pick] [--ench 14] [--xp-seed N]
  python3 tools/enchant_offers.py layout <uiw> <uih> <uiscale>
"""
import argparse
import json
import sys

M = (1 << 64) - 1
I64MIN = -(1 << 63)
I64MAX = (1 << 63) - 1
GOLDEN = 0x9E3779B97F4A7C15
K_SALT = 0xC0FFEE1234567890
K_XP_SEED_INIT = 0x5EED123456789ABC
U53 = 1 << 53


def splitmix64(x):
    x &= M  # the C++'s uint64's wrap's the input's the (the 65-bit's
    # intermediate's the high bit's the 30-shift's the 35-bit's XOR's
    # the low's — the mirror's first bug's the gate-catch's)
    x = (x ^ (x >> 30)) * 0xBF58476D1CE4E5B9 & M
    x = (x ^ (x >> 27)) * 0x94D049BB133111EB & M
    return x ^ (x >> 31)


def hash3(a, b, c, seed):
    h = seed & M
    h ^= splitmix64((a + 0x9E3779B97F4A7C15) & M)
    h = ((h + 0xBF58476D1CE4E5B9) ^
         (splitmix64((b + 0x94D049BB133111EB) & M) >> 1)) & M
    h = ((h + 0x27D4EB2F165667C5) ^
         (splitmix64((c + 0x2545F4914F6CDD1D) & M) >> 1)) & M
    return splitmix64(h)


def as_u64(v):
    # the C++'s int64 -> uint64's two's-complement's reinterpret's
    return v & M


class Stream:
    def __init__(self, s):
        self.state = s & M

    def next(self):
        self.state = (self.state + GOLDEN) & M
        return splitmix64(self.state)

    def rand_int(self, n):
        return self.next() % (n + 1)


# The registry (the file-name's sorted's load's order's — efficiency,
# infinite, power, protection, sharpness, speed, unbreaking): (id,
# weight, classes, eCost bands). The pick's class's the candidates's
# the (efficiency + unbreaking's the).
REGISTRY = [
    ("efficiency", 10, {"pick", "shovel", "axe"},
     [(1, 10), (11, 20), (21, 30), (31, 40), (41, 91)]),
    ("infinite", 1, {"bow"}, [(20, 50)]),
    ("power", 10, {"bow"}, [(1, 10), (11, 20), (21, 30),
                            (31, 40), (41, 56)]),
    ("protection", 10, {"armor"}, [(5, 12), (13, 20), (21, 28),
                                   (29, 37)]),
    ("sharpness", 10, {"axe"}, [(1, 11), (12, 22), (23, 33),
                                (34, 44), (45, 65)]),
    ("speed", 10, {"bow"}, [(12, 31), (32, 50), (51, 91)]),
    ("unbreaking", 5, {"axe", "pick", "shovel", "armor", "bow"},
     [(5, 12), (13, 20), (21, 71)]),
]


def level_for_cost(bands, cost):
    # the C++'s twin's: walk from the TOP level's down (the bands's
    # ascending's — the highest level's the band's contains's the
    # returns's the, 0's the none's the).
    for lvl in range(len(bands), 0, -1):
        lo, hi = bands[lvl - 1]
        if lo <= cost <= hi:
            return lvl
    return 0


def slot_xp_cost(slot_index, xp_base, B):
    if slot_index == 0:
        return max(1, xp_base // 3)
    if slot_index == 1:
        return (2 * xp_base) // 3 + 1
    return max(xp_base, 2 * B)


def trunc_div(a, b):
    q = abs(a) // abs(b)
    return -q if (a < 0) != (b < 0) else q


def slot_e_cost(s, xp_cost):
    base = xp_cost + 1 + s.rand_int(xp_cost // 4) + s.rand_int(xp_cost // 4)
    f1 = s.next() >> 11
    f2 = s.next() >> 11
    tri = (f1 + f2) - U53
    delta = trunc_div(base * 3 * tri, 20 * U53)
    return max(1, base + delta)


def fill_enchants(o, s, start_cost, cls):
    applied = []
    cost = start_cost
    while True:
        cand = []
        for (eid, weight, classes, bands) in REGISTRY:
            excluded = any(a == eid for a in applied)
            # the incompatible's pair's check's (the shipped's 7's the
            # no-pair's the — the data's the registry's the mirror's
            # belt's: read the real's data's at run time's the, the
            # hard-coded's empty's no-pair's assertion's the).
            if excluded:
                continue
            if cls not in classes:
                continue
            if level_for_cost(bands, cost) > 0:
                cand.append((eid, weight, bands))
        if not cand:
            break
        total = sum(w for (_, w, _) in cand)
        r = s.rand_int(total - 1)
        acc = 0
        chosen = cand[-1]
        for (eid, w, bands) in cand:
            acc += w
            if r < acc:
                chosen = (eid, w, bands)
                break
        eid, _, bands = chosen
        o["enchants"][eid] = level_for_cost(bands, cost)
        applied.append(eid)
        v = s.next() % (cost + 150)
        if v < 150 and cost > 1:
            cost //= 2
        else:
            break


def generate_offers(world_seed, table_pos, cls, enchantability,
                    xp_seed, B):
    tx, ty, tz = table_pos
    table_hash = hash3(as_u64(tx), as_u64(ty), as_u64(tz), K_SALT)
    s = Stream(splitmix64((world_seed ^ table_hash ^
                           (enchantability & M) ^ xp_seed) & M))
    b = max(0, B)
    out = []
    for row in range(3):
        o = {"enchants": {}}
        xp_base = 1 + s.rand_int(7) + b // 2 + s.rand_int(b)
        o["xpBase"] = xp_base
        o["xpCost"] = slot_xp_cost(row, xp_base, b)
        o["lapisCost"] = 1 + s.rand_int(2)
        e_cost = slot_e_cost(s, o["xpCost"])
        o["eCost"] = e_cost
        fill_enchants(o, s, e_cost, cls)
        out.append(o)
    return out


def check_incompatible_empty(data_dir="assets/data/enchantments"):
    """The shipped's 7's the no-pair's assertion's the (the registry's
    parse's reject's a pair's the the data's the closed's the — the
    mirror's the fill_enchants's the incompatible's removal's the
    hard-coded's empty's no-op's the loud's verify's)."""
    import os
    for fn in sorted(os.listdir(data_dir)):
        if fn.endswith(".json"):
            doc = json.load(open(os.path.join(data_dir, fn)))
            if doc.get("incompatible"):
                raise SystemExit("mirror: %s has an incompatible pair "
                                 "(the fill's empty-pair's assumption's "
                                 "broken)" % fn)


def cmd_offers(args):
    check_incompatible_empty()
    xp_seed = (args.world_seed ^ K_XP_SEED_INIT) & M \
        if args.xp_seed is None else args.xp_seed
    B = args.B
    offers = generate_offers(args.world_seed,
                             (args.tx, args.ty, args.tz), args.cls,
                             args.ench, xp_seed, B)
    for i, o in enumerate(offers):
        e = ",".join("%s:%d" % (k, v) for k, v in sorted(o["enchants"].items()))
        print("row%d: %s  xpCost=%d lapisCost=%d  (xpBase=%d eCost=%d)"
              % (i, e or "-", o["xpCost"], o["lapisCost"], o["xpBase"],
                 o["eCost"]))
    print("# xpSeed=%d B=%d cls=%s ench=%d" % (xp_seed, B, args.cls,
                                               args.ench))


# -- the EnchantLayout's mirror (the inventory_ui.cpp:750's verbatim's) --

K_SLOT, K_GAP = 52, 4
K_COLUMNS, K_STORAGE_ROWS = 9, 3
K_GRID_ROWS = K_STORAGE_ROWS + 1
K_TITLE_H, K_PAD, K_CRAFT_GAP = 40, 12, 12
K_OFFER_H, K_OFFER_W, K_OFFER_COL_GAP = 40, 170, 12


def lround(v):
    import math
    return int(math.floor(v + 0.5)) if v >= 0 else -int(math.floor(-v + 0.5))


def scaled_length(v):
    return max(1, lround(v))


def enchant_layout(uiw, uih):
    grid_w = K_COLUMNS * K_SLOT + (K_COLUMNS - 1) * K_GAP
    grid_h = K_GRID_ROWS * K_SLOT + (K_GRID_ROWS - 1) * K_GAP
    offer_col_h = 3 * K_OFFER_H + 2 * K_GAP
    section_w = 2 * K_SLOT + K_GAP + K_OFFER_COL_GAP + K_OFFER_W
    section_h = max(offer_col_h, K_SLOT)
    native_w = 2 * K_PAD + grid_w + K_CRAFT_GAP + section_w
    native_h = 2 * K_PAD + max(K_TITLE_H + grid_h, section_h)
    s = 1.0
    if uiw > 2 and uiw - 2 < native_w:
        s = min(s, (uiw - 2) / native_w)
    if uih > 2 and uih - 2 < native_h:
        s = min(s, (uih - 2) / native_h)
    slot_len, gap_len, pad_len = K_SLOT * s, K_GAP * s, K_PAD * s
    title_len = K_TITLE_H * s
    g_w, g_h = grid_w * s, grid_h * s
    sec_h = section_h * s
    panel_w, panel_h = native_w * s, native_h * s
    panel_x = (uiw - panel_w) / 2.0
    panel_y = (uih - panel_h) / 2.0
    grid_x = panel_x + pad_len
    grid_y = panel_y + pad_len + title_len
    rects = {}
    # the 36 slots (the hotbar's row = K_STORAGE_ROWS' index's 3's the)
    for sl in range(36):
        row = K_STORAGE_ROWS if sl < 9 else (sl - 9) // K_COLUMNS
        col = sl if sl < 9 else (sl - 9) % K_COLUMNS
        x = grid_x + col * (slot_len + gap_len)
        y = grid_y + row * (slot_len + gap_len)
        rects["slot%d" % sl] = (x, y, slot_len, slot_len)
    sec_x = grid_x + g_w + K_CRAFT_GAP * s
    sec_y = grid_y + (g_h - sec_h) / 2.0
    slot_y = sec_y + (sec_h - slot_len) / 2.0
    rects["item"] = (sec_x, slot_y, slot_len, slot_len)
    rects["lapis"] = (sec_x + slot_len + gap_len, slot_y, slot_len, slot_len)
    offer_x = sec_x + 2 * (slot_len + gap_len) + K_OFFER_COL_GAP * s
    offer_row_h = K_OFFER_H * s
    offer_col_hpx = 3 * offer_row_h + 2 * gap_len
    offer_y0 = sec_y + (sec_h - offer_col_hpx) / 2.0
    for r in range(3):
        rects["offer%d" % r] = (offer_x, offer_y0 + r * (offer_row_h + gap_len),
                                K_OFFER_W * s, offer_row_h)
    return rects, s


def cmd_layout(args):
    rects, s = enchant_layout(args.uiw, args.uih)
    print("# scale=%.6f (uiw=%d uih=%d)" % (s, args.uiw, args.uih))
    for name in ("item", "lapis", "offer0", "offer1", "offer2") + \
                tuple("slot%d" % i for i in range(9)):
        x, y, w, h = rects[name]
        cx, cy = x + w / 2.0, y + h / 2.0
        print("%-8s ui=(%9.3f,%9.3f) win=(%8.1f,%8.1f)"
              % (name, cx, cy, cx * args.ui_scale, cy * args.ui_scale))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    po = sub.add_parser("offers")
    po.add_argument("world_seed", type=int)
    po.add_argument("tx", type=int)
    po.add_argument("ty", type=int)
    po.add_argument("tz", type=int)
    po.add_argument("B", type=int)
    po.add_argument("--cls", default="pick")
    po.add_argument("--ench", type=int, default=14)
    po.add_argument("--xp-seed", default=None, type=int)
    po.set_defaults(fn=cmd_offers)
    pl = sub.add_parser("layout")
    pl.add_argument("uiw", type=int)
    pl.add_argument("uih", type=int)
    pl.add_argument("--ui-scale", type=float, default=2.0)
    pl.set_defaults(fn=cmd_layout)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    sys.exit(main() or 0)
