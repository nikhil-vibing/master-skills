# Tool Playbooks

For each tool: where standing rules live, how to send the first prompt, how to iterate, and where it is known to leak. Tool features change often; when a user reports that a feature named here no longer exists, trust them and adapt the pattern (rules file → first prompt with inventory → plan → targeted edits → audit) to whatever the tool offers now.

Contents
- Figma Make
- Figma MCP + Code Connect (with Cursor or Claude Code)
- Google Stitch
- v0 (Vercel)
- Lovable
- Cursor
- Claude Code
- Chat models used for UI (ChatGPT, Claude, Gemini)
- Other tools (Bolt, Uizard, Framer AI, Pencil and similar)

---

## Figma Make

- **Standing rules:** guidelines.md. Keep the main file lean and put topic-specific guidance in smaller files; Figma's own template warns that more context can confuse the model. Add the scope section from `rule-files.md`.
- **Design-system grounding:** use a Make kit or your library so the model composes from your components.
- **First prompt:** Template A, structured as task, context, constraints. Figma's help center says being specific makes the model less likely to proactively add features you don't intend.
- **Iterate:** select the element with the edit tool or point at it with an annotation before prompting, so the model focuses on that part. Write every follow-up as a delta: what changes, how, and what stays the same (Template E).
- **Known leak:** users report Make changing layouts or functions when asked about something unrelated. Revert to the previous version rather than stacking fixes.
- **Audit:** screenshot the result and run Template C in a fresh chat.

## Figma MCP + Code Connect (with Cursor or Claude Code)

- **Grounding:** Code Connect maps Figma components to real code components, the strongest form of "compose only from approved parts" for code agents. The MCP server can also generate a design-system rules file for the agent.
- **First prompt:** point the agent at a specific frame or node, not a whole page or file, so it doesn't pull in neighboring features. Combine with Template A and the agent's scope rule.
- **Iterate:** Template E, one frame at a time.
- **Audit:** compare the built screen against the frame (screenshot both) with Template C in a fresh session.

## Google Stitch

- **Standing rules:** DESIGN.md locks visual tokens (colors, type, spacing) across generations. It controls *style*, not *feature scope*, so the content inventory still goes in the prompt.
- **First prompt:** one screen at a time; start high level, then drill down. Include the inventory and out-of-scope list.
- **Iterate:** one or two changes per prompt; say *what* to change and *how*; reference elements precisely ("primary button on the sign-up form").
- **Known leak:** bundling several changes in one prompt can make it regenerate the whole screen. Split them.

## v0 (Vercel)

- **First prompt:** state the product surface explicitly (exact sections and components). Vercel's guidance is that explicit surfaces stop v0 inventing features you don't need. Include constraints for what not to invent.
- **Iterate:** use Design mode to select elements; select intruders and delete them directly. Every change becomes a version you can diff and revert.
- **Known leak:** targeting one element doesn't stop v0 editing its parent (e.g., layout rules) when it thinks it must. Check the diff; revert if it spread.

## Lovable

- **Standing rules:** the Knowledge file is always in context. Write it like a one-page brief, not a wiki, and add the scope section from `rule-files.md`.
- **Plan first:** Plan mode (and Chat mode) don't modify code. Ask for the plan (Template G), check it against the E-IDs, strike or accept extras, then build.
- **Iterate:** name the pages or components not to touch ("don't alter pages X or Y; change only Z"). Use @file references where available.
- **Known gap:** no native file locking. Rely on explicit "do not modify" lines and checking diffs.
- **Session start:** Template H to confirm it understood the knowledge file without importing extra features.

## Cursor

- **Standing rules:** `.cursor/rules/scope.mdc` with `alwaysApply: true` for the global scope rule; glob-scoped rules for per-feature briefs so they load only when relevant. Keep rules focused and under ~500 lines.
- **Plan first:** use a planning or ask mode before agent edits for anything multi-step.
- **Known leak:** Cursor staff describe rules as strong guidance, not runtime guards, and rule adherence can drop after context compression. Start a new chat per screen and audit.

## Claude Code

- **Standing rules:** CLAUDE.md is loaded every session; keep it short (overlong files get partially ignored). Put feature briefs in a subfolder CLAUDE.md or a referenced spec file.
- **Plan first:** plan mode (Shift+Tab) reads without changing anything. Skip it only when the change is a one-sentence diff.
- **Audit:** a fresh session reviewing the diff against the spec, specifically for unrequested elements.

## Chat models used for UI (ChatGPT, Claude, Gemini)

- Put the scope constraints at the start of the prompt (or in a system/custom instruction); Google's guidance favors putting essential constraints first.
- For edits, one instruction per prompt.
- Ask for the HTML/mockup plus the trace table (Template A's last rule).
- Start a new chat per screen; long design chats drift.

## Other tools (Bolt, Uizard, Framer AI, Pencil and similar)

No vendor-specific scope guidance was found for these. Apply the generic loop: inventory-first prompt (Template A), plan if possible (Template G), one change per prompt (Template E), audit (Template C). If the tool is driven by a coding agent (for example through MCP from Claude Code or Cursor), put the scope rule in that agent's rules file.
