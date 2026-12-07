---
name: design-handoff-checklist
description: Audits a design inside the user's design file (Figma, Pencil, Penpot, Paper or a similar canvas) and writes a design-specific developer-handoff checklist panel onto the canvas right beside it, catching the fine details developers and their AI coding agents miss (exact shades, near-duplicate colours, spacing, alignment, type styles, radii, shadows, states, motion, contrast, composition). Use whenever the user wants a handoff checklist, asks "is this ready for dev", "check or audit this frame/screen before handoff", "design QA checklist", "add a checklist in Figma/Pencil", "prep this for Cursor/Claude Code", says developers keep missing design details, or shares a design link and mentions handoff, even if they never say "checklist". Re-run it after fixes to refresh the panel and show what changed.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Design Workflow & Handoff"
---

# Design Handoff Checklist

This skill puts a checklist *inside the design file*, next to the design it describes, built from what is actually in that design.

Developers (and the AI agents they build with) miss fine details mostly because those details live in prose or in the designer's head instead of in values a machine can read. An agent that can't read the exact value falls back to a common default: a stock Tailwind colour, spacing that is close to the scale but not on it, a default radius. The checklist attacks this from both sides:

- it shows the **designer** what an agent can't read correctly yet (raw hex, near-duplicate shades, off-scale spacing, missing text styles, detached components, missing states), and
- it hands the **developer** this design's own fine details as concrete things to verify in the build (exact tokens, shadows, gradients, corner smoothing, truncation, motion, states, breakpoints).

## What you produce

One panel on the canvas, placed beside the target frame(s):

1. **Header**: target, platform, date, score, counts, and the handoff gate.
2. **Designer: fix before handoff**: FIX / REVIEW / OK items grouped by area. Each item names layers and values, gives a one-line fix and, in Figma, links straight to the layers.
3. **Developer: verify in build**: VERIFY items with this design's exact tokens and easy-to-miss details, plus how to feed the design to their agent.
4. **Sign-off**: the QA steps that close the loop.

Then a short summary in chat. On request you can also add Dev Mode annotations on the relevant layers, a Trello-pasteable list, or an SVG of the panel for tools you can't write to.

The panel never changes the design. Don't create styles, variables or components, and don't touch design layers (except annotations, only when asked). Re-running replaces the previous panel for the same target and reports what got fixed since then.

## Workflow

### 1. Identify the canvas and the target

Work out which tool you're in from the link or the tools you have:

| Signal | Tool | Read |
|---|---|---|
| `figma.com/design/...` link, or Figma MCP tools (`use_figma`, `get_metadata`) | Figma | `references/figma.md` |
| Pencil MCP tools (e.g. `get_editor_state`, `batch_design`) or a `.pen` file | Pencil | `references/pencil.md` |
| Penpot, Paper, Framer or Sketch, a screenshot only, or no write access | Other | `references/other-canvases.md` |

Then find the **target**: the frame, section or set of frames to check.

- Use the `node-id` in the link if there is one.
- Otherwise use the current selection.
- Otherwise list the top-level frames and ask one question: which one?

A flow (several screens, or a section) is fine: audit them together and make one panel.

Infer the **platform** from the frame width (≤ 430 → mobile, 600–1100 → tablet, ≥ 1200 → desktop web) unless the user said. Use a **base spacing unit** of 4 unless the file's spacing variables clearly use 8. Don't ask about either unless it's genuinely ambiguous.

### 2. Gather evidence (read-only)

Follow the tool reference for the exact calls. You need five things:

1. **Automated audit**: structural data the screenshot can't show (bound vs raw values, auto layout, text styles, detached instances, component states, contrast, hidden layers, effects). For Figma, run `assets/figma-audit.js`.
2. **Tokens in use**: variable and style names with resolved values.
3. **A screenshot** big enough to read text: at least 1600 px on the long edge for mobile, 2048 px for desktop.
4. **Previous checklist data**, if a panel from an earlier run exists. The audit returns it.
5. **Sibling frames** on the page (names and widths). They tell you which states and breakpoints already exist.

If a step fails, keep going with what you have and say in the panel's meta line what couldn't be checked. Never fill gaps with guessed values.

### 3. Visual review

Look at the screenshot properly. This is where composition and "feel" get checked, and scripts can't see either. Read the visual-review guide in `references/checklist-rules.md` §6. Things only you can catch:

- Misaligned edges and baselines.
- Uneven rhythm between repeated items.
- Deliberate optical tweaks that need an annotation.
- Similar cards with different radii or shadows.
- Text that will clip with real content.
- Content under system bars.
- States the UI implies but the file doesn't show.

Label these items "(visual review)" in their detail. Report only what you can actually see.

### 4. Write the checklist JSON

Read `references/checklist-rules.md` and follow it. It defines every check, its status rule, the item wording and the developer items. The essentials:

- **Be specific and measurable.** Name the layer, the value and the fix. Instead of "Ensure consistent spacing", write "'Card' padding 13 is off the 4 px scale → use 12 (space/3)".
- **Group repeats.** One item per problem, with a count and up to three examples, not one item per layer.
- **Attach node IDs and names** so the panel can link to the layers.
- **Cap the length.** At most 30 designer items, 14 developer items and 5 sign-off items. Prioritise what will actually break in code.

