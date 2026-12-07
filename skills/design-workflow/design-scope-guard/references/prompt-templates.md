# Prompt Templates

Fill the `[brackets]`. Keep the structure: inventory first, out-of-scope second, rules third, reason included. Templates work in any tool; adapt the wording with `tool-playbooks.md`.

Contents
- A. Scope-locked screen prompt (first build)
- B. Approval gate (standing rule or prompt suffix)
- C. Scope audit (fresh session or different model)
- D. Gap-finder (run on the brief, before generating)
- E. Delta / fix prompt (iterations and removals)
- F. Explore (divergent phase with labeling)
- G. Plan-first request
- H. Restate-understanding check

---

## A. Scope-locked screen prompt

```
Design ONE screen: [Screen name] for [product, one sentence].
User goal on this screen: [what the user is trying to do].
Entry point: [how the user arrives].

BUILD EXACTLY THESE ELEMENTS, in this order:
E1 [region: components and contents]
E2 [...]
E3 [...]
States in scope: [default, empty, loading, error ...]
Content: use this copy/data exactly: [paste]

OUT OF SCOPE (do not render, even if it exists elsewhere in the product
or is common in this kind of app):
[specific intruders: e.g., task list, reminders, notification badges,
"Answer first" banners, stats, streaks, AI summary card, extra tabs]

Why: this screen does one job; anything extra confuses that job and will be
removed in review.

RULES
- Compose only from the attached design system / existing components.
- Do not invent copy, CTAs, features or components not listed above.
- Accessibility labels, focus order and touch-target sizing are welcome
  without asking. Anything visible that isn't listed is not.
- If you think something is missing, DO NOT add it. List it at the end
  under "Proposed additions (not implemented)" with a one-line reason.
- After generating, output a table: element on screen -> E-ID.
```

The final trace table is optional in tools that can't output text alongside the design (some canvas tools). In that case rely on Template C afterwards.

---

## B. Approval gate

Use as a standing rule (rule file) or append to any build prompt.

```
APPROVAL GATE
You may suggest, but never implement, anything visible that was not
explicitly requested. For each suggestion output:
- ID: P1, P2 ...
- Category: missing state | edge case | accessibility | affordance | copy | other
- What and where (one line)
- Why it's needed (one line; cite the user goal or a named heuristic)
- Confidence: high / medium / low
- Source: "from this brief" | "from elsewhere in the product" | "common category pattern"
I will reply "accept P1, P3". Only then add those items, and nothing else.
```

---

## C. Scope audit

Run in a fresh chat or with a different model than the one that generated the screen.

```
You are a scope auditor. You did not design this screen.
Inputs: (1) the screen brief with element IDs, (2) the screenshot/code.

1. List every visible element, including every copy string, badge, banner,
   toast and notification.
2. Map each to a brief ID. Mark any element with no ID as UNREQUESTED.
3. For each UNREQUESTED element, label its likely origin:
   feature bleed (from another part of the product) | category prior |
   engagement nudge | invented copy | padding/duplicate | style drift |
   collateral edit.
4. List any brief items that are MISSING or CHANGED.
Do not suggest improvements. Output tables only.
```

---

## D. Gap-finder

Run on the brief before any design is generated. This is where the good additions come from.

```
Act as a senior product designer reviewing this screen brief, as a critic,
not an author. Do not design anything.
Check for gaps in:
- States: empty, loading, partial, error, success, offline, permission-denied
- Edge cases: long text, zero/one/many items, deleted or edited content,
  slow network, first-time vs returning user
- Accessibility: focus order, labels, contrast, touch targets, screen-reader
  announcements for dynamic content
- Affordances: back, undo, cancel, confirm destructive actions
- Nielsen's 10 heuristics (name the heuristic for each finding)
Rules: only gaps that serve THIS screen's user goal. Do not propose features
from other parts of the product. Max 10 items, ranked by impact, in the
approval-gate format (ID, category, what/where, why, confidence, source).
```

---

## E. Delta / fix prompt

For one change, or for removing intruders found by an audit.

```
Change only: [E-ID or selected element] -> [exact change].
Keep everything else identical: layout, copy, components, spacing,
other screens.
If this change requires touching anything else, stop and tell me what
and why before editing.
```

Removal variant:

```
Remove these elements and nothing else: [list from audit].
Do not replace them with anything. Keep all other elements, copy,
spacing and layout identical. If removing one leaves a gap, close the
gap by collapsing space only.
```

---

## F. Explore (divergent phase)

```
Explore [3] different directions for [screen] for [product].
User goal: [goal]. Must include: [E-list or "the core job"].
You may add ideas beyond the brief. Label every element on every
direction as [requested] or [idea], and give each [idea] a one-line
rationale and a source (this brief / elsewhere in the product /
common category pattern).
```

Afterwards, harvest the ideas you want into the inventory and switch to Template A.

---

## G. Plan-first request

For tools without a formal plan mode, or as the first message in one that has it.

```
Before building anything, reply with a plan only:
- The elements you will render, each mapped to an E-ID from the brief.
- Any element you want to add that has no E-ID, listed separately as a
  proposal (do not build it).
- Anything in the brief you find unclear.
Do not generate the design until I approve the plan.
```

Check the plan against the inventory. Anything in the plan without an E-ID should be accepted as a proposal or struck before you say "build".

---

## H. Restate-understanding check

Useful at the start of a session in tools with persistent knowledge files (Lovable, Figma Make guidelines, CLAUDE.md).

```
Before we start, restate in 5 lines: what this screen is for, the
elements you will build, and what is out of scope for it. Don't build
anything yet.
```

If the restatement includes features from elsewhere in the product, fix the context before generating.
