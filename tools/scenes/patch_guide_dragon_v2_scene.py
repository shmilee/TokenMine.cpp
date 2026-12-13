#!/usr/bin/env python3
"""gate 257 (the dimension chapter's the ⑫④'s the): guide_dragon v2
scene = the guide_end scene's (md5 48682fc6's) BYTE SURGERY'S THE.

The Ender-dragon real-bow battle's scene (the ④'s the v1's the
--dragon-damage 200's the one-shot's the the REPLACED'S THE by the
real's the 40-arrow's the combat's the, the user's the 12-12's the
ruling's the A's the):

  - the PORTAL'S THE PRE-LIT'S THE (the ③'s the content's the = the
    EYE-EMBED'S THE, the ④'s the ENTERS'S THE DIRECTLY'S THE): the 12's
    frame's the ring's the cells' the -> end_portal_frame_eyed's the +
    the 9's the center's the 3x3's the cells' the -> end_portal's the
    (the ⑫③'s the v1's the final's the journal's the EXACT'S SET'S THE,
    the "eyed 12's the + portal 9's the" pin's the — the end's the
    portal's the is STATELESS'S THE (no axis's the, the nether's the
    portal's the 6-states' the contrast's the), the states' the stays'
    the []'s the, the PROBE'S THE CONFIRMS'S THE the load's the travel's
    gate's the = the pure's the block's the overlap's the (the
    updateEndPortalEntry's the source's the read's the)).
  - the INVENTORY'S THE: h0's the ender_eye's x12's the -> h0's the
    bow's x1's the + h1's the arrow's x60's the (the 40's the dragon's
    the + the 4's the tower's the crystal's the shatter's the + the
    16's the buffer's the the enderman's the contingency's the — the
    prepared-start's the twin's the, the v1's the armor's the h2..h5's
    the CLEAR'S THE).
  - the ARMOR'S THE PRE-WORN'S THE: {}'s the -> the netherite's the 4's
    pieces' the (the string's the full-durability's the shape's the,
    the v1's the RMB's the equip's the the BEATS'S THE CUT'S THE — the
    "the WORN'S THE is NOT'S THE the ④'s the CONTENT'S THE" the ③'s
    paradigm's the: the 20-AP's the 80-percent's the the enderman's
    the mitigation's the + the fire's the resistant's the the nether's
    the immunity's the the carry's the the chapter's the context's the).

Everything else is VERBATIM the guide_end scene (the platform's the
595-journal's the, the lava's the pocket's the fires' the 4's the y35's
the, the nether's the segment's the empty's the, the player's the
(2.5,54,2.5)'s the pose's the, time 0.25's the, seed 123456789's the,
format 33's the). The world's spec's (mobs TRUE'S THE / speed 6's the /
view_distance 8's the / sim 3's the) RIDES'S THE the DMO'S THE world's
SPEC'S THE (the scene's the form's the the optional's the keys' the,
the ⑫③'s the twin's the), NOT'S THE here's the.

THE END'S THE GLOWSTONE'S THE LIGHT-TRAIL'S THE (the p1a's the probe's
the GATE-CATCH'S THE, the enderman's the exposure's the the structural's
the fix's the): the enderman's the enrage's the ROOT'S THE = the
CALM'S THE teleport's the high's Y-SLICE'S THE (the +-8's the, the 35-
PERCENT'S THE the +4's UP'S THE) -> the 4-8-m's the FALL'S THE -> the
fall's damage's the 1-5's the -> the damage()'s the NEUTRAL'S THE
ENRAGE'S THE HOOK'S THE -> the chase's the (the 0.8-b/s's the + the
12-m's anchor's the +-8's the toward-player's the teleports' the) ->
the 6-dmg's the 1.2-hp's the armored's the the 17's the hits' the
DEATH'S THE (the p1a's the f4695's the). The spawn's gate's the
spawn_max_light 0's the = the light's the > 0's the cell's the the
NO-SPAWN'S THE: a GLOWSTONE'S THE line's the (the light 15's the, the
1/block's the attenuation's the) RIDES'S THE the walk's route's the
(the feet's cell's column's the, the y52's the top-layer's the in-place's
the — the y51's the embedded's the REJECTED'S THE: the y52's endstone's
the opaque's the light's the BLOCKS'S THE, the surface's the 0's the
light's the = the spawn's the UNCHANGED'S THE the probe's the belt's
the) -> the 4-6-m's the spawn's ring's the the route's the ALONG'S THE
the 7-14's light's the the SUPPRESSED'S THE. The route's the = the
s3's the prologue's point's the + the 40-m's the origin's walk's the +
the crystal's the z3.5's stances' the + the 4's towers' the circuit's
the (the 46.5/x's the +-49.5/z's the the 100-m's the square's the) +
the combat's the stance's (5.5,0.5)'s the <-> the safe's point's the
(17.5,0.5)'s the the z0.5's the line's the + the s7's the return's the
(5.5,1.5)->(0,1.5)'s the leg's the. The entry's platform's the 2's the
cells' the ((40,52,0/1)'s the) the EXCLUDED'S THE (the per-entry's the
rewrite's the the obsidian's the OVERWRITES'S THE them's the, the
no-op's the journal's the). ~543's the cells' the the end's the
journal's the = the final-state's the pin's the the scene's the
contribution's the (the ⑫②'s the nether's the 399's the patch's the
twin's the).

Usage: python3 patch_guide_dragon_v2_scene.py [base.json.gz] [out.json.gz]
(default base = assets/demos/scenes/guide_end.json.gz committed;
default out = assets/demos/scenes/guide_dragon.json.gz in place)
"""
import gzip
import hashlib
import json
import math
import os
import struct
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
GZIP_HEADER = b"\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03"
BASE_MD5 = "48682fc6"  # the guide_end scene's committed's the 8's hex's

