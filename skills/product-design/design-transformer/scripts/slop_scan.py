#!/usr/bin/env python3
"""
slop_scan.py - deterministic first-pass scan of UI code for common "AI slop" design tells.

Findings are REVIEW PROMPTS, not verdicts: a card, a serif, a gradient or dark mode can be
the right call for a specific brief. The question is whether it was chosen.

Usage:
  python slop_scan.py <path> [<path> ...] [--json] [--max-per-rule N]

Scans: css/scss/less, html, js/jsx/ts/tsx, vue, svelte, astro, mdx, swift, dart, kotlin, xml.
Skips: node_modules, .git, build/dist outputs, Pods, etc.
No dependencies (standard library only).
"""
import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict

EXTS = {'.css', '.scss', '.sass', '.less', '.html', '.htm', '.jsx', '.tsx', '.js', '.ts', '.mjs',
        '.vue', '.svelte', '.astro', '.mdx', '.swift', '.dart', '.kt', '.kts', '.xml'}
WEB = {'.css', '.scss', '.sass', '.less', '.html', '.htm', '.jsx', '.tsx', '.js', '.ts', '.mjs',
       '.vue', '.svelte', '.astro', '.mdx'}
JSLIKE = {'.jsx', '.tsx', '.js', '.ts', '.mjs'}
SKIP_DIRS = {'node_modules', '.git', 'dist', 'build', '.next', '.nuxt', '.expo', 'Pods', 'DerivedData',
             '.gradle', 'coverage', '.turbo', '.vercel', 'out', 'vendor', '__pycache__', '.svelte-kit',
             '.dart_tool', '.idea', '.vscode'}
MAX_BYTES = 800_000
THEME_HINT = re.compile(r'(theme|token|color|colour|palette|tailwind\.config|design[-_]?system|variables|'
                        r'globals?\.css|styles/vars)', re.I)

SEV_ORDER = {'H': 0, 'M': 1, 'L': 2}
SEV_NAME = {'H': 'High', 'M': 'Medium', 'L': 'Low'}

