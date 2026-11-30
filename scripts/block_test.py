#!/usr/bin/env python3
"""Local alphabetical order: for pairs of codes at most `gap` apart, how often is the value of the
lower code alphabetically before the value of the higher code? 0.5 = no order (two-part code),
1.0 = strict alphabetical order (one-part code). A value that falls from near 1 at small gaps
towards 0.5 at large gaps means alphabetical runs (pages or columns) placed in shuffled order."""
import csv, pathlib, sys, unicodedata

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def fold(s):
    s = s.lower().replace("'", "")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def main():
    for path in sorted(DATA.glob("dictionary_*.tsv")):
        rows = [r for r in csv.DictReader(open(path, encoding="utf-8"), delimiter="\t")
                if r["status"] != "conflict" and "?" not in r["value"] and r["value"].strip()]
        d = {int(r["code"]): fold(r["value"].split(" | ")[0]) for r in rows}
        ks = sorted(d)
        print(path.stem)
        for gap in (1, 2, 5, 10, 20, 50, 100, 500):
            pairs = [(a, b) for i, a in enumerate(ks) for b in ks[i + 1:] if b - a <= gap]
            if pairs:
                agree = sum(d[a] <= d[b] for a, b in pairs)
                print(f"  gap <= {gap:3d}: {len(pairs):5d} pairs, in alphabetical order {agree / len(pairs):.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
