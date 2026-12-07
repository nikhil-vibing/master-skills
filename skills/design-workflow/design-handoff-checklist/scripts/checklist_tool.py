#!/usr/bin/env python3
"""checklist_tool.py — helpers for the design-handoff-checklist skill.

Subcommands
  finalize IN [--prev PREV] [-o OUT]   validate + lint wording, compute summary/score/delta
  svg      IN [-o OUT.svg]             render the panel as an SVG (for canvases you can't write to)
  md       IN [--trello] [-o OUT]      Markdown checklist, or plain lines to paste into a Trello checklist

Exit code 1 when finalize finds errors (warnings never fail). Standard library only.
"""
import argparse
import datetime as _dt
import json
import re
import sys
from xml.sax.saxutils import escape

STATUSES = {"fail", "warn", "pass", "todo"}
OWNERS = ["designer", "developer", "signoff"]
LABEL = {"fail": "FIX", "warn": "REVIEW", "pass": "OK", "todo": "VERIFY"}
VAGUE = ["ensure", "make sure", "as needed", "appropriate", "properly", "consider ", "various", "some elements", "etc."]
VALUE_SECTIONS = {"colour", "color", "spacing", "type", "typography", "dev"}
VALUE_RE = re.compile(r"(#[0-9a-fA-F]{3,8}\b|\d|[a-z]+/[a-z0-9]|\btoken\b|\bvariable\b|\bstyle\b)")
LIMITS = {"designer": 30, "developer": 14, "signoff": 5}


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def all_items(data):
    for sec in data.get("sections", []):
        for it in sec.get("items", []):
            yield sec, it


