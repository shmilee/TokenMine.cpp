# guide_materials v2 (the palace-v2's paradigm's) — the scene's the
# complete reference's (the 7 beds' + the wall's); the DEMO does the last
# part: mine the 7 specimens (the real duration's the hardness's data-'s)
# + mount them on the wall's 7 slots (the column's 1-to-1's) + the ending's
# (the third person's pan's + the aerial's hold's). ZERO FLIGHT'S (the
# ground's walk's only — the flight's ramp/coast's the lottery's the PITS
# 479's the avoided's).
#
# ROUND-1 DISCIPLINE'S (the palace's rounds 6-10's the full's belt's):
# the from-rest's the WALK_FROM_REST's the table's (the demo_author's
# the persisted's calib's); the walk's the axis's only's; every's pin's
# the MEASURED's the verbatim's (the probe's re-pin's loop's); the aim's
# the margin's the checked's (the ±1-m's the stance's drift's the absorbs's).
import math
import os
from demo_author import Guide, rest_hold_walk

g = Guide(scene="guide_materials", pos=(15.5, 54, -1.5), yaw=0.0,
          pitch=-0.1, speed=6)  # the 6x's default's (pacing-only's)

YAW_N = 0.0
YAW_S = math.pi
YAW_E = -math.pi / 2
YAW_W = math.pi / 2

C_LONG = 0.064   # the long leg's cruise's slope's (the mm2a's x leg's 0.064-m/f's the MEASURED'S)
COAST = 1.3      # the walk's release's coast's (the mm2a's the 40-f's → 1.5-m's the MEASURED'S the allowance's)
DRAIN = 35       # the coast's drain's (the orthogonal leg's the interference's — the mm2a's the z leg's the 70-f's the eaten's the PITS's new's)
GAP = 10         # the chunk's gap's (the key's registration's the jitter's the PITS 388 2's the mm2b's the 86-f's → 0.7-m's the dead's the twin's)
CHUNK = 3.5      # the leg's chunk's max's (the rest_hold_walk's the calib's the ≤3-m's domain's the twin's)


def holdlen(d):
    if d <= 3.0:
        return rest_hold_walk(d)
    return int(round((d - COAST) / C_LONG)) + 8


def pin(x=None, y=None, z=None):
    if x is not None:
        g.x = float(x)
    if y is not None:
        g.y = float(y)
    if z is not None:
        g.z = float(z)
    g._walkVx = 0.0
    g._walkVz = 0.0


def level(f):
    """the pitch's zero's (the mine's aim's the -66°'s the walk's speed's the x cos(pitch)'s the 0.41's the slow's the mm2a's the root's): the 5-m's ahead's the eye's height's."""
    ax = g.x - math.sin(g.yaw) * 5.0
    az = g.z - math.cos(g.yaw) * 5.0
    f = g.look_point(f, ax, g.y + 1.62, az)
    return f + 10


def face_to(f, yaw_target):
    """the pre-turn's SPLIT (the walk_leg/look's the 2-rad/s's clamp's 0.6-s =
    the 1.2-rad's max's — the Δ>1.2's the actual's yaw's the short's → the
    key's (the w/s/a/d's the relative's) the wrong direction's the mm2f's L6
    mount's x leg's the east 1.4-m's the root's): the intermediate's looks's
    each ≤1.0-rad's (the 0.5-s's the unclamped's)."""
    while True:
        dyaw = (yaw_target - g.yaw + math.pi) % (2 * math.pi) - math.pi
        if abs(dyaw) <= 1.1:
            return f
        mid = g.yaw + (1.1 if dyaw > 0 else -1.1)
        f = g.look_point(f, g.x - math.sin(mid) * 5.0, g.y + 1.62,
                         g.z - math.cos(mid) * 5.0)


