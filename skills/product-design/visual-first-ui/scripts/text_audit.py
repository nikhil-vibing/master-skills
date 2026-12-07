#!/usr/bin/env python3
"""
text_audit.py - heuristic text-density and text-smell audit for app screens.

Finds interface copy in design or UI code files, counts words per screen and
flags common "text smells": long strings, Label: value pairs, happy talk,
instructions, helper text, numbers written as sentences, confirmation copy,
loading copy, Note/Tip prefixes, empty-state explainers, apologetic errors
and long button labels.

It is a heuristic helper, not a judge. Use it to find candidates, then decide
each one against the principles in SKILL.md.

Supported inputs
  .pen / .json          Pencil (pen.dev) files or any JSON design tree.
                        Top-level children are treated as screens when present.
  .html / .htm          Visible text nodes and placeholder attributes.
  .jsx .tsx .js .ts .vue .svelte
                        JSX/template text and common text props.
  .swift                SwiftUI Text/Label/Button/TextField/navigationTitle.
  .dart                 Flutter Text widgets and labelText/hintText/helperText.
  .kt / .kts            Jetpack Compose Text and text/label params.

Usage
  python text_audit.py FILE [FILE ...] [--budget 40] [--max-words 12] [--json]
"""

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

# ---------------------------------------------------------------- detectors

SMELLS = {
    "label_value": (
        "Label: value pair - merge into the value or let format speak",
        re.compile(r"^\s*[A-Za-z][A-Za-z ]{1,24}:\s+\S"),
    ),
    "prefix_label": (
        "Note/Tip/Important prefix - use contrast or state instead",
        re.compile(r"^\s*(note|tip|important|info|hint|pro tip|reminder)\s*[:!-]", re.I),
    ),
    "happy_talk": (
        "Happy talk / welcome copy - usually delete",
        re.compile(
            r"(welcome to|we'?re (so |really )?(excited|happy|glad|thrilled)|"
            r"here you can|this (screen|page|section|tab) (shows|lets|allows|is where|displays)|"
            r"\b(easily|seamlessly|effortlessly)\b|get started with|we'?ve got you)",
            re.I,
        ),
    ),
    "instruction": (
        "Instruction explaining the UI - fix the signifier instead",
        re.compile(
            r"(^\s*(tap|click|press|swipe|select|use|drag|scroll)\s+(the|this|here|on|to|below|above)\b|"
            r"\b(tap|click) here\b|\bbelow to\b|\bin the (top|bottom) (right|left)\b|"
            r",\s*(tap|click|press)\b)",
            re.I,
        ),
    ),
    "confirmation": (
        "Confirmation copy - use inline state change, animation or a short snackbar",
        re.compile(
            r"(successfully|has been (saved|updated|created|deleted|sent|added|removed)|"
            r"^\s*success!?\s*$|you'?re all set)",
            re.I,
        ),
    ),
    "loading": (
        "Loading copy - use a skeleton",
        re.compile(r"(\bloading\b.*|please wait)", re.I),
    ),
    "apology": (
        "Apologetic error - state cause + fix, offer retry",
        re.compile(r"(\boops\b|\bsorry\b|something went wrong|inconvenience)", re.I),
    ),
}

HELPER = re.compile(
    r"(so (that )?we can|we('ll| will) (use|send|never)|enter your .{2,40}? (so|to|for)\b|make sure (you|to)|"
    r"this (is|will be) used (to|for))",
    re.I,
)

EMPTY_STATE = re.compile(
    r"(\bno\b.+\byet\b|don'?t have any|haven'?t (added|created|saved)|nothing (here|to show))",
    re.I,
)


def word_count(s):
    return len(re.findall(r"[A-Za-z0-9\u00C0-\uFFFF']+", s))


