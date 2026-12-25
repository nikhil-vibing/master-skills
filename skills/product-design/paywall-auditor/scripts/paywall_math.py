#!/usr/bin/env python3
"""Deterministic arithmetic for paywall audits.

Two subcommands:

  savings  Convert plan prices to true weekly / monthly / yearly equivalents,
           compute the real saving between every pair of plans, and check a
           claimed "Save X%" badge.

  score    Turn the eight 0-4 dimension scores into a weighted /100 total,
           a band, and a gate status from blocker / warning counts.

Examples:
  python paywall_math.py savings --plans weekly=14.99 monthly=39.99 annual=99.99 \
      --claimed 40 --claim-pair monthly:weekly
  python paywall_math.py score --scores value=3 price=1 plans=2 risk=1 focus=3 \
      proof=2 cta=2 craft=3 --blockers 2 --warnings 1
"""
from __future__ import annotations

import argparse
import sys

# Length of each billing period in days. A year is 365 days, so a month is
# 365/12 (about 30.42 days, 4.345 weeks). Paywalls that divide a monthly price
# by 4 to show a "per week" figure understate the weekly cost by about 8%.
PERIOD_DAYS = {
    "weekly": 7.0,
    "week": 7.0,
    "monthly": 365.0 / 12,
    "month": 365.0 / 12,
    "quarterly": 365.0 / 4,
    "quarter": 365.0 / 4,
    "3month": 365.0 / 4,
    "halfyearly": 365.0 / 2,
    "6month": 365.0 / 2,
    "annual": 365.0,
    "yearly": 365.0,
    "year": 365.0,
}

WEIGHTS = {
    "value": 20,
    "price": 15,
    "plans": 10,
    "risk": 15,
    "focus": 15,
    "proof": 10,
    "cta": 5,
    "craft": 10,
}

LABELS = {
    "value": "Value clarity",
    "price": "Price clarity",
    "plans": "Plan architecture",
    "risk": "Risk reversal",
    "focus": "Focus and hierarchy",
    "proof": "Proof and trust",
    "cta": "CTA and terms",
    "craft": "Craft and accessibility",
}

BANDS = [
    (85, "Strong: ship it and test structure, not styling"),
    (70, "Solid: a few clear fixes"),
    (55, "Leaking: comprehension or structure problems are costing conversions"),
    (40, "Weak: rework before spending on acquisition"),
    (0, "Broken: start again from the baseline layout"),
]