# ---------------------------------------------------------------------------
# Line rules: (id, name, severity, regex, extensions or None, fix, optional skip-if regex on same line)
# ---------------------------------------------------------------------------
LINE_RULES = [
    ('default-font', 'Default font as brand voice', 'M',
     re.compile(r'(font-family[^;{}\n]*\b(Inter|Roboto|Arial|Poppins|Open Sans|Montserrat)\b'
                r'|fontFamily\s*:\s*[\'"`](Inter|Roboto|Arial|Poppins|Open Sans|Montserrat)'
                r'|import\s*\{[^}]*\b(Inter|Roboto|Poppins|Montserrat)\b[^}]*\}\s*from\s*[\'"]next/font/google'
                r'|fonts\.googleapis\.com/css2?\?family=(Inter|Roboto|Poppins|Open\+Sans|Montserrat)\b)'),
     WEB, 'Pick a deliberate display face from the subject\'s world; system fonts are fine for native body text.', None),
    ('overcorrection-font', 'Overcorrection font (the "not-Inter" default)', 'L',
     re.compile(r'Space[ +_]Grotesk'), None,
     'Only keep if it truly fits this product; it is the common anti-default default.', None),
    ('tailwind-purple-gradient', 'Purple/indigo gradient (Tailwind)', 'M',
     re.compile(r'\b(from|via|to)-(purple|violet|indigo|fuchsia)-\d{2,3}\b'), WEB,
     'Color with purpose: accent marks "act here", used sparingly; no decorative washes.', None),
    ('default-purple-hex', 'Tailwind-default indigo/violet/purple value', 'M',
     re.compile(r'#(6366f1|4f46e5|4338ca|818cf8|8b5cf6|7c3aed|6d28d9|a855f7|9333ea|a78bfa|c084fc|d946ef)\b', re.I),
     None, 'Replace with a brand accent chosen for this product, defined once as a token.', None),
    ('gradient-text', 'Gradient text', 'M',
     re.compile(r'(bg-clip-text[^"\'\n]*text-transparent|text-transparent[^"\'\n]*bg-clip-text'
                r'|(-webkit-)?background-clip\s*:\s*text)'), WEB,
     'Solid type; make headlines memorable via typeface, size and space.', None),
    ('emoji-icon', 'Emoji used in UI (likely as icon)', 'M',
     re.compile('[\U0001F300-\U0001FAFF\U0001F000-\U0001F2FF\u2600-\u27BF\u2B50\uFE0F]'),
     None, 'Use one real icon set: SF Symbols / Material Symbols / Lucide / Phosphor.', None),
    ('copy-cliche', 'Marketing-cliché copy', 'M',
     re.compile(r'\b(transform your|supercharge|unlock (your|the)|seamless(ly)?|revolutioni[sz]e|elevate your|'
                r'empower(ing|s)?\b|unleash|next[- ]gen(eration)?|cutting[- ]edge|game[- ]chang|all[- ]in[- ]one|'
                r'effortless(ly)?|to the next level)', re.I),
     None, 'Plain verbs from the user\'s side; say exactly what the product does.', None),
    ('placeholder', 'Placeholder content', 'M',
     re.compile(r'(lorem ipsum|\bjohn doe\b|\bjane doe\b|\bacme\b|your company|product name here|placeholder text)', re.I),
     None, 'Use real content from PRODUCT.md.', None),
    ('bounce-easing', 'Bounce / overshoot easing', 'M',
     re.compile(r'\b(animate-bounce|easeOutBack|easeInOutBack|easeInBack|elastic|Easing\.bounce|Curves\.bounce\w*|Curves\.elastic\w*)\b'),
     WEB | {'.dart'}, 'Springs for gestures, short ease-out for state changes; no bounce on UI state.', None),
    ('overcorrection-palette', 'Overcorrection palette value (cream/terracotta/tinted black)', 'L',
     re.compile(r'#(f4f1ea|faf7f2|f5f0e8|d97757|0b0b0b|111111)\b|#111(?![0-9a-fA-F])', re.I),
     None, 'Legit for some briefs; confirm it was chosen for this product, not reached for by default.', None),
    ('rn-font-scaling-off', 'Font scaling disabled', 'H',
     re.compile(r'allowFontScaling\s*=\s*\{\s*false\s*\}|allowFontScaling\s*:\s*false|maxFontSizeMultiplier\s*=\s*\{\s*1(\.0)?\s*\}'),
     JSLIKE, 'Never disable Dynamic Type / font scaling; fix layouts to reflow instead.', None),
    ('flutter-font-scaling-off', 'Text scaling clamped', 'H',
     re.compile(r'textScaleFactor\s*:\s*1(\.0)?\b|TextScaler\.noScaling|TextScaler\.linear\(\s*1(\.0)?\s*\)'),
     {'.dart'}, 'Respect MediaQuery.textScaler; never force 1.0 app-wide.', None),
    ('rn-legacy-safeareaview', 'Legacy SafeAreaView from react-native', 'M',
     re.compile(r'import\s*\{[^}]*\bSafeAreaView\b[^}]*\}\s*from\s*[\'"]react-native[\'"]'), JSLIKE,
     'Use react-native-safe-area-context or contentInsetAdjustmentBehavior="automatic".', None),
    ('rn-custom-modal', 'Custom Modal (check: web-modal tell?)', 'L',
     re.compile(r'<Modal\b'), JSLIKE,
     'Prefer native sheets (Expo Router presentation: "formSheet"/"modal" with detents); alerts only for destructive.', None),
    ('rn-spinner-blink', 'Large full-screen spinner (spinner blink?)', 'L',
     re.compile(r'<ActivityIndicator[^>]*size\s*=\s*[\'"{]*\s*[\'"]large'), JSLIKE,
     'Skeletons, keep previous content while refreshing, inline progress, optimistic updates.', None),
    ('rn-legacy-shadow', 'Legacy elevation/shadow props', 'L',
     re.compile(r'\b(elevation\s*:\s*\d|shadowOpacity\s*:)'), JSLIKE,
     'On RN 0.76+/New Architecture prefer the boxShadow style prop; tokenise elevation.', None),
    ('zoom-disabled', 'Zoom disabled in viewport', 'H',
     re.compile(r'user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b'), WEB,
     'Never disable zoom; fix the layout instead.', None),
    ('outline-removed', 'Focus outline removed', 'M',
     re.compile(r'outline\s*:\s*(none|0)\b|\boutline-none\b'), WEB,
     'Provide a visible :focus-visible style.', re.compile(r'focus-visible|focus:ring|focus-visible:ring|ring-')),
    ('low-contrast-gray', 'Light gray text (check contrast)', 'L',
     re.compile(r'\btext-(gray|slate|zinc|neutral|stone)-(300|400)\b|color\s*:\s*#(9ca3af|d1d5db|94a3b8|a1a1aa|cbd5e1)\b', re.I),
     WEB, 'Body text must pass WCAG AA (4.5:1); use weight/size for hierarchy, not faintness.', None),
    ('vh-units', '100vh / h-screen on mobile web', 'L',
     re.compile(r'\b100vh\b|\bh-screen\b|\bmin-h-screen\b'), WEB,
     'Prefer dvh/svh (h-dvh / min-h-dvh) so layouts don\'t jump with browser chrome.', None),
    ('numbered-markers', 'Numbered 01/02/03 markers', 'L',
     re.compile(r'(>|[\'"`])\s*0[1-9]\s*(<|[\'"`])'), WEB,
     'Only for real sequences (steps, timelines).', None),
]

