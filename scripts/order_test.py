#!/usr/bin/env python3
"""Is the code one-part (codes in alphabetical order of the plaintext) or two-part (shuffled)?

For each key, take the codes with one value (no conflict), sort them by code, and measure the
rank correlation (Spearman) between code and the alphabetical rank of the value. A one-part code
gives a correlation near 1; a two-part (randomised) code gives a correlation near 0. A permutation
control (10,000 shuffles, seed 1867) gives the spread expected by chance.
"""
import csv
import pathlib
import random
import sys
import unicodedata

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def fold(s):
    s = s.lower().replace("'", "")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0] * len(xs)
    for k, i in enumerate(order):
        r[i] = k
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den


def main():
    rng = random.Random(1867)
    for path in sorted(DATA.glob("dictionary_*.tsv")):
        rows = [r for r in csv.DictReader(open(path, encoding="utf-8"), delimiter="\t")
                if r["status"] != "conflict" and "?" not in r["value"] and r["value"].strip()]
        codes = [int(r["code"]) for r in rows]
        vals = [fold(r["value"].split(" | ")[0]) for r in rows]
        rho = spearman(codes, vals)
        null = []
        for _ in range(10000):
            v = vals[:]
            rng.shuffle(v)
            null.append(spearman(codes, v))
        null.sort()
        lo, hi = null[250], null[9749]
        print(f"{path.stem}: n={len(rows)}  Spearman rho={rho:+.3f}  "
              f"shuffled 95% range [{lo:+.3f}, {hi:+.3f}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