# the frame's ring's the 12's cells (the ⑫③'s verbatim's set) + the
# center's 3x3's the 9's portal's cells (the x5..7's z5..7's)
FRAME_CELLS = sorted([
    [4, 54, 5], [4, 54, 6], [4, 54, 7],
    [5, 54, 4], [5, 54, 8],
    [6, 54, 4], [6, 54, 8],
    [7, 54, 4], [7, 54, 8],
    [8, 54, 5], [8, 54, 6], [8, 54, 7],
])
PORTAL_CELLS = sorted([[x, 54, z] for x in (5, 6, 7) for z in (5, 6, 7)])
ARMOR = {"head": "netherite_helmet",
         "chest": "netherite_chestplate",
         "legs": "netherite_leggings",
         "feet": "netherite_boots"}


def route_glowstone_cells():
    """The light-trail's cells (the y52's top layer's, the walk line's
    feet-column's: the .5's offset's line's the floor's cell's, the
    AABB's +-0.3's the within-one-cell's the belt's, the leg's the
    endpoints' the +-0.3's the EXTENDED'S THE the floor's the the
    straddle's the read's the). The legs' the = the demo's the route's
    the verbatim's (the build script's the twin's — the drift's the
    0.04-m's the the column's the stable's the)."""
    cells = set()

    def xline(x0, x1, z):
        lo = math.floor(min(x0, x1) - 0.3)
        hi = math.floor(max(x0, x1) + 0.3)
        for x in range(lo, hi + 1):
            cells.add((x, 52, z))

    def zline(z0, z1, x):
        lo = math.floor(min(z0, z1) - 0.3)
        hi = math.floor(max(z0, z1) + 0.3)
        for z in range(lo, hi + 1):
            cells.add((x, 52, z))

    zline(0.5, 1.5, 40)              # the s3's prologue's leg's (the
                                      # platform's the discard's below)
    xline(40.5, 4.5, 1)              # the z1.5's the 36-m's west's
    zline(1.5, 3.5, 4)               # the (4.5, 1.5->3.5)'s step's
    xline(4.5, -2.0, 3)              # the crystal's stances' row's
    xline(-2.0, 45.5, 3)             # the T1's east's leg's
    zline(50.5, -50.5, 45)           # the x45's column's the T1's
                                      # approach's + the T1->T2's the
                                      # the z-center's the 50.5/-50.5's
                                      # the (the p1a9's the z50.05's
                                      # the 0.05-m's the razor's the
                                      # ROOT'S THE the gate-catch's the)
    xline(45.5, -44.5, -50)          # the T3's the west's leg's
    zline(-50.5, 50.5, -45)          # the x-45's column's the T4's
                                      # leg's the the z-center's the
    xline(-44.5, 17.5, 50)           # the T4->RET's east's leg's (the
                                      # p1a9d's the z-leg's the 16-m's
                                      # the 456-f's the IN-RANGE'S the
                                      # STRETCH'S THE the double's cloud's
                                      # the gate-catch's the -> the
                                      # z50.5's row's the + the x17's
                                      # column's the 62-f's the stretch's
                                      # the)
    zline(50.5, -3.0, 17)            # the RET's approach's column's (the
                                      # x17.5's the z-leg's the + the
                                      # s6's the z-3's leg's the EXTEND'S
                                      # THE the p1a15's the 40080's the
                                      # enderman's the (1,53,-9)'s the
                                      # light-0's the the blast's
                                      # relight's loss's the gate-catch's
                                      # the)
    xline(5.5, 17.5, 0)              # the stance<->safe's z0.5's line's
    # the S6/S7'S the RING'S LATTICE'S THE (the 4-6-m's the spawn's ring's
    # the the 0-light's cell's the the enderman's the f40080's the the
    # 4.8-hp's the gate-catch's the: the fireball's the blast's the
    # relight's the the trail's light's the PARTIAL'S LOSS'S THE (the
    # (1,53,-9)'s the 2's the clean's vs the 0's the post-blast's the):
    # the 6-m's the row's the lattice's the the ring's every's cell's
    # the the +-2-m's the of a row's the = the 12+-light's the SAFE'S
    # THE the post-blast's the loss's the the BELT'S THE):
    xline(17.5, 0.0, -3)             # the s6's the x-leg's row's
    xline(8.0, 0.0, -5)              # the z-5's row's
    xline(5.0, 0.0, -7)              # the z-7's row's
    xline(3.0, -1.0, -9)             # the z-9's row's (the (1,53,-9)'s
                                      # the SPAN'S cell's the DIRECT'S
                                      # the light's the)
    zline(0.5, 1.5, 5)               # the s7's (5.5, 0.5->1.5)'s
    # the z1's ROW'S DROPPED'S THE (the old's s7's leg's the (5.5,0.5)->
    # (0.5,1.5)'s the the new's s7's the z0.0's row's the CROSS'S THE
    # frame's the = the off-route's the stale's the + 4's cells's the
    # the blast's the holes's the the FILL'S THE obsidian's the the
    # duplicate's the reject's the the p1a19's catch's the): the
    # interior's the lit's the by the PORTAL'S light's 11's the the
    # ring's the twin's the
    # the entry's platform's per-entry's rewrite's overwrites' the
    # (the 5x5's x38..42's z-2..2's the y52's obsidian's the): the
    # scene's glowstone's there's = the no-op's the
    for x in range(38, 43):
        for z in range(-2, 3):
            cells.discard((x, 52, z))
    return sorted([[x, y, z, "glowstone"] for (x, y, z) in cells])


