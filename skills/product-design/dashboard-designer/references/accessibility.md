# Accessibility

Accessibility is a **hard constraint that improves the design** — it forces the near-black backgrounds, off-white text, second-channel encoding, and clear focus states that also read as premium. Treat this as a gate before shipping, checked in **both** themes.

## Table of contents
1. Contrast thresholds
2. Never encode by color alone
3. Colorblind-safe design
4. Dark-mode specifics
5. Focus & keyboard
6. Screen readers: charts & tables
7. Motion & sizing
8. Pre-ship accessibility checklist

---

## 1. Contrast thresholds (WCAG 2.1 AA)

- **4.5:1** — normal body text.
- **3:1** — large text (≥18pt, or ≥14pt bold).
- **3:1** — **UI components and graphical objects** (SC 1.4.11 Non-text Contrast): input/card borders, focus rings, toggle states, **and chart lines, bars, and pie-slice edges** — the parts of a graphic "required to understand the content."
- Thresholds are **not rounded**: 2.999:1 fails 3:1.
- **Verify against the elevated surface**, not just the base. Body text on a card that sits on `#1C1C1C` must pass against `#1C1C1C`.

## 2. Never encode by color alone

The most common finance failure: gain/loss shown only by red/green. Every colored meaning needs a **second channel**:
- gain/loss → `+`/`−` sign and/or ▲/▼ arrow and/or label ("Up"/"Churn")
- status → icon and/or text label inside the pill
- chart series → direct labels, dashes/patterns, or markers so lines are told apart without color

**Grayscale test:** desaturate the whole screen. If gain vs. loss and every status are still distinguishable, you pass.

## 3. Colorblind-safe design

- Red-green deficiency affects **~8% of men, ~0.5% of women** (~99% of all color-blindness). Desaturated red/green is the worst case.
- Keep green/red for gain/loss (users expect it) **but** always add the second channel above.
- When color must carry the whole load (unlabeled multi-series chart), switch to **blue/orange** (blue is safest) or the **Okabe–Ito** palette (`#E69F00 #56B4E9 #009E73 #F0E442 #0072B2 #D55E00 #CC79A7 #000000`).
- For diverging scales (variance, waterfalls) prefer **RdBu**/**PiYG** over RdYlGn.
- Test with a simulator: Coblis, or Chrome DevTools → Rendering → "Emulate vision deficiencies" (protanopia, deuteranopia, tritanopia, achromatopsia).

## 4. Dark-mode specifics

- **No pure black** background (halation, OLED smear) — `#0A0A0A`–`#121212`.
- **No pure white** body text on near-black — it vibrates; use `#EDEDED`/`#E4E4E7`.
- Saturated accents glow on dark — desaturate/lighten per theme.
- **Recompute all ratios for dark** — passing on white ≠ passing on dark gray.

## 5. Focus & keyboard

- **Visible focus ring**, ≥3:1 against adjacent colors. A two-tone or offset ring works on any background (light-outer + dark-inner, or an `outline-offset` gap).
- **Full keyboard navigation:** every action reachable and operable via keyboard; logical tab order; no keyboard traps.
- Provide a **command palette (`⌘K`)** as a power-user accelerator — expected in premium tools (Linear, Mercury).
- Interactive targets ≥ **44×44px**.

## 6. Screen readers: charts & tables

- **Tables:** real `<table>` semantics — `<th scope="col">`/`<th scope="row">`, `<caption>`. Don't fake tables with divs.
- **Charts:** provide a **text summary** or a **"view as table"** alternative for each chart. WCAG's own guidance: a proper long-description/table alternative can exempt the graphic from some contrast burden and makes the data available to non-visual users.
- Give **meaningful `aria-label`s** to icon-only controls and status icons.
- Announce async updates with an `aria-live` region where a value changes after load.

## 7. Motion & sizing

- Honor **`prefers-reduced-motion`**: drop non-essential animation, avoid charts redrawing/counters ticking on every render.
- Body text ≥ **14–16px**; don't disable zoom; support 200% zoom without loss of content.

## 8. Pre-ship accessibility checklist

- [ ] All body text ≥ 4.5:1; large text/UI/chart series ≥ 3:1 — checked in **both** themes and against **elevated** surfaces.
- [ ] No meaning by color alone (grayscale test passes) — signs/arrows/labels on gain-loss and status.
- [ ] Colorblind simulator pass (deuteranopia + protanopia at minimum).
- [ ] Visible 3:1 focus rings on every interactive element; full keyboard nav; `⌘K` if power-user tool.
- [ ] Charts have a text/table alternative; tables use semantic markup with headers + caption.
- [ ] Dark: no pure black bg, no pure white text; light: navy-ink headings not pure black.
- [ ] `prefers-reduced-motion` respected; no decorative/looping motion.
- [ ] Touch targets ≥ 44px; text ≥ 14px; 200% zoom works.
