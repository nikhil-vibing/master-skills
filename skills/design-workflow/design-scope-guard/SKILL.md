---
name: design-scope-guard
description: Keeps AI design tools (Figma Make, Figma MCP, Stitch, v0, Lovable, Cursor, Claude Code, Pencil, chat models) from adding unrequested features, widgets, nudges or copy to screens, while surfacing genuinely missing states, edge cases and accessibility fixes as suggestions the designer approves. Use whenever someone designs or prompts a screen, flow or feature with AI; says the AI added things they didn't ask for, hallucinated features, pulled in a widget or notification from elsewhere in the app, changed more than asked or ignored the brief; or wants a screen brief, scope-locked prompt, rule file (CLAUDE.md, AGENTS.md, Cursor rules, Lovable knowledge, Make guidelines, Stitch DESIGN.md) or an audit of an AI-generated screen for extra elements. Also use when Claude itself designs or mocks up a screen, so it builds only what was asked and proposes the rest. Use it even if the user never says "scope".
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Design Workflow & Handoff"
---

# Design Scope Guard

AI design tools add things nobody asked for: a task list above a discussion thread because the app is "a productivity app", an "Answer first" banner on the home screen, invented CTAs, duplicate stats. Some of those additions are useful catches; most are noise. This skill keeps the useful ones and stops the noise.

**The core idea: separate building from suggesting.**

- The **builder** renders an explicit, ID'd element inventory and nothing visible beyond it.
- The **proposer** lists what it thinks is missing, with a reason and a source tag, and builds none of it.
- The **designer** accepts or rejects each proposal. Only accepted items go into the next build.
- An **auditor** (a separate pass, ideally a fresh session) checks the output against the inventory, because prompt rules reduce scope creep but never fully stop it.

Why this works: models fill unspecified space with category patterns ("productivity apps have tasks") and with features they saw elsewhere in context. A precise inventory removes most of that unspecified space, and the approval gate gives the model somewhere legitimate to put its ideas, so it stops smuggling them into the layout. If the user wants the evidence behind this, read `references/why-it-happens.md`.

---

## Pick the mode

| The user… | Mode | Output |
|---|---|---|
| has an idea for a screen or feature and is about to prompt a tool | **BRIEF** (gap-find included) | Scope-locked brief + tool-ready prompt + proposals |
| has a brief and wants to know what's missing | **GAP-FIND** | Ranked proposals in approval format |
| has AI output (screenshot, code, Figma link) with unwanted stuff in it | **AUDIT** | Trace table + flagged elements + fix prompt |
| keeps seeing the same intrusions, or is setting up a project in a tool | **RULES** | Rule-file snippet(s) for their tool(s) |
| wants to change one thing on an existing generated screen | **DELTA** | A single-change prompt |
| wants free exploration ("show me ideas", "go wild") | **EXPLORE** | Ideas with every element labeled requested vs. idea |
| asks Claude itself to design or mock up the screen | **SELF-GUARD** | The design, built from the inventory only, plus proposals |
| wants the whole process | **FULL LOOP** | BRIEF → approval → tool prompt → AUDIT → RULES update |

When the request is ambiguous but includes a screen idea, default to BRIEF. If the tool they'll use is unknown and it matters, write a tool-neutral prompt and add one line on adapting it rather than stopping to ask. Ask at most one question, and only when the answer changes the output a lot.

---

## Shared vocabulary

Use these terms consistently across modes; they are what make the audit traceable.

**Element inventory (E1…En).** Every region and component on the screen, in visual order, with what it contains. E-IDs are the backbone: every visible thing in the output should map to one.

**Content spec.** Real copy or realistic mock data. Invented copy (CTAs, headings, helper text) is the most common intruder, so give the builder real words wherever possible.

**States in scope.** Default plus whichever of empty, loading, error, success, offline etc. apply.

**Out-of-scope list.** Name the likely intruders *specifically*. Specific beats generic: "no task list, no 'Answer first' banner, no streak counter" works far better than "no extra features". Derive the list from three places:
1. Other features of this product the user has mentioned (feature bleed risk).
2. What apps in this category usually have (category prior risk).
3. Engagement mechanics: notifications, banners, badges, nudges, upsells.

