#!/usr/bin/env python3
"""
check.py: word-count band and 2026-filter lint for the moving-letter skill.

Usage:
    python check.py --original original.txt
    python check.py --original original.txt --rewrite rewrite.txt
    python check.py --rewrite rewrite.txt --target 250

A "word" is a whitespace-separated token containing at least one letter or
digit in any script (so Devanagari and Hinglish count; emoji and lone dashes
don't). Bracketed placeholders count as words.
"""

import argparse
import re
import sys
from pathlib import Path

# Phrases that read as AI, corporate or hype to 2026 tech readers.
FILTER = {
    "linkedin-bro": [
        "here's the thing", "here is the thing", "let that sink in", "read that again",
        "agree?", "thoughts?", "hot take", "unpopular opinion", "a thread",
    ],
    "hype": [
        "revolutionary", "revolutionize", "game-changer", "game changer", "game-changing",
        "10x", "unlock", "supercharge", "next-level", "next level", "disrupt",
        "insane", "cutting-edge", "cutting edge", "seamless", "seamlessly",
        "empower", "leverage", "leverages", "leveraging", "world-class", "best-in-class",
    ],
    "ai-tell": [
        "delve", "tapestry", "landscape", "realm", "testament to", "navigate the",
        "navigating the", "in today's fast-paced world", "in today's world",
        "fast-paced world", "it's not just", "it is not just", "journey",
        "in the ever-evolving", "ever-evolving", "embark", "elevate", "foster",
        "harness", "paradigm", "synergy",
    ],
    "fake-humility": [
        "humbled", "blessed", "thrilled to announce", "excited to announce",
        "excited to share", "thrilled to share", "proud to announce",
    ],
    "fear-selling": [
        "already behind", "adapt or die", "left behind", "before it's too late",
        "don't get left",
    ],
    "intimacy-overclaim": [
        "we are a family", "we're a family", "like a family", "our family",
    ],
}

WORD_RE = re.compile(r"\w", re.UNICODE)
PLACEHOLDER_RE = re.compile(r"\[[^\]]{2,}\]")
SENT_SPLIT_RE = re.compile(r"(?<=[.!?…])\s+")


def count_words(text: str) -> int:
    return sum(1 for tok in text.split() if WORD_RE.search(tok))


def band(n: int, pct: float):
    return round(n * (1 - pct)), round(n * (1 + pct))


def paragraphs(text: str):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def sentences(par: str):
    return [s for s in SENT_SPLIT_RE.split(par.replace("\n", " ")) if WORD_RE.search(s)]


def filter_hits(text: str):
    low = text.lower().replace("\u2019", "'")
    hits = []
    for cat, phrases in FILTER.items():
        for p in phrases:
            if p.endswith("?"):
                found = p in low
            else:
                found = re.search(r"(?<![\w-])" + re.escape(p) + r"(?![\w-])", low) is not None
            if found:
                hits.append((cat, p))
    return hits


def report_text(label: str, text: str):
    n = count_words(text)
    pars = paragraphs(text)
    sent_counts = [len(sentences(p)) for p in pars]
    all_sents = [s for p in pars for s in sentences(p)]
    avg_sent = (sum(count_words(s) for s in all_sents) / len(all_sents)) if all_sents else 0
    em = text.count("\u2014") + text.count(" -- ")
    em_per_150 = em / max(n, 1) * 150
    emoji = len(re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", text))
    hashtags = len(re.findall(r"(?<!\w)#\w+", text))
    print(f"[{label}] words: {n}")
    print(f"  paragraphs: {len(pars)} | one-sentence paragraphs: {sum(1 for c in sent_counts if c == 1)}"
          f" | longest paragraph: {max(sent_counts) if sent_counts else 0} sentences")
    print(f"  avg sentence length: {avg_sent:.1f} words | em dashes: {em} ({em_per_150:.1f} per 150 words)"
          f" | emoji: {emoji} | hashtags: {hashtags}")
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--original", help="path to the original text")
    ap.add_argument("--rewrite", help="path to the rewritten text")
    ap.add_argument("--target", type=int, help="target word count if no original file")
    args = ap.parse_args()

    if not args.original and not args.rewrite:
        ap.error("give --original and/or --rewrite")

    target = args.target
    if args.original:
        orig = Path(args.original).read_text(encoding="utf-8")
        target = report_text("original", orig)
        lo5, hi5 = band(target, 0.05)
        lo10, hi10 = band(target, 0.10)
        print(f"  target band: ideal {lo5}-{hi5} words (±5%), allowed {lo10}-{hi10} words (±10%)")

    if not args.rewrite:
        return 0

    rew = Path(args.rewrite).read_text(encoding="utf-8")
    print()
    m = report_text("rewrite", rew)
    ok = True

    if target:
        delta = (m - target) / target * 100
        if abs(delta) <= 5:
            status = "PASS (within ±5%)"
        elif abs(delta) <= 10:
            status = "PASS (within ±10%, outside ideal ±5%)"
        else:
            status = "FAIL (outside ±10%)"
            ok = False
        print(f"  length: {target} -> {m} ({delta:+.1f}%) {status}")

    em = rew.count("\u2014") + rew.count(" -- ")
    if em / max(m, 1) * 150 > 1.0 and em > 1:
        print("  WARN: em-dash density above ~1 per 150 words; prefer full stops")

    hits = filter_hits(rew)
    if hits:
        ok = False
        print("  FILTER HITS (replace or cut):")
        for cat, p in hits:
            print(f"    - [{cat}] {p}")
    else:
        print("  filter: clean")

    ph = PLACEHOLDER_RE.findall(rew)
    if ph:
        print(f"  placeholders to list in notes ({len(ph)}):")
        for p in ph:
            print(f"    - {p}")

    print()
    print("RESULT:", "OK" if ok else "FIX NEEDED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
