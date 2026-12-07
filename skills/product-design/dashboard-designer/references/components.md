# Component Anatomy

Specs for the recurring building blocks of a financial dashboard. Each is a locked pattern — reuse it identically so users learn it once.

## Table of contents
1. KPI / stat card
2. Financial data table
3. Chart selection (which chart for which data)
4. Chart styling (kill the junk)
5. Waterfall chart (MRR/ARR movement)
6. Status pills / badges
7. Loading, empty, error & success states

---

## 1. KPI / stat card

**Fixed four-part anatomy — never vary the order:**
```
┌─────────────────────────────────┐
│ GROSS COLLECTED            [ico] │  ← label: 11–13px uppercase, muted, +tracking
│                                  │
│ ₹15,200.00                       │  ← hero value: 28–48px, tabular, weight 600–700
│                                  │
│ ▲ +12.4% vs last period          │  ← delta: colored + SIGN/ARROW, secondary size
│ ╱╲___╱‾‾╲__                      │  ← sparkline: 8–12 periods, no axes (optional)
└─────────────────────────────────┘
```
Rules:
- **Label** small, uppercase, muted; optional small icon top-right in a tinted chip.
- **Hero value** is the visual anchor: 2–3× the label, tabular numerals, brand-neutral color (reserve the accent for *one* headline number, not all).
- **Delta** vs. prior period or target, always with a `+/−` sign **and** an ▲/▼ arrow (never color alone). Add the comparison basis ("vs last 30 days").
- **Sparkline** shows shape without axes; keep it one quiet color.
- **Limit the glance layer to 4–8 cards.** More causes the "Christmas tree effect" where nothing stands out.
- Card: chosen radius (e.g., 12px), 16–24px padding, hairline border, tonal raised surface (dark) or white + soft shadow (light).

**Context rule:** every KPI needs a delta *and* a trend, because "above target but declining" ≠ "above target and accelerating."

## 2. Financial data table

The workhorse for auditable detail (transactions, tier earnings, customer movement).
- **Alignment:** left-align text (customer, tier, contact), **right-align all numeric/currency columns**; tabular figures throughout.
- **Chrome:** prefer thin 1px horizontal rules or generous row spacing over heavy gridlines. Reserve **zebra striping** for tall/wide tables where row-tracking is hard (controlled studies show striping helps accuracy on complex comparisons; color/in-cell bars help find maxima).
- **Totals row:** bold and visually separated (top border, slightly stronger surface).
- **Units in headers, not cells** ("Amount (₹)"), so cells stay clean.
- **Sticky header** on scroll; consider a sticky first column for wide tables.
- **Row height:** offer comfortable (~48px) and compact (~36px) via a toggle.
- **Status** as a pill with icon + label (see §6), not a bare colored dot.
- Include **sort**, **search/filter**, and an **Export CSV** affordance — finance users reconcile elsewhere.
- For long lists: virtualize, paginate, and use optimistic updates (Ramp's core table craft).

## 3. Chart selection

| Data / question | Use |
|---|---|
| Metric over time (MRR, cash, revenue) | Line or area chart |
| **How a total changed** (Start→New→Expansion→Churn→End) | **Waterfall** |
| Composition per period (New/Expansion/Contraction/Churn by month) | Stacked bar |
| Actual vs. target | Bullet chart |
| Trend inside a KPI card | Sparkline |
| Auditable detail / exact figures | Table |
| Part-to-whole (few parts) | Bar (usually beats pie); avoid pie >4 slices |

Default to the view that answers the user's top question first; don't make them hunt.

## 4. Chart styling (kill the junk)

Per Tufte / data-ink ratio:
- Remove most gridlines; keep axis labels light and few.
- **Never truncate a bar-chart baseline** — start bars at zero or you exaggerate movement. (Line charts may use a non-zero axis if clearly labeled.)
- No 3D, no heavy borders, no drop shadows on data.
- Line weight ~2px; markers only where they add meaning (e.g., the hovered point).
- Subtle gradient fills under area charts are fine if quiet.
- **Every series must clear 3:1** against the chart background (WCAG 1.4.11 covers chart lines and slices). Tune light/dark palettes separately.
- Tooltips: show the period, the exact (full-precision) value, and the delta; use tabular numerals.

## 5. Waterfall chart (MRR/ARR movement)

The canonical tool for a revenue bridge:
```
Start MRR → + New → + Expansion → + Reactivation → − Contraction → − Churn → End MRR
```
- **Anchors** (Start / End / Subtotal) in **neutral** gray/blue; **increases** green; **decreases** red — each with a `+/−` label so it's not color-dependent.
- Connect steps with thin connector lines.
- **Abbreviate** values (`₹14.2K`) and label every step.
- Break long walks with **subtotals** (e.g., "Gross New MRR") to avoid a "picket fence."
- Consider a diverging colorblind-safe palette (RdBu) if the audience skews accessibility-critical.

## 6. Status pills / badges

- Filled badge with **icon or text label + color** — never color alone.
- Contrast: badge fill vs. surrounding surface ≥ **3:1**, *and* text vs. fill ≥ **4.5:1**. If a fill is too light to hit 3:1, add a 1px border.
- Keep a small, fixed vocabulary of statuses with consistent colors (e.g., completed = green, pending = amber, failed = red, refunded = neutral).
- Match the pill radius to the global radius system (or fully rounded — but then all pills fully rounded).

## 7. Loading, empty, error & success states

**~80% of perceived polish. Most templates ship none — designing them is the fastest premium upgrade.**

- **Skeleton loading:** mirror the real layout (card rectangles, table rows) rather than a spinner. Data dashboards fetch from APIs and routinely exceed the ~1s "flow of thought" threshold where a blank screen or spinner feels broken; a structural placeholder preserves the sense of speed. Use skeletons for data-heavy panels; a spinner is fine only for sub-second actions.
- **Empty states — design all three:** new user (no data yet, with a next step), no results (genuinely zero), and **filtered-to-nothing** (tell them a filter is hiding data + a "clear filters" action).
- **Error states:** explain what failed and offer a retry; never a raw stack trace.
- **Success/confirmation:** brief, non-blocking (toast or inline), with tabular numerals if it echoes an amount.

Motion: 200–500ms, purposeful (hover lightening a surface, live validation, subtle transitions). **No** animated counters or charts that redraw on every load — decorative motion slows decisions and reads as cheap. Honor `prefers-reduced-motion`.
