#!/usr/bin/env python3
"""
lint_soul.py — check a soul.md core against the rules that make context files work.

Usage:  python3 lint_soul.py path/to/soul.md

Catches the failure modes that make a context file useless:
  - too long (degrades instruction-following across the WHOLE file)
  - vague adjectives a model cannot act on
  - hedged instructions the model will quietly ignore
  - missing load-bearing sections
  - unfilled template placeholders
  - a NEVER list that's too thin to subtract from model defaults
"""

import re
import sys
from pathlib import Path

MAX_LINES = 200
SOFT_LINES = 150

# Words that feel like direction but instruct nothing. A model fills the gap
# with its training-data average — which is exactly the generic output we're escaping.
VAGUE = [
    "clean", "modern", "sleek", "premium", "elegant", "beautiful", "polished",
    "intuitive", "seamless", "robust", "dynamic", "engaging", "cutting-edge",
    "innovative", "user-friendly", "best-in-class", "world-class", "delightful",
    "aesthetic", "professional-looking", "nice", "good-looking", "well-designed",
]

# Hedges: the model reads these as optional.
HEDGE = [
    "try to", "consider", "maybe", "perhaps", "if possible", "where appropriate",
    "as needed", "generally", "usually", "ideally", "it would be nice",
    "be careful", "pay attention to", "keep in mind", "be mindful",
]

REQUIRED = {
    "purpose": r"^#{1,3}\s*purpose",
    "register": r"^#{1,3}\s*register",
    "subject / audience": r"^#{1,3}\s*(subject|audience)",
    "aesthetic direction": r"^#{1,3}\s*aesthetic",
    "hard bans": r"^#{1,3}\s*(hard bans|bans|never)",
    "definition of done": r"^#{1,3}\s*definition of done",
}

PLACEHOLDER = re.compile(r"\[(?:project name|value|family|name|x|\.\.\.|"
                         r"concrete, checkable|banned typefaces|one sentence)[^\]]*\]", re.I)


def strip_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: lint_soul.py path/to/soul.md")
        return 2

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"not found: {path}")
        return 2

    raw = path.read_text(encoding="utf-8")
    body = strip_comments(raw)
    lines = body.splitlines()
    lower = body.lower()

    errors, warnings, notes = [], [], []

    # --- length -------------------------------------------------------------
    n = len([l for l in lines if l.strip()])
    if n > MAX_LINES:
        errors.append(
            f"{n} non-empty lines (max {MAX_LINES}). Every extra line degrades adherence to "
            f"the lines that matter — uniformly, not just for the new ones. Move detail into "
            f".soul/ modules."
        )
    elif n > SOFT_LINES:
        warnings.append(f"{n} lines — approaching the {MAX_LINES} ceiling. Start splitting.")
    else:
        notes.append(f"{n} lines — within budget.")

    # --- required sections --------------------------------------------------
    for label, pattern in REQUIRED.items():
        if not re.search(pattern, body, re.I | re.M):
            errors.append(f"missing section: {label}")

    # --- vague adjectives / hedges -----------------------------------------
    # Scan only prose lines. Headings and @pointer lines are structure, not instruction —
    # flagging "## Aesthetic Direction" would be noise, and a linter that cries wolf gets ignored.
    hits, hedges = [], []
    for i, line in enumerate(lines, start=1):
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("`@") or "@.soul/" in s:
            continue
        low = s.lower()
        for w in VAGUE:
            if re.search(rf"\b{re.escape(w)}\b", low):
                hits.append((i, w, s))
        for h in HEDGE:
            if re.search(rf"\b{re.escape(h)}\b", low):
                hedges.append((i, h))

    if hits:
        warnings.append(
            "vague adjectives — a model cannot act on these and will substitute its default:"
        )
        for ln, w, s in hits[:12]:
            warnings.append(f"    line {ln}: “{w}” → replace with a value, a reference, or a ban")
        if len(hits) > 12:
            warnings.append(f"    ... and {len(hits) - 12} more")

    if hedges:
        warnings.append("hedged instructions — the model reads these as optional:")
        for ln, h in hedges[:8]:
            warnings.append(f"    line {ln}: “{h}” → make it imperative, or cut it")

    # --- bans ---------------------------------------------------------------
    bans = len(re.findall(r"^\s*[-*]\s*(?:\*\*)?never\b", body, re.I | re.M))
    if bans == 0:
        errors.append(
            "no NEVER lines. Prohibitions are the most reliable lever you have — positive "
            "instructions compete with the entire training distribution; bans subtract from it."
        )
    elif bans < 4:
        warnings.append(f"only {bans} NEVER lines. Aim for 5–10 in the core.")
    else:
        notes.append(f"{bans} hard bans.")

    # --- risk ---------------------------------------------------------------
    if not re.search(r"the one risk|one risk:", lower):
        warnings.append(
            "no stated 'one risk'. Without it the agent defaults to safe — and safe is generic."
        )

    # --- assumptions --------------------------------------------------------
    assumed = len(re.findall(r"\[assumed\]", lower))
    if assumed:
        notes.append(f"{assumed} [ASSUMED] line(s) — surface these to the user for confirmation.")

    # --- placeholders -------------------------------------------------------
    left = PLACEHOLDER.findall(body)
    if left:
        errors.append(f"{len(left)} unfilled template placeholder(s), e.g. {left[0]!r}")

    # --- meta rule ----------------------------------------------------------
    if "flag it" not in lower:
        warnings.append(
            "missing the meta-rule ('if anything contradicts or isn't covered, flag it') — "
            "this is what turns the agent into a maintainer of its own context."
        )

    # --- report -------------------------------------------------------------
    print(f"\n  soul lint — {path.name}\n")
    for e in errors:
        print(f"  FAIL  {e}")
    for w in warnings:
        print(f"  WARN  {w}" if not w.startswith("    ") else f"  {w}")
    for note in notes:
        print(f"  ok    {note}")

    print()
    if errors:
        print(f"  {len(errors)} error(s), {len([w for w in warnings if not w.startswith('    ')])} warning(s)\n")
        return 1
    print(f"  passes. {len([w for w in warnings if not w.startswith('    ')])} warning(s) to consider.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
