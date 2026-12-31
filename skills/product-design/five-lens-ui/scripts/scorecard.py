#!/usr/bin/env python3
"""
scorecard.py - turn rubric scores into a weighted scorecard and verdict. Standard library only.

  python scorecard.py scores.json
  python scorecard.py scores.json --json

scores.json:
  {"screen": "Home",
   "scores": {"H1": 1, "H2": 0, "T3": null, ...},      0, 1, 2, or null for "not observable"
   "notes":  {"H2": "Three filled buttons"},           optional
   "before": {"H1": 0, ...}}                           optional, adds a before column

Checks you leave out are treated as null and listed, so nothing is skipped silently.
"""
import argparse
import json
import sys

LENSES = [("H", "Hierarchy", 30), ("S", "Spacing", 20), ("T", "Type", 20),
          ("L", "Light and elevation", 15), ("G", "Glass and layering", 15)]
BLOCKERS = ["H1", "H5", "S2", "T3", "G1", "G2"]
NAMES = {
    "H1": "Right element read first", "H2": "One filled primary action", "H3": "Three levels of emphasis",
    "H4": "Content outranks chrome", "H5": "Contrast",
    "S1": "Values on the 4/8 scale", "S2": "Touch targets", "S3": "Space shows grouping",
    "S4": "Edges line up", "S5": "Layout adapts",
    "T1": "4 sizes or fewer", "T2": "Text mapped to roles", "T3": "Text scales",
    "T4": "Weights and minimum size", "T5": "Levels visibly different",
    "L1": "One light source", "L2": "Few levels with meaning", "L3": "Dark mode lifts by tone",
    "L4": "Glow and gradients earned", "L5": "One separator per surface",
    "G1": "Glass only on floating layer", "G2": "Readable over worst content", "G3": "Platform material used properly",
    "G4": "Solid fallback", "G5": "Platform fit and smoothness",
}


def check(scores, label):
    bad = [k for k in scores if k not in NAMES]
    if bad:
        sys.exit(f"Unknown check id in {label}: {', '.join(bad)}")
    for k, v in scores.items():
        if v is not None and (isinstance(v, bool) or v not in (0, 1, 2)):
            sys.exit(f"{label}.{k} must be 0, 1, 2 or null, got {v!r}")


def score(scores):
    lenses, got, weight = {}, 0.0, 0
    for key, _, w in LENSES:
        vals = [scores.get(f"{key}{i}") for i in range(1, 6)]
        vals = [v for v in vals if v is not None]
        if not vals:
            lenses[key] = None
            continue
        pct = 100 * sum(vals) / (2 * len(vals))
        lenses[key] = pct
        got += pct * w
        weight += w
    total = got / weight if weight else None
    return lenses, total, [b for b in BLOCKERS if scores.get(b) == 0]


def verdict(total, failed):
    if total is None:
        return "Nothing could be scored"
    if failed:
        return "Not ready to ship: blocker failed (" + ", ".join(f"{b} {NAMES[b]}" for b in failed) + ")"
    if total >= 85:
        return "Ready, once the device tests are done"
    if total >= 70:
        return "Good base, fix the top items"
    if total >= 50:
        return "Redesign the weakest lenses"
    return "Start again from hierarchy"


def pct(v):
    return "not observable" if v is None else f"{v:.0f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    with open(a.file, encoding="utf-8") as f:
        data = json.load(f)
    now, before, notes = data.get("scores", {}), data.get("before"), data.get("notes", {})
    check(now, "scores")
    lenses, total, failed = score(now)
    b = None
    if before:
        check(before, "before")
        b = score(before)
    if a.json:
        print(json.dumps({"lenses": lenses, "total": total, "failed_blockers": failed, "verdict": verdict(total, failed),
                          "before": None if not b else {"lenses": b[0], "total": b[1], "failed_blockers": b[2]}}, indent=2))
        return
    print(f"# Scorecard: {data.get('screen', 'Screen')}\n")
    if b:
        print("| Lens | Weight | Before | After |\n|---|---|---|---|")
        for k, n, w in LENSES:
            print(f"| {n} | {w} | {pct(b[0][k])} | {pct(lenses[k])} |")
        print(f"| **Total** | 100 | **{pct(b[1])}** | **{pct(total)}** |")
    else:
        print("| Lens | Weight | Score |\n|---|---|---|")
        for k, n, w in LENSES:
            print(f"| {n} | {w} | {pct(lenses[k])} |")
        print(f"| **Total** | 100 | **{pct(total)}** |")
    print(f"\n**Verdict:** {verdict(total, failed)}\n")
    low = [k for k in NAMES if now.get(k) in (0, 1)]
    if low:
        print("| Check | Score | Note |\n|---|---|---|")
        for k in sorted(low, key=lambda k: (k not in failed, now[k])):
            star = " ★" if k in BLOCKERS else ""
            print(f"| {k}{star} {NAMES[k]} | {now[k]}/2 | {notes.get(k, '')} |")
    unseen = [k for k in NAMES if now.get(k) is None]
    if unseen:
        print("\nNot observable or not applicable: " + ", ".join(f"{k} {NAMES[k]}" for k in unseen))


if __name__ == "__main__":
    main()
