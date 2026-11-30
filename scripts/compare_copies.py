#!/usr/bin/env python3
"""Compare an independent second copy of a telegram (groups only) with the transcribed
groups of its labelled copy. Files in data/second_copies/ are named
<frame>_of_<frameA>-<frameB>.txt and hold the groups separated by white space."""
import csv, difflib, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
groups = list(csv.DictReader(open(ROOT / "data" / "groups.tsv", encoding="utf-8"), delimiter="\t"))
for f in sorted((ROOT / "data" / "second_copies").glob("*.txt")):
    m = re.match(r"(\w+)_of_([\w-]+)\.txt", f.name)
    frames = m.group(2).split("-")
    a = [g["code"] for g in groups if g["frame"] in frames]
    b = f.read_text().split()
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    diffs = [op for op in sm.get_opcodes() if op[0] != "equal"]
    print(f"{f.name}: {len(b)} groups vs {len(a)}; {len(diffs)} differences")
    for op in diffs:
        print("  ", op[0], a[op[1]:op[2]], "->", b[op[3]:op[4]])
