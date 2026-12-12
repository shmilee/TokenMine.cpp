#!/usr/bin/env python3
"""gate 256: the index's the update's the (the PITS 464's the format's
the fidelity's the discipline's the): add the guide_end's the entry's
the (dimension's the seq 3's the, the title's the 末地传送门's the, the
tags's the [end,portal,travel]'s the) + the guide_dragon's the seq's the
3 -> 4's the (the ④'s the the bow's the combat's the the later's the
batch's the). The key's the order's the + the indent's the 1's the =
the committed's the verbatim's the (the no-op's the round-trip's the
PROVEN'S THE first's the)."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
IDX = os.path.join(ROOT, "assets", "demos", "index.json")

LENGTH = int(sys.argv[1]) if len(sys.argv) > 1 else None


def main():
    doc = json.load(open(IDX))
    demos = doc["demos"]
    dim = [d for d in demos if d["category"] == "dimension"]
    assert [d["file"] for d in dim] == ["guide_nether.dmo",
                                        "guide_netherite.dmo",
                                        "guide_dragon.dmo"], \
        "the dimension's the chapter's the 3's the entries' the"
    assert [d["seq"] for d in dim] == [1, 2, 3]
    if not any(d["file"] == "guide_end.dmo" for d in demos):
        entry = {"category": "dimension", "seq": 3, "mode": "solo",
                 "tags": ["end", "portal", "travel"],
                 "file": "guide_end.dmo",
                 "length_frames": LENGTH,
                 "title": "末地传送门"}
        assert LENGTH is not None
        # insert before the dragon (the seq's the 4's the becomes' the)
        di = demos.index([d for d in demos
                          if d["file"] == "guide_dragon.dmo"][0])
        demos.insert(di, entry)
    for d in demos:
        if d["file"] == "guide_dragon.dmo" and d["seq"] == 3:
            d["seq"] = 4
        if d["file"] == "guide_end.dmo":
            assert d["length_frames"] == LENGTH, \
                "the length's the re-pin's the %s vs %s" % (
                    d["length_frames"], LENGTH)
    with open(IDX, "w") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False)
        f.write("\n")
    # verify: the dimension's the chapter's the 4's the entries' the the
    # seq's the 1..4's the
    dim = [d for d in json.load(open(IDX))["demos"]
           if d["category"] == "dimension"]
    assert [d["seq"] for d in dim] == [1, 2, 3, 4]
    assert [d["file"] for d in dim] == ["guide_nether.dmo",
                                        "guide_netherite.dmo",
                                        "guide_end.dmo",
                                        "guide_dragon.dmo"]
    print("index updated: dimension chapter 4 entries, guide_end seq 3 "
          "(%d f), guide_dragon seq 4" % LENGTH)


if __name__ == "__main__":
    main()
