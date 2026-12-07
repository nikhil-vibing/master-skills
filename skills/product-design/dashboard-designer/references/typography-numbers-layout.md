# Typography, Numbers, Layout & Density

How to make numbers legible and aligned, and how to arrange a dashboard so the most important thing is seen first.

## Table of contents
1. Typeface selection
2. Type scale & hierarchy
3. Tabular lining numerals (the money rule)
4. Number & currency formatting
5. Spacing scale
6. Grid & responsive layout
7. Visual hierarchy & the inverted pyramid
8. Density (Bloomberg-dense vs. Mercury-airy)
9. Sticky headers, filters & freshness

---

## 1. Typeface selection

Pick **one** clean sans-serif with:
- true **tabular lining figures**,
- disambiguated `0/O` and `1/l/I`,
- multiple weights (400–700).

Strong choices: **Inter**, **IBM Plex Sans**, **SF Pro**, **Söhne** (Stripe/Mercury vibe), **Geist** (Vercel). Optionally add a monospace (IBM Plex Mono, SF Mono, Geist Mono) for IDs, invoice numbers, and API keys. Consider a uniwidth/multiplexed face (e.g., Recursive) so switching a number to bold doesn't reflow a column.

## 2. Type scale & hierarchy

Make the **hero KPI value 2–3× its label**. A workable scale:
```
micro-label   11–13px   uppercase, +0.04em tracking, muted color, weight 500
caption       12px
body          14–16px
subhead       18–20px   weight 600
section title 24px      weight 700
KPI value     28–48px   weight 600–700, tabular
display       48–64px   for a single hero figure
```
Tighten letter-spacing as size grows (Stripe: ~−0.01em at ≤26px down to −0.03em at display sizes). In dark mode, medium weight can read like semibold — consider dropping body one step.

## 3. Tabular lining numerals (the money rule)

**The single most important typographic rule for finance.** Proportional figures make `1` narrow and `8` wide, so currency columns don't align and totals look ragged. Use figures that are **lining** (uniform height) and **tabular** (uniform width):

```css
.numeric, td.num, .kpi-value {
  font-variant-numeric: tabular-nums lining-nums;
  /* or: font-feature-settings: "tnum" 1, "lnum" 1; */
}
```

Apply this to every account balance, transaction row, chart axis label, and KPI value — Stripe and Mercury put it on *every* money surface. Right-align numeric table columns so magnitudes stack and the eye compares place values.

## 4. Number & currency formatting

- **Abbreviate on cards, full precision in tables.** Card: `₹15.2K`, `$14.2M`, `1.2B`. Table/tooltip: `₹15,200.00`.
- **Match decimals to the decision.** Board-level revenue: no cents. A reconciliation table: cents.
- **Locale-aware:** use `Intl.NumberFormat` (grouping, currency symbol, sign display). Indian numbering groups differently (`₹1,50,000`) — respect the locale.
- **Negatives:** pick one convention and keep it — leading `−` or parentheses `(1,200)`. In colored contexts still include the sign (never rely on red alone).
- **Percentages & deltas:** show both the absolute and relative change where space allows (`+₹800 · +80%`), and a direction cue (▲/▼).
- **Align on the decimal** in columns; show trailing zeros (`700.00`, not `700`) so decimals line up.

## 5. Spacing scale

4px base, 8px rhythm. Only use:
```
4  8  12  16  24  32  48  64  (96, 128 for page sections)
```
Never an off-scale value (no 15px, no 7px). **More space around a group than within it** — this is what makes sections read as groups. Card internal padding 16–24px; gap between cards 16–24px; section gap 32–48px.

## 6. Grid & responsive layout

- **Page shell:** 12-column grid, max content width ~1440–1600px for wide dashboards, with a persistent left sidebar (nav) and top filter bar.
- **KPI strip:** responsive card grid — 4-up desktop → 2-up tablet → 1-up mobile.
- **Charts:** full-width for a single hero trend; 2-up for comparisons (e.g., MRR Trend beside Customer Count Trend).
- **Radii:** pick **one** primary radius (8, 10, or 12px) and lock it across cards, inputs, buttons, and pills. Inconsistent radii are a top "cheap" tell.
- Don't be a slave to the grid for bespoke modules (Linear's approach) — but everything still lands on the spacing scale.

## 7. Visual hierarchy & the inverted pyramid

- **Most important number top-left** (F/Z reading pattern).
- Order top→bottom: **glance layer** (KPI cards) → **trend charts** → **dense detail tables**. This mirrors how a CFO reads: headline first, then shape, then audit trail.
- Establish hierarchy with **size, weight, and color** — not boxes and dividers everywhere. Three levels of text color (primary/secondary/muted) does most of the work.

## 8. Density: Bloomberg-dense vs. Mercury-airy

Density is a deliberate choice tied to the user's job, not a default:
- **Airy** (Mercury) — few big numbers, generous whitespace. Right for occasional readers, board views, founders.
- **Dense** (Bloomberg) — maximum information per screen, zero clicks, instant loads. Right for traders/ops monitoring continuously; power users treat density as a feature.

**For most financial dashboards: layer both.** Keep the Overview/glance layer airy and scannable; let detail tables (transactions, customer movement) run dense. Offer a **comfortable/compact row-height toggle** so power users can compress tables. Structure any density with strong hierarchy (size/contrast/position) so it reads as organized, not cluttered.

## 9. Sticky headers, filters & freshness

- Keep the **filter row** (Date Range, Currency, Tier, Payment Type, etc.) and **table headers** sticky on scroll.
- Keep legends, filters, and tab bars in the **same position on every tab** — consistency lowers re-learning cost.
- **Stamp freshness and scope:** "Updated 14:32 UTC", the active date range, and any quirks ("Refunds excluded", "VAT included"). Showing scope and freshness is a strong trust signal in finance and cheap to add.
