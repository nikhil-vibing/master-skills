#!/usr/bin/env python3
"""
Estimate characters per line (reading measure) for a mobile reading view.
No dependencies. This is an estimate: it assumes an average character width
(including spaces) as a fraction of the font size. Measure the real font for
precision.

Examples:
    python measure_estimate.py --device iphone --size 17 --margin 20
    python measure_estimate.py --width 820 --margin 24 --size 18 --max-column 680
    python measure_estimate.py --all --size 17 --margin 20

Average character width (em) for running English text:
    ~0.50  typical UI sans (SF Pro, Roboto, Inter)       [default]
    ~0.47  typical text serif (New York, Georgia)
    ~0.55  wide or rounded sans

Targets used for the verdict (see references/content-heavy.md):
    phone portrait  ~40-60 cpl
    anywhere        cap around 66-75 cpl
Research on line length is mixed; treat these as ranges, not hard limits.
"""

import argparse

DEVICES = {
    "iphone-se": 375,
    "iphone": 390,
    "iphone-pro-max": 430,
    "android": 412,
    "ipad-portrait": 820,
    "ipad-landscape": 1180,
    "android-tablet": 800,
}


def estimate(width, margin, size, char_em, max_column=None):
    column = width - 2 * margin
    if max_column:
        column = min(column, max_column)
    return column, column / (size * char_em)


def verdict(cpl, width):
    phone = width < 600
    if cpl < 35:
        return "too short: choppy reading; reduce margins or font size, or accept for large text settings"
    if phone and cpl <= 60:
        return "ok for phone (40-60 target)" if cpl >= 40 else "slightly short but typical for phones"
    if cpl <= 75:
        return "ok (within 45-75)"
    return "too long: cap the column with a max width (aim ~66-75 cpl)"


def main():
    ap = argparse.ArgumentParser(description="Estimate characters per line")
    ap.add_argument("--device", choices=sorted(DEVICES), help="preset screen width in pt/dp")
    ap.add_argument("--width", type=float, help="screen width in pt/dp (overrides --device)")
    ap.add_argument("--margin", type=float, default=20, help="side margin in pt/dp (each side)")
    ap.add_argument("--size", type=float, default=17, help="body font size in pt/sp")
    ap.add_argument("--char-em", type=float, default=0.5, help="average char width in em")
    ap.add_argument("--max-column", type=float, help="max text column width in pt/dp")
    ap.add_argument("--all", action="store_true", help="show all device presets")
    args = ap.parse_args()

    if args.all:
        targets = list(DEVICES.items())
    else:
        width = args.width or DEVICES.get(args.device or "iphone")
        targets = [(args.device or "custom", width)]

    print(f"font {args.size}pt, margins {args.margin}pt each, char width {args.char_em}em"
          + (f", max column {args.max_column}pt" if args.max_column else ""))
    print(f"{'device':<16} {'width':>6} {'column':>7} {'~cpl':>6}  verdict")
    for name, width in targets:
        column, cpl = estimate(width, args.margin, args.size, args.char_em, args.max_column)
        print(f"{name:<16} {width:>6.0f} {column:>7.0f} {cpl:>6.0f}  {verdict(cpl, width)}")


if __name__ == "__main__":
    main()
