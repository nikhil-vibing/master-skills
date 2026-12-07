# Masters: Who Demonstrated Each Pattern

This skill's method is the overlap of what these practitioners and tool makers documented in 2025–26. Much of the evidence is vendor-authored, and star or feature counts vary between sources. Treat the table as provenance, not proof of user preference.

## Patterns ranked by corroboration

| Rank | Pattern | Demonstrated by | Skill step |
|---|---|---|---|
| 1 | **Explicit negative constraints**: ban the named tells | Anthropic (cookbook and frontend-design skill), Leon Lin (taste-skill), Paul Bakaus (Impeccable anti-patterns and detector), Expo (native anti-patterns), UI/UX Pro Max, Unslop UI | 2, 5 |
| 2 | **A persistent design-context file** | Google Stitch (DESIGN.md, open-sourced Apr 2026), Anthropic (aesthetics block in the system prompt or CLAUDE.md), Claude Design onboarding, Aura (DESIGN.md generator), Impeccable (PRODUCT.md), Expo (single theme file), shadcn presets, Figma variables via MCP | 1, 5 |
| 3 | **Reference-driven prompting** | Meng To (screenshots as top context; capturing whole simulator flows), Anthropic ("reference design inspirations"), Aura (image-to-UI), Stitch (DESIGN.md from a brand URL or image), Mobbin MCP (real shipped screens) | 3 |
| 4 | **Commit to a named aesthetic direction** | Anthropic (a list of bold directions; "intentionality, not intensity"), taste-skill (variance, motion and density dials), Unslop UI, Adpharm's Claude Design formula | 4 |
| 5 | **Screenshot critique loops** | Meng To (Playwright self-iteration), Impeccable (audit, critique, detect), Expo (multimodal agents reading simulator screenshots, plus a self-critique pass), Figma MCP (screenshots), Gemini in Android Studio (validating UI from previews) | 7 |
| 6 | **Generate many, then select** | Meng To (several divergent designs), Stitch (multi-screen generation), Impeccable live variants | 4 |
| 7 | **Platform-native components over custom ones** | Expo skills, community SwiftUI/Liquid Glass and HIG skills, Google Android skills and Agent Mode (Material 3 from a screenshot), Expo UI (real SwiftUI and Compose) | 6 |
| 8 | **The human owns the last 20%** | Meng To (slop versus taste is decided in the final iterations), Classmethod's independent Impeccable test (13 → 18 /20, yet brand and intent issues were missed), Aura walkthroughs (visual vocabulary still needed) | 8 |

## The people and teams

- **Anthropic:** the frontend aesthetics cookbook (Oct 2025), the open-source frontend-design skill, and Claude Design (Apr 2026). Their approach guides typography, color, motion and backgrounds as separate dimensions, names the defaults outright, and commits to one bold direction.
- **Google Labs Stitch team:** Stitch 2.0 (Mar 2026: infinite canvas, multi-screen generation, voice, prototyping, MCP), plus the DESIGN.md format. DESIGN.md records what each color is for, so agents can check their choices, including against WCAG.
- **Meng To (Design+Code, Aura):** plan mode first, screenshots over paragraphs, a taste skill, Playwright self-screenshots, divergent designs, mid-flow steering, and the final-20% principle.
- **Leon Lin (taste-skill):** brief inference, the variance, motion and density dials, a redesign audit protocol, and a strict pre-flight check.
- **Paul Bakaus (Impeccable):** a PRODUCT.md versus DESIGN.md split, shape → craft for new work, and live mode with bolder, quieter, clarify and polish passes. Also audit, critique and deterministic detection.
- **Expo:** official agent skills (design system, native UI, router, animation, Expo UI), including the named "native slop" anti-patterns, the single theme file, platform semantic colors, native tabs, stacks and sheets, and simulator screenshots for review.
- **Mobbin:** an MCP that gives agents real shipped app screens and flows instead of generated guesses.
- **Figma:** an MCP server (reading design context, writing to the canvas) and Code Connect, so agents emit your real components.
- **shadcn:** CLI v4 presets, which pack a design system into a code you can hand an agent.
- **Riley Brown (Vibecode) and Rork:** prompt-to-native mobile on Expo, with screenshot-driven restyling.
- **Paper and pen.dev:** agent-connected canvases for designers and design engineers.

## Evidence caveats

- There is no rigorous evidence that end users prefer AI-designed apps as such. The defensible claim is narrower: these methods make AI output converge on native conventions and a coherent system, and users experience that as "professional".
- Tooling raises the floor; it doesn't set direction. Designers with a strong visual vocabulary get more from it than people expecting the model to invent taste.