def looks_like_copy(s):
    """Filter out colours, ids, paths, urls, tokens and other non-copy strings."""
    s = s.strip()
    if not s or len(s) > 2000:
        return False
    if not re.search(r"[A-Za-z\u00C0-\uFFFF]", s):
        return False
    if re.fullmatch(r"#?[0-9a-fA-F]{3,8}", s):
        return False
    if re.match(r"^(https?://|/|\./|\.\./|data:|\$|--|var\()", s):
        return False
    if re.fullmatch(r"[\w.-]+\.(png|jpe?g|svg|webp|gif|pen|json|ttf|otf|woff2?)", s, re.I):
        return False
    if re.fullmatch(r"[0-9a-f]{8}-[0-9a-f-]{27,}", s, re.I):
        return False
    if " " not in s and re.search(r"[A-Z].*[a-z].*[A-Z]|_|\.", s) and len(s) > 12:
        return False  # camelCase / snake_case / dotted identifiers
    return True


def classify(text, is_button, max_words):
    flags = []
    words = word_count(text)
    for key, (_, rx) in SMELLS.items():
        if rx.search(text):
            if key == "label_value" and re.search(r"\d{1,2}:\d{2}", text):
                continue  # times like 9:14
            flags.append(key)
    if "prefix_label" in flags and "label_value" in flags:
        flags.remove("label_value")
    if EMPTY_STATE.search(text) and words > 6:
        flags.append("empty_explainer")
    if HELPER.search(text):
        flags.append("helper_text")
    if re.search(r"\d", text) and words > 8 and "label_value" not in flags and "empty_explainer" not in flags:
        flags.append("stat_sentence")
    if is_button and words > 3:
        flags.append("long_button")
    elif words > max_words:
        flags.append("long_text")
    return flags


FLAG_HELP = {k: v[0] for k, v in SMELLS.items()}
FLAG_HELP.update(
    {
        "empty_explainer": "Empty state explained in words - illustration, short headline, one CTA",
        "helper_text": "Helper text explaining a field - use label + placeholder + input type; help only on error",
        "stat_sentence": "Numbers written as a sentence - use a ring, bar, sparkline or delta chip",
        "long_button": "Button label over 3 words - use a 1-3 word verb",
        "long_text": "Long string - over the one-line budget; replace with a component or cut",
    }
)

# ---------------------------------------------------------------- extractors

JSON_TEXT_KEYS = ("content", "text", "characters")
JSON_EXTRA_KEYS = ("label", "placeholder")


def _is_buttonish(node):
    for k in ("name", "type", "component", "componentName", "ref"):
        v = node.get(k) if isinstance(node, dict) else None
        if isinstance(v, str) and re.search(r"button|btn|cta", v, re.I):
            return True
    return False


def _span_text(v):
    if isinstance(v, str):
        return v
    if isinstance(v, list):
        parts = []
        for item in v:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                for k in JSON_TEXT_KEYS:
                    if isinstance(item.get(k), str):
                        parts.append(item[k])
                        break
        return "".join(parts) if parts else None
    return None


def extract_json(tree):
    """Return list of (screen_name, [(text, is_button), ...])."""

    def walk(node, in_button, out):
        if isinstance(node, dict):
            button_here = in_button or _is_buttonish(node)
            ntype = str(node.get("type", "")).lower()
            taken = set()
            if ntype in ("text", "textnode", "label"):
                for k in JSON_TEXT_KEYS:
                    t = _span_text(node.get(k))
                    if t and looks_like_copy(t):
                        out.append((t.strip(), button_here))
                        taken.add(k)
                        break
            for k in JSON_TEXT_KEYS + JSON_EXTRA_KEYS:
                if k in taken:
                    continue
                v = node.get(k)
                if isinstance(v, str) and looks_like_copy(v) and (" " in v.strip() or ntype in ("text", "label") or k in JSON_EXTRA_KEYS):
                    out.append((v.strip(), button_here))
            for k, v in node.items():
                if isinstance(v, (dict, list)) and k not in JSON_TEXT_KEYS:
                    walk(v, button_here, out)
        elif isinstance(node, list):
            for item in node:
                walk(item, in_button, out)

    screens = []
    top = None
    if isinstance(tree, dict):
        for key in ("children", "frames", "screens", "pages"):
            if isinstance(tree.get(key), list) and tree[key] and all(isinstance(c, dict) for c in tree[key]):
                top = tree[key]
                break
    elif isinstance(tree, list) and tree and all(isinstance(c, dict) for c in tree):
        top = tree

    if top:
        for i, child in enumerate(top):
            name = child.get("name") or child.get("id") or f"screen {i + 1}"
            items = []
            walk(child, False, items)
            if items:
                screens.append((str(name), items))
    else:
        items = []
        walk(tree, False, items)
        screens.append(("document", items))
    return screens


