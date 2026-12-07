# Color & Theming

Concrete color systems for premium financial dashboards, in both light and dark themes. All ratios below use the standard WCAG 2.1 contrast formula; **always re-verify chosen pairs in a checker after implementation**, especially against elevated surfaces.

## Table of contents
1. The token architecture (why semantic, not raw)
2. Neutral / gray ramp
3. Dark-mode surfaces & elevation
4. Light-mode surfaces & elevation
5. Accent + semantic colors (with hex + ratios)
6. The red/green problem and how to solve it
7. Data-visualization palettes
8. Dual-theme rules (why you can't invert)
9. Color psychology for trust

---

## 1. The token architecture

Define **semantic tokens**, give each a value *per theme*, and have components reference tokens only — never raw hex. This is how every mature system (IBM Carbon, Radix, Material) ships dual mode with a single swap.

Minimum token set:
```
--surface-base        (page canvas)
--surface-raised      (cards, sidebar)
--surface-overlay     (modals, dropdowns, tooltips)
--surface-hover       (row/card hover)
--text-primary
--text-secondary
--text-muted
--border-subtle
--border-strong
--accent              (brand; primary actions, active states)
--accent-hover
--positive            (gain / up / success)
--negative            (loss / down / error)
--warning
--focus-ring
```

A ready-to-use implementation is in `../assets/design-tokens.css`.

---

## 2. Neutral / gray ramp

Build an 8–10 step gray scale from near-white to near-black. Add a subtle tint (cool blue-gray reads "fintech"; warm reads "editorial/friendly"). Never use pure `#000` or pure `#FFF` as the extremes for surfaces or body text.

Cool neutral ramp (Tailwind slate-like), safe default for finance:
```
50  #f8fafc
100 #f1f5f9
200 #e2e8f0
300 #cbd5e1
400 #94a3b8
500 #64748b
600 #475569
700 #334155
800 #1e293b
900 #0f172a
950 #020617
```

De-emphasize with a lighter *color* or smaller size — not a thinner font weight. Avoid weights under 400 for UI.

---

## 3. Dark-mode surfaces & elevation

**Never pure black.** Use `#0A0A0A`–`#121212` as the base to avoid halation, OLED smear, and to let borders register. Material's canonical dark surface is `#121212`; Linear goes darker (`~#08090a` canvas). Step each higher layer ~5–8% lighter in luminance.

Recommended dark surface ladder:
```
--surface-base     #0A0A0A   (page)
--surface-raised   #141414   (cards, sidebar)   ~+4% L
--surface-overlay  #1C1C1C   (modals, dropdowns) ~+7% L
--surface-hover    #1F1F1F   (interactive hover)
--border-subtle    rgba(255,255,255,0.08)
--border-strong    rgba(255,255,255,0.14)
```

Dark text (off-white, never `#FFF`):
```
--text-primary     #EDEDED
--text-secondary   #A1A1AA
--text-muted       #71717A
```
`#EDEDED` on `#0A0A0A` ≈ 15:1 (comfortable, no vibration). If you use pure white on near-black, large display type can shimmer ("halation") — soften to `#EDEDED`/`#E4E4E7`.

**Critical:** verify body text contrast against the *highest elevated surface a card can reach*, not just the base. A ratio that passes on `#0A0A0A` may fail on `#1C1C1C`.

---

## 4. Light-mode surfaces & elevation

In light mode, elevation **can** use soft shadows again (they register on light backgrounds) *plus* a hairline border. Use a tinted canvas so white cards separate.

Recommended light surface ladder:
```
--surface-base     #F7F8FA   (page canvas — slightly off-white)
--surface-raised   #FFFFFF   (cards)
--surface-overlay  #FFFFFF   (modals; add shadow)
--surface-hover    #F1F5F9
--border-subtle    #E5E7EB
--border-strong    #D1D5DB
--shadow-card      0 1px 2px rgba(16,24,40,0.06), 0 1px 3px rgba(16,24,40,0.10)
```
Headings: use a deep navy-ink (`#0F172A` / `#0D253D`) rather than pure black — Stripe's signature. Body text `#334155`, muted `#6B7280`.

---

## 5. Accent + semantic colors

### Accent (brand)
Use exactly one. Appears on primary CTA, active nav/tab, focus ring, and the single number that matters. Everything else neutral.

Reference accents from best-in-class products (approximate): Stripe indigo `#635BFF`/`#533afd`, Ramp chartreuse `#E4F222`, Linear lavender `#5E6AD2`, Mercury indigo. For an **emerald/green** brand (e.g., a revenue dashboard):

```
Dark theme accent/positive:
  emerald-400  #34D399   ~10.3:1 on #0A0A0A   ✅ text + UI
  emerald-500  #10B981   ~7.8:1  on #0A0A0A   ✅ text + UI
  green-400    #4ADE80   ~11.4:1 on #0A0A0A   ✅

Light theme accent/positive:
  emerald-700  #047857   ~5.5:1 on #FFFFFF    ✅ text
  green-700    #15803D   ~5.0:1 on #FFFFFF    ✅ text
  emerald-600  #059669   ~3.8:1 on #FFFFFF    ⚠️ large text / icons / UI only — NOT body
```

**Rule:** the same semantic color needs *different hex per theme*. Dark themes need lighter/less-saturated accents; light themes need darker ones to hit 4.5:1.

### Negative / loss
```
Dark:  red-500  #EF4444   (~5.9:1 on #0A0A0A)
Light: red-600  #DC2626  or red-700 #B91C1C
```

### Warning
```
Dark:  amber-400 #FBBF24
Light: amber-600 #D97706
```

### Radix Colors alternative (hand-tuned per theme, APCA-based)
If you want a system that auto-solves per-theme steps: Radix `green` step 9 `#30A46C` (same both themes), on-dark text step 11 `#4CC38A`, on-light text step 11 `#18794E`. Radix ships 12-step scales × light/dark and is an excellent shortcut.

---

## 6. The red/green problem and how to solve it

Red-green color-vision deficiency affects **~8% of men and ~0.5% of women** (~1 in 12 / 1 in 200). Deuteranopia/protanopia make red and green look similar (brownish), and *desaturated* red/green is even harder. Since finance leans hard on green=gain / red=loss, this is the single most common accessibility failure.

**Two valid strategies:**

**A. Keep green/red (users expect it) + always add a second channel.** This is the default for finance. Pair every colored value with:
- a sign: `+₹2,700` / `−₹500`
- and/or an arrow: ▲ / ▼
- and/or a label: "Up" / "Churn"

**B. Switch to blue/orange when color must carry the whole load** (e.g., a two-series chart with no labels). Blue is the safest hue for color-blind viewers.

**Okabe–Ito colorblind-safe anchors** (use for categorical charts, or as a blue/orange gain-loss swap):
```
orange          #E69F00
sky blue        #56B4E9
bluish green    #009E73
yellow          #F0E442
blue            #0072B2
vermillion      #D55E00
reddish purple  #CC79A7
black           #000000
```

**Litmus test:** render the whole dashboard in grayscale. If gain vs. loss and status are still distinguishable, you're safe.

---

## 7. Data-visualization palettes

Tune light and dark dataviz palettes **separately** — computationally-picked palettes often look better in dark than light. Restrict chart backgrounds to your brightest/darkest surface so series keep 3:1.

- **Categorical** (distinct series, no order): max 5–7 hues. Use Okabe–Ito, Paul Tol's schemes, IBM Carbon's categorical palette, or ColorBrewer "Qualitative". Add dashes/markers/direct labels so lines are distinguishable without color.
- **Sequential** (low→high magnitude): Viridis or Cividis — perceptually uniform and colorblind-safe. Avoid rainbow/jet.
- **Diverging** (variance, waterfalls centered on zero): prefer **RdBu** or **PiYG** over RdYlGn for colorblind safety; anchor the neutral midpoint at true zero.

For a KPI-card multi-metric layout, it's fine to color each metric's sparkline with a muted tint of a categorical set (e.g., emerald for MRR, blue for ARR, amber for customers) — but keep it quiet.

---

## 8. Dual-theme rules (why you can't invert)

Dark mode is a *designed system*, not `filter: invert()`:

1. **Elevation flips direction.** Light mode raises with shadow; dark mode raises with *lighter* surfaces. Shadows are nearly invisible on dark.
2. **Accents must desaturate/lighten for dark.** A saturated accent that looks right on white "vibrates" (neon glow) on near-black. Lighten and slightly desaturate.
3. **Borders get lighter and more visible in dark.** Use `rgba(255,255,255,0.08–0.14)`.
4. **Recompute every contrast ratio per theme.** A button passing on white can fail on dark gray.
5. **Error red must feel equally urgent in both** without glowing — pick a per-theme red.
6. **Default to `prefers-color-scheme`**, let users override, and **persist** the choice.

**When each theme wins:** dark for long monitoring/trading sessions, low-light, OLED savings, and focusing on colorful charts; light for reports, printing, exports, dense long-form reading, and bright rooms. Ship both.

---

## 9. Color psychology for trust

- Blue / green → trust, stability, growth. Good for brand chrome and "healthy" metrics.
- Red → warning, loss, urgency. Reserve it; don't let neutral data bleed into red.
- Keep a report to **5–8 colors total**. Reserve one "pay attention" color and one risk color; render everything else in brand neutrals. Restraint *is* the premium signal.
