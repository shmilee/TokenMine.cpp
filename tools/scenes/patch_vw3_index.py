#!/usr/bin/env python3
"""vw3: the index.json's the +1's the (the survival's seq 4's the, the
title's 打怪附魔's the glyph-safe's the 471's table's verified's)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
idx = os.path.join(ROOT, "assets", "demos", "index.json")
doc = json.load(open(idx))
demos = doc["demos"]
assert not any(d["file"] == "guide_enchant.dmo" for d in demos), \
    "guide_enchant already indexed"
# the survival's the seq's next's (the 3's +1's the = 4's)
surv = [d for d in demos if d["category"] == "survival"]
seq = max(d["seq"] for d in surv) + 1
assert seq == 4
entry = {
    "category": "survival",
    "seq": seq,
    "mode": "solo",
    "tags": ["night", "zombie", "bow", "xp", "enchant"],
    "file": "guide_enchant.dmo",
    "length_frames": 12501,
    "title": "打怪附魔",
}
# the sorted's insert's (the file's the current's order's the: the
# category's then's the seq's the stable's)
out = []
inserted = False
for d in demos:
    if not inserted and d["category"] == "survival" and d["seq"] == seq:
        out.append(entry)
        inserted = True
    out.append(d)
if not inserted:
    # the survival's group's the end's the (the seq's order's keep's)
    pos = max(i for i, d in enumerate(out)
              if d["category"] == "survival") + 1
    out.insert(pos, entry)
json.dump({"demos": out}, open(idx, "w"), indent=1,
          ensure_ascii=False)
open(idx, "a").write("\n")
print("index +1: survival seq %d = %s (title %s)" % (seq, entry["file"],
                                                      entry["title"]))
