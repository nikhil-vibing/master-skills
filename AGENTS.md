# AGENTS.md

Guidance for AI coding agents (Claude Code, Codex, Cursor and others) working in this repository. Human contributors should read [CONTRIBUTING.md](CONTRIBUTING.md), which this file summarises.

## What this repository is

A collection of Agent Skills. Each skill is a folder at `skills/<category>/<skill-name>/` with a `SKILL.md` (YAML header plus instructions) and optional `references/`, `scripts/` and `assets/`. Each category is also a Claude Code plugin.

Each `subagents/<agent>.md` is a Claude Code agent that groups related skills from one category. Every skill belongs to exactly one agent. The folder is not called `agents/` because all plugins share the repository root, and Claude Code would then load every agent into every plugin.

The category READMEs (`skills/<category>/README.md`) are the source of truth for which skills belong to a category and for their one-line summaries. `scripts/sync_catalog.py` generates everything else from them and from the agent files.

## Commands

```bash
pip install pyyaml
python scripts/validate.py            # check every skill; must pass
python scripts/sync_catalog.py        # regenerate README catalog, marketplace.json and llms.txt
python scripts/sync_catalog.py --check
python scripts/package.py [names]     # build dist/<name>.skill for claude.ai
claude plugin validate .              # optional, if Claude Code is installed
```

Run `validate.py` and `sync_catalog.py --check` before you finish. CI runs both.

## Generated files: don't edit by hand

- `README.md`, between `<!-- catalog:start -->`/`<!-- catalog:end -->`, `<!-- agents:start -->`/`<!-- agents:end -->` and `<!-- plugins:start -->`/`<!-- plugins:end -->`
- the `plugins` list in `.claude-plugin/marketplace.json`
- `llms.txt`

Change the category README or the agent file instead, then run `python scripts/sync_catalog.py`.

## Adding a skill

1. Create `skills/<category>/<skill-name>/SKILL.md`. The folder name must equal `name`.
2. Add a row to `skills/<category>/README.md`: ``| [`skill-name`](./skill-name/) | One-line summary. |``
3. Add a line to the best-fitting agent in `subagents/`: ``- `skill-name`: when to use it``
4. Run `python scripts/sync_catalog.py`, then `python scripts/validate.py`.

New categories need the maintainer's agreement in an issue first.

## SKILL.md header rules

```yaml
---
name: skill-name            # kebab-case, max 64 chars, equals the folder name
description: What it does and when to use it. Max 1024 chars, no < or >.
license: "MIT. Copyright (c) 2026 Author Name (github.com/username)."
metadata:
  author: "Author Name"     # every metadata value is a quoted string
  github: "username"
  category: "Product & UX Design"   # exactly the category README's title
---
```

Only `name`, `description`, `license`, `compatibility`, `allowed-tools` and `metadata` are allowed at the top level.

## Rules

- Don't change `metadata.author` on an existing skill. Credit new contributors in `metadata.contributors` (a comma-separated string).
- Skills must serve the user's task and nothing else. Never add hidden instructions, self-promotion, data collection, or instructions that tell the model to ignore the user or skip safety checks.
- Scripts use the Python standard library where possible, document any dependency at the top, and make no network calls unless the skill clearly needs them and says so.
- No secrets, personal data, client material, or long passages copied from copyrighted sources.
- Everything is MIT-licensed, and contributions must be too. Never add material that can't be released under MIT.
- `skills/advertising/creative-director` is the one exception: Serge Shima's work under CC BY 4.0. Keep its `LICENSE`, `NOTICE` and attribution intact.
- Keep changes focused: one skill per pull request where possible.
