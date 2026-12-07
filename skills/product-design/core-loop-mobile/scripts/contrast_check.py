#!/usr/bin/env python3
"""
WCAG contrast checker for mobile color tokens. No dependencies.

Single pair:
    python contrast_check.py "#6E6E73" "#FFFFFF" --role text

Token file (checks every pair in every mode):
    python contrast_check.py --tokens tokens.json

Token file format (either form works):

  Form A, named tokens per mode plus pairs to check in each mode:
    {
      "modes": {
        "light": {"surface": "#FFFFFF", "label-primary": "#1C1C1E", "accent": "#0A7C66"},
        "dark":  {"surface": "#000000", "label-primary": "#F2F2F7", "accent": "#3FD1AE"}
      },
      "pairs": [
        ["label-primary", "surface", "text"],
        ["accent", "surface", "ui"]
      ]
    }

  Form B, explicit pairs:
    {"pairs": [{"name": "meta on card", "fg": "#8E8E93", "bg": "#FFFFFF", "role": "text"}]}

Roles and required ratios (WCAG 2.x):
    text  4.5:1   normal body/UI text (SC 1.4.3)
    large 3.0:1   large text: 18pt/24px regular or 14pt/~19px bold (SC 1.4.3)
    ui    3.0:1   controls, focus indicators, meaningful icons and graphics (SC 1.4.11)
    aaa   7.0:1   enhanced text contrast (SC 1.4.6)

Hex colors may be #RGB, #RRGGBB or #RRGGBBAA. A translucent foreground is
composited over the background before measuring. The background must be opaque.

Exit code is 1 if any pair fails, so it can gate a CI step.
"""

import argparse
import json
import sys

REQUIRED = {"text": 4.5, "large": 3.0, "ui": 3.0, "aaa": 7.0}


def parse_hex(value):
    h = value.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h) + "ff"
    elif len(h) == 6:
        h += "ff"
    elif len(h) != 8:
        raise ValueError(f"Not a hex color: {value}")
    r, g, b, a = (int(h[i:i + 2], 16) for i in (0, 2, 4, 6))
    return r, g, b, a / 255


def composite(fg, bg):
    r1, g1, b1, a = fg
    r2, g2, b2, _ = bg
    return (r1 * a + r2 * (1 - a), g1 * a + g2 * (1 - a), b1 * a + b2 * (1 - a), 1.0)


def luminance(rgb):
    def channel(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = rgb[:3]
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def ratio(fg_hex, bg_hex):
    bg = parse_hex(bg_hex)
    if bg[3] < 1:
        raise ValueError(f"Background must be opaque: {bg_hex}")
    fg = parse_hex(fg_hex)
    if fg[3] < 1:
        fg = composite(fg, bg)
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def rows_from_tokens(data):
    rows = []
    if "modes" in data:
        for mode, tokens in data["modes"].items():
            for pair in data.get("pairs", []):
                fg_name, bg_name = pair[0], pair[1]
                role = pair[2] if len(pair) > 2 else "text"
                if fg_name not in tokens or bg_name not in tokens:
                    rows.append((f"{fg_name} on {bg_name}", mode, None, None, role,
                                 "missing token"))
                    continue
                rows.append((f"{fg_name} on {bg_name}", mode, tokens[fg_name],
                             tokens[bg_name], role, None))
    else:
        for p in data.get("pairs", []):
            rows.append((p.get("name", f"{p['fg']} on {p['bg']}"), p.get("mode", "-"),
                         p["fg"], p["bg"], p.get("role", "text"), None))
    return rows


def main():
    ap = argparse.ArgumentParser(description="WCAG contrast checker")
    ap.add_argument("fg", nargs="?", help="foreground hex")
    ap.add_argument("bg", nargs="?", help="background hex")
    ap.add_argument("--role", default="text", choices=sorted(REQUIRED))
    ap.add_argument("--tokens", help="path to a token JSON file")
    args = ap.parse_args()

    if args.tokens:
        with open(args.tokens) as f:
            rows = rows_from_tokens(json.load(f))
    elif args.fg and args.bg:
        rows = [(f"{args.fg} on {args.bg}", "-", args.fg, args.bg, args.role, None)]
    else:
        ap.print_help()
        sys.exit(2)

    failures = 0
    header = f"{'pair':<34} {'mode':<6} {'fg':<10} {'bg':<10} {'ratio':>8} {'need':>6}  result"
    print(header)
    print("-" * len(header))
    for name, mode, fg, bg, role, err in rows:
        if err:
            failures += 1
            print(f"{name:<34} {mode:<6} {'':<10} {'':<10} {'':>8} {'':>6}  ERROR: {err}")
            continue
        try:
            r = ratio(fg, bg)
        except ValueError as e:
            failures += 1
            print(f"{name:<34} {mode:<6} {fg:<10} {bg:<10} {'':>8} {'':>6}  ERROR: {e}")
            continue
        need = REQUIRED[role]
        ok = r >= need
        failures += 0 if ok else 1
        print(f"{name:<34} {mode:<6} {fg:<10} {bg:<10} {f'{r:.2f}:1':>8} {f'{need}:1':>6}  "
              f"{'PASS' if ok else 'FAIL'} ({role})")

    print()
    print("All pairs pass." if failures == 0 else f"{failures} pair(s) fail or errored.")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
