#!/usr/bin/env python3
"""The dmo's WORLD-SPEC field patcher (the demo_fly_patch.py's the
container's parity's twin).

WHY: the dmo's world spec (the scene form's the optional's —
growth_speed / speed / mobs / day_length / view_distance) is content:
a re-author's the full's the beat's re-pin's, the field's only = a
byte's surgery's (the scene's the time's 0.25->0.68's the byte's
twin's precedent). This tool inserts/replaces ONE world-spec field in
a committed dmo, keeping the container's + the JSON's the byte's
parity (the no-op's self-check's assert's every's run's).

Usage:
    python3 tools/demo_worldspec_patch.py BASE.dmo OUT.dmo            # no-op check
    python3 tools/demo_worldspec_patch.py BASE.dmo OUT.dmo k=v        # add/replace
    python3 tools/demo_worldspec_patch.py BASE.dmo OUT.dmo k1=v1 k2=v2
Values: JSON-typed (16 / 6 / true / false / 150). Only the `world`
object is touched; events/dts/sim/recorded_with are byte-inert.
"""
import json
import sys
import zlib

K_GZIP_HEADER = bytes([0x1F, 0x8B, 0x08, 0x00, 0x00, 0x00, 0x00, 0x00,
                       0x00, 0x03])
K_LEVEL = 6      # save.cpp's kSaveGzipLevel
K_MEM_LEVEL = 8  # save.cpp's kSaveGzipMemLevel
K_2POW53 = 9007199254740992  # the game's writer's integral's bound's twin


def _ungzip(raw):
    if raw[:10] != K_GZIP_HEADER:
        sys.exit("bad container: the pinned 10-B header's mismatch")
    co = zlib.decompressobj(-15)
    payload = co.decompress(raw[10:-8]) + co.flush()
    crc = int.from_bytes(raw[-8:-4], "little")
    isize = int.from_bytes(raw[-4:], "little")
    if (zlib.crc32(payload) & 0xFFFFFFFF) != crc or isize != len(payload):
        sys.exit("bad container: the CRC/ISIZE's trailer's mismatch")
    return payload


def normalize(v):
    """The game's Json's number's notation's twin: the integral double's
    (|v| < 2^53's) the int's, the rest's the shortest-round-trip's."""
    if isinstance(v, bool):
        return v
    if isinstance(v, float):
        if v.is_integer() and abs(v) < K_2POW53:
            return int(v)
        return v
    if isinstance(v, list):
        return [normalize(x) for x in v]
    if isinstance(v, dict):
        return {k: normalize(x) for k, x in v.items()}
    return v


def gzip_encode(payload):
    co = zlib.compressobj(K_LEVEL, zlib.DEFLATED, -15, K_MEM_LEVEL, 0)
    body = co.compress(payload) + co.flush()
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    return (K_GZIP_HEADER + body +
            crc.to_bytes(4, "little") +
            (len(payload) & 0xFFFFFFFF).to_bytes(4, "little"))


def dump_json(obj, raw_utf8):
    # The game's dump(-1)'s twin: the sorted keys' + the compact's.
    # TWO committed forms coexist (the json.cpp's escapeString's
    # \\u%04x's canonical's = the palace's the batch-8's dmo's; the
    # python's author's the raw UTF-8's = the materials/river/night's
    # batch-9..11's dmo's): the form's detected from the input's bytes'
    # (a non-ASCII's payload's byte's = the raw's), the no-op's
    # self-check's the wrong's form's the loud's fail's.
    if raw_utf8:
        return json.dumps(normalize(obj), sort_keys=True,
                          separators=(",", ":"),
                          ensure_ascii=False).encode("utf-8")
    return json.dumps(normalize(obj), sort_keys=True,
                      separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    base = sys.argv[1]
    out = sys.argv[2]
    fields = {}
    for kv in sys.argv[3:]:
        if "=" not in kv:
            sys.exit(f"bad field {kv!r}: the k=v's form's required")
        k, v = kv.split("=", 1)
        fields[k] = json.loads(v)

    raw = open(base, "rb").read()
    payload0 = _ungzip(raw)
    raw_utf8 = any(b > 0x7F for b in payload0)
    doc = json.loads(payload0)

    if "sim" in fields:
        # PITS 490 (the sim bump's the dmo's re-stamp's face): the
        # top-level 'sim' field (the record-time kDemoSimVersion, the
        # replay-admissibility gate) — any world form (not the
        # scene-only family). The bump's the worldgen's
        # no-caves-under-the-sea's the sim face's the 14-dmo's
        # re-stamp's.
        v = fields.pop("sim")
        if not isinstance(v, int) or not 1 <= v <= 100:
            sys.exit(f"sim={v!r}: the strict int's 1..100's form's required")
        if fields:
            sys.exit("sim= is standalone (the world-spec's k=v's "
                     "are the separate invocation's)")
        _parity_or_exit(doc, raw, raw_utf8, base)
        old = doc.get("sim")
        doc["sim"] = v
        print(f"sim: {old!r} -> {v!r}")
        payload = dump_json(doc, raw_utf8)
        open(out, "wb").write(gzip_encode(payload))
        print(f"wrote {out} ({len(gzip_encode(payload))} B)")
        return

    if not fields:
        _parity_or_exit(doc, raw, raw_utf8, base)
        print(f"no-op: {base} byte-identical ({len(raw)} B)")
        return

    world = doc["world"]
    if world.get("type") != "scene":
        sys.exit("world spec is not the scene form (the field's "
                 "scene-only vocabulary)")
    for k, v in fields.items():
        old = world.get(k)
        world[k] = v
        note = "replaced" if old is not None else "added"
        print(f"world.{k}: {note} {old!r} -> {v!r}")

    payload = dump_json(doc, raw_utf8)
    open(out, "wb").write(gzip_encode(payload))
    print(f"wrote {out} ({len(gzip_encode(payload))} B)")


def _parity_or_exit(doc, raw, raw_utf8, base):
    re = gzip_encode(dump_json(doc, raw_utf8))
    if re != raw:
        for i in range(min(len(raw), len(re))):
            if raw[i] != re[i]:
                sys.exit(f"NO-OP PARITY FAIL: byte {i} "
                         f"{raw[i]:02x} != {re[i]:02x} (len {len(raw)} "
                         f"vs {len(re)})")
        sys.exit(f"NO-OP PARITY FAIL: length {len(raw)} vs {len(re)}")


if __name__ == "__main__":
    main()
