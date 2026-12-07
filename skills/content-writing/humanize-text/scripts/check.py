#!/usr/bin/env python3
"""
humanize-text checker.

Compares an original text with a rewrite and flags:
  - word-count drift (default tolerance +/-10%)
  - AI vocabulary, stock phrases and sentence patterns
  - leftover decoration (bold, headings, emoji, bold-label bullets)
  - flat rhythm (sentences of near-identical length)
  - facts that went missing (numbers, quotes, links) or numbers that appeared from nowhere

Usage:
  python check.py original.txt rewrite.txt [--tolerance 10]
  python check.py text.txt                  # diagnose a single text

The check is advisory. A clean report does not prove the text reads as human,
and a flag is a prompt to look, not an automatic error.
"""

import re
import sys
import statistics
import argparse

# ---------------------------------------------------------------------------
# Pattern lists. Last reviewed: October 2026.
# Word lists go stale as models change (see references/tells.md), so treat the
# structural patterns as more durable than the vocabulary.
# ---------------------------------------------------------------------------

AI_WORDS = [
    # classic 2023-2025 markers
    "delve", "delves", "delving", "delved",
    "tapestry", "testament", "pivotal", "intricate", "intricacies",
    "meticulous", "meticulously", "underscore", "underscores", "underscored", "underscoring",
    "realm", "foster", "fosters", "fostering", "seamless", "seamlessly",
    "robust", "holistic", "multifaceted", "embark", "embarking",
    "elevate", "elevates", "elevating", "unlock", "unlocks", "unlocking",
    "showcase", "showcases", "showcasing", "boasts", "nestled",
    "vibrant", "bustling", "enhance", "enhances", "enhancing",
    "leverage", "leverages", "leveraging", "utilize", "utilizes", "utilizing",
    "paramount", "invaluable", "noteworthy", "commendable", "transformative",
    "game-changer", "game-changing", "groundbreaking", "cutting-edge",
    "synergy", "synergies", "paradigm", "ever-evolving", "ever-changing",
    "navigating", "navigate", "landscape", "crucial", "vital",
    "empower", "empowers", "empowering", "streamline", "streamlines",
    "harness", "harnessing", "resonate", "resonates", "garner", "garnered",
    "bolster", "bolstered", "spearheaded", "endeavor", "endeavour",
    # newer, plainer markers seen in 2025-2026 model output
    "reframes", "reframe", "collapses", "persists",
]

AI_PHRASES = [
    r"in today'?s ([\w-]+ ){1,3}(world|age|landscape|era|market|economy)",
    r"in (an|this) (era|age) of",
    r"it'?s (important|worth|crucial) (to note|noting|to remember|mentioning)",
    r"at the end of the day",
    r"plays? an? (crucial|pivotal|vital|key|significant|important) role",
    r"(serves|stands|acts) as an? ",
    r"a testament to",
    r"rich (cultural )?(heritage|history|tapestry)",
    r"the (ever[- ])?(evolving|changing) (world|landscape)",
    r"(when|whether) it comes to",
    r"(dive|delve) (deep(er)?|into)",
    r"let'?s (dive|break (it|this) down|explore|unpack)",
    r"here'?s the (thing|kicker|catch)",
    r"(the|a) (real )?game[- ]changer",
    r"(navigate|navigating) the (complexities|challenges|landscape)",
    r"key takeaways?",
    r"in (conclusion|summary)",
    r"to (sum|wrap) (it )?up",
    r"all in all",
    r"(i )?hope this helps",
    r"great question",
    r"let me know (if|in the comments|your thoughts|below)",
    r"(what'?s|what is) your (experience|take|favou?rite)",
    r"drop (a|your) .{0,20}(comment|thoughts) below",
    r"watch (your|it|them) .{0,30}(soar|grow|thrive|skyrocket)",
    r"the bottom line",
    r"(firsthand|first-hand) how",
    r"feel free to",
    r"happy to help",
    r"as an ai",
    r"as of my (last|knowledge)",
    r"(certainly|absolutely|of course)!",
    r"whether you'?re an? .{1,40} or an? ",
    r"(unlock|unleash)[^.!?\n]{0,30}(power|potential)",
    r"take (it|your .{1,20}) to the next level",
    r"(more|now) than ever( before)?",
    r"a (deep|closer) dive",
    r"(it'?s|this is) (no secret|no surprise)",
]

