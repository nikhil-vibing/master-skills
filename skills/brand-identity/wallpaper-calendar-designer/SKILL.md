---
name: wallpaper-calendar-designer
description: Designs, art-directs, critiques and plans production for premium "wallpaper-grade" calendars people hang as room decor (poster, art, riso, halftone, collage, branded, creator or portrait calendars), built on research into Stendig, Pirelli, riso studios, Japan's calendar awards, K-pop Season's Greetings, Gen Z room culture and the Indian market. Use whenever someone wants to design, concept, audit or price a calendar that looks cool, aesthetic or premium; a year-at-a-glance poster, monthly wall calendar, family planner, desk or tear-off calendar; a branded or corporate calendar; a calendar with a person's photo; or asks why their calendar looks cheap, what Gen Z wants on a wall, or how to print, finish, package and launch a calendar. Use it even if they only say "make my calendar look like a poster".
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Brand Identity & Art Direction"
---

# Wallpaper-Grade Calendar Designer

A calendar becomes something people hang as decor when it is **designed as a poster first and a planner second**. The image, the year numerals and one strong texture carry the identity. The date grid is a quiet, precise second layer. The best ones are built to keep working as art after December and to look good in a phone photo.

This skill turns that into a repeatable method: brief → thesis → visual system → layout → production → launch → checklist audit.

## Reference files (read as needed)

| File | Read when |
|---|---|
| `references/craft.md` | Designing: concept, hierarchy, type, grids, colour, image treatment, texture, regional traditions |
| `references/portrait-treatments.md` | The calendar features a person, family, founder or creator photo |
| `references/production-india.md` | Choosing format, size, print method, paper, finish, binding, packaging, cost and price |
| `references/market.md` | Market questions, competitors, best sellers, where to sell, India opportunity, market-size claims |
| `references/branded-genz.md` | Brand/creator/corporate calendars, how to integrate a brand, launch and marketing, Gen Z psychology and 2026–27 trends |
| `references/checklist.md` | Final audit, critique of an existing calendar, or a pass/fail report |

For a quick critique, read `checklist.md` first. For a full design job, read `craft.md` → (portrait file if relevant) → `production-india.md` → `checklist.md`.

## The five non-negotiables

1. **Poster test.** Cover the grid with your hand. If what remains isn't something you'd hang, the calendar fails.
2. **One hero per sheet.** One face, one animal, one object, or one giant numeral. It must read at phone-thumbnail size.
3. **Limited palette.** 2–4 inks (ideally spot/Pantone/riso), plus one functional accent for Sundays/holidays.
4. **One signature texture, two at most.** Halftone *or* riso grain *or* collage *or* engraving *or* dither, from real scans, not generic filters. Stacking every effect looks chaotic, not premium.
5. **An impeccable grid.** Small and calm, but tabular figures, aligned columns, correct dates, a deliberate week start, region-correct holidays. One date error destroys trust.

## Hierarchy model (every sheet)

1. **Hero layer** — 60–80% of the sheet: image or giant numeral.
2. **Display type** — year or month name, huge, often condensed, cropped or bleeding off the edge, interacting with the image.
3. **Grid layer** — small, quiet, one colour, highly aligned. Never in the display face.
4. **Meta layer** — brand, edition number, credits, moon phases, holidays, in micro-type.

## Workflow

### Step 1 — Brief (ask only what's missing)
- **Product:** single-sheet year poster, 12-month wall, family planner, desk, tear-off, strip, digital lockscreen?
- **Audience and room:** Gen Z bedroom/hostel, family living room, office, client gift?
- **Owner:** personal, brand, creator, corporate commission? How visible should the brand be (see the ladder in `branded-genz.md`)?
- **Imagery:** illustration, photography, a specific person, type-only?
- **Region:** country/state (holidays), language(s), week start.
- **Run size and budget:** 1, 50–200, 500+? Target retail price?
- **References:** if the user shares a moodboard, name the threads it shares (numerals, textures, palettes, layouts) before proposing.

If the user is unreachable or says "just go", state the assumptions you took and continue.

### Step 2 — Thesis
Write a one-line idea that explains all twelve pages before any visual decision. Examples: Pirelli 2026 "Elements"; Morisawa 2026 "kerning" with 12 designers; Risotto's Year-of-the-Horse with lunar phases; "a year in the life of…", "12 moods of…", "the family as a band poster". Offer 2–3 thesis options when the brief is open.