def wleg(f, tx=None, tz=None):
    """the axis-aligned's legs's (the chunk's ≤3.5-m's the calib's domain's
    + the face_to's the split's + the gap's the registration's + the drain's
    the coast's + the pin's the zero's). the OLD's form's (the cur = tgt's
    the PITS 485 1's the revert's)."""
    if tx is not None and abs(tx - g.x) > 0.05:
        face = YAW_E if tx > g.x else YAW_W
        f = face_to(f, face)
        cur = g.x
        d = abs(tx - cur)
        while d > 0.05:
            seg = min(CHUNK, d)
            tgt = cur + (seg if face == YAW_E else -seg)
            f = g.walk_leg(f, tgt, g.z, face=face, hold=rest_hold_walk(seg))
            f += GAP
            cur = tgt
            d -= seg
        f += DRAIN
        pin(tx, None, None)
    if tz is not None and abs(tz - g.z) > 0.05:
        face = YAW_S if tz > g.z else YAW_N
        f = face_to(f, face)
        cur = g.z
        d = abs(tz - cur)
        while d > 0.05:
            seg = min(CHUNK, d)
            tgt = cur + (seg if face == YAW_S else -seg)
            f = g.walk_leg(f, g.x, tgt, face=face, hold=rest_hold_walk(seg))
            f += GAP
            cur = tgt
            d -= seg
        f += DRAIN
        pin(None, None, tz)
    return f


VIA_X = 10.0    # the west corridor's (the wall's x11's the margin's 0.45+'s the overshoot's ±0.4's the covered's; the bed1's x10's the margin's 0.0 = the z's flush stop's the deterministic's)


def via(f):
    """the approach's to the VIA_X's (the single's leg's the ±0.4's the
    landing's the wall's margin's 0.32's the covered's 10.0+0.4+0.3=10.7's
    the mm2f's the +0.38-m's the worst's the MEASURED'S; the bed1's col's
    the x9..10's the z-clearance's the saved's the row's the ∅'s)."""
    return wleg(f, VIA_X, None)


def move(f, tx, tz):
    """the wall-aware's route's (the wall's x11..17's z-8's the blocked's):
    the z's straddle's -8's → the via's the WEST corridor's x10.0's (the
    mm2f's the x10.5's the long's x leg's the +0.38-m's the overshoot's the
    wall's col's x11's the in's the 7 mount's z legs's the stuck's z-8.3's
    the root's → the 10.0's the margin's 0.45+'s)."""
    z1, z2 = g.z, tz
    if not ((z1 < -8.0 < z2) or (z2 < -8.0 < z1)):
        return wleg(f, tx, tz)
    f = via(f)
    f = wleg(f, None, tz)
    f = wleg(f, tx, None)
    return f


def place(f, point):
    landed = g.look_point(f, *point)
    g.click(landed + 45, "right", hold=3)    # the 3-f's hold's (the RMB's = wasPressed's the edge's the 1 place's the PROVEN'S the jitter's the 1-f's tap's the absorbed's the PITS 388 2's the twin's)
    return g._now() + 30


# the 7 loops's data's: (bed_x, bed_z, slot_x, name, hint, the mine's dur's)
# the mining's time's = 1.5 x hardness / speed's (the kBreakBase's 1.5's):
# the pickaxe's 2.0's x fast_against's 2.0's = 4.0's on the stone's family's
# (the iron's the glowstone's the stone's); the wrong tool's = 2.0 x 0.1's
# = 0.2's (the 10x's the slow's the kWrongToolFactor's) → the bare hand's
# (the 1.0's the empty's slot's h1's) for the wood/cactus/snow/wool's:
# wood 1.5x2.0/1.0 = 3.0-s's 180-f's; cactus 0.6-s's 36-f's; snow 0.15-s's
# 9-f's; iron 1.5x3.0/4.0 = 1.125-s's 67-f's; wool 1.2-s's 72-f's;
# glowstone 0.1125-s's 7-f's (the pickaxe's); allium 0's the instant's.
LOOPS = (
    (9, -15, 11, "allium", "采一株", 1, 0, "2"),
    (11, -13, 12, "wood", "采木", 2, 180, "2"),
    (13, -15, 13, "cactus", "取块", 2, 36, "2"),
    (15, -13, 14, "snow", "取纯白", 2, 9, "2"),
    (17, -15, 15, "iron_ore", "镐挖铁块", 1, 67, None),
    (19, -13, 16, "wool", "取白色", 2, 72, "3"),
    (21, -15, 17, "glowstone", "石发光", 1, 7, "3"),
)