STRUCTURES = {
    "not just / not only contrast": r"(\bnot|n't) (just|only|merely|simply)\b",
    "\"it's not X, it's Y\" flip": r"(\bnot|n't) (just |only |merely )?(about )?[^.!?\n]{1,60}[,;:\u2014\u2013-]+\s*(it'?s|this is|that'?s|they'?re|we'?re|but)\b",
    "\"not X. It's Y.\" flip across sentences": r"(\bnot|n't) (just |only |merely )?(about )?[^.!?\n]{1,60}\.\s+(It'?s|This is|That'?s|They'?re|We'?re)\b",
    "\"No X. No Y. Just Z.\" run": r"(^|[.!?]\s+)No [^.!?\n]{1,40}[.!?]\s+No [^.!?\n]{1,40}[.!?]",
    "question-then-reveal (\"The result? ...\")": r"(^|[.!?]\s+|\n)(the |and the |but the )?\w+( \w+){0,2}\?\s+[A-Z]",
    "stock sentence-opening transition": r"(^|[.!?]\s+|\n)(Moreover|Furthermore|Additionally|Notably|Importantly|Crucially|Ultimately|Consequently|In addition|That said|In essence),",
    "summary ending marker": r"(^|[.!?]\s+|\n)(Overall|In conclusion|In summary|To sum up|In short|Ultimately|All in all)\b",
    "hedge stack": r"\b(may|might|could) (potentially|possibly|perhaps)\b",
}

OPENER_TELLS = r"^\s*(in today'?s|in an era|in the (world|realm) of|have you ever|imagine|picture this|great question|certainly|absolutely|let'?s (dive|talk|explore)|ever wondered|did you know|here'?s the thing)"

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF\u2B50\u2B06\u2194-\u21FF\u2705\u274C\u2728]"
)

# ---------------------------------------------------------------------------


def strip_markdown(text):
    t = re.sub(r"^\s{0,3}#{1,6}\s*", "", text, flags=re.M)
    t = re.sub(r"^\s*([-*\u2022+]|\d+[.)])\s+", "", t, flags=re.M)
    t = t.replace("**", "").replace("__", "")
    return t


def words(text):
    return [tok for tok in strip_markdown(text).split() if re.search(r"\w", tok)]


def sentences(text):
    t = strip_markdown(text)
    parts = re.split(r"(?<=[.!?])\s+|\n+", t)
    out = []
    for p in parts:
        n = len([w for w in p.split() if re.search(r"\w", w)])
        if n:
            out.append((p.strip(), n))
    return out


def paragraphs(text):
    return [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]


def numbers(text):
    return set(re.findall(r"\d+(?:[.,]\d+)*%?", text))


def quotes(text):
    q = re.findall(r"\"([^\"]{6,})\"|\u201c([^\u201d]{6,})\u201d", text)
    return {a or b for a, b in q}


def urls(text):
    return set(re.findall(r"https?://\S+|www\.\S+|@\w{2,}|#\w{2,}", text))


def find_ai_words(text):
    found = {}
    for w in AI_WORDS:
        n = len(re.findall(r"\b" + re.escape(w) + r"\b", text, flags=re.I))
        if n:
            found[w] = n
    return found


def find_patterns(text, patterns):
    hits = []
    for p in patterns:
        for m in re.finditer(p, text, flags=re.I | re.M):
            hits.append(m.group(0).lstrip(".!?;: \n").strip()[:70])
    return hits