Save the JSON to a file, e.g. `/home/claude/checklist.json`, using the format below.

### 5. Finalize

```bash
python3 scripts/checklist_tool.py finalize /home/claude/checklist.json --prev /home/claude/prev.json -o /home/claude/checklist.final.json
```

Omit `--prev` if there was no earlier panel. This step:

- validates the structure,
- computes the summary, score and delta against the previous run, and
- lints wording: vague phrases, FIX items without a fix, colour or spacing items without a concrete value.

Fix every error, reread the warnings and finalize again. If you have no shell, compute the summary by hand using the formula in the rules file.

### 6. Render and verify

Render the finalized JSON next to the target using the tool reference. For Figma, inject it into `assets/figma-render-checklist.js` and run that. Then look at the screenshot the script returns and check for:

- clipped text,
- overlaps with other frames, and
- a collapsed (near-zero-width) column.

Do one targeted fix if needed, then stop.

### 7. Report in chat

Keep it to a few lines:

- the score and the counts,
- the top three things to fix, in priority order,
- where the panel is (a link, if you have one).

Then offer, in one line, whichever extras make sense: Dev Mode annotations for the VERIFY details (`assets/figma-annotate.js`), a Trello-pasteable list (`checklist_tool.py md --trello`), or a re-run after fixes.

## Checklist JSON format

```json
{
  "title": "Community feed – mobile",
  "tool": "figma",
  "target": {
    "name": "Community feed",
    "nodeIds": ["120:455"],
    "fileKey": "AbC123",
    "url": "https://www.figma.com/design/AbC123/App?node-id=120-455",
    "platform": "ios",
    "widths": [393]
  },
  "generatedAt": "2026-10-04",
  "meta": "Audited 412 layers · contrast unverified on 3 image backgrounds",
  "gate": "Designer section all OK before the card moves to review. Developer section verified before release.",
  "sections": [
    {
      "id": "colour",
      "title": "Colour & tokens",
      "owner": "designer",
      "items": [
        {
          "key": "colour.near-duplicates",
          "status": "fail",
          "text": "2 near-identical purples used side by side",
          "detail": "'CTA / bg' #6C5CE7 vs 'Badge' #6B5BE6 (ΔE 0.6). Only #6C5CE7 is a token (color/brand/primary).",
          "fix": "Bind both to color/brand/primary.",
          "nodeIds": ["120:470", "120:488"],
          "nodeNames": ["CTA / bg", "Badge"]
        }
      ]
    }
  ]
}
```

| Field | Values |
|---|---|
| `owner` | `designer`, `developer` or `signoff`. Sections are rendered grouped by owner, in that order. |
| `status` | `fail` (FIX), `warn` (REVIEW), `pass` (OK) or `todo` (VERIFY, developer and sign-off items only). |
| `key` | Stable across runs, e.g. `colour.raw-fills` or `states.button-primary`. This is how "fixed since last run" works. |

`finalize` adds `summary` and `delta`. Don't write them yourself.

## The handoff gate

The `gate` line tells everyone when the design may move on. Phrase it in the team's own workflow terms if you know them. For example, in a Trello flow of Review / Feedback → Approved → Delivered: "Designer section all OK before the card moves to Review / Feedback. Developer section verified before it moves to Delivered."

Otherwise use: "Fix every FIX item (or annotate why it's intentional) before marking Ready for dev. Developer confirms every VERIFY item before merge."

## Guardrails

- **Read-only on the design.** The only writes are the panel and, if asked, annotations. If the user has view-only access, produce the SVG and Markdown fallback instead (`references/other-canvases.md`).
- **No invented values.** Every hex, size and token name comes from the audit, the token data or a canvas read. If you can only estimate from pixels, say so or leave the value out.
- **Figma usage limits.** A run uses about 5–7 Figma MCP calls. A View or Collab seat only gets about 6 calls a month, so warn the user before starting if they seem to be on one. Dev and Full seats are fine.
- **Big targets.** If the audit reports `truncated: true` (more than 8,000 layers), run it per frame and merge the results into one checklist.
- **Respect intent.** If an annotation already explains an exception, mark that item OK ("annotated as intentional") instead of FIX.

## Files

Paths are relative to this skill's folder. Resolve them against wherever the skill is installed (e.g. `/mnt/skills/user/design-handoff-checklist/`) before reading or running.


- `references/checklist-rules.md`: every check, its status rule and wording, the developer items, the visual-review guide and examples. Read this every run.
- `references/figma.md`: the Figma MCP call sequence, placeholders, gotchas and limits.
- `references/pencil.md`: the Pencil MCP adapter.
- `references/other-canvases.md`: Penpot, Paper, Framer, Sketch, screenshot-only and view-only fallbacks.
- `assets/figma-audit.js`: read-only audit script for `use_figma`.
- `assets/figma-render-checklist.js`: draws the panel from the finalized JSON.
- `assets/figma-annotate.js`: optional Dev Mode annotations for VERIFY details.
- `scripts/checklist_tool.py`: `finalize` (validate, summary, delta, lint), `svg` (panel as an SVG for any canvas), `md` (Markdown or Trello list).

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
