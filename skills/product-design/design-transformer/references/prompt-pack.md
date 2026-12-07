# Prompt Pack: Driving External AI Design Tools Without Slop

Use this reference in Prompt-pack mode, or whenever the user will generate in another tool.

**Always ship two context files, PRODUCT.md and DESIGN.md, and every prompt below assumes them.** A persistent design-context file is the most widely corroborated anti-slop method of 2026. Google open-sourced the DESIGN.md format from Stitch so any agent can read it.

Tool features change monthly. Treat the tool notes as orientation and check current docs.

## 1. Stage → tool map

| Stage | Good tools | Human judgment |
|---|---|---|
| Product truth | PRODUCT.md written by hand or with an agent in plan mode | Essential: audience, jobs, voice |
| Reference research | Mobbin (web, or its MCP in agents), simulator captures of real apps | Essential: which conventions apply |
| Design system | DESIGN.md (hand-written, or drafted in Stitch or Aura, then edited), Figma variables, a shadcn preset, an Expo theme | Essential: brand, type pairing, accent |
| Divergent exploration | Google Stitch (several screens at once), Claude Design, Aura, Paper, pen.dev | Essential: selection |
| Canvas refinement (optional) | Figma (MCP read/write, Code Connect), Paper, pen.dev | Partial |
| Build | Claude Code, Codex or Cursor with skills (Expo skills, taste or anti-slop skills); Rork or Vibecode for fast mobile MVPs | Partial |
| Critique | Screenshot loops (Playwright, simulator), audit skills | Partial: automation catches metrics, not intent |
| Polish | You: copy, motion, empty and error states, hierarchy, brand consistency | Entirely human |

## 2. The master generation prompt

```text
Context: Read PRODUCT.md and DESIGN.md. They override your defaults.
Task: Design the [screen name] screen for [iOS / Android / Expo / web].
Job of this screen: [one sentence].
References: [attach 2–4 screenshots] — borrow structure and conventions, not style.
Content: use these real strings and data: [paste]. No placeholders.
Constraints: [platform rules, e.g. native stack header with large title; formSheet for secondary
tasks; 44pt targets; semantic colors + accent only; SF Symbols].
Do NOT: Inter/Roboto as the brand face, purple/indigo gradients, gradient text, emoji icons,
a card per list row, nested cards, one radius everywhere, centered custom modals, full-screen
spinners, placeholder copy, bounce easing, fade-in on every element, ALL-CAPS eyebrow labels.
Process: Plan first and show me the plan. Then produce 3 divergent variants that differ in
density and hierarchy only (all obey DESIGN.md). Screenshot each, critique against DESIGN.md
and the do-not list, list violations, fix, and re-screenshot.
```

## 3. Restyle an existing screen (screenshot in)

```text
Here is a screenshot of our current [screen]. Keep: the features, information architecture,
[logo/brand color/anything locked]. Change: everything that reads generic.
1) Diagnose: list every generic "AI default" you see and every usability issue, with a severity.
2) Propose the fix for each, grounded in DESIGN.md and [platform] conventions.
3) Rebuild the screen with the same real content from the screenshot.
4) Screenshot your result and critique it against your own diagnosis list before finishing.
```

## 4. Critique-only prompt

```text
Critique this UI as a senior product designer. Score 0–2 on: intent, hierarchy, platform
conventions, typography, color, spacing/shape/components, copy, states/feedback, motion,
accessibility (total /20). List findings as: tell | where | severity H/M/L | why generic | fix.
Name what is already good and should be kept. No redesign yet.
```

## 5. The negative-constraints block (paste anywhere)

```text
Avoid these AI-default tells unless DESIGN.md explicitly asks for them: Inter/Roboto/Arial/Poppins
as the brand face; Space Grotesk as the "interesting" alternative; purple/indigo/violet gradients;
gradient text; cream + terracotta or near-black + acid-green palettes by default; identical
rounded shadowed cards; cards nested in cards; one border-radius everywhere; emoji as icons;
glassmorphism on content; centered-everything layouts; ALL-CAPS tracked eyebrow labels; "A · B · C"
meta strings; "→" on every link; 01/02/03 markers on non-sequences; bounce easing; fade-in on every
element; full-screen spinners; centered custom modals on mobile; placeholder or marketing-cliché copy.
```

## 6. Tool notes

**Claude Code / Codex / Cursor (agentic coding)**
- Put PRODUCT.md and DESIGN.md at the repo root and reference them from CLAUDE.md or AGENTS.md.
- Use plan mode first.
- Screenshots are the highest-leverage context. For mobile flows, capture every screen of the reference flow in a simulator.
- Add a design skill: taste or anti-slop skills, Impeccable-style audit commands, and Expo's official skills for React Native.
- Give the agent a Playwright (web) or simulator (mobile) screenshot step so it critiques its own output.
- Steer mid-flow instead of re-prompting from scratch.
- Default to HTML or code as the output. Go to Figma only when a designer must continue in Figma.

**Google Stitch**
- Generates multiple screens at once on an infinite canvas, with voice and prototyping.
- It can derive a DESIGN.md from a vibe, a brand URL or an image. Edit the draft before trusting it.
- Export to code or Figma, or connect agents via MCP.
- Best for divergent exploration and first drafts of a system. Free-tier limits have been reported inconsistently, so check the current terms.

**Claude Design (Anthropic)**
- Onboarding can read your codebase and design files to build a design system.
- Iterate with its fine-tuning controls instead of re-prompting.
- A formula that practitioners report works: DESIGN.md, the frontend-aesthetics guidance, a named aesthetic family, 2–3 brand references, then tweaks.

**v0 / Lovable / Bolt (prompt-to-app)**
- Paste DESIGN.md into project instructions or knowledge so it persists across prompts.
- Pin component tokens (for example, a shadcn preset) so output uses your system, not the kit defaults.
- Put the negative-constraints block in the project instructions.

**Figma (MCP, Make, Code Connect)**
- Use Figma variables as the source of truth for tokens.
- Through MCP, agents read design context and can write to the canvas.
- Code Connect maps design components to real code components, so generated code uses your components instead of generic JSX.

**Mobile builders (Rork, Vibecode)**
- Prompt-to-native mobile on Expo, which makes them fast for MVPs.
- The same rules apply: attach DESIGN.md content and reference screenshots, and demand native tabs, sheets and safe areas explicitly.
- Screenshot the preview and restyle from there.

**Paper / pen.dev (agent-connected canvases)**
- Design files live next to code (HTML/CSS or `.pen` files in the repo) and agents work on them via MCP.
- Suited to designers pairing with agents rather than one-shot generation.

## 7. Variant-exploration prompt

```text
Using DESIGN.md invariants (brand color, type, voice), generate [3–5] divergent directions for
[screen]. Vary ONLY: density (sparse↔packed), tone (serious↔playful), color energy (muted↔vivid),
structure (classic↔experimental). Give each a 2–4 word name. No two may share a layout skeleton
and palette treatment. Present side by side; I'll pick one to refine.
```
