#!/usr/bin/env python3
"""Build the codebook of the Victor Emmanuel II - Prince Napoleon code (1867-1873)
from the transcribed telegrams, and check it.

Input:  data/groups.tsv     one row per cipher group: frame, pos, code, value, note
        data/telegrams.tsv  one row per telegram
Output: data/dictionary.tsv one row per code: code, value(s), occurrences, frames, status
        stdout              summary, conflicts and homophones

Each value comes from the decipherment written above the groups on the copy
(Archives nationales 400AP/162). A code read twice with different values is a
'conflict': either a misreading by us, a slip by the decipherer, or a real
change of key. Conflicts are listed, never resolved silently.
"""
import csv
import collections
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def norm(v: str) -> str:
    """Normalise a value for comparison (case, apostrophes, accents kept)."""
    return v.strip().lower().replace("’", "'")


def stem(v: str) -> str:
    """Rough stem used only to tell inflection variants from real conflicts."""
    import unicodedata
    v = norm(v)
    if v.endswith("'"):
        v = v[:-1]
    for art in ("l'", "le ", "la "):
        if v.startswith(art):
            v = v[len(art):]
    for art in (" l'",):
        if v.endswith(art):
            v = v[: -len(art)]
    v = "".join(c for c in unicodedata.normalize("NFD", v) if unicodedata.category(c) != "Mn")
    return v.rstrip("s").rstrip("r").rstrip("e")


def close(vals):
    """True if all labels are spelling or inflection variants of one word
    (common prefix of 5+ letters, e.g. 'continuent' / 'continue', 'envoyé' / 'envoie'),
    or one label is the end of the other (e.g. 'rait' / 'ait')."""
    import os
    vals = [stem(v) for v in vals]
    pre = os.path.commonprefix(vals)
    if len(pre) >= 5:
        return True
    vals = sorted(set(vals), key=len)
    return len(vals) == 2 and len(vals[0]) >= 3 and vals[1].endswith(vals[0])


def contained(vals):
    """True if every label is a word-level part of the longest one (e.g. 'pas' / 'pas de')."""
    vals = sorted(vals, key=len)
    longest = vals[-1].replace("'", "' ").split()
    return all(all(w in longest for w in v.replace("'", "' ").split()) for v in vals[:-1])


def load_groups():
    with open(DATA / "groups.tsv", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def build(rows):
    by_code = collections.defaultdict(list)
    for r in rows:
        code = r["code"].strip()
        if not code.isdigit():
            continue
        by_code[int(code)].append(r)
    out = []
    for code in sorted(by_code):
        occ = by_code[code]
        values = collections.Counter(norm(r["value"]) for r in occ)
        uncertain = any("uncertain" in (r.get("note") or "") or r["value"].endswith("?") for r in occ)
        if len(values) > 1 and (len({stem(v) for v in values}) == 1 or contained(list(values)) or close(list(values))):
            status = "variant"  # same word: other inflection, article, or a longer label
        elif len(values) > 1:
            status = "conflict"
        elif len(occ) > 1:
            status = "confirmed"  # same value in two or more places
        else:
            status = "single"
        if uncertain and status != "conflict":
            status += "+uncertain"
        if all("aligned" in (r.get("note") or "") for r in occ):
            status += "+aligned_only"  # no written label anywhere: value inferred from a clear text
        out.append({
            "code": code,
            "value": " | ".join(v for v, _ in values.most_common()),
            "occurrences": len(occ),
            "frames": ",".join(sorted({f'{r["frame"]}:{r["pos"]}' for r in occ})),
            "status": status,
        })
    return out


def homophones(dic):
    by_value = collections.defaultdict(list)
    for d in dic:
        if d["status"] != "conflict" and "?" not in d["value"]:
            by_value[d["value"]].append(d["code"])
    return {v: c for v, c in by_value.items() if len(c) > 1}


def load_keys():
    """frame -> key letter, from telegrams.tsv (A = 1867-1868, B = 1870-1873)."""
    with open(DATA / "telegrams.tsv", encoding="utf-8") as f:
        return {r["frame"]: (r.get("key") or "").strip() for r in csv.DictReader(f, delimiter="\t")}


def main():
    keys = load_keys()
    allrows = load_groups()
    for key in sorted({k for k in keys.values() if k}):
        rows = [r for r in allrows if keys.get(r["frame"]) == key]
        report(key, rows)
    return 0


def report(key, rows):
    dic = build(rows)
    with open(DATA / f"dictionary_{key}.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["code", "value", "occurrences", "frames", "status"], delimiter="\t")
        w.writeheader()
        w.writerows(dic)
    print(f"=== key {key} ===")
    frames = sorted({r["frame"] for r in rows})
    st = collections.Counter(d["status"].split("+")[0] for d in dic)
    print(f"telegrams: {len(frames)}   groups: {len(rows)}   distinct codes: {len(dic)}")
    print(f"codes confirmed (2+ same value): {st['confirmed']}   variants: {st['variant']}   single: {st['single']}   conflicts: {st['conflict']}")
    codes = [d["code"] for d in dic]
    print(f"code range: {min(codes)}-{max(codes)}")
    print("\nconflicts:")
    for d in dic:
        if d["status"] == "conflict":
            print(f"  {d['code']}: {d['value']}  ({d['frames']})")
    print("\nhomophones (several codes, same value):")
    for v, c in sorted(homophones(dic).items()):
        print(f"  {v}: {', '.join(map(str, c))}")
    print()


if __name__ == "__main__":
    sys.exit(main())