# ---------------------------------------------------------------- finalize
def finalize(data, prev=None):
    errors, warnings = [], []
    if not data.get("title"):
        errors.append("missing 'title'")
    tgt = data.get("target") or {}
    if not tgt.get("name"):
        errors.append("missing target.name")
    ids = tgt.get("nodeIds") or ([tgt["nodeId"]] if tgt.get("nodeId") else [])
    if not ids:
        errors.append("missing target.nodeIds")
    else:
        tgt["nodeIds"] = ids
    data["target"] = tgt
    data.setdefault("generatedAt", _dt.date.today().isoformat())
    tool = (data.get("tool") or "").lower()
    if not isinstance(data.get("sections"), list) or not data["sections"]:
        errors.append("'sections' must be a non-empty list")
        return data, errors, warnings

    seen, per_owner = set(), {o: 0 for o in OWNERS}
    for sec in data["sections"]:
        sid = sec.get("id") or "?"
        owner = sec.get("owner", "designer")
        if owner not in OWNERS:
            errors.append(f"section {sid}: owner must be one of {OWNERS}")
            owner = "designer"
        sec["owner"] = owner
        if not sec.get("title"):
            warnings.append(f"section {sid}: no title")
        for it in sec.get("items", []):
            key = it.get("key") or ""
            where = f"{sid}/{key or '?'}"
            per_owner[owner] += 1
            if not key:
                errors.append(f"{where}: item has no key")
            elif key in seen:
                errors.append(f"{where}: duplicate key")
            seen.add(key)
            st = it.get("status")
            if st not in STATUSES:
                errors.append(f"{where}: status must be one of {sorted(STATUSES)}")
                continue
            text = it.get("text") or ""
            if not text:
                errors.append(f"{where}: empty text")
            if len(text) > 140:
                warnings.append(f"{where}: text is {len(text)} chars (keep ≤120)")
            if len(it.get("detail") or "") > 320:
                warnings.append(f"{where}: detail is long ({len(it['detail'])} chars)")
            if st == "fail" and not it.get("fix"):
                errors.append(f"{where}: FIX item needs a 'fix'")
            if st == "warn" and not it.get("fix"):
                warnings.append(f"{where}: REVIEW item has no 'fix'")
            if st == "todo" and owner == "designer":
                warnings.append(f"{where}: VERIFY items belong in developer/sign-off sections")
            low = (text + " " + (it.get("detail") or "")).lower()
            for v in VAGUE:
                if v in low:
                    warnings.append(f"{where}: vague wording '{v.strip()}' — name the layer/value instead")
                    break
            if st in ("fail", "warn", "todo") and sid in VALUE_SECTIONS and not VALUE_RE.search(text + " " + (it.get("detail") or "")):
                warnings.append(f"{where}: no concrete value (hex, number, token) in a {sid} item")
            nids = it.get("nodeIds") or []
            if tool == "figma":
                bad = [n for n in nids if not re.match(r"^I?\d+[:-]\d+(;\d+[:-]\d+)*$", str(n))]
                if bad:
                    errors.append(f"{where}: invalid Figma node ids {bad}")
            names = it.get("nodeNames")
            if names is not None and len(names) != len(nids):
                warnings.append(f"{where}: nodeNames length differs from nodeIds")
    for o, n in per_owner.items():
        if n > LIMITS[o]:
            warnings.append(f"{o} section has {n} items (limit {LIMITS[o]}) — merge or drop the minor ones")

    counts = {s: 0 for s in STATUSES}
    for _, it in all_items(data):
        if it.get("status") in counts:
            counts[it["status"]] += 1
    data["summary"] = {
        "score": max(0, 100 - 6 * counts["fail"] - 2 * counts["warn"]),
        "blockers": counts["fail"],
        "warnings": counts["warn"],
        "passes": counts["pass"],
        "toVerify": counts["todo"],
    }

    delta = {"hasPrevious": False, "fixed": [], "new": [], "stillOpen": []}
    if prev:
        before = {i.get("key"): i.get("status") for i in prev.get("items", [])}
        now = {it.get("key"): it.get("status") for _, it in all_items(data)}
        openst = {"fail", "warn"}
        delta["hasPrevious"] = True
        delta["fixed"] = sorted(k for k, s in before.items() if s in openst and now.get(k) not in openst)
        delta["new"] = sorted(k for k, s in now.items() if s in openst and before.get(k) not in openst)
        delta["stillOpen"] = sorted(k for k, s in now.items() if s in openst and before.get(k) in openst)
    data["delta"] = delta
    return data, errors, warnings


# ---------------------------------------------------------------- svg
CHAR_W = {"narrow": 0.32, "wide": 0.86, "upper": 0.70, "digit": 0.63, "space": 0.30, "other": 0.59}


def text_width(s, size, bold=False):
    w = 0.0
    for ch in s:
        if ch in "il.,:;'|!ítjf()[]":
            k = "narrow"
        elif ch in "mwMW@%":
            k = "wide"
        elif ch.isupper():
            k = "upper"
        elif ch.isdigit():
            k = "digit"
        elif ch == " ":
            k = "space"
        else:
            k = "other"
        w += CHAR_W[k] * size
    return w * (1.06 if bold else 1.0)


def wrap(s, size, width, bold=False):
    out = []
    for para in str(s).split("\n"):
        line = ""
        for word in para.split(" "):
            cand = (line + " " + word).strip() if line else word
            if text_width(cand, size, bold) <= width or not line:
                line = cand
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


