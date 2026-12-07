# Pencil (pen.dev) + Conductor + Claude Code

Tool-specific steps for applying this skill in this toolchain. Details are current as of September 2026. These tools change quickly, so check the live tool list and docs before relying on any tool name below.

## Contents
1. What the tools are
2. One-time setup
3. The screen-by-screen loop
4. Parallel visual directions with Conductor
5. Known caveats

---

## 1. What the tools are

**Pencil, now pen.dev.** An AI-native design canvas. Designs are `.pen` files: JSON that works with Git like code. Don't hand-edit `.pen` files; change them through the app or the MCP tools.

**Pencil MCP server.** Claude Code talks to Pencil over MCP (stdio; the server reaches the app through a local socket). Enable the client in Pencil's Settings → MCP. The current public server registers:
- `get_style`: current styles and variables
- `read_skill`: Pencil's own instructions for using its tools
- `get_app_state`: which file and frame are open and selected
- `execute`: runs design operations, including `TakeScreenshot()`
- `browser`: only when targeting the desktop app
- `spawn_agents`: only when started with `-enable_spawn_agents`

Older tutorials and community skills describe a different tool set (`batch_design`, `batch_get`, `get_screenshot`, `get_guidelines`, `get_variables`). If you see those names in a guide, the guide is out of date. Always check which tools are actually available in the session.

**Design-system features.**
- Variables behave like CSS custom properties or design tokens, with theme axes (light/dark, plus custom axes such as Device).
- Libraries are `.lib.pen` files of components and variables that other files import. Instance overrides take precedence over library updates. Turning a file into a library cannot be undone, so duplicate it first if unsure.
- Built-in design systems: Shadcn, Halo, Lunarus, Nitro. Useful starting points, but restyle them so output doesn't look like every other Pencil project.
- Variables can be created from and synced back to `globals.css`, so design and code share one source of truth.

**Pencil's desktop agent.** Canvas selections are added to the agent's context automatically. A third-party review (UXMagic, a competitor) reports 1–6 agents in "Split Work" or "Side by Side" mode and a "Let it cook" option that generates 2–6 successive variants. Treat these details as unconfirmed by Pencil's own docs.

**Conductor.** A Mac app that runs several Claude Code agents in parallel. Each workspace is a git worktree with its own branch, chat, diff and a gitignored `.context` folder. Setup scripts run when a workspace is created; `CONDUCTOR_PORT` lets workspaces run side by side; the Diff Viewer opens with ⌘⇧D.

## 2. One-time setup

1. **Build a component library** as `mobile.lib.pen` (or similar) with the minimum set in `components.md` section 6. Put semantic colour roles, a 4-point spacing scale and a type scale in variables. Jerad Bitner's Lullabot library (56 colour variables, 16 components, 4px grid) shows a workable scale; his observation was that once the library exists, the agent stops improvising colours.
2. **Add the rule block** from `assets/claude-md-rules.md` to the project's `CLAUDE.md`. Edit the aesthetic direction and budgets for the app.
3. **Commit everything** the agents need (CLAUDE.md, library, briefs). Conductor workspaces only receive git-tracked files. For untracked material, put it in `.context` or copy it in with the workspace setup script.
4. **Write a flow note**: a short list of screens in order, with each screen's one job. Pencil tends to work screen by screen, so the flow has to live somewhere the agent can read.

## 3. The screen-by-screen loop

For each screen:

1. **Target precisely.** Give the full path to the `.pen` file and name an empty frame to design into. If the agent edits the wrong file, ask it to call `get_app_state()` first.
2. **Brief.** Paste the screen brief (one job, primary action, real data, states). Use the prompt template in SKILL.md.
3. **Wireframe pass.** Ask for layout using library components and grey placeholder blocks only, no colour and minimal text. Screenshot and check hierarchy.
4. **Content and colour pass.** Add real content and apply colour roles. Screenshot.
5. **Audit pass.** Ask the agent to list every text element in the screenshot and say whether a component, format, position, colour-plus-icon or state could carry it. If you can access the `.pen` file from Claude Code, also run `python scripts/text_audit.py path/to/file.pen`.
6. **Fix one smell at a time.** Replace text with a carrier, re-screenshot, repeat until within the text budget.
7. **States.** Duplicate the frame for empty, loading, error and success, and design each against the budget.
8. **Hand-tune.** Nudging spacing and labels by hand costs no tokens. Save prompts for structural changes.

If MCP calls start failing, ask the agent to run `read_skill()` before retrying; Pencil's troubleshooting docs recommend this.

## 4. Parallel visual directions with Conductor

Divergence works better than asking one agent to keep patching a wordy draft.

1. Create one Conductor workspace per aesthetic direction (for example "Scandinavian minimal", "bold typographic", "illustration-led"). All workspaces use the same library, rules and brief; only the direction changes.
2. Have each agent design the same key screen, then screenshot it.
3. Compare the screenshots side by side. Judge on: is the one job obvious in two seconds, how many interface words remain, does colour carry meaning, does it feel on-brand.
4. Keep the winner. Conductor's docs recommend archiving the other workspaces, or copying useful context into the winning workspace.
5. For smaller variations inside one direction, Pencil's own side-by-side agents or variant generation are faster than new workspaces.

Avoid two agents editing the same `.pen` file at the same time. Pencil's docs also recommend saving and closing a file before switching branches.

## 5. Known caveats

- **Renaming and tool churn.** Pencil became pen.dev and its MCP tool set changed. Many tutorials describe old tools.
- **Screens more than flows.** Reviewers note Pencil is oriented to single screens. Keep the flow note and generate screens in order.
- **Unverified details.** Parallel-agent and variant features come from a competitor's review. One practitioner described `.pen` files as encrypted, which contradicts the docs (JSON).
- **Community skills** such as partme-ai/pencil-skills and Nisus74/pencil-skill may use the older tool names; check before installing.