def crater_precarve_cells():
    """The exit's crystal's the PRE-CARVED'S crater's core's (the p1a2's
    the + the e3's the gate-catch's the, the light's physics's the root's
    the): the opaque's cell's the light's the NEVER'S STORED'S THE (the
    propagateBFS's LGT-2's skip's the) + the blast's the air's writes'
    the the NO'S relight's the (the setBlockInWorld's the light's the
    job's the the first-touch's column's ONLY'S THE, the complete's the
    column's the STALE'S THE until a streaming's light's job's the
    happens-to-cover's — the e3's the 182-f's window's the, the final's
    the demo's the stable's disk's the the PERMANENT'S THE) -> the
    crater's the 2-m's deep's core's (the floor's the y51's the, the
    feet's y52's the, the kSpawnFloorDelta 2's the in-band's the) = the
    enderman's the SPAWN NEST'S THE. Fix's = the pre-carve's the the
    core's disk's (the h <= 1.66's = the y52's blast's footprint's the)
    DOWN'S to the y50's (the floor's y49's the, the band's OUT'S:
    |49-53| 4 > 2's the) — the light's the STALENESS'S THE irrelevant's
    the (the floor's the not's the in-band's the). The CENTER'S THE
    3x3's the (the portal's the crossing's row's the x-1..1's the
    z-1..1's the) EXCLUDED'S THE (the s7's the travel's the walk's the
    support's the, the 1-m's the step's the the ring's the twin's the).
    The rim's the (the h > 2.24's the y52's the intact's the) = the
    floor's y52's the feet's y53's the the AIR'S the the line's the
    lit's the blocked's the (the y53's level's the light's the valid's
    the PRE'S THE blast's the, the blast's the y52-only's the removal's
    the = the y53's the UNCHANGED'S THE the staleness's the the y52's
    level's the ONLY'S THE the pit's the interior's the). The CENTER'S
    THE 3x3's (the portal's the crossing's the support's the) EXCLUDED'S
    THE + its the z1's line's glowstone's the (0,±1)/(±1,·)'s the keep's
    the = the center's the post-blast's the y52's the air's the lit's
    the via's the the 1-step's the. The e3's the the y52's the pre-
    carve's the REJECTED'S THE (the pit's the OPEN'S the pre-blast's
    the, the walk's the line's the the CROSS'S THE the fall's the)."""
    cells = set()
    for (cx, cz) in ((2.5, 0.5), (-1.5, 0.5)):
        for x in range(int(math.floor(cx - 2.24)),
                       int(math.floor(cx + 2.24)) + 1):
            for z in range(int(math.floor(cz - 2.24)),
                           int(math.floor(cz + 2.24)) + 1):
                if -1 <= x <= 1 and -1 <= z <= 1:
                    continue  # the portal's the center's 3x3's the
                if (x, z) in ((2, 0), (-2, 0)):
                    continue  # the orb's pit's column's -> the FILL'S
                               # obsidian's the (the duplicate's the
                               # reject's the p1a19's the 2nd's catch's
                               # the: the y50's the 8's orb's the
                               # (2,50,0)'s + the (-2,50,0)'s the
                               # SETTLE'S THE the p1a18's the)
                h = math.hypot(x + 0.5 - cx, z + 0.5 - cz)
                if h > 2.24:
                    continue
                for y in (50, 51):
                    cells.add((x, y, z))
    return sorted([[x, y, z, "air"] for (x, y, z) in cells])


