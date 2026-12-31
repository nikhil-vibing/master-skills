#!/usr/bin/env python3
"""
ui_lint.py - check app UI code against the five lenses. Standard library only.

  python ui_lint.py <file or folder> [...] [--json] [--fail-on high|medium] [--max 6] [--all-files]

Reads SwiftUI (.swift), Compose (.kt), React Native (.tsx .jsx .ts .js), Flutter (.dart) and mockups (.html .css).
Theme and token files are skipped, because raw values belong there.

This is pattern matching. Every finding is a prompt to look at the line, not a verdict. It can't see
values computed at runtime, or a style defined in another file.
"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict

KIND = {".swift": "swift", ".kt": "kt", ".tsx": "rn", ".jsx": "rn", ".ts": "rn", ".js": "rn", ".dart": "dart",
        ".html": "css", ".css": "css"}
SKIP = {"node_modules", ".git", "build", "dist", "Pods", "DerivedData", ".gradle", ".expo", ".dart_tool", "vendor",
        "ios/Pods", "__pycache__", "coverage"}
THEME = re.compile(r"(theme|tokens?|typography|colou?rs?|spacing|dimens|palette)[^/]*\.\w+$", re.I)
TEST = re.compile(r"(\.test\.|\.spec\.|Tests?\.(swift|kt)|_test\.dart|\.stories\.)")
SCALE = {0, 1, 2, 4, 8, 12, 16, 24, 32, 48, 64}
SYSTEM_OK = {20, 44}                           # wide iOS margin, iOS target

IOS = {"largeTitle": 34, "title": 28, "title2": 22, "title3": 20, "headline": 17, "body": 17, "callout": 16,
       "subheadline": 15, "footnote": 13, "caption": 12, "caption2": 11}
M3 = {"displayLarge": 57, "displayMedium": 45, "displaySmall": 36, "headlineLarge": 32, "headlineMedium": 28,
      "headlineSmall": 24, "titleLarge": 22, "titleMedium": 16, "titleSmall": 14, "bodyLarge": 16, "bodyMedium": 14,
      "bodySmall": 12, "labelLarge": 14, "labelMedium": 12, "labelSmall": 11}

ROLES = {"screenTitle": (34, 28), "sectionTitle": (20, 22), "rowTitle": (17, 16), "body": (17, 16), "secondary": (15, 14),
         "caption": (12, 12)}                  # this skill's token names: iOS size, Android size
TAILWIND = {"xs": 12, "sm": 14, "base": 16, "lg": 18, "xl": 20, "2xl": 24, "3xl": 30, "4xl": 36, "5xl": 48, "6xl": 60}

N = r"(-?\d+(?:\.\d+)?)"
SPACING = {
    "swift": [rf"\.padding\(\s*{N}\s*\)", rf"\.padding\([^()]*?,\s*{N}\s*\)", rf"\b[HVZ]Stack\([^()]*spacing:\s*{N}",
              rf"\b(?:Lazy[HV](?:Stack|Grid)|Grid)\([^()]*pacing:\s*{N}", rf"\b(?:top|leading|bottom|trailing):\s*{N}"],
    "kt": [rf"\b(?:padding|PaddingValues)\([^()]*?{N}\.dp", rf"\bspacedBy\(\s*{N}\.dp",
           rf"Spacer\([^\n]*?(?:height|width|size)\(\s*{N}\.dp"],
    "rn": [rf"\b(?:padding|margin)(?:Top|Bottom|Left|Right|Start|End|Horizontal|Vertical)?\s*[:=]\s*\{{?\s*{N}\b",
           rf"\b(?:gap|rowGap|columnGap)\s*[:=]\s*\{{?\s*{N}\b", rf"\b-?(?:p|m|gap)[trblxy]?-\[{N}px\]"],
    "dart": [rf"EdgeInsets\.\w+\([^()]*?{N}", rf"SizedBox\(\s*(?:height|width):\s*{N}\s*\)", rf"\b(?:spacing|runSpacing|mainAxisSpacing|crossAxisSpacing):\s*{N}"],
    "css": [],
}
RAW_SIZE = {
    "swift": [rf"\.system\(\s*size:\s*{N}", rf"\.custom\([^()]*size:\s*{N}(?![^()]*relativeTo)", rf"UIFont\.\w*ystemFont\(ofSize:\s*{N}"],
    "kt": [rf"fontSize\s*=\s*{N}\.sp"],
    "rn": [rf"fontSize\s*:\s*{N}", rf"\btext-\[{N}px\]"],
    "dart": [rf"fontSize:\s*{N}"],
    "css": [rf"font-size:\s*{N}px", rf"\bfont:\s*[^;{{}}]*?{N}px(?!\s*\*)"],
}
THIN = {
    "swift": r"\.(?:weight|fontWeight)\(\s*\.(ultraLight|thin|light)\b|weight:\s*\.(ultraLight|thin|light)\b",
    "kt": r"FontWeight\.(Thin|ExtraLight|Light)\b|FontWeight\(\s*[123]00\s*\)",
    "rn": r"fontWeight\s*:\s*['\"][123]00['\"]",
    "dart": r"FontWeight\.w[123]00\b",
    "css": r"font-weight:\s*[123]00\b",
}
GLASS = {
    "swift": r"\.glassEffect\(|UIGlassEffect",
    "kt": r"\.haze(?:Effect|Blur|Glass)\b|setBackdropRenderEffect",
    "rn": r"<(?:GlassView|BlurView)\b",
    "dart": r"\bBackdropFilter\(",
    "css": r"(?<!-)backdrop-filter:\s*(?!none)",
}
REPEAT = re.compile(r"\b(ForEach|List|LazyVStack|LazyVGrid|LazyHStack|LazyHGrid|LazyColumn|LazyRow|LazyVerticalGrid|items|itemsIndexed|"
                    r"FlatList|FlashList|SectionList|renderItem|ListView|GridView|SliverList|itemBuilder|Card|ListTile)\b\s*[.({<=:]|\.map\(")
GRADIENT = {
    "swift": r"\b(?:Linear|Radial|Angular|Mesh)Gradient\(",
    "kt": r"Brush\.\w*[gG]radient\(",
    "rn": r"<(?:Linear|Radial)Gradient\b",
    "dart": r"\b(?:Linear|Radial|Sweep)Gradient\(",
    "css": r"(?:linear|radial|conic)-gradient\(",
}
COLOURED_SHADOW = {
    "swift": r"\.shadow\(\s*color:\s*(?:Color)?\.(?!black|clear|primary|gray)(\w+)",
    "kt": r"(?:ambientColor|spotColor)\s*=",
    "rn": r"shadowColor\s*:\s*['\"](?!#0|#1|black|#000)[^'\"]+",
    "dart": r"BoxShadow\([^()]*color:\s*Colors\.(?!black|grey)(\w+)",
    "css": None,
}
PURPLE = re.compile(r"(#(?:6366f1|4f46e5|4338ca|818cf8|8b5cf6|7c3aed|6d28d9|a855f7|9333ea|a78bfa|c084fc|d946ef)\b|0xFF(?:6366F1|4F46E5|8B5CF6|7C3AED|A855F7)\b)", re.I)
NO_SCALE = {
    "swift": r"\.dynamicTypeSize\(\s*\.\w+\s*\)",
    "rn": r"allowFontScaling\s*[:=]\s*\{?\s*false|maxFontSizeMultiplier\s*[:=]\s*\{?\s*1(?:\.0)?\b",
    "dart": r"TextScaler\.noScaling|textScaleFactor:\s*1(?:\.0)?\b",
    "kt": r"fontScale\s*=\s*1(?:\.0)?f",
    "css": None,
}
PRIMARY = {
    "swift": r"\.buttonStyle\(\s*\.(?:borderedProminent|glassProminent)",
    "kt": r"(?<![A-Za-z])Button\(",
    "rn": None, "css": None,
    "dart": r"\b(?:FilledButton|ElevatedButton)(?:\.icon)?\(",
}


def blank_comments(src, kind):
    """Replace comments with spaces so line numbers stay the same."""
    def sp(m):
        return re.sub(r"[^\n]", " ", m.group(0))
    src = re.sub(r"/\*.*?\*/", sp, src, flags=re.S)
    if kind == "css":
        return re.sub(r"<!--.*?-->", sp, src, flags=re.S)
    return re.sub(r"(?<![:\"'/])//[^\n]*", sp, src)


def ancestors(src):
    """For each character, which opening brackets enclose it. Returns a function pos -> list of header texts."""
    opens, close = [], {}
    stack, quote, i = [], None, 0
    while i < len(src):
        c = src[i]
        if quote:
            if c == "\\":
                i += 1
            elif c == quote or c == "\n" and quote != "`":
                quote = None
        elif c == '"' or c == "`":
            quote = c
        elif c in "({":
            stack.append(len(opens))
            opens.append(i)
        elif c in ")}" and stack:
            close[stack.pop()] = i
        i += 1

    def find(pos):
        res = []
        for k, o in enumerate(opens):
            if o >= pos:
                break
            if close.get(k, len(src)) > pos:
                start = src.rfind("\n", 0, o) + 1
                res.append(src[start:o + 1])
        return res
    return find


def line_of(src, pos):
    return src.count("\n", 0, pos) + 1


def css_blocks(src):
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", src):
        yield m.group(1).strip(), m.group(2), m.start(2)


def lint(path, kind):
    with open(path, encoding="utf-8", errors="ignore") as f:
        raw = f.read()
    src = blank_comments(raw, kind)
    lines = raw.split("\n")
    out, sizes, glass_n, shadows = [], defaultdict(int), 0, []

    def add(lens, rule, sev, pos, msg, fix):
        n = line_of(src, pos)
        out.append({"lens": lens, "rule": rule, "severity": sev, "file": path, "line": n,
                    "code": lines[n - 1].strip()[:110], "message": msg, "fix": fix})

    def spacing(v, pos):
        v = abs(float(v))
        if v in SCALE or v in SYSTEM_OK or v > 64 and v % 8 == 0:
            return "on"
        near = min(SCALE - {0, 1, 2}, key=lambda s: abs(s - v)) if v > 2 else 2
        add("Spacing", "off-scale", "medium", pos, f"{v:g} is off the 4/8 scale, nearest is {near}", "snap to the scale, through a token")
        return "off"

    # Spacing
    raw_ok = []
    seen = set()
    for rx in SPACING[kind]:
        for m in re.finditer(rx, src):
            # check every number in the matched call, not just the first
            chunk_end = src.find(")", m.end(1))
            seg = src[m.start():max(m.end(), chunk_end if kind in ("kt", "dart") and chunk_end > 0 else m.end())]
            pat = rf"{N}\.dp" if kind == "kt" else N
            nums = [(x.group(1), m.start() + x.start(1)) for x in re.finditer(pat, seg)] if kind in ("kt", "dart") else [(m.group(1), m.start(1))]
            for v, p in nums:
                if p in seen:
                    continue
                seen.add(p)
                if spacing(v, p) == "on" and float(v) not in (0, 1, 2):
                    raw_ok.append(p)
    if kind == "css":
        for m in re.finditer(r"(?<![-\w])(padding|margin|gap|row-gap|column-gap)(?:-(?:top|right|bottom|left|inline|block))?\s*:\s*([^;{}]+)", src):
            for x in re.finditer(rf"{N}px", m.group(2)):
                p = m.start(2) + x.start(1)
                if spacing(x.group(1), p) == "on" and float(x.group(1)) not in (0, 1, 2):
                    raw_ok.append(p)
    if raw_ok and kind != "css":
        add("Spacing", "raw-spacing", "low", raw_ok[0], f"{len(raw_ok)} on-scale spacing value(s) typed as raw numbers",
            "replace with Space tokens so agents and people pick from a list")

    # Type
    for rx in RAW_SIZE[kind]:
        for m in re.finditer(rx, src):
            v = float(m.group(1))
            sizes[v] += 1
            if kind != "css":
                add("Type", "raw-size", "medium", m.start(1), f"raw font size {v:g}", "use a type role that scales with the user's text setting")
            if v < 11:
                add("Type", "too-small", "high", m.start(1), f"{v:g} is under the 11 minimum", "11 at least, 12 for captions")
    if kind == "swift":
        for m in re.finditer(r"\.font\(\s*(?:Font)?\.(\w+)", src):
            if m.group(1) in IOS:
                sizes[float(IOS[m.group(1)])] += 1
    if kind in ("kt", "dart"):
        for m in re.finditer(r"(?:typography|textTheme|\bt)\.(\w+)", src):
            if m.group(1) in M3:
                sizes[float(M3[m.group(1)])] += 1
    if kind in ("swift", "kt", "rn"):
        for m in re.finditer(r"\b(?:TypeRole|type)\.(\w+)", src):
            if m.group(1) in ROLES:
                sizes[float(ROLES[m.group(1)][1 if kind == "kt" else 0])] += 1
    if kind == "rn":                               # NativeWind classes
        for m in re.finditer(r"(?<![\w-])text-(xs|sm|base|lg|[2-6]?xl)(?![\w-])", src):
            sizes[float(TAILWIND[m.group(1)])] += 1
        for m in re.finditer(r"(?<![\w-])(?:p|m|gap)[trblxy]?-(\d+\.5)(?![\w-])", src):
            spacing(float(m.group(1)) * 4, m.start(1))
    if len(sizes) > 4:
        lst = ", ".join(f"{s:g}" for s in sorted(sizes, reverse=True))
        add("Type", "too-many-sizes", "high" if len(sizes) > 5 else "medium", 0, f"{len(sizes)} font sizes in this file: {lst}",
            "4 per screen; turn the rest into weight or colour changes (fine if this file holds several screens)")
    ss = sorted(sizes)
    near = [f"{x:g}/{y:g}" for x, y in zip(ss, ss[1:]) if y - x < 2]
    if near:
        add("Type", "near-duplicates", "medium", 0, f"sizes too close to tell apart: {', '.join(near)}", "merge each pair into one role")
    for m in re.finditer(THIN[kind], src):
        add("Type", "thin-weight", "medium", m.start(), "weight lighter than Regular", "Regular or heavier for text")
    if NO_SCALE.get(kind):
        for m in re.finditer(NO_SCALE[kind], src):
            add("Type", "scaling-off", "high", m.start(), "the user's text size is ignored or pinned", "let text scale; fix the layout so it reflows")

    # Hierarchy
    if PRIMARY.get(kind):
        hits = list(re.finditer(PRIMARY[kind], src))
        if len(hits) > 1:
            add("Hierarchy", "many-primaries", "medium", hits[1].start(), f"{len(hits)} filled primary buttons in this file",
                "one per view; make the others tonal, bordered or plain (ignore if they are in separate states or screens)")

    # Glass
    if kind == "css":
        for sel, body, pos in css_blocks(src):
            g = re.search(GLASS["css"], body)
            if g:
                glass_n += 1
                if re.search(r"card|row|item|cell|list|tile|section|post", sel.split("}")[-1], re.I):
                    add("Glass", "glass-in-content", "high", pos + g.start(), f"blur on what looks like content: {sel.split()[-1]}",
                        "plain or tonal surface; keep glass for bars and floating controls")
    else:
        anc = ancestors(src)
        for m in re.finditer(GLASS[kind], src):
            glass_n += 1
            holder = [h for h in anc(m.start()) if REPEAT.search(h)]
            if holder:
                add("Glass", "glass-in-content", "high", m.start(), f"glass or blur inside repeated content ({holder[-1].strip()[:40]})",
                    "plain or tonal surface; keep glass for bars and floating controls")
    if glass_n > 3:
        add("Glass", "much-glass", "medium", 0, f"{glass_n} glass or blur surfaces in this file", "two or three floating pieces at most; group neighbours in one container")
    if glass_n and kind in ("swift", "rn") and not re.search(r"educeTransparency", src):
        add("Glass", "no-fallback", "medium", 0, "custom glass, but no Reduce Transparency check in this file", "swap to a solid surface when it is on (ignore if a shared component does this)")
    if kind == "swift" and re.search(r"\.glassEffect\(\s*\.clear", src) and re.search(r"\.glassEffect\(\s*(?:\.regular|\))", src):
        add("Glass", "mixed-variants", "medium", 0, "Regular and Clear glass in the same file", "use one variant; Clear only over photos or video")

    # Light
    if kind == "swift":
        for m in re.finditer(rf"\.shadow\(([^\n]*)", src):
            a = m.group(1)
            g = lambda k: (re.search(rf"\b{k}:\s*{N}", a) or [None, 0])[1]
            shadows.append((float(g("x")), float(g("y")), float(g("radius")), m.start()))
    elif kind == "rn":
        for m in re.finditer(rf"shadowOffset\s*:\s*\{{\s*width\s*:\s*{N}\s*,\s*height\s*:\s*{N}", src):
            r = re.search(rf"shadowRadius\s*:\s*{N}", src[m.start():m.start() + 250])
            shadows.append((float(m.group(1)), float(m.group(2)), float(r.group(1)) if r else 0, m.start()))
    elif kind == "dart":
        for m in re.finditer(rf"BoxShadow\(", src):
            seg = src[m.start():m.start() + 250]
            o = re.search(rf"Offset\(\s*{N}\s*,\s*{N}", seg)
            b = re.search(rf"blurRadius:\s*{N}", seg)
            shadows.append((float(o.group(1)) if o else 0, float(o.group(2)) if o else 0, float(b.group(1)) if b else 0, m.start()))
    elif kind == "kt":
        for m in re.finditer(rf"(?:shadowElevation\s*=\s*|\.shadow\(\s*(?:elevation\s*=\s*)?){N}\.dp", src):
            shadows.append((0, float(m.group(1)), 0, m.start()))
    else:
        for m in re.finditer(r"box-shadow:\s*([^;{}]+)", src):
            for part in re.split(r",(?![^()]*\))", m.group(1)):
                if "inset" in part or "none" in part or "var(" in part.split("rgb")[0]:
                    continue
                part = re.sub(r"\([^()]*\)|#\w+", " ", part)
                v = [float(x) for x in re.findall(r"(-?\d*\.?\d+)(?:px)?", part)]
                if len(v) >= 2:
                    shadows.append((v[0], v[1], v[2] if len(v) > 2 else 0, m.start()))
    sign = lambda v: (v > 0) - (v < 0)
    dirs = {(sign(x), sign(y)) for x, y, r, _ in shadows if x or y}
    if len(dirs) > 1:
        add("Light", "mixed-light", "medium", shadows[-1][3], f"shadows fall in {len(dirs)} different directions", "one light from above: x 0, y positive")
    styles = {(x, y, r) for x, y, r, _ in shadows}
    if len(styles) > 3:
        add("Light", "many-shadows", "medium", shadows[0][3], f"{len(styles)} different shadow styles", "two are usually enough: floating and overlay")
    if kind != "css":
        for m in re.finditer(GRADIENT[kind], src):
            add("Light", "gradient", "low", m.start(), "gradient", "keep only if it comes from the content or a written brand rule")
    else:
        for m in re.finditer(GRADIENT[kind], src):
            add("Light", "gradient", "low", m.start(), "gradient", "keep only if it comes from the content or a written brand rule")
    if COLOURED_SHADOW.get(kind):
        for m in re.finditer(COLOURED_SHADOW[kind], src):
            add("Light", "coloured-shadow", "medium", m.start(), "coloured shadow or glow", "neutral shadow, or none")
    for m in PURPLE.finditer(src):
        add("Light", "default-purple", "medium", m.start(), f"default indigo or purple {m.group(1)}", "use the brand accent; this value is a well-known AI default")

    # Targets
    small = []
    if kind == "swift":
        for m in re.finditer(r"\bButton\b", src):
            seg = src[m.start():m.start() + 420]
            nxt = re.search(r"\n\s*\n|\bButton\b", seg[6:])
            seg = seg[:nxt.start() + 6] if nxt else seg
            f = re.findall(rf"\.frame\(\s*width:\s*{N}\s*,\s*height:\s*{N}", seg)
            if f and max(min(float(w), float(h)) for w, h in f) < 44 and "contentShape" not in seg and "minHeight" not in seg:
                small.append((m.start(), max(min(float(w), float(h)) for w, h in f), 44))
    elif kind == "kt":
        for m in re.finditer(rf"\.size\(\s*{N}\.dp\s*\)[^\n]*\.clickable|\.clickable[^\n]*\.size\(\s*{N}\.dp", src):
            v = float(m.group(1) or m.group(2))
            if v < 48:
                small.append((m.start(), v, 48))
    elif kind == "css":
        for sel, body, pos in css_blocks(src):
            if re.search(r"(button|btn|icon-btn|tap|\ba\b|\.tab\b|chip)", sel.split("\n")[-1]):
                h = re.search(rf"(?<![-\w])height:\s*{N}px", body)
                if h and float(h.group(1)) < 44 and "min-height" not in body:
                    small.append((pos + h.start(), float(h.group(1)), 44))
    for p, v, need in small:
        add("Spacing", "small-target", "high", p, f"tappable area looks like {v:g}, needs {need}", "keep the icon size and grow the hit area")
    return out, {"sizes": sorted(sizes, reverse=True), "glass": glass_n, "shadow_styles": len(styles)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--fail-on", choices=["high", "medium"])
    ap.add_argument("--max", type=int, default=6, help="lines shown per rule (default 6)")
    ap.add_argument("--all-files", action="store_true", help="include theme, token and test files")
    a = ap.parse_args()
    files = []
    for p in a.paths:
        if os.path.isfile(p):
            files.append(p)
            continue
        if not os.path.isdir(p):
            sys.exit(f"No such file or folder: {p}")
        for root, dirs, names in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP]
            files += [os.path.join(root, n) for n in names]
    findings, stats, skipped = [], {}, 0
    for f in sorted(files):
        kind = KIND.get(os.path.splitext(f)[1])
        if not kind:
            continue
        if not a.all_files and f not in a.paths and (THEME.search(f) or TEST.search(f)):
            skipped += 1
            continue
        got, st = lint(f, kind)
        findings += got
        stats[f] = st
    if not stats:
        sys.exit("No SwiftUI, Compose, React Native, Flutter, HTML or CSS files found.")
    rank = {"high": 0, "medium": 1, "low": 2}
    if a.json:
        print(json.dumps({"files": stats, "findings": sorted(findings, key=lambda x: rank[x["severity"]])}, indent=2))
    else:
        c = {s: sum(x["severity"] == s for x in findings) for s in rank}
        print(f"{len(stats)} file(s) checked, {skipped} theme or test file(s) skipped. High {c['high']}, medium {c['medium']}, low {c['low']}.\n")
        for lens in ("Hierarchy", "Spacing", "Type", "Light", "Glass"):
            mine = [x for x in findings if x["lens"] == lens]
            print(f"## {lens}: {'nothing found' if not mine else str(len(mine)) + ' finding(s)'}")
            by = defaultdict(list)
            for x in mine:
                by[x["rule"]].append(x)
            for rule, xs in sorted(by.items(), key=lambda kv: rank[kv[1][0]["severity"]]):
                print(f"- [{xs[0]['severity']}] {rule} ×{len(xs)} → {xs[0]['fix']}")
                for x in xs[:a.max]:
                    print(f"    {x['file']}:{x['line']}  {x['message']}   | {x['code']}")
                if len(xs) > a.max:
                    print(f"    … and {len(xs) - a.max} more")
            print()
        print("Sizes per file: " + "; ".join(f"{os.path.basename(f)} {[int(s) if s == int(s) else s for s in st['sizes']]}" for f, st in stats.items() if st["sizes"]))
        print("Findings are prompts to look, not verdicts. Confirm each one in the code.")
    if a.fail_on and any(rank[x["severity"]] <= rank[a.fail_on] for x in findings):
        sys.exit(1)


if __name__ == "__main__":
    main()
