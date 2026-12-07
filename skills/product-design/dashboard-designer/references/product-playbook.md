# Product Playbook & The Premium Feel

What the best-in-class products actually do, the density decision, and the intangibles that separate an expensive-feeling dashboard from a templated one.

## Table of contents
1. Reverse-engineered products
2. The density decision
3. The "premium feel" intangibles
4. Recommended tooling

---

## 1. Reverse-engineered products

Exact hex/spec values below are high-confidence approximations from third-party design-system extractions and observable UIs, not always official brand docs — trust the *patterns* more than the exact numbers.

**Stripe** — the reference for fintech craft. Near-monochrome light canvas; deep navy ink for headings (never pure black); one indigo accent (`~#635BFF`/`#533afd`) used sparingly. Depth via background tint shifts (white → `#f8fafd` → `#e5edf5`), not shadows; where shadows appear they're *brand-tinted* blue-gray, not neutral. **4px radius** on controls. Custom typeface, `tnum` on all numbers. Rebuilt its color system in perceptually-uniform CIELAB so vibrant colors still pass contrast — the model for "accessible AND premium." Migrated dashboard from card-based to card-less as complexity grew.

**Mercury** — best-in-class banking UI. Editorial-warm Stripe variant: cream/warm-gray canvas, one indigo action color, hairline tables, persistent left sidebar, **tabular numerals on every money surface**, ~36px balances with 13px uppercase eyebrow labels, `⌘K` palette. Mood: trustworthy, deliberate, unhurried. Cards: 8px radius, 1px border, no shadow.

**Ramp** — black-and-white editorial with one highlighter-chartreuse accent (`~#E4F222`) only on CTAs, live counters, active states. Flat, hairline-bordered, shadow-free; radii 6/10/12/16; spacing 8/12/16/24. Dense expense tables in a white environment. Core craft signal: transaction tables with filters, pagination, virtualization, optimistic updates.

**Linear** — the bar for premium dark UI. Deepest-black canvas (`~#08090a`), light-gray text (`~#f7f8f8`), one lavender accent (`~#5E6AD2`) on brand mark, focus rings, select CTAs. Custom display+text sans with aggressive negative tracking on large sizes; 8px scale; modular components over rigid grid. Publicly documents its craft/quality process; throughline is zero-bugs, dogfooding, relentless contrast tuning.

**Bloomberg Terminal** — the density extreme: black bg, dense multi-panel data, function-code grammar, instant loads, keyboard-first. UX team designs to "conceal complexity" and rolls changes out gradually because users make mission-critical decisions and hate disruption. Lesson: power users value information-per-screen and speed over minimalism — offer a dense mode, but organize density with hierarchy so it reads as structured, not cluttered.

**Also mirror:**
- **Tremor** (Vercel-acquired) — best open-source React library for exactly this: accessible KPI cards, area/bar charts, tables with built-in currency/percent formatting, on Radix + Tailwind. Great starting point for React builds.
- **IBM Carbon** — the enterprise reference for a fully tokenized dual-theme system (White / Gray-10 / Gray-90 / Gray-100) with a dedicated data-viz palette. Study its token structure.
- **Radix Colors** — 12-step, per-theme (light/dark), APCA-tuned scales; solves accessible color math for you.

## 2. The density decision

Decide density from the **user's job**, then usually **layer** it:
- Occasional reader / board view / founder → **airy** (Mercury): few big numbers, whitespace.
- Continuous monitoring / trading / ops → **dense** (Bloomberg): max info, zero clicks, instant.
- **Most CFO/revenue dashboards → both:** airy glance layer of KPIs on top, Bloomberg-dense detail tables below, with a comfortable/compact toggle. Structure density with size/contrast/position hierarchy so it never reads as clutter.

## 3. The "premium feel" intangibles

What separates expensive from templated:

- **Restraint** — one accent, one type family (maybe +mono for IDs), one locked radius, a 5–8 color palette total. Great UI is *systems and constraints*, not flourishes. Predefine colors/spacing/type/shadows/radii and always pick from the scale (Refactoring UI's core thesis).
- **Craft signals shared by Linear/Stripe/Vercel/Mercury/Raycast:** consistent corner radii, optical alignment, hairline borders, tasteful subtle gradients/glows, negative letter-spacing on display type, and invisible details (context menus, empty states, focus states).
- **States are ~80% of perceived polish** — skeleton, empty (incl. filtered-to-nothing), error, success. Templates skip these; designing them is the fastest premium upgrade.
- **Micro-interactions** 200–500ms, purposeful (hover lightening a surface, live validation). Never decorative; no animated counters or charts redrawing each load.
- **Perceived performance** — instant filter response, optimistic updates, skeletons over spinners for data-heavy panels. Sub-0.1s feels instant; ~1s is the limit for uninterrupted flow; ~10s is the limit for holding attention — API-fed panels routinely cross the 1s line, which is exactly where a structural skeleton beats a blank screen.
- **Trust cues** — data-freshness timestamp, active date-range and filter summary, scope notes ("Refunds excluded"). Finance users trust interfaces that show their provenance.
- **A design-token/system approach** underneath all of it, so consistency is automatic rather than hand-maintained.

## 4. Recommended tooling

- **Build (React):** Tremor for chart/KPI/table primitives; Radix UI + Radix Colors for accessible components and per-theme color; Tailwind for the spacing/type scale; `Intl.NumberFormat` for currency.
- **Color/contrast:** WebAIM Contrast Checker, Leonardo (Adobe), Radix Colors, ColorBrewer / Viz Palette for dataviz.
- **Colorblind testing:** Coblis, Chrome DevTools vision-deficiency emulation.
- **Typography:** Inter / IBM Plex / Geist / Söhne with `tabular-nums lining-nums`.
