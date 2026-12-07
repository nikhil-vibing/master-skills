---
name: visual-first-ui
description: Design app screens that communicate through components, icons, colour roles, state, data-viz and flows instead of paragraphs, labels and helper copy. Use whenever designing, generating, prompting, critiquing or fixing mobile app screens or UI with AI, especially in Pencil (pen.dev), Conductor or Claude Code. Trigger when a screen feels text-heavy, wordy, over-explained, generic or AI-made; when the user asks for minimal, visual, human-centred or show-don't-tell UI; when they want to turn copy into components, cut words, pick colours by meaning, or design empty, loading, error and success states; or when they want CLAUDE.md or design rules so an agent stops adding text everywhere. Also for auditing screens for text smells. Use it even if the user just says design this screen or make this less wordy.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Visual-First UI

AI-generated screens come out text-heavy for a predictable reason. Models are trained mostly on documentation, marketing pages and help articles, where meaning travels in sentences. Anthropic calls the result "distributional convergence": without direction, the model samples the safe centre of its training data. A sentence can never be visually wrong, but a progress ring forces a decision about what to measure, so prose becomes the default.

The fix is not a cleverer prompt. It is supplying what the model lacks: a clear job for each screen, a vocabulary of visual carriers, a text budget it can check, a design system, and a loop where it looks at its own output.

**The goal is not zero text.** It is removing text that is doing a job that layout, a component, a format or a state change should be doing. Short labels that help people recognise things stay; explanatory prose goes.

## The principles (and who proved them)

These recur across Krug, Nielsen/NN/g, Refactoring UI, Wroblewski, Norman and WCAG. Use them as the reasoning behind every decision, and cite them when explaining a change to the user.

1. **Self-evident beats explained.** Krug: "eliminate instructions entirely by making everything self-explanatory." If a screen needs instructions, a signifier has failed (Norman). Fix the control, don't add a caption.
2. **People skim.** NN/g found users read about 20% of the words on a page. Every helper paragraph is mostly unread and hides what matters.
3. **Hierarchy through contrast, not headings.** Size, weight, colour and space show importance. A title plus subtitle plus paragraph stack is the classic AI tell.
4. **Format and context replace labels.** Refactoring UI: "Labels are a last resort." "$19.99" needs no "Price:". "In stock: 12" becomes "12 left".
5. **Obvious always wins** (Wroblewski). Hiding core navigation to look clean cut engagement at Polar; a visible tab bar raised Redbooth's DAU by 65%. Minimal means the right signal, not the fewest elements.
6. **Icons need labels.** NN/g: labels alongside icons, visible at all times. Norman: icon plus label beats either alone.
7. **Never colour alone.** WCAG 1.4.1. Pair colour with an icon and a word. NN/g measured colour plus icon about 37% faster to scan than text alone.
8. **Feedback through state and motion, not messages** (Saffer). A check animation and a changed row beat a "Success!" dialog.
9. **Show the value before explaining it.** Duolingo lets people do a lesson before sign-up; moving sign-up later raised DAU about 20%.

For quotes, sources and the evidence behind each, read `references/principles.md`.

## Choose the mode

Work out which of these the user needs, then follow that path:

- **Generate**: new screens or flows from a brief → Workflow below, steps 1–7.
- **Audit or fix**: an existing screen, screenshot, `.pen` file or code is too wordy → go to "Auditing a screen".
- **Set up rules**: the user wants their agent to behave this way by default → go to "Project setup" and `assets/claude-md-rules.md`.

If the user is working in Pencil, Conductor or Claude Code, also read `references/pencil-conductor.md` for tool-specific steps.

## Workflow for generating screens

### 1. Write a screen brief before any pixels

Most wordy screens start as purpose problems. Jerad Bitner, designing with Pencil and Claude Code, found his early attempts failed because he jumped to pixels before defining purpose, content and priorities. For each screen, pin down:

- **One job**: the single task this screen exists for, in one sentence.
- **User and moment**: who arrives here and from where.
- **Primary action**: exactly one. Everything else is secondary or tertiary.
- **Data shown**: the real data, with realistic values ("$42.10, Blue Bottle, 9:14 AM"), not descriptions of data.
- **States**: default, empty, loading, error, success.

Use `assets/screen-brief.md` as the template. If the user gives only a vague request, fill in a sensible brief yourself and state your assumptions rather than stalling.

### 2. Map every piece of information to a visual carrier