def parse_pairs(items: list[str], what: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for item in items:
        if "=" not in item:
            sys.exit(f"error: expected {what} as name=value, got '{item}'")
        key, value = item.split("=", 1)
        out[key.strip().lower()] = value.strip()
    return out


def cmd_savings(args: argparse.Namespace) -> None:
    raw = parse_pairs(args.plans, "plan")
    plans: dict[str, tuple[float, float]] = {}
    for name, value in raw.items():
        if name not in PERIOD_DAYS:
            known = ", ".join(sorted(set(PERIOD_DAYS)))
            sys.exit(f"error: unknown period '{name}'. Use one of: {known}")
        try:
            price = float(value)
        except ValueError:
            sys.exit(f"error: price for '{name}' is not a number: '{value}'")
        if price <= 0:
            sys.exit(f"error: price for '{name}' must be positive")
        plans[name] = (price, PERIOD_DAYS[name])

    if not plans:
        sys.exit("error: give at least one plan, e.g. --plans monthly=9.99 annual=59.99")

    print("True equivalents (365-day year; a month is 4.345 weeks)")
    print(f"{'plan':<12}{'billed':>10}{'per week':>11}{'per month':>11}{'per year':>11}")
    per_day: dict[str, float] = {}
    for name, (price, days) in plans.items():
        d = price / days
        per_day[name] = d
        print(
            f"{name:<12}{price:>10.2f}{d * 7:>11.2f}{d * 365 / 12:>11.2f}{d * 365:>11.2f}"
        )

    names = list(plans)
    if len(names) > 1:
        print("\nReal saving of the cheaper-per-day plan against the dearer one")
        for i, a in enumerate(names):
            for b in names[i + 1 :]:
                cheap, dear = (a, b) if per_day[a] < per_day[b] else (b, a)
                saving = (1 - per_day[cheap] / per_day[dear]) * 100
                print(f"  {cheap} vs {dear}: {saving:.1f}% cheaper per day")

    if args.claimed is not None:
        if not args.claim_pair:
            if len(names) != 2:
                sys.exit(
                    "error: with --claimed and more than two plans, say which pair the "
                    "badge compares, e.g. --claim-pair annual:monthly"
                )
            a, b = names
        else:
            try:
                a, b = (p.strip().lower() for p in args.claim_pair.split(":", 1))
            except ValueError:
                sys.exit("error: --claim-pair must look like annual:monthly")
            for p in (a, b):
                if p not in per_day:
                    sys.exit(f"error: --claim-pair names '{p}', which is not in --plans")
        cheap, dear = (a, b) if per_day[a] < per_day[b] else (b, a)
        real = (1 - per_day[cheap] / per_day[dear]) * 100
        gap = args.claimed - real
        print(f"\nClaim check: badge says {args.claimed:g}%, real saving is {real:.1f}%")
        if gap > 5:
            print("  OVERSTATED by more than 5 points: treat as a compliance blocker.")
        elif gap > 1:
            print("  Overstated by more than 1 point: warning, round down instead of up.")
        elif gap < -5:
            print("  Understated: the badge could honestly claim more.")
        else:
            print("  Holds (within 1 point).")

    print(
        "\nReminder: a saving is only meaningful if both plans give the same access "
        "and the dearer price is one people are really charged."
    )


def cmd_score(args: argparse.Namespace) -> None:
    raw = parse_pairs(args.scores, "score")
    unknown = set(raw) - set(WEIGHTS)
    if unknown:
        sys.exit(
            f"error: unknown dimension(s) {sorted(unknown)}. Use: {', '.join(WEIGHTS)}"
        )
    missing = set(WEIGHTS) - set(raw)
    if missing:
        sys.exit(
            f"error: missing dimension(s) {sorted(missing)}. Score each 0-4 or 'na'."
        )

    earned = 0.0
    available = 0.0
    rows = []
    for key, weight in WEIGHTS.items():
        value = raw[key]
        if value in ("na", "n/a"):
            rows.append((LABELS[key], weight, "n/a", "not assessed"))
            continue
        try:
            s = float(value)
        except ValueError:
            sys.exit(f"error: score for '{key}' must be 0-4 or 'na', got '{value}'")
        if not 0 <= s <= 4:
            sys.exit(f"error: score for '{key}' must be between 0 and 4")
        points = weight * s / 4
        earned += points
        available += weight
        rows.append((LABELS[key], weight, f"{s:g}/4", f"{points:.1f}"))

    if available == 0:
        sys.exit("error: every dimension is 'na'; nothing to score")

    total = round(earned / available * 100)
    band = next(text for floor, text in BANDS if total >= floor)

    print(f"{'dimension':<26}{'weight':>7}{'score':>8}{'points':>14}")
    for label, weight, score, points in rows:
        print(f"{label:<26}{weight:>7}{score:>8}{points:>14}")
    print(f"\nScore: {total}/100")
    if available < 100:
        print(f"  (rescaled over the {available:g} weight points that were assessed)")
    print(f"Band:  {band}")

    if args.blockers > 0:
        gate = f"BLOCKED: {args.blockers} blocker(s). Fix before shipping; the score does not apply until they are gone."
    elif args.warnings > 0:
        gate = f"AT RISK: {args.warnings} warning(s), no blockers."
    else:
        gate = "CLEAR: no blockers or warnings found on this screen."
    print(f"Gate:  {gate}")

    assessed = [(LABELS[k], float(raw[k]), WEIGHTS[k]) for k in WEIGHTS if raw[k] not in ("na", "n/a")]
    # Points lost = how much a dimension pulls the total down. Largest first.
    losses = sorted(assessed, key=lambda r: r[2] * (4 - r[1]) / 4, reverse=True)
    top = [f"{name} (-{w * (4 - s) / 4 / available * 100:.0f})" for name, s, w in losses[:3] if s < 4]
    if top:
        print("Biggest point losses: " + ", ".join(top))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p_sav = sub.add_parser("savings", help="price equivalents and savings-claim check")
    p_sav.add_argument("--plans", nargs="+", required=True, metavar="PERIOD=PRICE",
                       help="e.g. weekly=6.99 monthly=11.99 annual=39.99")
    p_sav.add_argument("--claimed", type=float, help="the Save X%% figure shown on the paywall")
    p_sav.add_argument("--claim-pair", metavar="A:B", help="which two plans the badge compares")
    p_sav.set_defaults(func=cmd_savings)

    p_sc = sub.add_parser("score", help="weighted /100 score and gate status")
    p_sc.add_argument("--scores", nargs="+", required=True, metavar="DIM=0-4",
                      help="value price plans risk focus proof cta craft, each 0-4 or na")
    p_sc.add_argument("--blockers", type=int, default=0)
    p_sc.add_argument("--warnings", type=int, default=0)
    p_sc.set_defaults(func=cmd_score)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
