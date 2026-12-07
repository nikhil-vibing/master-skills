# Principles, Masters and Evidence

Use this file when you need to justify a design decision, explain a change to the user, or resolve a disagreement between principles. Quotes are kept short; sources are listed so the user can follow up.

## Contents
1. Why AI UI is text-heavy
2. The masters and their methods
3. Evidence and case studies
4. Where the masters disagree, and how to resolve it
5. Evidence quality notes

---

## 1. Why AI UI is text-heavy

**Distributional convergence (Anthropic, "Improving frontend design through Skills", Nov 2025).** Safe design choices dominate web training data, so without direction Claude samples from that high-probability centre. Anthropic's fix was a ~400-token skill giving guidance at "the right altitude": more specific than "make it nice", less rigid than hardcoded hex values. They found Claude is highly steerable: naming what to avoid ("avoid Inter and Roboto") improved results immediately, and fixing one dimension (typography) tended to lift the others.

**Measurable slop fingerprints.** An audit of Show HN launches summarised by Developers Digest found the most common tells were a permanent dark theme (34% of pages), gradient backgrounds (27%) and icon-card grids (22%), plus barely-passing body-text contrast in dark themes.

**Tailwind defaults.** Superdesign traces the "vibecode purple" to Tailwind's prominent `bg-indigo-500` default spreading through tutorials and demos.

**Why text specifically (inference).** LLMs learn from documentation, marketing and help content, where meaning is carried by sentences. Prose is also the lowest-risk output: a sentence can't be visually wrong, but a chart requires choosing what to measure. Asking for a specific structure (component, state, visualisation) removes the default.

## 2. The masters and their methods

### Steve Krug, *Don't Make Me Think*
- Third law of usability: "Get rid of half the words on each page, then get rid of half of what's left."
- "Happy talk must die": welcome copy and self-congratulation that nobody reads.
- "Instructions must die": "eliminate instructions entirely by making everything self-explanatory."
- Self-evident first; self-explanatory if you must; explained only as a last resort.

### Jakob Nielsen / NN/g
- Heuristic #8, Aesthetic and Minimalist Design: every extra unit of information competes with relevant information and diminishes its visibility. Interfaces shouldn't contain information that is irrelevant or rarely needed.
- "How Little Do Users Read?": users have time to read at most 28% of words on an average visit; 20% is more likely. Each extra 100 words adds only about 4.4 seconds of reading time.
- Icon Usability: a text label should be present alongside an icon to clarify its meaning; icon labels should be visible at all times.
- "Visual Indicators to Differentiate Items in a List" (2016): items marked with both colour and icon were found roughly 37% faster than text alone (about 14s vs 22s).
- "Clutter-Free Charts": applies Tufte's data-ink thinking to UI data display.
- Kate Moran's framing of heuristic #8: maximise the signal-to-noise ratio.

### Adam Wathan & Steve Schoger, *Refactoring UI*
- "Labels are a last resort." Let format and context identify data: "$19.99" is obviously a price; an email address looks like an email.
- Merge labels into values: "In stock: 12" → "12 left in stock"; "Bedrooms: 3" → "3 bedrooms".
- Hierarchy through de-emphasis: make secondary things quieter rather than making primary things louder.
- Finishing touches: empty states deserve design attention because they are a user's first impression.

### Luke Wroblewski, *Mobile First*
- "Obvious always wins."
- Hidden navigation reduced engagement at Polar and Zeebox. Visible bottom tabs raised Facebook's and Redbooth's metrics.
- Mobile constraints force focus on what matters.

### Don Norman, *The Design of Everyday Things*, *Emotional Design*
- Affordances, signifiers, mapping, feedback, constraints. When people need instructions, a signifier has failed.
- "Attractive things work better": aesthetics affect perceived and actual usability.
- On icons (via uxdesign.cc): icon plus label is superior to icon alone or label alone.

### Dieter Rams
- "Less, but better." Good design is as little design as possible. Useful as an aesthetic anchor, not a word-count rule.

### Edward Tufte
- Data-ink ratio: maximise the share of ink showing data. Remove chartjunk. Replace stat paragraphs with small, clean visuals.

### Dan Saffer, *Microinteractions*
- Trigger → rules → feedback → loops and modes. Feedback should be as close to the action as possible, and often visual or haptic rather than textual.

### Jon Yablonski, *Laws of UX*
- Hick's law (more choices, slower decisions), Fitts's law (big, close targets), Miller's law (chunking), Jakob's law (users expect your app to work like the ones they already use). Platform conventions reduce what needs explaining.

### UX-writing masters: Kinneret Yifrah (*Microcopy*), Torrey Podmajersky (*Strategic Writing for UX*), Sarah Winters / Content Design London
- Words are part of the interface. Remaining copy should help the user act, in their language, at the moment they need it. Visual-first doesn't mean careless copy; it means less copy, each word earning its place.

### Platform guidelines: Apple HIG, Material Design 3
- Standard components and symbol sets (SF Symbols, Material Symbols) are already understood.
- M3 semantic colour roles: primary, secondary, tertiary, error, surface, each with an "on" colour. Container roles are fills for elements like buttons. Error is static under dynamic colour. Elevation is shown with tonal colour, not borders or labels.

### WCAG
- 1.4.1 Use of Color (Level A): colour is not the only visual means of conveying information, indicating an action, prompting a response or distinguishing an element.
- 1.4.3 Contrast (Minimum): 4.5:1 for normal text, 3:1 for large text.
- 1.4.11 Non-text Contrast: 3:1 for UI components and graphical objects.

## 3. Evidence and case studies

| Case | What changed | Result | Source |
|---|---|---|---|
| Redbooth | Hamburger → visible bottom tab bar | Session time +70%, DAU +65%, sessions more than doubled | Redbooth blog; cited by LukeW and Google Design |
| Polar, Zeebox | Moved navigation into a hidden menu | Engagement dropped | LukeW |
| Duolingo | Sign-up moved later, after a first lesson | ~20% DAU increase; later soft/hard wall refinements +8.2% DAU | Gina Gotthilf, First Round Review interview |
| NN/g list study | Colour + icon vs text only | ~37% faster finding items | NN/g, 2016 |

## 4. Where the masters disagree, and how to resolve it

| Tension | Resolution |
|---|---|
| Cut words (Krug) vs label icons (NN/g, Norman) | Keep short recognition labels; cut explanatory prose. |
| Minimalism (Rams, heuristic #8) vs visible controls (LukeW) | Remove noise, never hide core tasks. Progressive disclosure is for rare details only. |
| Colour for meaning vs accessibility | Colour is always one of two or three cues. |
| Brevity vs clarity in errors, money and consent | Clarity wins; brevity is the default elsewhere. |
| Delight (Norman) vs efficiency | Motion and illustration should carry information or feedback, not decorate. |

## 5. Evidence quality notes

- **Colour psychology.** Elliot & Maier, *Annual Review of Psychology* 65 (2014): colour affects affect, cognition and behaviour, but effects depend on context, saturation and lightness, and the literature is still at an early stage. Labrecque & Milne (2012): fit between colour and brand personality matters more than hue alone. Don't design by "blue = trust".
- **60-30-10** comes from interior design. It is a heuristic starting ratio.
- **Second-hand metrics.** Redbooth figures come from the company's own blog; Duolingo figures come from an interview, not a published study.
- **Vendor sources.** Many "AI slop" guides are written by companies selling a fix. Their diagnoses agree with Anthropic's primary source, but treat product claims as marketing.
- **Text budgets** in SKILL.md are a synthesis of these principles, not a researched threshold. Tune per app and test with real users.
