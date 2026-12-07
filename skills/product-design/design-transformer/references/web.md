# Web: Professional, Non-Generic Site Design

Read this at Step 6 for websites and web apps. If the environment has a frontend-design skill, read it too; this file is consistent with it.

## 1. Ground the design in the subject

- Identify the subject, the audience and the page's primary job before any styling. Distinctive choices come from the subject's materials, vocabulary and audience. A toy for 8-year-olds and an analyst dashboard should look nothing alike.
- **Hero:** open with the most characteristic thing in the subject's world. That might be a headline, an image, a live demo, an interactive moment or real product UI. "Big number + small label + gradient accent" is the default treatment, so use it only if it's truly best.
- Build with real content throughout (from PRODUCT.md).

## 2. Typography (it carries the personality)

- Use 1–2 families. With two, make them clearly distinct (e.g. an expressive display face with a quiet text face). One family with a strong weight range is often enough.
- Choose faces deliberately. The default choices (Inter, Roboto, Arial, Poppins) and the anti-default default (Space Grotesk) all read as unchosen.
- **Use a real type scale.** A modular ratio (1.2–1.333) with intentional weights and spacing: tight tracking on large display type, and normal or loose tracking on small caps if you use them.
- **Line length:** 45–75 characters, never over 80. Serif body text needs slightly more line-height than sans.
- **Body size:** 16–18 px on the web, with line-height around 1.5 for body and 1.1–1.2 for display.
- **Avoid these defaults:**
  - accenting one word in a headline
  - ALL-CAPS labels by default
  - eyebrow labels above every heading
- When type is the visual element, make the treatment itself the design.

## 3. Layout

- Left-align reading content, and center deliberately.
- Compare 2–3 layout concepts as one-line descriptions or ASCII wireframes before building.
- Visual structure is information. Borders, numbering, dividers and labels must encode something. Use numbered markers only for real sequences.
- Break the SaaS landing kit order (hero → logos → 3 feature cards → testimonials → pricing → FAQ) unless the content genuinely needs it.
- Use bento grids only when the content is genuinely modular.
- Spacing: use one scale (e.g. 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96), with tighter spacing within groups and generous spacing between sections.

## 4. Color

- Name a core palette of 4–6 hex values, each with a role. Implement them as CSS custom properties or tokens.
- The accent marks action and is used sparingly.
- Build light and dark themes from the same semantic tokens, e.g. `--surface`, `--text`, `--text-muted`, `--accent`, `--accent-contrast`, `--border`. Both must pass WCAG AA.
- **Tailwind trap:** indigo/violet accents, `text-gray-400` body text, and `from-purple-500 to-pink-500` gradients are the median of 2019–2025 web design. Override the theme.

## 5. Components

- Treat shadcn/ui (or any kit) as a base, not a look. Restyle its tokens (radius, colors, fonts, density), for example with a shadcn preset.
- Vary radius by role. Use shadows only where layering is real.
- Use one icon set (Lucide, Phosphor, or a custom one). No emoji icons.
- **Buttons:** the label says exactly what happens, with one primary per view.

## 6. Motion

- Save non-user-triggered motion for one orchestrated moment, such as a single load sequence or one reveal. Fade-and-slide entrances on every section and hover transitions on every card read as generated.
- Motion that answers a person's action (open, expand, confirm) is welcome when it shows what changed.
- Always implement `@media (prefers-reduced-motion: reduce)`.

## 7. Responsive and touch

- Design mobile-first and test at 320, 390, 768, 1024 and 1440 widths.
- On mobile browsers, prefer `dvh` / `svh` over `100vh`, which jumps with the browser chrome.
- On touch, targets need to be at least 44×44 px, and nothing can depend on hover alone.
- Use `max-width: 100%` on media. Wide tables and code should scroll inside their own container.
- Never disable zoom (`user-scalable=no`, `maximum-scale=1`).

## 8. Accessibility

- Use semantic HTML (landmarks, headings in order, real buttons and links).
- Provide a visible `:focus-visible` style. Never leave `outline: none` without a replacement.
- Labels on inputs and icon-only buttons; `alt` text on meaningful images.
- Meet AA contrast (4.5:1 for body text, 3:1 for large text and UI components).
- The layout must still work at 200% zoom.

## 9. CSS hygiene

- Keep tokens in one place (custom properties or a Tailwind theme). Keep hardcoded values out of components.
- Watch selector specificity. Type-based classes (`.section`) fighting element-level ones (`.cta`) cause padding and margin bugs between sections.
- Use a consistent breakpoint set, and container queries for components reused in different widths.

## 10. Copy on the page

- Write from the user's side, in plain verbs and sentence case, with no filler.
- **Name things by what users understand:** "Notifications", not "Webhook config".
- An action keeps the same name through the flow ("Publish" → "Published").
- Errors say what happened and how to fix it. Empty states invite action.

## Web checklist

- [ ] The hero opens with something characteristic of this subject, not the template formula.
- [ ] 1–2 deliberate families, a real scale, and line length under 80 characters.
- [ ] A palette of 4–6 named tokens, an accent used sparingly, and light and dark at AA.
- [ ] No SaaS-kit section order, bento or card grid unless the content calls for it.
- [ ] One orchestrated motion moment, and reduced motion honored.
- [ ] Works at 320 px, with no horizontal scroll and no hover-only affordances.
- [ ] Visible focus, semantic HTML, labeled controls, and zoom not disabled.
- [ ] Real copy, consistent action names, and direct errors.
