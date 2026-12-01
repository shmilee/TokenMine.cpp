#!/usr/bin/env python3
"""guide_house scene surgery (gate 247 house v2: the doors and the
window panes get their items PRE-STAGED in the scene inventory - the
user's ask: "the door and the windows are not installed, just these
items are handed out at the start" is the v69 state; v2 installs
them). Idempotent: the slots are set to the exact values; a second
run is byte-identical (the same json indent=2 format + the project's
deterministic gzip container: 10B header + raw deflate 6 + CRC32/ISIZE).

Adds: glass_pane x5 (h3) + door x2 (h4). The planks 83 (h0 64 + h2 19)
and the wool 3 (h1) are UNTOUCHED (the bed recipe's arithmetic holds).
"""
import gzip
import json
import struct
import sys
import zlib

SCENE = 'assets/demos/scenes/guide_house.json.gz'
ADD = {3: ('glass_pane', 5), 4: ('door', 2)}


def load(path):
    raw = open(path, 'rb').read()
    assert raw[:2] == b'\x1f\x8b', 'the scene is a gzip container'
    return json.loads(gzip.decompress(raw))


def pin(payload):
    co = zlib.compressobj(6, zlib.DEFLATED, -15)
    raw = co.compress(payload) + co.flush()
    hdr = bytes([0x1f, 0x8b, 0x08, 0, 0, 0, 0, 0, 0, 0x03])
    return hdr + raw + struct.pack(
        '<II', zlib.crc32(payload) & 0xFFFFFFFF,
        len(payload) & 0xFFFFFFFF)


def main():
    s = load(SCENE)
    slots = s['players'][0]['inventory']['slots']
    for idx, (item, count) in ADD.items():
        cur = slots[idx]
        if cur.get('item') == item and cur.get('count') == count:
            continue  # idempotent: already staged
        assert not cur.get('item'), \
            'slot %d holds %r - the surgery must not clobber' % (
                idx, cur.get('item'))
        slots[idx] = {'item': item, 'count': count}
    payload = json.dumps(s, indent=2).encode()
    out = pin(payload)
    if len(sys.argv) > 1 and sys.argv[1] == '--check':
        open(SCENE, 'rb').read()
        print('current bytes:', len(open(SCENE, 'rb').read()),
              'new bytes:', len(out))
        return 0
    open(SCENE, 'wb').write(out)
    print('scene staged: glass_pane x5 (h3) + door x2 (h4); %d bytes'
          % len(out))
    # the idempotence proof: a second run over the written file
    s2 = load(SCENE)
    assert json.dumps(s2, indent=2).encode() == payload
    print('idempotent: re-serialization byte-identical')
    return 0


if __name__ == '__main__':
    sys.exit(main())
