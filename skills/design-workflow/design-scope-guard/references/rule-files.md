# Rule-File Snippets

Customize every snippet with the project's real intruders (the **intruder ledger** below). Specific names work far better than "no extra features". Keep each snippet short; long rule files get partially ignored.

Contents
- The intruder ledger
- Design-tool knowledge files (Lovable knowledge, Figma Make guidelines.md, Stitch DESIGN.md)
- Agent rule files (CLAUDE.md, AGENTS.md, .cursor/rules/scope.mdc)
- Per-feature brief file
- Where each snippet goes

---

## The intruder ledger

A short, growing list of things the AI keeps adding to this project, with the screen where each must not appear. Add a line every time an intruder shows up twice.

```
## Intruder ledger (things the AI keeps adding; never add unless the brief names them)
- Task list / to-dos: not on Discussions, Profile, Settings
- "Answer first" / unanswered-question banners: nowhere unless requested
- Streaks, stats, progress rings: only on Dashboard
- AI summary cards: nowhere unless requested
```

---

## Design-tool knowledge files

Append to Lovable's knowledge file, Figma Make's guidelines.md, or (as a separate content section) a Stitch prompt. Stitch's DESIGN.md is for visual tokens; keep the content rules in the prompt or alongside it.

```
## Scope rules
- Each screen contains only the elements in its brief. The product being a
  [productivity] app does NOT mean every screen gets [tasks, reminders or stats].
- Never import features, widgets or nudges from other screens unless the
  brief names them.
- Never add notifications, banners, badges, empty-state CTAs or marketing
  copy unless requested.
- Accessibility labels, focus order and touch-target sizing are always welcome.
- Put any idea for a visible addition in a "Proposed additions
  (not implemented)" list with a one-line reason.

[paste intruder ledger]
```

---

## Agent rule files

For CLAUDE.md, AGENTS.md, or `.cursor/rules/scope.mdc` (with `alwaysApply: true` in the frontmatter for Cursor).

```
# Scope discipline (UI work)
- Implement exactly what the task or spec lists. No extra features,
  components, copy or UX embellishments. Only make changes that are
  directly requested.
- Use only existing design-system components and tokens; no new colors,
  shadows or animations unless requested.
- Features from other parts of the app are out of scope unless the task
  names them.
- Accessibility attributes and semantic structure are always in scope.
- Adjacent ideas or missing states: list them under "Proposed additions"
  in your summary with category, reason and source; do not implement.
- If the request is ambiguous, ask, or choose the simplest interpretation.
- After a UI change, report: files touched, and every visible element added
  with its spec reference.

[paste intruder ledger]
```

Cursor frontmatter example:

```
---
description: Scope discipline for all UI work
alwaysApply: true
---
```

---

## Per-feature brief file

Keep feature briefs out of the global rule file. Put them in a scoped file: a glob-scoped Cursor rule, a subfolder CLAUDE.md, or a spec file the prompt references.

```
# Brief: [Feature / screen]
User goal: [...]
Elements: E1 [...], E2 [...], E3 [...]
States: [...]
Out of scope here: [specific intruders]
```

For Cursor, scope it with a glob so it only loads for that feature's files:

```
---
description: Brief for the discussion thread screen
globs: src/features/discussions/**
---
```

---

## Where each snippet goes

| Tool | Standing rules | Per-screen brief |
|---|---|---|
| Lovable | Knowledge file (one-page brief + scope rules) | In the prompt; confirm with plan mode |
| Figma Make | guidelines.md (+ small topic files) | In the prompt |
| Stitch | DESIGN.md for tokens; scope rules in the prompt | In the prompt |
| v0 | Project instructions, if available; otherwise the prompt | In the prompt |
| Cursor | `.cursor/rules/scope.mdc` (alwaysApply) | Glob-scoped rule or spec file |
| Claude Code | CLAUDE.md (short) | Subfolder CLAUDE.md or spec file |
| Codex / other agents | AGENTS.md | Spec file referenced in the task |
