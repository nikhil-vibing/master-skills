---
name: dashboard-designer
description: >-
  World-class design system for building premium, accessible financial and data dashboards — the
  repeatable patterns behind Stripe, Mercury, Ramp, Linear, and Bloomberg. Use whenever the user wants to
  design, build, improve, redesign, or critique a dashboard, admin panel, analytics or reporting view, KPI
  or metrics display, data-visualization interface, or any screen showing financial/business data (revenue,
  MRR/ARR, cash flow, transactions, churn, stat cards, charts, tables) — in React, HTML, or as design
  guidance. Trigger even when "dashboard" isn't said: "show these metrics", "a page for our numbers", "make
  this look premium", "monitor our financials", "stat cards", "a revenue view", "why does my dashboard look
  cheap/generic" all apply. Covers color and theming (light + dark), typography and number formatting,
  layout and density, chart selection, component anatomy, and WCAG accessibility, with concrete hex values,
  spacing, and specs ready to apply.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Dashboard Designer

A design system for building **premium, trustworthy, accessible** dashboards for high-stakes data — especially company financials that decision-makers (CFOs, founders, operators) use to move real money.

The premium feeling is **manufactured, not magical**. The best financial dashboards converge on the same repeatable system. This skill encodes that system so you can apply it deliberately instead of guessing.

## The three pillars

Every decision serves one of these. When in doubt, ask which pillar a choice advances:

1. **Premiumisation** — restraint, craft, and consistency that make an interface feel expensive and trustworthy.
2. **Data visualization** — the right chart/table for the data, styled to reveal signal and kill noise.
3. **Accessibility** — WCAG-compliant contrast, never-color-alone encoding, keyboard + screen-reader support. This is a *constraint that improves the design*, not a tax on it.

## Core principle: copy the system, not the screenshot

Mediocre dashboards are cheap because they lack a system — random spacing, three accent colors, proportional numbers that don't align, shadows everywhere. Great ones share a small set of hard rules. **Internalize these seven cross-cutting patterns; they matter more than any individual spec:**

1. **One accent color, spent like money.** A single vivid accent appears *only* on the primary action, the active state, or the number that matters — never decoratively. Everything else is a near-monochrome neutral scale. (Stripe indigo, Ramp chartreuse, Linear lavender — each uses exactly one.)
2. **Tabular lining numerals on every figure.** Money must align on the decimal so columns are scannable and `$1,111.11` isn't visually shorter than `$999.99`. Non-negotiable: `font-variant-numeric: tabular-nums lining-nums;`.
3. **Elevation is tonal, not shadowed** (in dark mode). Shadows die on dark backgrounds. Layer surfaces by stepping each higher level ~5–8% lighter, separated by hairline borders — not drop shadows.
4. **An 8px spacing rhythm, always on-scale.** `4 / 8 / 12 / 16 / 24 / 32 / 48 / 64`. Never invent a 15px. More space *around* a group than *within* it.
5. **A locked KPI-card anatomy.** Uppercase muted label → hero number (2–3× the label) → colored delta with a **+/− sign or arrow** → optional sparkline. Same anatomy on every card so users don't re-learn.
6. **Never encode meaning by color alone.** Gain/loss and status always carry a second channel (sign, arrow, icon, label). ~8% of men have red-green color-vision deficiency; the whole dashboard must read in grayscale.
7. **Design the states, not just the happy path.** Skeleton loading, empty, error, and "filtered-to-nothing" states are ~80% of perceived polish and the fastest way to feel expensive. Most templates ship none.

## The design workflow

Work through these in order. Don't jump to pixels before the tokens are set.

### 1. Understand the user and the job
Ask (or infer) who reads this and what decision it drives. A **CFO board view** wants an airy glance layer of a few big numbers; a **trader/ops monitor** wants Bloomberg-density with everything visible at once. The answer is usually **layered**: an airy, scannable KPI glance layer up top, dense detail tables below. Decide the density posture before anything else — see `references/product-playbook.md`.

### 2. Lock the token system FIRST
Before building any component, establish the semantic design tokens for **both** light and dark themes: surfaces (base/raised/overlay), text (primary/secondary/muted), borders, accent, positive, negative, focus. Components reference tokens, never raw hex. A ready-to-use starter lives in `assets/design-tokens.css` — adapt its accent to the brand. Full guidance and concrete values: `references/color-and-theming.md`.