# -- P0 (the full view's: the walkway's the between's — the beds' in front's
#    the wall's behind's the one glance's the task's) --------------------
g.capture(0)
f = 30
# P0 = the STATIC's 60-f's the full view's (the 12-04's the user's ruling's:
# the opening's the turn's the walk's all CUT — the initial's pose's
# (15.5,54,-1.5) yaw 0 pitch -0.1 = the beds' row's 13-m's the front's +
# the wall's 6.5-m's the same frame's the verified's; no move's no sweep's)
f += 60

# -- the 7 LOOPS'S (the bed's mine's → the magnet's → the slot's mount's) --
# the mm2g's DESIGN's pins's (the route's the CHANGED's again's — the via's 10.0's +
# the face_to's split's + the 0.5-m's final's approaches's → the convergence's
# loop's the PITS 479's belt's: mm2g's measure's → mm2h's if's the needed's)
for i, (xb, zb, xs, name, hint, mine_sel, dur, mount_sel) in enumerate(LOOPS):
    # the MINE'S route's (the stance's zb+1.4's the z's the flush's bounded's — the
    # bed's col's the stop's at zb+1.3's the deterministic's the north's overshoot's
    # the z's drift's ≤0.15's the aim's y's swing's ≤0.42's the face's bottom's
    # margin's 0.5's the safe's; the zb+1.4's the magnet's drop's 1.03-m's in-range's)
    if i in (4, 6):
        # the L5/L7's shuttle's (the z-12.2's row's — the z-13.6's row's the
        # bed4/bed6's col's the blocked's before's the mined's)
        f = via(f)
        f = wleg(f, None, -12.2)
        f = wleg(f, xb, None)
        f = wleg(f, None, zb + 1.9)
        f = wleg(f, None, zb + 1.4)          # the final's 0.5-m's (the flush's bounded's)
    else:
        f = move(f, xb, zb + 1.9)            # the via's + the z's the intermediate's
        f = wleg(f, None, zb + 1.4)          # the final's 0.5-m's
    pin(xb, 54.0, zb + 1.4)
    g.select(f, mine_sel)                  # the mine's tool's (the 1's the pickaxe's the fast's / the 2's the h1's the bare's)
    f += 10
    g.hint(f + 10, hint)
    f += 20
    f = g.look_point(f, xb + 0.5, 54.5, zb + 1.0)   # the bed's +Z FACE'S CENTER'S (the aim's ON the face's t≈1's the drift's the 1x's the mm2e's zb+1.3's the 5.6x's the amplified's the fix's)
    f += 10
    if dur == 0:
        g.click(f, "left", hold=1)                # the 1-f's tap's (the hardness's 0's the instant's)
        f = g._now() + 20
    else:
        g.click(f, "left", hold=dur + 15)         # the break's + the 15-f's the margin's
        f = g._now() + 15
    f += 30                                   # the magnet's dwell's (the drop's 1.03-m's the pull's the 24-f's swirl's + margin's)
    g.select(f, 2)                            # the specimen's (the h1's = the pickup's the first empty's the mount's the success's the clears's the always's)
    f += 10
    # the MOUNT'S route's (the via's 10.0's the wall's margin's 0.45+'s + the z's
    # the 0.5-m's final's + the x's the 2-step's the rest's xs±0.2's; the L5's =
    # the DISPLAY's only's the no place's — the scene's slot 5's the PRESET'S
    # iron_ore's the ingot's unplaceable's the 12-04's ruling's (c)'s):
    if i in (4, 6):
        f = wleg(f, None, -12.2)
        f = via(f)
    else:
        f = via(f)
    f = wleg(f, None, -5.8)
    f = wleg(f, None, -5.3)                   # the final's 0.5-m's
    if mount_sel is None:
        # the L5's DISPLAY'S (the ore→ingot's the teaching's: the wall's slot 5's
        # preset's iron_ore's + the hand's ingot's the side-by-side's the mm2g's
        # 4/7's mount's the h1's the stack's the iron's the no block's form's the
        # root's the fix's): the stand's the slot's col's front's + the ingot's
        # in hand's + the look's the preset's block's + the dwell's
        f = wleg(f, xs, None)                 # the display's position's (the slot's col's front's the 1.7-m's)
        pin(xs, 54.0, -5.3)
        g.select(f, 2)                        # the ingot's in hand's (the h1's the magnet's the landed's)
        f += 10
        f = g.look_point(f, xs + 0.5, 55.4, -6.5)   # the preset's ore's block's (the slot's cell's center's)
        f += 40
        f += 30                               # the display's dwell's (the user's 30-f's)
        f += 25                               # the beat's
    else:
        f = wleg(f, xs - 1.0, None)           # the mid's (the long's x leg's the ±0.4's absorbed's)
        f = wleg(f, xs, None)                 # the final's 1-m's (the rest's xs±0.2's)
        pin(xs, 54.0, -5.3)
        g.select(f, mount_sel)                # the DYNAMIC's select's (the pickup's the first empty's: L1-4's h1's the '2's / L6's h2's the '3's / L7's h2's the '3's the ingot's h1's the occupied's the h2's the L6's the placed's the cleared's — the mm2g's the h1's the stack's the fix's the mm2i's the '4's the empty's slot's the select's the index's error's the fix's)
        f += 10
        f = place(f, (xs + 0.5, 55.3, -7.0))  # the aim's = the slot's column's CENTER'S (the mm2g's the 4x's PROVEN'S)
        g.select(f, 1)                        # the pickaxe's back's (the next's mine's)
        f += 10
        f += 25                               # the beat's