# Counted patterns -> flagged when count crosses a threshold (project-wide)
COUNT_RULES = [
    ('glass-everywhere', 'Glassmorphism / blur used widely', 'M', 5,
     re.compile(r'backdrop-filter\s*:\s*blur|backdrop-blur|<BlurView|ultraThinMaterial|\.glassEffect|BackdropFilter\('),
     'Glass/blur only on navigation and controls, never on content.'),
    ('uniform-shadow', 'Same soft shadow on many elements', 'M', 8,
     re.compile(r'\bshadow-(md|lg|xl|2xl)\b|rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*0?\.1\s*\)'),
     'Elevation only where layering is real; tokenised levels, or borders/surface tints.'),
    ('entrance-everywhere', 'Same entrance animation on many elements', 'M', 5,
     re.compile(r'fade-?in|fadeIn|fade-?up|fadeUp|slide-?up|slideUp|animate-in\b|data-aos|whileInView|FadeIn\w*|SlideIn\w*'),
     'One orchestrated moment beats scattered effects; motion should answer user actions.'),
    ('eyebrow-caps', 'Tracked ALL-CAPS labels as chrome', 'L', 4,
     re.compile(r'uppercase[^"\'\n]*tracking-|tracking-[^"\'\n]*uppercase|text-transform\s*:\s*uppercase|textTransform\s*:\s*[\'"]uppercase'),
     'Use only where caps carry meaning; not an eyebrow above every heading.'),
    ('arrow-cta', '"→" appended to links/buttons', 'L', 3,
     re.compile(r'→|&rarr;|\\u2192'),
     'Labels say what happens; arrows only where they add direction.'),
    ('middle-dot-meta', '"A · B · C" meta strings', 'L', 3,
     re.compile(r' · |&middot;|\\u00b7'),
     'Encode metadata structurally, not as dotted decoration.'),
    ('gradients', 'Decorative gradients', 'L', 6,
     re.compile(r'(linear|radial|conic)-gradient\(|bg-gradient-to-|LinearGradient\b'),
     'Gradients only with a purpose (depth, brand moment), not as default washes.'),
]

HEX = re.compile(r'#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b')
CUBIC = re.compile(r'cubic-bezier\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*,\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)')
RADIUS_TW = re.compile(r'\brounded(?:-(?:t|b|l|r|tl|tr|bl|br|s|e|ss|se|es|ee))?(?:-(none|sm|md|lg|xl|2xl|3xl|full|\[[^\]]+\]))?\b')
RADIUS_CSS = re.compile(r'border-radius\s*:\s*([^;}\n]+)')
RADIUS_RN = re.compile(r'borderRadius\s*:\s*([\d.]+|[\w.]+)')
FONT_SIZE = re.compile(r'font-size\s*:\s*([\d.]+(?:px|rem|em))|fontSize\s*:\s*([\d.]+)|\btext-(xs|sm|base|lg|xl|[2-9]xl)\b|\btext-\[(\d+(?:px|rem))\]')
FONT_FAMILY = re.compile(r'font-family\s*:\s*([^;}\n]+)|fontFamily\s*:\s*[\'"`]([^\'"`]+)')
PRESSABLE = re.compile(r'<(Pressable|TouchableOpacity|TouchableHighlight|TouchableWithoutFeedback)\b')
A11Y_LABEL = re.compile(r'accessibilityLabel\s*=|aria-label\s*=')
COMMENT_START = ('//', '#', '/*', '*', '<!--', '--')


def norm_radius(val):
    """'16px' (CSS) and 16 (React Native) are the same radius; compare them as one value."""
    v = val.strip().rstrip(';').strip()
    m = re.fullmatch(r'(\d+(?:\.\d+)?)(px)?', v)
    return (m.group(1).rstrip('0').rstrip('.') if '.' in m.group(1) else m.group(1)) + 'px' if m else v


def iter_files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith('.')]
            for f in files:
                if os.path.splitext(f)[1].lower() in EXTS:
                    yield os.path.join(root, f)


