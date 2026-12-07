# Slop Tells Catalog

This file lists the tells that mark a design as generic, and a fix for each.

Use these as **review prompts, not blanket bans**. Any of them can be right for a specific brief; what makes them tells is that they turn up regardless of the subject. The brief's own words always win.

## Contents
1. Why slop happens
2. Universal tells
3. Template chrome (typographic and structural)
4. Copy and content tells
5. Motion tells
6. Mobile-specific tells ("native slop")
7. Web-specific tells
8. Overcorrection tells (the new slop)
9. Diagnosis entry format

---

## 1. Why slop happens

1. **Averaging.** Models return the median of what they saw. For UI, that median is roughly the Tailwind default palette plus the SaaS template layouts that dominated the web from 2019 onward.
2. **Missing constraints.** When nobody makes a taste decision, the model makes the most probable one. Slop is design with no author.
3. **Missing context.** The model doesn't know the audience, brand, platform or real content, so it invents placeholders.

Fixing one default often creates a new one. Ban Inter and you tend to get Space Grotesk everywhere instead. That's why section 8 exists.

---

## 2. Universal tells

| Tell | What it looks like | Fix |
|---|---|---|
| **Default brand font** | Inter, Roboto, Arial, Poppins or Open Sans used as the brand's voice | Pick a display face that comes from the subject's world. System fonts (SF Pro, Roboto) are fine for native body text; they just can't carry the brand alone. |
| **Purple/indigo gradient** | Tailwind indigo-500/violet-500, purple-to-pink hero washes | Color with a purpose. The accent marks "act here" and appears sparingly. |
| **Gradient text** | `bg-clip-text text-transparent` headlines | Solid type. Make it memorable through the typeface, size and space instead. |
| **Everything's a card** | Every block in an identical rounded, shadowed box; cards nested inside cards | Use whitespace, grouping, dividers and grouped lists. Reserve cards for genuinely separate objects such as media, products or people. |
| **One radius everywhere** | Same `rounded-xl` on buttons, inputs, cards, sheets and avatars | Radius by role: small for controls, larger for containers and sheets, capsule for chips and pills. |
| **Uniform soft shadow** | `rgba(0,0,0,.1)` under everything | Use elevation only where layering is real, as a tokenized scale. Prefer borders or surface tints in flat UIs. |
| **Emoji as icons** | 🚀 ✨ 📊 standing in for icons | One real icon set: SF Symbols (iOS), Material Symbols (Android), or Lucide/Phosphor on web. |
| **Glassmorphism everywhere** | Blur panels on content, cards and backgrounds | Glass only on navigation and controls, where it signals "floating chrome". |
| **Centered everything** | Every section symmetric and centered | Left-align reading content. Use centered layouts deliberately, for moments. |
| **Flat rhythm** | Identical padding and gaps everywhere, so nothing groups | A spacing scale with tighter spacing inside groups and more between them. |
| **Low-contrast body text** | gray-400 body copy on white | Meet WCAG AA (4.5:1 for body text). Show hierarchy with weight and size, not faintness alone. |
| **Reflex dark mode** | Dark by default with no reason, or a dark mode that is just inverted | Design both themes from semantic tokens. Choose the default for the context of use. |
| **Stat-card overload** | Four KPI cards plus a chart as the answer to every screen | Lead with the one number or task that matters. Everything else is secondary. |
| **Palette sprawl** | 30+ hardcoded hex values, near-duplicates | Tokens in one file. A brand set of 3 or fewer over semantic roles. |

## 3. Template chrome (typographic and structural)

These are calibration traits that Anthropic's frontend-design guidance names as common tells of generated pages.

- A tracked-out ALL-CAPS "eyebrow" label above every heading.
- Accenting one word or phrase in a headline with italic, bold or a different color.
- Meta strings joined with middle dots (`A · B · C`) as decoration.
- Labels built as `WORD — fragment` with a spaced em dash.
- `→` appended to every link and button label.
- A monospace face for small data labels whatever the subject.
- Numbered markers (01 / 02 / 03) on content that isn't actually a sequence.
- Unneeded typographic labels above content.

**The fix** is to treat visual structure as information. A border, number, label or divider should encode something about the content. If it doesn't, cut it.

## 4. Copy and content tells

- **Marketing clichés:** "Transform your X", "Supercharge", "Unlock your…", "Seamless", "Elevate", "Empower", "Unleash", "Next-gen", "Cutting-edge", "Game-changer", "All-in-one", "Effortless".
- **Placeholders:** lorem ipsum, John/Jane Doe, Acme, "Product Name", "Your Company".
- **Vague CTAs:** "Submit", "Get started" everywhere, "Learn more" on everything.
- **Apologetic or cute errors:** "Oops! Something went wrong 😅".
- **Flashing empty states:** "No items yet" briefly appearing while data is still loading.
- **Inconsistent action names:** "Publish" on the button but "Posted!" on the toast.