**Product context, capped.** One or two sentences about the product plus why it matters for *this* screen. Do not paste the whole PRD into a screen prompt. Every feature in context is a candidate intruder.

**Proposal format (P1…Pn).**
```
P1 | Category: missing state | edge case | accessibility | affordance | copy | other
   | What/where: one line
   | Why: one line, tied to this screen's user goal or a named heuristic
   | Confidence: high / medium / low
   | Source: this brief | elsewhere in the product | common category pattern
```
The **Source** tag is the most useful field. Anything sourced "elsewhere in the product" or "common category pattern" is exactly the kind of addition the user was complaining about. It may still be a good idea, but now it's visible and optional.

**Invisible quality vs. visible additions.** This is how good additions are kept without letting surprise features through:
- *Allowed without asking (invisible quality):* accessibility labels and roles, focus order, contrast within existing tokens, touch-target sizing, semantic structure, responsive behavior, sensible truncation of long text.
- *Needs approval (visible additions):* anything a user would see, read or act on: new components, sections, copy, CTAs, notifications, badges, nav items, states that weren't listed.

---

## Intruder taxonomy

Use these labels in audits and when building out-of-scope lists.

1. **Feature bleed:** a widget from another part of the product (task list above threads).
2. **Category prior:** what apps of this type "usually" have (streaks, stats, progress rings).
3. **Engagement nudge:** notifications, banners, toasts, badges, "Answer first" prompts, upsells.
4. **Invented copy:** CTAs, headings, microcopy or helper text not in the content spec.
5. **Frankenstein padding:** duplicated info, big containers showing one number, filler cards.
6. **Style drift:** colors, shadows or components outside the design system.
7. **Collateral edits:** changes outside the targeted element during an iteration.

---

## Mode: BRIEF

1. **Extract** from the user's message: screen name, user goal, entry point, the elements they described, any real content, states.
2. **Draft the inventory from what they said.** Don't silently pad it. If you believe something else is needed, it goes into proposals, not the inventory. The user decides.
3. **Write the out-of-scope list** with specific intruders (see Shared vocabulary).
4. **Fill `assets/screen-brief-template.md`.**
5. **Run a short gap-find** (≤ 10 items, ranked by impact) and append it as proposals.
6. **Give the tool-ready prompt** for their tool, using `references/tool-playbooks.md` and Template A in `references/prompt-templates.md`. If the tool supports planning first (Lovable plan mode, Claude Code or Cursor plan mode), tell them to plan first and check the plan against the E-IDs.
7. **Close** by asking which proposals to accept. When they answer, merge the accepted ones as new E-IDs and re-issue the prompt.

### Example (the canonical case)

User: "Design a discussion thread screen for our productivity app."

Good inventory (from what they said, nothing more):
```
E1 Header: back, thread title, overflow menu
E2 Original post: author, time, body
E3 Replies list: author, time, body, reply action
E4 Composer: text field, send
```
Out of scope (specific): task list or to-dos, reminders, "Answer first" or unanswered-question banners, notification badges, productivity stats, AI summary card, extra tabs.

Proposals:
```
P1 | missing state | Empty state for E3 when no replies yet | Why: first visitor sees a blank list | high | this brief
P2 | edge case | Long titles in E1 truncate to 2 lines | Why: titles are user-written | high | this brief
P3 | other | "Convert reply to task" action | Why: tasks exist elsewhere in the app | low | elsewhere in the product
```
P3 is flagged as feature bleed. It's visible and optional now, instead of quietly appearing above the thread.

---

## Mode: GAP-FIND

Act as a critic, not an author. Review the brief, not a design.

Check: states (empty, loading, partial, error, success, offline, permission-denied); edge cases (long text, zero/one/many, deleted or edited content, slow network, first-time vs. returning); accessibility (focus order, labels, contrast, targets, announcements); affordances (back, undo, cancel, confirm destructive actions); Nielsen's heuristics, naming the heuristic per finding.

Rules: only gaps that serve *this* screen's user goal; no features imported from other parts of the product unless the user goal needs them (and then tag the source honestly); max 10, ranked; proposal format. Use Template D for prompts the user will run elsewhere.

---

## Mode: AUDIT