def render_svg(data):
    W, PAD = 600, 32
    CW = W - 2 * PAD
    PILL, GAPX = 64, 12
    TW = CW - PILL - GAPX
    font = "Inter, 'Helvetica Neue', Arial, sans-serif"
    colors = {"fail": ("#B42318", "#FEE4E2"), "warn": ("#B54708", "#FEF0C7"), "pass": ("#067647", "#DCFAE6"), "todo": ("#344054", "#EAECF0")}
    parts, y = [], PAD

    def text(x, y, s, size, color, weight=400, ls=0):
        parts.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" letter-spacing="{ls}">{escape(s)}</text>')

    def block(x, y, s, size, color, width, weight=400):
        lh = round(size * 1.45)
        for line in wrap(s, size, width, weight >= 600):
            y += lh
            text(x, y - round(size * 0.35), line, size, color, weight)
        return y

    text(PAD, y + 11, "HANDOFF CHECKLIST", 11, "#667085", 600, 0.9)
    y += 18
    y = block(PAD, y, data.get("title", ""), 22, "#101828", CW, 700) + 2
    t = data.get("target", {})
    meta = "  ·  ".join(str(b) for b in [t.get("platform"), " / ".join(f"{w}px" for w in t.get("widths", []) or []), data.get("generatedAt"), data.get("meta")] if b)
    if meta:
        y = block(PAD, y, meta, 13, "#475467", CW)
    y += 16
    s = data.get("summary", {})
    chips = [(f"Score {s.get('score', '–')}/100", "#101828", "#F2F4F7")]
    for k, lab, st in (("blockers", "to fix", "fail"), ("warnings", "to review", "warn"), ("passes", "OK", "pass"), ("toVerify", "for dev to verify", "todo")):
        if s.get(k):
            chips.append((f"{s[k]} {lab}", *colors[st]))
    x = PAD
    for lab, fg, bg in chips:
        w = text_width(lab, 12, True) + 20
        if x + w > PAD + CW:
            x, y = PAD, y + 32
        parts.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="24" rx="12" fill="{bg}"/>')
        text(round(x + 10, 1), y + 16, lab, 12, fg, 600)
        x += w + 8
    y += 24 + 24
    lines = []
    if data.get("gate"):
        lines.append(data["gate"])
    d = data.get("delta") or {}
    if d.get("hasPrevious"):
        lines.append(f"Since last run: {len(d['fixed'])} fixed · {len(d['new'])} new · {len(d['stillOpen'])} still open")
    if lines:
        h = sum(len(wrap(l, 13, CW - 28)) for l in lines) * 19 + 24
        parts.append(f'<rect x="{PAD}" y="{y}" width="{CW}" height="{h}" rx="10" fill="#F5F8FF"/>')
        yy = y + 12
        for i, l in enumerate(lines):
            yy = block(PAD + 14, yy, l, 13, "#1D2939", CW - 28, 500 if i == 0 else 400)
        y += h + 24
    titles = {"designer": "DESIGNER — FIX BEFORE HANDOFF", "developer": "DEVELOPER — VERIFY IN BUILD", "signoff": "SIGN-OFF"}
    secs = sorted([sc for sc in data.get("sections", []) if sc.get("items")], key=lambda sc: OWNERS.index(sc.get("owner", "designer")))
    per_owner = {o: sum(1 for sc in secs if sc.get("owner") == o) for o in OWNERS}
    last = None
    for sec in secs:
        if sec.get("owner") != last:
            parts.append(f'<rect x="{PAD}" y="{y}" width="{CW}" height="1" fill="#EAECF0"/>')
            y += 24
            text(PAD, y + 4, titles.get(sec.get("owner"), ""), 12, "#344054", 700, 0.7)
            y += 24
            last = sec.get("owner")
        if per_owner.get(sec.get("owner"), 0) > 1:  # a lone section needs no title under its owner heading
            y = block(PAD, y, sec.get("title", sec.get("id", "")), 15, "#101828", CW, 600) + 10
        for it in sec["items"]:
            fg, bg = colors.get(it.get("status"), colors["todo"])
            parts.append(f'<rect x="{PAD}" y="{y + 1}" width="{PILL}" height="22" rx="6" fill="{bg}"/>')
            lab = LABEL.get(it.get("status"), "VERIFY")
            text(round(PAD + (PILL - text_width(lab, 10, True)) / 2, 1), y + 16, lab, 10, fg, 700)
            ty = block(PAD + PILL + GAPX, y, it.get("text", ""), 13, "#101828", TW, 500)
            sub = "\n".join(b for b in [it.get("detail"), ("Fix: " + it["fix"]) if it.get("fix") else None] if b)
            if sub:
                ty = block(PAD + PILL + GAPX, ty + 2, sub, 12, "#475467", TW)
            y = max(ty, y + 24) + 12
        y += 12
    parts.append(f'<rect x="{PAD}" y="{y}" width="{CW}" height="1" fill="#EAECF0"/>')
    y = block(PAD, y + 8, "Generated by design-handoff-checklist. Re-run after fixes to refresh.", 11, "#98A2B3", CW)
    H = y + PAD
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="#FFFFFF" stroke="#D0D5DD"/>')
    return head + "".join(parts) + "</svg>"