### 3. Set typography and number formatting
Pick one clean sans with true tabular figures (Inter, IBM Plex Sans, SF Pro, Söhne). Define the type scale, make the hero KPI 2–3× its label, and standardize number formatting (abbreviate on cards `₹15.2K`, full precision in tables `₹15,200.00`). Details: `references/typography-numbers-layout.md`.

### 4. Lay out with grid, spacing, and hierarchy
Inverted pyramid: most important number top-left (F/Z scan). Glance layer → trend charts → detail tables. Sticky filters and table headers. 12-column shell, responsive KPI card grid. Details: `references/typography-numbers-layout.md`.

### 5. Choose and style the visualizations
Match chart to data: line/area for trends, **waterfall for MRR/ARR movement bridges**, stacked bars for composition, sparklines in cards, tables for auditable detail. Strip chart junk, keep zero baselines, ensure every series clears 3:1 contrast. Component anatomy for cards, charts, tables, pills, and states: `references/components.md`.

### 6. Run the accessibility pass
This is a gate, not an afterthought. Check both themes in a contrast checker and a colorblind simulator. Full checklist: `references/accessibility.md`.

### 7. Polish
Purposeful 200–500ms micro-interactions, data-freshness timestamp + active-filter summary, consistent radii and optical alignment, all four component states present. Remove decorative motion. See the "premium feel" section of `references/product-playbook.md`.

## Reference map — read the file that matches the task

Load only what you need:

| File | Read it when you need… |
|------|------------------------|
| `references/color-and-theming.md` | Concrete color tokens, dark/light values, surface elevation, dataviz palettes, the red/green problem, dual-theme architecture. |
| `references/typography-numbers-layout.md` | Type scale, tabular numerals, number/currency formatting, spacing scale, grid, density, sticky headers, freshness stamps. |
| `references/components.md` | Anatomy + specs for KPI cards, financial tables, waterfall/line/bar charts, status pills, and loading/empty/error/success states. |
| `references/accessibility.md` | The full WCAG pre-ship checklist with contrast thresholds, colorblind rules, focus/keyboard, and chart/table screen-reader guidance. |
| `references/product-playbook.md` | Reverse-engineered patterns from Stripe, Mercury, Ramp, Linear, Bloomberg, Tremor, Carbon; the density decision; and the "premium feel" intangibles. |
| `assets/design-tokens.css` | A drop-in CSS custom-property token set for light + dark to adapt and build on. |

## Pre-ship checklist

Before calling a dashboard done, confirm:

- [ ] Exactly **one** accent color, used only where it earns attention.
- [ ] Every number uses **tabular lining figures**; currency columns are right-aligned and decimal-aligned.
- [ ] Spacing is entirely on the 4/8px scale.
- [ ] Dark-mode elevation uses lighter surfaces + hairline borders, **not** shadows; background is near-black (`#0A0A0A`–`#121212`), never pure `#000`; text is off-white, never pure `#FFF`.
- [ ] Gain/loss and status carry a **non-color** cue (sign, arrow, icon, label). The dashboard reads in grayscale.
- [ ] Every KPI has context (delta vs. prior period **and** a trend).
- [ ] MRR/revenue movement is a **waterfall**, not a bar chart; charts have zero baselines and no junk.
- [ ] Tables: right-aligned numbers, bold totals row, sticky header, hairline rules.
- [ ] Contrast passes in **both** themes: 4.5:1 text, 3:1 large text / UI components / chart series — verified against the *elevated* surface, not just the base.
- [ ] Visible 3:1 focus rings; full keyboard nav; charts have a text/table alternative.
- [ ] Skeleton, empty, error, and success states all exist.
- [ ] `prefers-color-scheme` respected with a persisted user override; `prefers-reduced-motion` honored.

## Adapting to an existing product

When improving a dashboard that already exists (e.g., a dark, green-accented revenue dashboard), don't rebuild from scratch — audit it against the seven core patterns and the checklist, then fix the highest-leverage gaps first (usually: tabular numerals, color-alone encoding, missing deltas, shadow-based dark elevation, and absent loading/empty states). Keep the brand accent; discipline *where* it's used rather than replacing it.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