Before you write any text node, ask: *can a component, format, position, colour-plus-icon or state carry this instead?* Use this table as the default mapping:

| Information | Visual carrier |
|---|---|
| Progress toward a goal | Ring or bar, plus a compact "3/5" |
| Status | Badge: colour role + icon + one word |
| Choice among 2–5 options | Chips or segmented control |
| On/off setting | Toggle with a short label |
| Amount or range | Slider or stepper |
| Trend over time | Sparkline plus a delta chip (▲ 12%) |
| Comparison | Bars, not sentences |
| People | Avatars, avatar stacks |
| Content items | List rows with thumbnail, title, one metadata line |
| Time | Relative time as metadata ("2h"), or a timeline |
| Importance | Size, weight, colour contrast; never "Important:" |
| Confirmation | Inline state change, check animation, haptic |
| Loading | Skeleton matching the final layout |
| Nothing here yet | Illustration + short headline + one CTA |
| Rarely needed detail | Bottom sheet or detail screen (progressive disclosure) |
| Core navigation | Bottom tab bar, icon + label |
| Destructive action | Error colour role + explicit verb ("Delete") |

For the full component vocabulary, platform notes and when icon-only is acceptable, read `references/components.md`.

### 3. Apply a text budget

These defaults come from synthesising the principles above, not from a single study. Tune them per app, but always have a number, because "keep it short" is not checkable and a number is.

| Element | Default budget |
|---|---|
| Screen headline | ≤ 5 words (onboarding ≤ 7) |
| Supporting line | At most one, ≤ 12 words; none on task screens |
| Body paragraphs | None on task screens |
| Buttons | 1–3 words, verb first ("Save", "Book table") |
| Badges and chips | 1–2 words |
| Helper text | Only on fields with a known error risk |
| Error message | What happened + how to fix, ≤ 12 words |
| Empty state | Headline ≤ 6 words + one CTA |
| Words per screen (excluding real content data) | Aim under ~40 |

Real content (a message someone wrote, a product name, an address) doesn't count against the budget. The budget is for interface copy.

### 4. Wireframe first, then content, then colour

Generate the layout with grey blocks and components first, and check hierarchy and flow at that stage. When structure is decided before words, the model can't use text to fill space. Then add real content, then apply colour roles.

### 5. Build from the design system

- Use library components before drawing anything new. An agent that has a chip component to hand is far less likely to write a paragraph.
- Use **semantic colour roles** (primary, on-primary, container, surface, error, success, warning), not raw hex values or colour-psychology folklore. "Blue means trust" is weak evidence; Elliot & Maier's review found colour effects depend heavily on context. Choose colours for role and brand fit.
- One accent colour. A 60-30-10 split (surface, secondary, accent) is a useful starting heuristic, not a law.
- Colour encodes: status, selection, progress, the primary action, destructive actions. Always pair it with a second cue.
- Contrast: 4.5:1 for body text, 3:1 for large text and UI components.

### 6. Commit to a named aesthetic direction

Pick a direction and name it ("Scandinavian minimal", "bold typographic", "illustration-led", "soft tactile"). Without one, output drifts to the generic centre: purple gradients on white, icon-card grids, permanent dark theme, everything in rounded cards.

For native mobile, SF Pro (iOS) and Roboto (Android) are platform conventions and perfectly fine. The problem is defaulting without intent, not the typeface.

### 7. Verify visually, then fix one smell at a time

Always look at the result: take a screenshot or render it, then audit it against the text smells below. For code or `.pen` files, also run the text audit script:

```bash
python scripts/text_audit.py path/to/file.pen   # or .html .jsx .tsx .swift .dart .kt
python scripts/text_audit.py path/to/file.pen --json   # machine-readable output
```

It counts interface words per screen and flags long strings, `Label: value` pairs, happy talk, instructions, helper text, numbers written as sentences, confirmation and loading copy, and long button labels. It is heuristic: use it to find candidates, then judge each one against the principles. Fix the smells one at a time, replacing text with a carrier from step 2, and re-check after each fix.

Don't forget flows. For each step, design the empty, loading, error and success states, because that is where AI adds the most explanatory text.

## Guardrails: where text must stay

Over-minimal UI fails too. Keep words where they do real work:

