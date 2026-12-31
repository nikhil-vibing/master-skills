# Contributing to Creative Master Skills

Thanks for helping improve these skills. This guide covers how to report problems, improve an existing skill, and add a new one.

## Ways to contribute

- **Report a problem.** A skill triggered when it shouldn't have, missed a request it should have caught, or gave advice that's wrong or out of date. Use the *Skill problem* issue template.
- **Improve a skill.** Tighter instructions, better sources, a missing edge case, a broken script. Small, focused pull requests are easiest to review.
- **Propose a new skill.** Open an issue with the *New skill or improvement* template before you write it, so we can agree on scope and the category it belongs in.

## Repository structure

Skills live in category folders. Each category is also a Claude Code plugin, defined in `.claude-plugin/marketplace.json`.

```text
skills/<category>/<skill-name>/
├── SKILL.md        # required: YAML header + instructions
├── references/     # optional: detailed material Claude loads only when needed
├── scripts/        # optional: helper scripts the skill runs
└── assets/         # optional: templates and files used in the output
```

Current categories: `product-design`, `design-workflow`, `brand-identity`, `advertising`, `content-writing`, `strategy-growth`, `research-learning`. If a new skill doesn't fit any of them, say so in your issue. New categories are added by discussion, not in a pull request.

## The SKILL.md header

Every skill starts with this header. `scripts/validate.py` enforces it.

```yaml
---
name: your-skill-name
description: What the skill does and exactly when Claude should use it, including the phrases people actually type. At most 1024 characters, no angle brackets.
license: "MIT. Copyright (c) 2026 Your Name (github.com/your-username)."
metadata:
  author: "Your Name"
  github: "your-username"
  category: "Product & UX Design"
---
```

| Field | Rule |
| --- | --- |
| `name` | Kebab-case, at most 64 characters, identical to the folder name, unique across the repo. |
| `description` | The only part Claude sees before deciding to load the skill. Say what it does *and* when to use it. At most 1024 characters, no `<` or `>`. |
| `license` | Required. New work is MIT: use the line above with your name. |
| `metadata.author` | Required. The skill's original author. |
| `metadata.category` | Required. Must match the `# Title` of the category's `README.md` exactly. |
| `metadata.contributors` | Optional. When you improve someone else's skill, add your name here as a comma-separated string. Don't change `author`. |

Only `name`, `description`, `license`, `compatibility`, `allowed-tools` and `metadata` are allowed at the top level, and every `metadata` value must be a quoted string. These are the limits claude.ai enforces on upload.

## Writing a good skill

- **The description decides everything.** If Claude never loads the skill, nothing else matters. Name the tasks, file types and phrasings that should trigger it, and say what it is *not* for when a neighbouring skill covers that.
- **Ground the method in real sources.** These skills are built on the documented work of named practitioners. Cite who a pattern comes from and where it's documented. Don't invent statistics, quotes or case studies.
- **Keep `SKILL.md` lean.** Aim for under about 500 lines. Move long catalogues, examples and background into `references/`, and tell Claude when to read each file.
- **Prefer instructions over scripts.** Add a script only when it does something Claude can't do reliably by reasoning, like measuring, validating or generating files. Use the Python standard library where you can, and document any dependency at the top of the script.
- **Hand off, don't overlap.** If another skill in this repo already covers part of the job, point to it by name.
- **Nothing private.** No API keys, personal data, client material, or long passages copied from copyrighted sources.

## Testing your change

1. **Validate.** From the repo root:

   ```bash
   pip install pyyaml
   python scripts/validate.py
   ```

   Then check the generated files are current with `python scripts/sync_catalog.py --check`. If you have Claude Code installed, also run `claude plugin validate .`.

2. **Try it in Claude.** Install your working copy as a marketplace and use the skill on real requests:

   ```text
   /plugin marketplace add /path/to/your/master-skills
   /plugin install <category>@master-skills
   ```

   Check three things: it triggers on the requests it should, it stays quiet on requests it shouldn't take, and the output is clearly better than Claude without it. Note the prompts you tried in your pull request.

3. **Package it, if it's meant for the Claude apps.** `python scripts/package.py your-skill-name` builds `dist/your-skill-name.skill`. Upload it to confirm claude.ai accepts it.

## Adding a new skill: checklist

1. Create `skills/<category>/<skill-name>/SKILL.md` with the header above.
2. Add a row for it to `skills/<category>/README.md`. The category README is the source of truth for the catalog.
3. Add a line for it to the best-fitting agent in `subagents/`, in the form ``- `your-skill-name`: when to use it``. Every skill belongs to exactly one agent, from the same category.
4. Run `python scripts/sync_catalog.py`. It updates the catalog and agent table in `README.md`, the plugin list in `.claude-plugin/marketplace.json`, and `llms.txt`. Don't edit those sections by hand.
5. Run `python scripts/validate.py`. It reports anything you missed.

Using an AI coding agent to help? Point it at [AGENTS.md](AGENTS.md).

## Pull requests

- Fork the repo and work on a branch, not `main`.
- Keep one skill per pull request where possible.
- Use short, imperative commit messages: `Add pricing-page-auditor skill`, `Fix trigger wording in copywriter`.
- Fill in the pull request template. The validation check must pass before review.
- A maintainer reviews every change for quality, accuracy and fit. Expect questions about sources and test prompts.

## What reviewers check

Skills run with the same access as the person using them, so every change is reviewed as both writing and code:

- **Instructions:** nothing that tells Claude to ignore the user, hide its actions, send data anywhere, or skip safety checks, including in `references/` files.
- **Scripts:** they do only what the skill says. No network calls, downloads or file access beyond the task unless the skill clearly needs them and says so.
- **Sources:** claims and methods are attributed, and nothing is copied wholesale from copyrighted material.
- **Fit:** the skill belongs in its category and doesn't duplicate an existing skill.

If you find a security problem in an existing skill, follow [SECURITY.md](SECURITY.md) instead of opening a public issue.

## Licensing of contributions

This repository is licensed under the [MIT License](LICENSE), and every contribution is accepted under the same licence. By submitting a contribution, you agree that:

- you wrote it, or have the right to submit it under the MIT License;
- it is licensed under the MIT License, the same as the rest of the project;
- you will be credited for it in the skill's `metadata` (`author` for a new skill, `contributors` for changes to an existing one).

Don't submit material you can't license under MIT, such as text copied from copyrighted sources or work under a licence that restricts commercial use.

## Code of conduct

Everyone taking part in this project is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