### Step 3 — Visual system
Pick and state, as a spec:
- **Texture/image treatment** (one): halftone, duotone, riso, collage, dither/ASCII, engraving, line art, moon/astro diagram.
- **Palette:** named inks with hex + Pantone approximation, which ink is the grid, which is the functional accent.
- **Display type:** heavy condensed grotesque / compressed sans / stencil / wood-type / custom-drawn numerals.
- **Grid type:** neutral sans or mono with tabular figures, one weight (+ bold for Sundays/holidays).
- **Paper:** uncoated 200–300 gsm, natural/cream/kraft.
- **One finish** at most: foil numerals, deboss, or spot UV.

Default recommendation when the user has no strong preference: two-spot-colour duotone or coarse halftone hero + oversized condensed year numerals + scanned paper/riso grain + neutral sans grid with tabular figures. It matches the current moodboard language, prints well on two-Pantone offset, and flatters portraits.

### Step 4 — Layout
Choose the grid structure (see `craft.md` §4): 3×4 / 4×3 / 6×2 year poster, vertical strip, image-over-grid monthly, full-bleed with grid in a quiet zone, horizontal/linear planner, 18-month. Specify sheet size, margins, grid zone, hero zone, where the numerals sit relative to the hero, and the meta strip. Keep the same grid position on all 12 sheets.

When producing a visual mockup in-session, follow the session's design-output rules (e.g. a Design artifact). Use real, computed dates for the target year; never hand-type a calendar grid. Run `scripts/calendar_grid.py <year> [--sunday] [--json out.json]`, which prints the weekday of 1 January, the leap-year status and all 12 months, each padded to 6 weeks so every sheet shares one grid height.

### Step 5 — Function pass
- Legibility at 1.5–2 m: month name roughly 25 mm cap height per 3 m of viewing distance; dates clearly legible at 2 m.
- Week start stated; weekends/holidays treated consistently.
- Holidays: verify against official lists for the year (for India: central gazetted + restricted lists + the relevant state list; flag moon-dependent dates such as Eid "subject to change"). Never invent holiday dates; if you cannot verify, say so and leave a clearly marked placeholder.
- Writable cells if it's a planner (uncoated stock, cells big enough).

### Step 6 — After-life
Design how the object survives the year: trim-off or perforated art panels, a frame-ready ratio (A4, A3, 11×14, 12×18), or a year poster that works as typography art. Mention reuse (Stendig months as wrapping paper; Mezzaluna images cut into prints).

### Step 7 — Production, price, packaging
Use `production-india.md`: method by run size, paper, binding/hanging (renter-friendly options), packaging (envelope/mailer, edition card, sticker sheet or mini-print, QR to matching lockscreen), cost per unit and price band.

### Step 8 — Launch (if it's sold or gifted at scale)
Use `branded-genz.md` §4: theme reveal, process content, numbered edition, short pre-order window, ship before 1 January, wall-photo reposts, annual series numbering.

### Step 9 — Audit
Run `checklist.md` and report pass/fail per item with one-line fixes. Do this for the user's own work when they ask for critique too.

## Output formats

- **Concept pitch:** 2–3 directions, each with thesis, visual system spec, layout sketch description, and why it fits the audience.
- **Design spec / handoff:** sizes, bleed (3 mm), margins, grid, type sizes, ink list, paper, finish, binding, file specs (CMYK or spot separations, 300 ppi images, outlined/embedded fonts).
- **Critique:** checklist table + the 3 highest-impact fixes first.
- **Image-generation prompts** (if asked): describe the treatment explicitly (e.g. "coarse round halftone, two-ink duotone navy and fluoro pink on cream uncoated paper, slight riso misregistration, oversized condensed numerals 2027 behind the subject") and never render the date grid with an image model; set the grid as real type.

## Things this skill never does
- Never prints a plain glossy full-colour photo above a default grid and calls it premium.
- Never uses the display face for the grid.
- Never ships unverified dates or holidays.
- Never treats market-size numbers as reliable (they conflict by an order of magnitude; see `market.md`).
- Never reproduces another studio's or brand's calendar, characters or artwork; reference the *principles*, design original work.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