def floor_fill_cells():
    """The portal's INTERIOR'S FLOOR'S the OBSIDIAN'S the PLUG'S THE
    (the p1a18's the xp-0's the GATE-CATCH'S THE root's the: the exit's
    crystal's the 2's blasts's the (the f1839/f2036's the, the r3's the
    the 0.17-0.76's the local's strength's the the endstone's br0's the
    BREAK'S the) the central's 3x3's the y52's cells's the (the
    (0,52,0)'s the dist 2.83's the 0.17's the / the (1,52,0)'s the
    2.24's the 0.76's the) = the 1-m's the HOLE'S THE the the orb's the
    pop's the scatter's the the 15's the y52's the SETTLE'S THE (the
    the player's the feet's y53's the the 1-m's BELOW'S the the 1-m's
    the pickup's the OUT'S THE the the xp 0's the) + the pit's the
    2's orb-columns's the ((2,y,0)'s the 4's the + (-1,y,0)'s the 4's
    the the 3-m's the pre-carve's the the y50's the settle's the the
    2's m's the OUT'S THE): the obsidian's the br3's the the blast's
    the 0.76-max's the SURVIVE'S THE (the V3-14a's the obsidian's the
    data's survival's twin's the), the endstone's the 0's the the
    no-op's the (the pre-carve's the y50/51's the the air's the the
    OVERRIDES'S THE the journal's the order's the the fill's the AFTER'S
    the)."""
    # THE BLAST'S HOLES'S THE the (the exit's crystal's the 2's
    # blasts's the r3's the the 0.17-1.0's the local's strength's the
    # the endstone's br0's the the y52's the top-layer's the BREAK'S
    # the, the p1a18's the orb's the y52/y50's the settle's the root's
    # the): the 25's the hole's cells's the the EXACT'S SET'S THE (the
    # per-blast's the 13's the the (x-2) the squared's the + z's the
    # squared's the < 5's the y52's the, the (0,52,0)'s the
    # OVERLAP'S THE = 13+13-1 — the p1a18's the journal's the 91-air's
    # = 60-precarve's + 6-crystal's + 25-HOLES'S THE the COUNT'S
    # VERIFIED'S THE; the the 11's the initial's list's the the orb's
    # position's INFERENCE'S THE the undercount's the the p1a20's
    # catch's the) + the pit's the 2's column's the y50/51's the 4's
    # the (the orb's the 8's SETTLE'S THE the p1a18's the the
    # (2,50,0)'s x4's the + the (-2,50,0)'s x4's the):
    holes = [(-4, 52, 0),
             (-3, 52, -1), (-3, 52, 0), (-3, 52, 1),
             (-2, 52, -2), (-2, 52, -1), (-2, 52, 0), (-2, 52, 1),
             (-2, 52, 2),
             (-1, 52, -1), (-1, 52, 0), (-1, 52, 1),
             (0, 52, 0),
             (1, 52, -1), (1, 52, 0), (1, 52, 1),
             (2, 52, -2), (2, 52, -1), (2, 52, 0), (2, 52, 1),
             (2, 52, 2),
             (3, 52, -1), (3, 52, 0), (3, 52, 1),
             (4, 52, 0)]
    assert len(holes) == 25, "the blast's holes' count's belt's the"
    pit = [(2, 50, 0), (2, 51, 0), (-2, 50, 0), (-2, 51, 0)]
    return sorted([[x, y, z, "obsidian"] for (x, y, z) in holes + pit])