# 7/7's (the mine's 7's + the mount's 7's)

# -- the ENDING'S (the completed's wall's the third person's slow pan's + the near view's static's + the hint's) --
# the aerial's CUT's (the 12-04's the user's ruling's): the SURVIVAL's branch's the high place's = the double-tap Space's
# the fly's hard face's (the palace's CREATIVE's domain's 4 rounds' to tame's the PITS 479's the not paid's the 2-mins'
# tutorial's cost's; the P0's opening's full view's the panorama's given's the twin's; the spiral's stair's the future's
# option's not implemented's) — the track's g.y=74's teleport's the SURVIVAL's no lift's the actual's the y54's the
# -54°'s view's the ground's stare's the mm2d's MEASURED'S (the pos's y54.000000's the pitch's -0.9467's).
f += 20
f = g.look_point(f, 14, 55.5, -8.0)         # the completed's wall's the close's
f += 80
g.tap(f, "c")                                # the third person's ON's (the replay's fixed's third's the no-op's the author's preview's semantics' kept's)
f += 25
g.sweep_gradual(f, 81, 2.356)                # the 135°'s the wall's slow pan's
f += 81 + 20
g.tap(f, "c")                                # the third person's OFF's
f += 25
landed = g.look_point(f, 14, 55.5, -8.0)    # the wall's near view's re-aim's (the player's at the L7's mount's rest's (16.9,-5.26)'s the 1.7-m's the wall's the close's)
f = landed + 20
# -- the BOOKEND'S (the 12-04's the user's ruling's: the walk's back's to the P0's viewpoint's
# (15.5, 54, -1.5) yaw 0 = the opening's verbatim's the twin's; the hint's moved's to the
# ARRIVAL's the static's tail's the full's visible's): the x's the 2-step's + the z's the
# 2-step's the final's ≤1-m's the ±0.05-m's bookend's belt's the aim's
f += 30
f = wleg(f, 15.64, None)                     # the x's SINGLE's leg's 1.226-m's (the mm2k/l/m/n's the 2-leg's route's the +0.15-m's the systematic's overshoot's the falsified's — the single's leg's the drift's -0.12's the mm2j's via's MEASURED'S → the target's 15.5+0.12-0.14's = 15.64's the land's 15.50±0.04's)                  # the x's final's (the mm2k's the -0.1435-m's the measured's drift's the offset's the PITS 479's the convergence's belt's)
f = wleg(f, None, -2.5)
f = wleg(f, None, -1.5)                      # the z's final's 1-m's (the P0's z's)
pin(15.5, 54.0, -1.5)
face_to(f, 0.0)                              # the 180°'s the turn's the split's (the look's clamp's 1.2-rad's the 3's intermediate's)
f = g.look_point(f, 15.5, 55.3, -6.5)        # the yaw 0's the wall's full's re-aim's (the pitch's -0.06's ≈ P0's -0.1's)
f = g._now() + 20
g.hint(f, "收集成了")                          # the arrival's the hint's
f += 300                                     # the 5-s's the STATIC's tail's (the PITS 441 3's)
g.at(f + 240)

g.dump(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..", "assets", "demos",
                    "guide_materials_timeline.json"))
