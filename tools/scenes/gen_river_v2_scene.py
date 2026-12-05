#!/usr/bin/env python3
"""Gate 250 (12-05): the guide_river v2 SCENE (the 12-05 user's ruling's
(b): the WEST HALF's pre-dug's = the reference's open channel's; the
demo's digs the east half's 7 + the water's line's; time's the dusk's
0.6's).

The surgery = the committed v1 scene's document (the platform's
authority, the 3967 edits + the 18 fluids + the 1 campfire) + the
delta's, re-serialized in the game's deterministic gzip (the PITS
385's recipe, the mk_scene's twin).

ONE-SHOT v1->v2 (the palace's scene 0.68's surgery's twin): the input
is the v1 asset (recoverable from git after the commit — the PITS
317's rebuild's face). Purity's proof = two INDEPENDENT copies of the
v1 document -> byte-identical payloads (the assertion's).

The delta (the closed's):
  1. the trench's the WEST HALF's (x2..x9, y53, z-7) dirt -> air (the
     8 journal entries' the in-place's rename's — the cells' the
     scene's pre-dug's the reference's)
  2. the time's 0.25 -> 0.6 (the dusk's: the campfire's lit's the
     opening's + the torch's contrast's the night's the presentation's
     the palace v2's twin's; the cascade's out's law's tick-based's
     light-independent's)
  3. the player's yaw/pitch 0.0/-0.1 -> -pi/2/-0.25 (the P0's STATIC's
     full view's facing EAST: the pre-dug channel's + the campfire's +
     the pool's one glance's; the BOOKEND's the target's the twin's)
Everything else (the pool's 16 sources' the campfire's the platform's
the fire cluster's the base's journal's) = the v1's verbatim's.
"""
import copy
import gzip
import json
import math
import os
import struct
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
SCENE = os.path.join(ROOT, 'assets', 'demos', 'scenes',
                     'guide_river.json.gz')
GZIP_HEADER = b'\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03'

TZ = -7
WEST = range(2, 10)     # the x2..x9's the pre-dug's (the 8's)
T_NEW = 0.6
YAW_NEW = -math.pi / 2
PITCH_NEW = -0.25


def gzip_pin(payload):
    co = zlib.compressobj(6, zlib.DEFLATED, -15)
    body = co.compress(payload) + co.flush()
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    return GZIP_HEADER + body + struct.pack('<II', crc, len(payload)
                                            & 0xFFFFFFFF)


def load(path):
    data = open(path, 'rb').read()
    if data[:2] == b'\x1f\x8b':
        data = gzip.decompress(data)
    return json.loads(data)


def mutate(doc):
    # the 1's: the west half's dirt -> air (the journal's in-place's)
    n = 0
    for e in doc['blocks']:
        if e[1] == 53 and e[2] == TZ and e[0] in WEST and e[3] == 'dirt':
            e[3] = 'air'
            n += 1
    assert n == 8, f"the west half rename expected 8 got {n}"
    # the 2's: the time's dusk's
    assert doc["time"] == 0.25, f"the time expected 0.25 got {doc['time']}"
    doc['time'] = T_NEW
    # the 3's: the player's the P0's pose's (east's facing's)
    p = doc['players'][0]
    assert p['yaw'] == 0.0 and p['pitch'] == -0.1, \
        f"the player pose unexpected {p['yaw']}/{p['pitch']}"
    assert p['pos'] == [1.5, 54, -4.5]
    p['yaw'] = YAW_NEW
    p['pitch'] = PITCH_NEW
    # the belt's: the east half's intact's (the dirt's 7's) + the
    # pool's the 16's sources' the campfire's lit's
    east = [e for e in doc['blocks']
            if e[1] == 53 and e[2] == TZ and e[0] in range(11, 18)]
    assert len(east) == 7 and all(e[3] == 'dirt' for e in east), \
        "the east half must stay dirt (the demo digs it)"
    pool = [e for e in doc['fluids']
            if e[0] in range(18, 22) and e[2] in range(-13, -9)]
    assert len(pool) == 16 and all(e[3] == 8 for e in pool), \
        "the pool 16 sources intact"
    cfs = [e for e in doc['blocks']
           if e[0] == 10 and e[1] == 53 and e[2] == TZ]
    assert cfs == [[10, 53, TZ, 'campfire']], "the campfire lit"
    return doc


def payload(doc):
    return json.dumps(doc, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=False).encode('utf-8')


def main():
    v1 = load(SCENE)
    # the purity's proof (the two independent copies' the verbatim's)
    pa = gzip_pin(payload(mutate(copy.deepcopy(v1))))
    pb = gzip_pin(payload(mutate(copy.deepcopy(v1))))
    assert pa == pb, "the surgery not pure"
    with open(SCENE, 'wb') as f:
        f.write(pa)
    print(f"scene guide_river v2: {len(pa)} B (pure x2 proven, "  
          f"time {T_NEW}, west {len(list(WEST))} pre-dug, yaw {YAW_NEW})")


if __name__ == '__main__':
    main()