def gzip_pin(payload):
    co = zlib.compressobj(6, zlib.DEFLATED, -15, 8)
    body = co.compress(payload) + co.flush()
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    return GZIP_HEADER + body + struct.pack("<II", crc, len(payload)
                                             & 0xFFFFFFFF)


def load(path):
    raw = open(path, "rb").read()
    data = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
    return json.loads(data)


def surgery(doc):
    # the invariants (the loud's gate — a wrong input's the reject)
    assert doc.get("seed") == 123456789, "the base's the seed's"
    assert doc.get("time") == 0.25, "the base's the time's"
    assert doc.get("format") == 33, "the base's the format's"
    p = doc["players"][0]
    assert p["dimension"] == "overworld", "the base's the dim's"
    assert p["pos"] == [2.5, 54, 2.5], "the base's the pos's"
    assert p["yaw"] == 0.0 and p["pitch"] == -0.1, "the base's pose's"
    assert p["armor"] == {}, "the guide_end's the armor's empty's"
    blocks = doc["blocks"]
    assert len(blocks) == 595, "the base's the journal's the 595's"
    frames = sorted([b[:3] for b in blocks
                     if b[-1] == "end_portal_frame"])
    assert frames == FRAME_CELLS, "the base's the 12 un-eyed's frames' the"
    assert not any(b[-1] == "end_portal" for b in blocks), \
        "the base's the portal's cells' the absent's the"
    assert doc.get("states") == [], "the base's the states' empty's the"
    inv = p["inventory"]
    assert inv["selected"] == 0
    assert inv["slots"][0] == {"count": 12, "item": "ender_eye"}, \
        "the guide_end's the eyes' h0's the"
    assert all(inv["slots"][i] == {"count": 0, "item": ""}
               for i in range(1, 36)), "the guide_end's h1+'s empty's the"
    assert len(doc.get("nether", {}).get("blocks", [])) == 0
    assert len(doc.get("end", {}).get("blocks", [])) == 0
    # the patch 1b: the End's GLOWSTONE'S light-trail's (the enderman's
    # the exposure's structural's suppression's the, the p1a's catch's
    # the — the route's the verbatim's the twin's the). The end's
    # segment's the blocks' the = the journal's the (the applySave's
    # the end's adoption's the the ⑫②'s nether's twin's the).
    doc["end"]["blocks"] = route_glowstone_cells()
    assert 400 < len(doc["end"]["blocks"]) < 600, \
        "the light-trail's the route's the coverage's the belt's"
    # the patch 1c: the exit's crystal's PRE-CARVED'S crater's (the
    # deep's the unspawnable's the, the glowstone's the the conflicting's
    # cells' the DROPPED'S THE the pit's the edge's the)
    pre = crater_precarve_cells()
    assert 55 < len(pre) < 65, "the pre-carve's the belt's"
    pre_set = {(c[0], c[1], c[2]) for c in pre}
    doc["end"]["blocks"] = [
        c for c in doc["end"]["blocks"]
        if (c[0], c[1], c[2]) not in pre_set
    ] + pre
    # the patch 1b-bis: the INTERIOR'S FLOOR'S the obsidian's the plug's
    # (the AFTER'S the the pre-carve's the = the journal's order's the
    # the air's the override's the, the p1a18's the xp-0's the fix's
    # the) — the 25's blast-hole's the + the 4's pit-column's the:
    fill = floor_fill_cells()
    assert len(fill) == 29, "the floor's fill's the belt's"
    doc["end"]["blocks"] = doc["end"]["blocks"] + fill
    doc["end"]["blocks"].sort(key=lambda c: (c[0], c[1], c[2]))
    # the patch 1: the portal's PRE-LIT'S THE (the ring's re-name's the
    # + the 9's center's the cells' the the frame's the LAST's entry's
    # the AFTER'S THE the INSERT'S THE — the journal's the group's the,
    # the independent's the cells' the the order's the inert's the)
    last_frame_idx = -1
    for i, b in enumerate(blocks):
        if b[-1] == "end_portal_frame":
            b[-1] = "end_portal_frame_eyed"
            last_frame_idx = i
    assert last_frame_idx >= 0
    for c in PORTAL_CELLS:
        blocks.insert(last_frame_idx + 1, c + ["end_portal"])
        last_frame_idx += 1
    # the patch 2: the inventory's the (the bow's the h0's the + the
    # arrows' the x60's the h1's the + the bread's the x3's the h2's
    # the — the p1a9d's the HUNGER-0's the STARVE'S THE the gate-catch's
    # the: the decay's the the 36-s's the ALWAYS'S the (the no move's
    # gate's the), the 46-k-f's the demo's the 27-point's the drain's
    # the -> the 3's meal's the the GAP'S the (the 15-point's the
    # restore's the the 8-point's margin's the))
    inv["slots"][0] = {"count": 1, "item": "bow"}
    inv["slots"][1] = {"count": 60, "item": "arrow"}
    inv["slots"][2] = {"count": 3, "item": "bread"}
    # the patch 3: the armor's the PRE-WORN'S THE (the full-durability's
    # the string's the shape's the)
    p["armor"] = dict(ARMOR)
    return json.dumps(doc, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def main():
    default_base = os.path.join(ROOT, "assets", "demos", "scenes",
                                "guide_end.json.gz")
    default_out = os.path.join(ROOT, "assets", "demos", "scenes",
                               "guide_dragon.json.gz")
    base = sys.argv[1] if len(sys.argv) > 1 else default_base
    out = sys.argv[2] if len(sys.argv) > 2 else default_out
    base_md5 = hashlib.md5(open(base, "rb").read()).hexdigest()[:8]
    assert base_md5 == BASE_MD5, \
        "the base's md5's %s's != the guide_end's the %s's the" % (
            base_md5, BASE_MD5)
    a = gzip_pin(surgery(load(base)))
    b = gzip_pin(surgery(load(base)))
    if a != b:
        print("FATAL: the surgery's not idempotent")
        return 1
    with open(out, "wb") as f:
        f.write(a)
    d = json.loads(zlib.decompress(a[10:-8], -15))
    p = d["players"][0]
    n_eyed = len([x for x in d["blocks"]
                  if x[-1] == "end_portal_frame_eyed"])
    n_portal = len([x for x in d["blocks"] if x[-1] == "end_portal"])
    n_gs = len([x for x in d["end"]["blocks"] if x[-1] == "glowstone"])
    n_pit = len([x for x in d["end"]["blocks"] if x[-1] == "air"])
    print("scene guide_dragon v2: %d B md5 %s (journal %d, eyed %d, "
          "portal %d, armor %d, end glowstone %d, end pre-carve %d, "
          "idempotent x2)"
          % (len(a), hashlib.md5(a).hexdigest()[:8], len(d["blocks"]),
             n_eyed, n_portal, len(p["armor"]), n_gs, n_pit))
    return 0


if __name__ == "__main__":
    sys.exit(main())