class _HTMLText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []
        self.skip = 0
        self.button = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg"):
            self.skip += 1
        if tag == "button" or dict(attrs).get("role") == "button":
            self.button += 1
        ph = dict(attrs).get("placeholder")
        if ph and looks_like_copy(ph):
            self.items.append((ph.strip(), False))

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self.skip:
            self.skip -= 1
        if tag == "button" and self.button:
            self.button -= 1

    def handle_data(self, data):
        if self.skip:
            return
        t = " ".join(data.split())
        if t and looks_like_copy(t):
            self.items.append((t, self.button > 0))


def extract_html(src):
    p = _HTMLText()
    p.feed(src)
    return [("document", p.items)]


def extract_jsx(src):
    items = []
    # <button ...>text</button> and <Button ...>text</Button>
    for m in re.finditer(r"<(button|Button)\b[^>]*>([^<{]+)<", src):
        t = " ".join(m.group(2).split())
        if looks_like_copy(t):
            items.append((t, True))
    button_texts = {t for t, _ in items}
    for m in re.finditer(r">\s*([^<>{}=;]+?)\s*<", src):
        t = " ".join(m.group(1).split())
        if t in button_texts:
            continue
        if looks_like_copy(t) and not re.search(r"[(){};=]|=>|\bconst\b|\breturn\b", t):
            items.append((t, False))
    for m in re.finditer(
        r"\b(placeholder|label|title|subtitle|description|helperText|text|caption|message)\s*=\s*[\"']([^\"']+)[\"']",
        src,
    ):
        t = m.group(2)
        if looks_like_copy(t):
            items.append((t.strip(), False))
    return [("document", items)]


def extract_swift(src):
    items = []
    for m in re.finditer(r"\bButton\s*\(\s*\"([^\"]+)\"", src):
        items.append((m.group(1), True))
    for m in re.finditer(
        r"\b(Text|Label|TextField|SecureField|Toggle|navigationTitle|alert|Section)\s*\(\s*\"([^\"]+)\"", src
    ):
        items.append((m.group(2), False))
    return [("document", [(t, b) for t, b in items if looks_like_copy(t)])]


def extract_dart(src):
    items = []
    for m in re.finditer(r"(ElevatedButton|TextButton|FilledButton|OutlinedButton)\b[\s\S]{0,200}?Text\s*\(\s*(['\"])(.+?)\2", src):
        items.append((m.group(3), True))
    btn = {t for t, _ in items}
    for m in re.finditer(r"\bText\s*\(\s*(['\"])(.+?)\1", src):
        if m.group(2) not in btn:
            items.append((m.group(2), False))
    for m in re.finditer(r"\b(labelText|hintText|helperText|title|subtitle|tooltip|message)\s*:\s*(['\"])(.+?)\2", src):
        items.append((m.group(3), False))
    return [("document", [(t, b) for t, b in items if looks_like_copy(t)])]