- **Navigation icons** keep visible labels.
- **Destructive or irreversible actions** use an explicit verb and, where needed, the consequence ("Delete 3 photos").
- **Errors** name the cause and the fix. A red border alone fails WCAG 1.4.1.
- **Money, consent, legal and privacy** need clarity over brevity.
- **Unfamiliar icons** (anything beyond home, search, back, close, share, settings, profile) need labels or testing.
- **Accessibility**: every icon-only control needs an accessibility label; tap targets at least 44×44 pt (iOS) or 48×48 dp (Android).
- **Core navigation** stays visible, not behind a hamburger menu.

## Auditing a screen

When the user shares a screen, screenshot, file or code:

1. Identify the screen's one job. If you can't, that is the first finding.
2. Walk the screen top to bottom and list every text smell (see `references/text-smells.md` for the full catalogue with before/after examples). Run `scripts/text_audit.py` if you have the file.
3. For each smell, name the visual replacement and the principle behind it.
4. Check the guardrails so the fix doesn't create a new problem.
5. If you can edit the file, apply the fixes; otherwise give the user the change list.

Report findings in this shape:

| # | Smell | Where | Replace with | Why |
|---|---|---|---|---|
| 1 | Subtitle repeats title | Header | Delete; use weight contrast | Hierarchy through contrast (Refactoring UI) |

Lead with the two or three changes that remove the most text or fix the biggest hierarchy problem. Then give a before/after word count if you have one.

## The top text smells (quick reference)

1. Subtitle repeating the title → delete; use size and weight.
2. A paragraph inside every card → thumbnail, one-line title, one metadata chip.
3. `Label: value` rows → merged value ("3 bedrooms") or formatted data.
4. Helper text under every field → placeholder or input mask; help only on error.
5. Welcome or "happy talk" copy → remove (Krug).
6. Onboarding slides describing features → an interactive first task.
7. Stats written as sentences → ring, bar, sparkline or delta chip.
8. "Success!" dialogs → inline state change, animation, haptic.
9. Status as a coloured word only → colour + icon + word.
10. Several equal-weight buttons → one filled primary; others tonal or text.
11. Instructions explaining the UI → better signifiers; delete the instructions.
12. Icon-only navigation → icon plus visible label.
13. Hamburger hiding core sections → bottom tab bar.
14. Empty state with a long explanation → illustration, short headline, CTA.
15. Purple gradient, card grid, no direction → a named aesthetic direction.

## Prompt templates

When the user wants a prompt for their design agent, or you are prompting Pencil through Claude Code yourself, use this shape:

```
Design [screen name] in [full path to .pen file], frame "[frame name]".
Job: [one sentence]. User arrives from [previous screen].
Primary action: [one action].
Show [data] visually as [ring / chips / list rows with thumbnails / sparkline].
Use components from [library name]; use semantic colour roles only.
Aesthetic: [named direction].
Text budget: headline ≤ 5 words, no body paragraphs, buttons 1–3 words.
Include [empty / loading / error] state as separate frames.
When done, screenshot the frame and list any text that a component could replace.
```

For an audit prompt:

```
Screenshot [frame]. List every text element. For each one, say whether a
component, format, position, colour+icon or state change could carry the
meaning instead. Replace the top 3, keeping icon labels and error text.
Screenshot again and report the before/after word count.
```

## Project setup

To make an agent visual-first by default, add a rule block to the project's `CLAUDE.md` (or a skill the agent loads). A ready-to-edit version is in `assets/claude-md-rules.md`. Rules work best when they are concrete and checkable ("no paragraph over one line on task screens") rather than vague ("keep it minimal"). One caution from Justin Wetch's review of Anthropic's frontend skill: rules like "never converge across generations" can't work, because the agent can't see its other generations. Write rules that can be checked within one session.

In Conductor, workspaces only get git-tracked files, so commit the rules and library, or copy them in with a setup script.

## Reference files

- `references/principles.md`: the masters, their key quotes, the evidence and case studies. Read when you need to justify a decision or the user asks why.
- `references/text-smells.md`: full smell catalogue with before/after examples and detection hints. Read for audits.
- `references/components.md`: component vocabulary, icon labelling rules, colour roles, iOS and Android notes. Read when choosing carriers.
- `references/pencil-conductor.md`: Pencil (pen.dev) MCP tools, libraries, variables, screenshot loop, Conductor parallel directions and known caveats. Read whenever the user works in these tools.
- `assets/screen-brief.md`: screen brief template.
- `assets/claude-md-rules.md`: drop-in rule block for CLAUDE.md.
- `scripts/text_audit.py`: heuristic text-density and text-smell audit for `.pen`, JSON, HTML, JSX/TSX, SwiftUI, Compose and Flutter files.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
