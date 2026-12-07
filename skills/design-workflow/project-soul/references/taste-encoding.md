# Taste encoding: making the output not generic

Read this before writing anything aesthetic. This is where the skill earns its keep.

## Contents
1. Why AI output looks generic (the actual mechanism)
2. Register: the decision that reorients everything
3. Grounding in the subject
4. The default-slop inventory
5. References and anti-references
6. Vocabulary: the words that make instructions actionable
7. The one-risk rule
8. Reading images and mood boards
9. The shelf-life problem

---

## 1. Why AI output looks generic

Not a model-capability problem. A **vocabulary and defaults** problem, in two parts:

**The user's side.** People say "make it look good" because they lack the terms — *tinted neutrals, vertical rhythm, optical alignment, fluid type scale, register, density.* Underspecified input → the model fills the gap with its training-data average.

**The model's side.** Absent a specific instruction, the model reaches for the most-represented pattern in its training data. That's the average of every template, every Dribbble shot, every landing page. The average of everything is, by definition, the thing that looks like everything.

So generic output is not the model failing to try. It's the model correctly answering a question that wasn't asked precisely enough.

Two levers, and only two:
- **Specificity** — replace "modern" with values, references, and rules a model can act on.
- **Prohibition** — name the defaults and ban them. Positive instructions compete with the entire training distribution. Bans don't compete; they subtract.

Bans are the more reliable lever. Use both, but if you only have room for one, ban.

---

## 2. Register

**Brand surface** — design *is* the product. Launch pages, zines, identities, portfolios, event sites. Someone should remember it. Risk is required; being forgettable is the failure mode. Type can be expressive. Layout can break the grid. The hero is a *thesis*, not a headline-plus-button.

**Product surface** — design *serves* the task. Dashboards, settings, checkout, forms. Someone should get their job done and not notice the design. Restraint is required; being clever is the failure mode. Density, legibility, familiar patterns, no surprises.

Most projects have both. Say which surface each piece of work is. This one line prevents the two most common design failures — a boring launch page and an annoying dashboard — and an agent will never infer it correctly on its own.

---

## 3. Grounding in the subject

The strongest anti-generic move: make the design come from **what the thing actually is**.

A design about a *San Francisco zine* should smell of risograph ink, staples, flyposting, Muni maps, the specific ugliness of a Xerox at 3am. A design for a *payroll tool* has a world too: ledger paper, receipts, the dread of a deadline, the relief of a green checkmark.

So in the core, write the project's **world**: its materials, vernacular, textures, references, the physical objects it's adjacent to. This gives the agent somewhere to reach that isn't the training-data average. Without it, it designs "a website," and a website looks like every website.

Interview prompt that unlocks this: *"If this project were a physical object, what would it be made of, and where would you find it?"*

---

## 4. The default-slop inventory

Draw from this; **do not paste it wholesale**. Tailor to the project — a banned font is only worth banning if it's a plausible temptation here.

**Typography**
- Inter / Roboto / Open Sans / Arial as the default UI face
- Instrument Serif italic headline on warm beige (the 2026 default; already slop)
- Three or more typefaces
- No optical adjustment: display sizes at default letter-spacing
- Line-length running past ~75 characters

**Color**
- Purple→blue gradient. Any gradient orb. Any glow.
- Pure `#000000` / `#FFFFFF`. Real designers tint neutrals warm or cool.
- Six accent colors. **One accent per project** — a second accent is almost always a failure of nerve.
- Untinted grey scales (`#666`, `#999`, `#CCC`)

**Layout**
- Centered hero, headline + subhead + two buttons
- Three equal columns of feature cards, each with an icon on top
- Everything at max-width 1200px, centered, forever
- Rounded corners on everything, uniformly
- Drop shadows as the only depth cue
- Section-section-section-section with identical vertical rhythm

**Motion**
- Fade-in-on-scroll on every element
- Scroll-jacking
- Motion that ignores `prefers-reduced-motion`

**Copy**
- "Seamless," "robust," "leverage," "empower," "unlock," "elevate," "delve," "in today's fast-paced world"
- "We're excited to announce"
- Adjectives where numbers belong

**Structural tells**
- Emoji as section headers
- A wall of equally-weighted content with no hierarchy
- Iconography that could belong to any company

The *reason* to write reasons next to each ban: an agent that understands "we tint neutrals because untinted greys read as unconsidered" will generalize to cases you never listed. An agent that merely obeys "no #666" will pick #676767.

---

## 5. References and anti-references

**A reference without an extraction instruction is decoration.**

Bad: *"Inspiration: Stripe, Linear, Vercel."* (The agent learns: make it look like every dev tool.)

Good:
> **Stripe** — take the density and typographic restraint of the docs, and the way tables carry a lot without feeling heavy. Do **not** take the gradients or the illustration style.
> **Anti-reference: every other AI startup** — dark background, purple gradient, glowing orb, "The future of X." If our page could have its logo swapped for a competitor's and still work, we've failed.

Anti-references are the highest-leverage lines in the whole soul. They:
- are easy for the user to answer (people know what they hate),
- are almost never volunteered,
- and directly subtract from the model's default distribution.

Always ask for them. Always write them down.

---

## 6. Vocabulary that makes instructions actionable

| Instead of | Write |
|---|---|
| clean | generous whitespace; ≤2 typefaces; one accent |
| modern | tight tracking on display; flat surfaces; high type contrast |
| premium | restraint; real photography; slow motion (400–600ms); tinted neutrals |
| bold | one 96px+ display element per view; high-contrast accent used once |
| minimal | remove until it breaks, then add one thing back |
| dynamic | motion only on interaction, never on scroll |
| playful | asymmetric layout; a display face with personality; one unexpected color |
| professional | consistent grid; predictable patterns; no decorative motion |

If a line in the soul contains a word from the left column and nothing from the right, it is not yet an instruction. It's a wish.

---

## 7. The one-risk rule

**Spend your boldness in one place.** One expressive typeface *or* one unexpected color *or* one broken grid — not three. Bold everywhere reads as noise; bold in exactly one place reads as confidence, because it implies everything else was a choice.

Write the risk into the core explicitly: *"The one risk: [X]. Everything else is disciplined."* This gives the agent permission to be interesting *and* the constraint that keeps it coherent.

---

## 8. Reading images and mood boards

When the user supplies visual references, look at them and translate to design vocabulary. Never write "clean and modern" — that's the vocabulary gap reproducing itself inside the file you were hired to fix.

Extract, per image:
- **Type**: class (grotesque / geometric / transitional serif / slab / mono), weight range, size contrast, tracking, case
- **Color**: temperature, saturation, neutral tint, how many hues actually appear, where the accent lands
- **Layout**: grid or not, symmetry, density, alignment, margin generosity
- **Texture/material**: flat / grain / paper / photographic / 3D
- **Density**: airy vs. packed — and note that density is a *choice*, not a default
- **The one thing** that makes it distinctive — name it precisely, because that's usually what the user actually responded to

Then synthesize across the board: *what do these share?* That shared thing is the direction. What one image has and the others don't is probably noise.

---

## 9. The shelf-life problem

Every antidote to slop becomes slop once everyone reaches for it. Warm beige and Instrument Serif were the escape from purple gradients; now they're the new default. You cannot bottle taste, and the ban list in §4 will be partly wrong within a year.

Two consequences:
- **The project-specific bans (§4's first source) outlive the generic ones.** Grounding in the subject (§3) is durable in a way that "don't use Inter" is not.
- **Tell the user to revisit the list.** The soul is a living file, and the slop inventory is its most perishable section.