def extract_kotlin(src):
    items = []
    for m in re.finditer(r"\bButton\s*\([\s\S]{0,200}?Text\s*\(\s*(?:text\s*=\s*)?\"([^\"]+)\"", src):
        items.append((m.group(1), True))
    btn = {t for t, _ in items}
    for m in re.finditer(r"\bText\s*\(\s*(?:text\s*=\s*)?\"([^\"]+)\"", src):
        if m.group(1) not in btn:
            items.append((m.group(1), False))
    for m in re.finditer(r"\b(label|placeholder|title|supportingText|text)\s*=\s*\"([^\"]+)\"", src):
        items.append((m.group(2), False))
    return [("document", [(t, b) for t, b in items if looks_like_copy(t)])]


def extract(path):
    ext = path.suffix.lower()
    src = path.read_text(encoding="utf-8", errors="replace")
    if ext in (".pen", ".json"):
        return extract_json(json.loads(src))
    if ext in (".html", ".htm"):
        return extract_html(src)
    if ext in (".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte"):
        return extract_jsx(src)
    if ext == ".swift":
        return extract_swift(src)
    if ext == ".dart":
        return extract_dart(src)
    if ext in (".kt", ".kts"):
        return extract_kotlin(src)
    raise ValueError(f"Unsupported file type: {ext}")


# ---------------------------------------------------------------- report


def audit(path, budget, max_words):
    results = []
    for name, items in extract(path):
        seen = set()
        strings = []
        for text, is_button in items:
            key = (text, is_button)
            if key in seen:
                continue
            seen.add(key)
            flags = classify(text, is_button, max_words)
            strings.append({"text": text, "words": word_count(text), "button": is_button, "flags": flags})
        total = sum(s["words"] for s in strings)
        results.append(
            {
                "screen": name,
                "text_nodes": len(strings),
                "interface_words": total,
                "budget": budget,
                "over_budget": total > budget,
                "flagged": [s for s in strings if s["flags"]],
                "longest": sorted(strings, key=lambda s: -s["words"])[:5],
            }
        )
    return {"file": str(path), "screens": results}


def print_report(report):
    print(f"\n=== {report['file']} ===")
    for s in report["screens"]:
        status = "OVER BUDGET" if s["over_budget"] else "within budget"
        print(f"\n[{s['screen']}] {s['interface_words']} words in {s['text_nodes']} text nodes "
              f"(budget {s['budget']}: {status})")
        print("  Note: real content (names, messages, prices) is counted too - discount it when judging.")
        if s["flagged"]:
            print(f"  Flagged strings ({len(s['flagged'])}):")
            for f in s["flagged"]:
                tag = " [button]" if f["button"] else ""
                txt = f["text"] if len(f["text"]) <= 90 else f["text"][:87] + "..."
                print(f"    - \"{txt}\"{tag} ({f['words']} words)")
                for fl in f["flags"]:
                    print(f"        {fl}: {FLAG_HELP[fl]}")
        else:
            print("  No text smells flagged.")
        if s["longest"]:
            print("  Longest strings:")
            for l in s["longest"][:3]:
                txt = l["text"] if len(l["text"]) <= 70 else l["text"][:67] + "..."
                print(f"    {l['words']:>3}w  \"{txt}\"")


def main():
    ap = argparse.ArgumentParser(description="Heuristic text-density and text-smell audit for app screens.")
    ap.add_argument("files", nargs="+", help="Design or UI code files to audit")
    ap.add_argument("--budget", type=int, default=40, help="Interface-word budget per screen (default 40)")
    ap.add_argument("--max-words", type=int, default=12, help="Words allowed in a single string (default 12)")
    ap.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = ap.parse_args()

    reports, errors = [], []
    for f in args.files:
        p = Path(f)
        try:
            reports.append(audit(p, args.budget, args.max_words))
        except Exception as e:  # keep going on other files
            errors.append({"file": f, "error": str(e)})

    if args.json:
        print(json.dumps({"reports": reports, "errors": errors}, indent=2, ensure_ascii=False))
    else:
        for r in reports:
            print_report(r)
        for e in errors:
            print(f"\n!! {e['file']}: {e['error']}", file=sys.stderr)
    sys.exit(1 if errors and not reports else 0)


if __name__ == "__main__":
    main()