def find_structures(text):
    hits = {}
    for name, p in STRUCTURES.items():
        flags = re.M if name.startswith("question") or name.startswith("stock") or name.startswith("summary") else re.I | re.M
        ms = [m.group(0).lstrip(".!?;: \n").strip()[:70] for m in re.finditer(p, text, flags=flags)]
        if ms:
            hits[name] = ms
    return hits


def decoration(text):
    lines = text.splitlines()
    bold = len(re.findall(r"\*\*[^*]+\*\*|__[^_]+__", text))
    headings = sum(1 for l in lines if re.match(r"^\s{0,3}#{1,6}\s", l))
    bullets = sum(1 for l in lines if re.match(r"^\s*([-*\u2022+]|\d+[.)])\s+", l) or (EMOJI_RE.match(l.strip()[:1] or " ") and len(l.split()) > 3))
    bold_label_bullets = sum(
        1 for l in lines if re.match(r"^\s*([-*\u2022+]|\d+[.)]|\S{1,2})\s+\*\*[^*]{1,60}\*\*", l)
    )
    emoji = len(EMOJI_RE.findall(text))
    em_dash = text.count("\u2014") + len(re.findall(r"\s--\s", text))
    title_case = 0
    small = {"a", "an", "the", "and", "or", "of", "to", "in", "for", "on", "with", "vs", "at", "by", "is", "it"}
    for l in lines:
        line = re.sub(r"^\s{0,3}#{1,6}\s*", "", l).strip().strip("*").strip()
        ws = line.split()
        if not (2 <= len(ws) <= 12) or line.endswith((".", "?", "!", ",", ";")):
            continue
        content = [w for w in ws if w[:1].isalpha() and w.lower().strip(":") not in small]
        if len(content) >= 3 and all(w[:1].isupper() for w in content):
            title_case += 1
    return dict(bold=bold, headings=headings, bullets=bullets, bold_label_bullets=bold_label_bullets,
                emoji=emoji, em_dash=em_dash, title_case_lines=title_case)


def rhythm(text):
    s = sentences(text)
    lens = [n for _, n in s]
    if len(lens) < 4:
        return dict(n=len(lens), mean=None, cv=None, flat_runs=0)
    mean = statistics.mean(lens)
    sd = statistics.pstdev(lens)
    cv = sd / mean if mean else 0
    flat_runs = 0
    i = 0
    while i <= len(lens) - 3:
        a, b, c = lens[i:i + 3]
        if max(a, b, c) - min(a, b, c) <= 3 and min(a, b, c) >= 6:
            flat_runs += 1
            i += 3
        else:
            i += 1
    return dict(n=len(lens), mean=round(mean, 1), cv=round(cv, 2), flat_runs=flat_runs,
                shortest=min(lens), longest=max(lens))


def normalise(text):
    return text.replace("\u2019", "'").replace("\u2018", "'")