def scan(paths, max_per_rule=8):
    findings = defaultdict(list)          # rule_id -> [(file, line_no, snippet)]
    counts = defaultdict(list)            # count_rule_id -> [(file, line_no, snippet)]
    rule_meta = {r[0]: r for r in LINE_RULES}
    hex_all, hex_nontheme = Counter(), Counter()
    radii, font_sizes, families = Counter(), Counter(), Counter()
    pressables = labels = 0
    files_scanned = 0

    for path in iter_files(paths):
        try:
            if os.path.getsize(path) > MAX_BYTES:
                continue
            with open(path, encoding='utf-8', errors='ignore') as fh:
                lines = fh.readlines()
        except OSError:
            continue
        files_scanned += 1
        ext = os.path.splitext(path)[1].lower()
        is_theme = bool(THEME_HINT.search(path))

        for i, raw in enumerate(lines, 1):
            line = raw.rstrip('\n')
            stripped = line.strip()
            if not stripped:
                continue
            is_comment = stripped.startswith(COMMENT_START)
            snippet = stripped[:140]

            for rid, name, sev, rx, exts, fix, skip in LINE_RULES:
                if exts is not None and ext not in exts:
                    continue
                if rid in ('emoji-icon', 'copy-cliche', 'placeholder') and is_comment:
                    continue
                if rx.search(line) and not (skip and skip.search(line)):
                    findings[rid].append((path, i, snippet))

            # overshoot cubic-bezier
            for m in CUBIC.finditer(line):
                try:
                    y1, y2 = float(m.group(2)), float(m.group(4))
                    if y1 > 1 or y2 > 1 or y1 < 0 or y2 < 0:
                        findings['bounce-easing'].append((path, i, snippet))
                except ValueError:
                    pass

            for rid, name, sev, thresh, rx, fix in COUNT_RULES:
                if rid in ('arrow-cta', 'middle-dot-meta') and is_comment:
                    continue
                if rx.search(line):
                    counts[rid].append((path, i, snippet))

            for hm in HEX.finditer(line):
                h = hm.group(0).lower()
                if len(h) == 4:
                    h = '#' + ''.join(c * 2 for c in h[1:])
                hex_all[h] += 1
                # a CSS custom property definition (--token: #hex) IS the theme, wherever it lives
                decl_start = max(line.rfind(';', 0, hm.start()), line.rfind('{', 0, hm.start())) + 1
                is_token_def = line[decl_start:hm.start()].lstrip().startswith('--')
                if not is_theme and not is_token_def:
                    hex_nontheme[h] += 1

            if ext in WEB:
                for m in RADIUS_TW.finditer(line):
                    val = m.group(1) or 'DEFAULT'
                    if val not in ('none', 'full'):
                        radii['rounded-' + val] += 1
                for m in RADIUS_CSS.finditer(line):
                    val = m.group(1).strip()
                    if val not in ('0', '50%', '9999px', '999px', 'inherit'):
                        radii[norm_radius(val)] += 1
            if ext in JSLIKE:
                for m in RADIUS_RN.finditer(line):
                    radii[norm_radius(m.group(1))] += 1

            for m in FONT_SIZE.finditer(line):
                val = next(g for g in m.groups() if g)
                font_sizes[val] += 1
            for m in FONT_FAMILY.finditer(line):
                fam = (m.group(1) or m.group(2) or '').split(',')[0].strip().strip('\'"')
                if fam and not fam.startswith(('var(', 'inherit', '$', '{')):
                    families[fam] += 1

            if ext in JSLIKE:
                pressables += len(PRESSABLE.findall(line))
            labels += len(A11Y_LABEL.findall(line))

    # ---- assemble results
    results = []
    for rid, hits in findings.items():
        _, name, sev, _, _, fix, _ = rule_meta[rid]
        results.append({'id': rid, 'name': name, 'severity': sev, 'count': len(hits), 'fix': fix,
                        'hits': [{'file': f, 'line': n, 'snippet': s} for f, n, s in hits[:max_per_rule]]})
    for rid, name, sev, thresh, _, fix in COUNT_RULES:
        hits = counts.get(rid, [])
        if len(hits) >= thresh:
            results.append({'id': rid, 'name': name, 'severity': sev, 'count': len(hits), 'fix': fix,
                            'threshold': thresh,
                            'hits': [{'file': f, 'line': n, 'snippet': s} for f, n, s in hits[:max_per_rule]]})

    metrics = {
        'files_scanned': files_scanned,
        'distinct_hex_colors': len(hex_all),
        'distinct_hex_outside_theme_files': len(hex_nontheme),
        'top_hex': hex_all.most_common(8),
        'distinct_font_sizes': len(font_sizes),
        'font_sizes': font_sizes.most_common(12),
        'font_families': families.most_common(8),
        'radius_values': radii.most_common(8),
        'pressables': pressables,
        'accessibility_labels': labels,
    }

    # metric-derived findings
    if len(hex_nontheme) > 12:
        results.append({'id': 'palette-sprawl', 'name': 'Palette sprawl / hardcoded colors outside theme',
                        'severity': 'M', 'count': len(hex_nontheme),
                        'fix': 'Move colors into one tokens file; brand set ≤3 over semantic roles.', 'hits': []})
    if len(font_sizes) > 10:
        results.append({'id': 'type-sprawl', 'name': 'Type-scale sprawl', 'severity': 'M',
                        'count': len(font_sizes),
                        'fix': 'Collapse to one scale (platform text styles or a modular web scale).', 'hits': []})
    total_r = sum(radii.values())
    if total_r >= 10:
        top_val, top_n = radii.most_common(1)[0]
        if top_n / total_r >= 0.75:
            results.append({'id': 'one-radius', 'name': f'One radius everywhere ({top_val} = {top_n}/{total_r})',
                            'severity': 'M', 'count': top_n,
                            'fix': 'Radius by role: controls small, containers larger, sheets largest, chips capsule.',
                            'hits': []})
    if pressables >= 5 and labels == 0:
        results.append({'id': 'no-a11y-labels', 'name': f'{pressables} pressables, 0 accessibility labels',
                        'severity': 'M', 'count': pressables,
                        'fix': 'Add accessibilityLabel/accessibilityRole to icon-only controls.', 'hits': []})

    results.sort(key=lambda r: (SEV_ORDER[r['severity']], -r['count']))
    return results, metrics