**Fixes:**
- Write from the user's side, in plain verbs and sentence case.
- A CTA says exactly what happens, e.g. "Save changes" or "Start practice".
- An action keeps the same name through the whole flow.
- Errors state what happened and how to fix it, without apologizing.
- Empty states invite the next action.
- Use real strings from PRODUCT.md.

## 5. Motion tells

- The same fade-and-slide-up entrance on every section or element.
- Bounce or overshoot easing on UI state changes.
- Hover transitions on every card.
- Spinners and skeletons that flash for 100 ms.
- Decorative looping animation with no meaning.

**Fixes:**
- One orchestrated moment beats scattered effects.
- Motion should answer an action by showing what changed: opening, expanding, confirming.
- Use springs for gesture-driven motion and a short ease-out for state changes.
- Always honor Reduce Motion.

## 6. Mobile-specific tells ("native slop")

The first five are named anti-patterns from Expo's official design-system agent skill; the rest are common mobile failures.

| Tell | Fix |
|---|---|
| **The Web Modal**: a custom centered dialog | A native sheet (formSheet or bottom sheet with detents), an action sheet, or a system alert, with alerts reserved for destructive confirmations. |
| **Everything's a Card**: each row and section in its own white, rounded, shadowed box | Grouped or inset lists with hairline separators. |
| **Emoji Iconography** | SF Symbols on iOS, Material Symbols on Android. |
| **The Purple-Gradient Hero** | Content-first top screens with the platform's large title. |
| **The Spinner Blink**: a full-screen spinner between every state | Skeletons, the previous content kept visible while refreshing, optimistic updates, or inline progress. |
| Custom text title instead of a navigation header | The native stack header title, with a large title on top-level iOS screens. |
| Hamburger menu for 3–5 main destinations | A bottom tab bar (iOS) or navigation bar (Android). |
| Web-style top nav, footers or breadcrumbs inside an app | Platform navigation patterns. |
| Content under the notch or home indicator, or padded twice | Safe-area handling via headers and scroll inset adjustment. |
| Tiny targets, no pressed state, hover styles on touch | Targets of 44 pt / 48 dp or more, plus pressed feedback on everything tappable. |
| Font scaling disabled | Support Dynamic Type or font scale, and test at the largest size. |
| Glass or blur on content (iOS 26) | Liquid Glass on navigation and controls only. |
| iOS idioms forced onto Android (or the reverse) by accident | Choose deliberately: platform-adaptive, or a unified brand system that still respects each platform's behaviors (back gesture, targets, scaling). |
| No dark mode, or a broken one | Platform semantic colors, plus brand tokens with dark variants. |

## 7. Web-specific tells

- **The SaaS landing kit, in fixed order:** centered hero with gradient blob, logo cloud, three feature cards with icons, testimonial carousel, pricing trio, FAQ accordion, with the same sequence whatever the subject.
- **Hero formula:** big number, small label, gradient accent.
- **Bento grids** used because they're trendy, not because the content is modular.
- **Tailwind defaults unchanged:** indigo accent, gray-400 body text, `rounded-xl shadow-md` on everything.
- **Untouched shadcn/ui components:** default zinc/gray, left exactly as installed, when the brand needs a distinct identity.
- **Cramped or endless lines:** line lengths over ~80 characters, or body text at 14 px on a desktop site.
- **Hover-only affordances** that don't work on touch.

**The fix:** open with the most characteristic thing from the subject's world. That could be a headline, an image, a live demo or an interactive moment. Structure the page around what this product needs to say.

## 8. Overcorrection tells (the new slop)

These are what models reach for once told to "avoid AI slop". Each is legitimate for some briefs; used by default, each is a tell.

- A warm cream background (near `#F4F1EA`), a high-contrast serif display and a terracotta or clay accent (near `#D97757`).
- A near-black background with a single acid-green or vermilion accent.
- Broadsheet layout: hairline rules, zero border-radius, dense newspaper columns.
- Space Grotesk (or another "interesting" grotesk) as the automatic not-Inter choice.
- Tinted near-black (`#0B0B0B`, `#111`) standing in for black.
- A "brutalist" look on a product whose audience needs calm.

**Test:** would you have picked this direction for any similar product? If yes, it's a default, not a choice.

## 9. Diagnosis entry format

| # | Tell | Where | Sev | Why it reads generic | Fix |
|---|---|---|---|---|---|
| 1 | Everything's a card | Home, Settings | H | 14 identical shadowed boxes; no grouping, so no hierarchy | Inset grouped list, one hero module |

**Severity:**
- **H:** breaks usability or accessibility, or dominates the first impression.
- **M:** a visible, repeated pattern.
- **L:** polish.

Sort by severity first, then by leverage (structure before paint).