# ---------------------------------------------------------------- markdown / trello
def render_md(data, trello=False):
    out = []
    secs = sorted([sc for sc in data.get("sections", []) if sc.get("items")], key=lambda sc: OWNERS.index(sc.get("owner", "designer")))
    if trello:
        for sec in secs:
            for it in sec["items"]:
                if it.get("status") == "pass":
                    continue
                line = f"[{LABEL[it['status']]}] {it['text']}"
                if it.get("fix"):
                    line += f" → {it['fix']}"
                out.append(line)
        return "\n".join(out) + "\n"
    s = data.get("summary", {})
    out.append(f"# Handoff checklist — {data.get('title', '')}")
    out.append(f"Score {s.get('score', '–')}/100 · {s.get('blockers', 0)} to fix · {s.get('warnings', 0)} to review · {s.get('toVerify', 0)} to verify")
    if data.get("gate"):
        out.append(f"\n> {data['gate']}")
    titles = {"designer": "Designer — fix before handoff", "developer": "Developer — verify in build", "signoff": "Sign-off"}
    last = None
    for sec in secs:
        if sec.get("owner") != last:
            out.append(f"\n## {titles.get(sec.get('owner'), '')}")
            last = sec.get("owner")
        out.append(f"\n### {sec.get('title', sec.get('id', ''))}")
        for it in sec["items"]:
            box = "[x]" if it.get("status") == "pass" else "[ ]"
            line = f"- {box} **{LABEL[it['status']]}** {it['text']}"
            if it.get("detail"):
                line += f" — {it['detail']}"
            if it.get("fix"):
                line += f" *Fix: {it['fix']}*"
            out.append(line)
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("finalize")
    f.add_argument("input")
    f.add_argument("--prev")
    f.add_argument("-o", "--output")
    s = sub.add_parser("svg")
    s.add_argument("input")
    s.add_argument("-o", "--output")
    m = sub.add_parser("md")
    m.add_argument("input")
    m.add_argument("--trello", action="store_true")
    m.add_argument("-o", "--output")
    a = ap.parse_args()

    data = load(a.input)
    if a.cmd == "finalize":
        prev = load(a.prev) if a.prev else None
        data, errors, warnings = finalize(data, prev)
        for w in warnings:
            print("warning:", w, file=sys.stderr)
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        out = json.dumps(data, ensure_ascii=False, indent=2)
        if a.output:
            with open(a.output, "w", encoding="utf-8") as fh:
                fh.write(out)
        else:
            print(out)
        s = data.get("summary", {})
        print(f"summary: score {s.get('score')} · {s.get('blockers')} fix · {s.get('warnings')} review · {s.get('passes')} ok · {s.get('toVerify')} verify"
              f" · {len(errors)} errors · {len(warnings)} warnings", file=sys.stderr)
        sys.exit(1 if errors else 0)
    if a.cmd == "svg":
        if "summary" not in data:
            data, _, _ = finalize(data)
        out = render_svg(data)
    else:
        if "summary" not in data:
            data, _, _ = finalize(data)
        out = render_md(data, a.trello)
    if a.output:
        with open(a.output, "w", encoding="utf-8") as fh:
            fh.write(out)
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