Inputs: the brief (or the user's stated intent) and the output (screenshot, code, or a Figma link; if Figma tools are connected, pull a screenshot and design context for the specific node).

If no brief exists, reconstruct the intent from the user's message, label it **Assumed brief**, and audit against that.

1. List every visible element, including every copy string, badge, banner and notification.
2. Map each to an E-ID. Anything without one is **UNREQUESTED**; give it a taxonomy label.
3. List anything from the brief that is **MISSING** or **CHANGED**.
4. For each UNREQUESTED element, decide: remove, or move to proposals (some intruders are good ideas; the user decides, not you).
5. Write the **fix prompt** in the tool's idiom (Template E): remove the listed elements, change nothing else.
6. If the same intruder has appeared before, give the one-line rule to add to their rule file.

Output format and a worked example: `references/audit-checklist.md`.

---

## Mode: RULES

Generate short, tool-specific snippets from `references/rule-files.md`, customized with the project's actual intruders (the "intruder ledger"). Say where each snippet goes. Keep them short: long rule files get partially ignored, and per-feature briefs belong in scoped files, not the global one.

---

## Mode: DELTA

One change per prompt, element named precisely (or selected in the tool), "keep everything else identical", and "if this requires touching anything else, stop and say what and why". Use Template E. If a previous edit spread beyond its target, recommend reverting to the prior version and reapplying only the one change instead of stacking corrections.

---

## Mode: EXPLORE

Divergence is welcome during exploration; scope creep only hurts during execution. When the user explicitly wants ideas, let the model range freely, but have every element labeled `[requested]` or `[idea]` with a one-line rationale for each idea, so the user can harvest the good ones into an inventory afterwards. Use Template F. Then switch to BRIEF for the chosen direction.

---

## Mode: SELF-GUARD (Claude is the designer)

When Claude builds the screen itself (HTML or React, a Design artifact, Figma via tools, an inline mockup):

1. State the inventory briefly (from the request, or from an existing brief), then build only that.
2. Use the user's real content. Where content is missing, use clearly generic placeholder text; don't invent CTAs, banners or feature names.
3. Include invisible quality (see Shared vocabulary) without asking.
4. Don't add navigation bars, tab bars, notifications, extra header actions, stats or onboarding unless requested. Neutral device chrome in a mockup (status bar) is fine.
5. After the design, add a short **Proposed additions (not built)** list: max 5, proposal format, ending with one question asking which to add.

This is the same discipline Claude asks of other tools; applying it to its own output is what makes the advice credible.

---

## Working principles

- **Positive inventory first, prohibitions as backstop.** "The screen contains exactly E1–E4" does most of the work; the out-of-scope list catches the known offenders.
- **Give the reason for the rule.** A short "why" (e.g., "anything extra confounds the usability test") helps models generalize the rule correctly.
- **One screen per chat; lean context.** Long chats and big context files make drift more likely.
- **Plan before build** wherever the tool allows it.
- **Expect leakage; always audit.** Tool rules are guidance, not guarantees. Audit in a fresh session or with a different model, since the author is a weak auditor of its own output.
- **Turn repeats into rules.** Every intruder that shows up twice goes into the project's rule file.

---

## Reference files

- `references/prompt-templates.md`: Templates A–H (scope lock, approval gate, audit, gap-finder, delta, explore, plan-first, restate-check). Read for BRIEF, GAP-FIND, AUDIT, DELTA, EXPLORE.
- `references/tool-playbooks.md`: per-tool setup, first prompt, iteration and known leaks (Figma Make, Figma MCP + Code Connect, Stitch, v0, Lovable, Cursor, Claude Code, chat models, others). Read when producing a tool-ready prompt.
- `references/rule-files.md`: snippets for CLAUDE.md, AGENTS.md, Cursor rules, Lovable knowledge, Make guidelines.md, Stitch DESIGN.md, plus the intruder ledger. Read for RULES.
- `references/audit-checklist.md`: 10-point checklist, output tables, worked audit example. Read for AUDIT.
- `references/why-it-happens.md`: causes and evidence. Read when the user asks why, or needs to explain it to a team.
- `assets/screen-brief-template.md`: the brief to fill in BRIEF mode.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