def to_markdown(results, metrics, paths):
    sev_counts = Counter(r['severity'] for r in results)
    out = [f"# Slop scan — {', '.join(paths)}",
           f"Files scanned: {metrics['files_scanned']}  |  Tells flagged: "
           f"H {sev_counts.get('H', 0)} · M {sev_counts.get('M', 0)} · L {sev_counts.get('L', 0)}",
           "> Review prompts, not verdicts. Keep anything the brief deliberately asks for.", ""]
    for sev in ('H', 'M', 'L'):
        group = [r for r in results if r['severity'] == sev]
        if not group:
            continue
        out.append(f"## {SEV_NAME[sev]}")
        for r in group:
            out.append(f"- **{r['name']}** [{r['id']}] ×{r['count']} → {r['fix']}")
            for h in r['hits']:
                out.append(f"    - {h['file']}:{h['line']}  `{h['snippet']}`")
            shown = len(r['hits'])
            if r['hits'] and r['count'] > shown:
                out.append(f"    - … +{r['count'] - shown} more")
        out.append("")
    m = metrics
    out += ["## Metrics",
            f"- Distinct hex colors: {m['distinct_hex_colors']} (outside theme files: {m['distinct_hex_outside_theme_files']})",
            f"- Top colors: {', '.join(f'{c}×{n}' for c, n in m['top_hex']) or '—'}",
            f"- Distinct font sizes: {m['distinct_font_sizes']} — {', '.join(f'{s}×{n}' for s, n in m['font_sizes']) or '—'}",
            f"- Font families: {', '.join(f'{f}×{n}' for f, n in m['font_families']) or '—'}",
            f"- Radius values: {', '.join(f'{v}×{n}' for v, n in m['radius_values']) or '—'}",
            f"- Pressables: {m['pressables']} · accessibility labels: {m['accessibility_labels']}"]
    if not results:
        out.insert(3, "No tells flagged by the static scan. Still review screenshots — most slop is visual.\n")
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('paths', nargs='+')
    ap.add_argument('--json', action='store_true', help='machine-readable output')
    ap.add_argument('--max-per-rule', type=int, default=8)
    a = ap.parse_args()
    missing = [p for p in a.paths if not os.path.exists(p)]
    if missing:
        sys.exit(f"Path not found: {', '.join(missing)}")
    results, metrics = scan(a.paths, a.max_per_rule)
    if a.json:
        print(json.dumps({'findings': results, 'metrics': metrics}, indent=2, ensure_ascii=False))
    else:
        print(to_markdown(results, metrics, a.paths))


if __name__ == '__main__':
    main()