def report_one(label, text):
    text = normalise(text)
    out = []
    wc = len(words(text))
    out.append(f"{label}: {wc} words, {len(paragraphs(text))} paragraphs")
    aiw = find_ai_words(text)
    if aiw:
        out.append("  AI vocabulary: " + ", ".join(f"{k} x{v}" if v > 1 else k for k, v in aiw.items()))
    ph = find_patterns(text, AI_PHRASES)
    if ph:
        out.append("  Stock phrases: " + " | ".join(dict.fromkeys(ph)))
    st = find_structures(text)
    for name, ms in st.items():
        out.append(f"  Pattern - {name}: " + " | ".join(dict.fromkeys(ms)))
    if re.search(OPENER_TELLS, text, flags=re.I):
        out.append("  Opener tell: first line starts with a stock warm-up")
    paras = paragraphs(text)
    if paras and re.match(r"\s*(overall|in conclusion|in summary|to sum up|ultimately|all in all|in short)\b", paras[-1], re.I):
        out.append("  Ending tell: last paragraph opens with a summary marker")
    d = decoration(text)
    deco = [f"{k}={v}" for k, v in d.items() if v]
    if deco:
        out.append("  Decoration: " + ", ".join(deco))
    triads = len(re.findall(r"\b[\w'-]+(?: [\w'-]+)?, [\w'-]+(?: [\w'-]+)?,? (?:and|or) [\w'-]+", text))
    if triads:
        out.append(f"  Three-item lists: {triads} (fine once; a habit if repeated)")
    r = rhythm(text)
    if r["cv"] is not None:
        verdict = "flat" if r["cv"] < 0.35 else "ok" if r["cv"] < 0.5 else "varied"
        out.append(f"  Rhythm: {r['n']} sentences, mean {r['mean']} words, spread {r['shortest']}-{r['longest']}, "
                   f"variation {r['cv']} ({verdict}), flat runs of 3 = {r['flat_runs']}")
    return wc, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--tolerance", type=float, default=10.0, help="allowed word-count drift in percent")
    a = ap.parse_args()

    texts = [open(f, encoding="utf-8").read() for f in a.files]

    if len(texts) == 1:
        _, lines = report_one("TEXT", texts[0])
        print("\n".join(lines))
        return

    orig, new = normalise(texts[0]), normalise(texts[1])
    wo, lo = report_one("ORIGINAL", orig)
    wn, ln = report_one("REWRITE", new)
    print("\n".join(lo))
    print()
    print("\n".join(ln))
    print()

    todo = []
    drift = (wn - wo) / wo * 100 if wo else 0
    lo_b, hi_b = round(wo * (1 - a.tolerance / 100)), round(wo * (1 + a.tolerance / 100))
    status = "OK" if abs(drift) <= a.tolerance else "OUT OF RANGE"
    print(f"WORD COUNT: {wo} -> {wn} ({drift:+.1f}%), target {lo_b}-{hi_b}: {status}")
    if status != "OK":
        todo.append(f"Bring the rewrite to {lo_b}-{hi_b} words (now {wn}).")

    missing_nums = numbers(orig) - numbers(new)
    added_nums = numbers(new) - numbers(orig)
    missing_q = [q for q in quotes(orig) if q not in new]
    missing_u = urls(orig) - urls(new)
    if missing_nums:
        print("FACT CHECK - numbers in original but not in rewrite: " + ", ".join(sorted(missing_nums)))
        todo.append("Restore or deliberately account for the missing numbers.")
    if added_nums:
        print("FACT CHECK - numbers in rewrite that the original never had: " + ", ".join(sorted(added_nums)))
        todo.append("Remove any invented numbers (spelled-out vs digit swaps are fine).")
    if missing_q:
        print("FACT CHECK - quotes not kept verbatim: " + " | ".join(q[:60] for q in missing_q))
        todo.append("Keep quoted wording exactly as written.")
    if missing_u:
        print("FACT CHECK - links/handles/hashtags dropped: " + ", ".join(sorted(missing_u)))
        todo.append("Put back dropped links, handles or hashtags.")
    if not (missing_nums or added_nums or missing_q or missing_u):
        print("FACT CHECK: numbers, quotes and links carried over.")

    if find_ai_words(new):
        todo.append("Replace remaining AI vocabulary with plain words.")
    if find_patterns(new, AI_PHRASES):
        todo.append("Rewrite remaining stock phrases.")
    if find_structures(new):
        todo.append("Rework flagged sentence patterns (check each; some may be legitimate).")
    d = decoration(new)
    if d["bold"] > 1 or d["headings"] or d["emoji"] or d["bold_label_bullets"]:
        todo.append("Cut leftover decoration (bold, headings, emoji, bold-label bullets).")
    if d["em_dash"] > 1:
        todo.append(f"Reduce em dashes ({d['em_dash']}) to one or none.")
    r = rhythm(new)
    if r["cv"] is not None and (r["cv"] < 0.35 or r["flat_runs"] >= 2):
        todo.append("Vary sentence length more (break flat runs, add a very short sentence).")

    print()
    if todo:
        print("TO FIX:")
        for t in todo:
            print("  - " + t)
    else:
        print("No flags. Now read it aloud once: does it sound like one specific person?")


if __name__ == "__main__":
    main()
