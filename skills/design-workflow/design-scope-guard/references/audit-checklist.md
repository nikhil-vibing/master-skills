# Audit Checklist and Output Format

## The 10-point checklist

1. Does every visible element map to an E-ID?
2. Any **notifications, banners, toasts, badges or nudges** ("Answer first", "You have 3 unanswered…")?
3. Any **widget borrowed from another feature** (tasks, calendar, stats, streaks, AI assistant)?
4. Any **invented copy**: CTAs, microcopy, labels or headings not in the content spec?
5. Any **extra navigation**: items, tabs or menu entries?
6. Any **duplicated information**, the same stat or progress shown twice?
7. Any large containers showing a **single low-value number** or filler card?
8. Did **anything outside the targeted element change** in the last edit (spacing, other sections, other screens)?
9. Any **colors, shadows or components outside the design system**?
10. Did the AI list its proposed additions separately, and did any of them end up **built without approval**?

## Output format

Always produce these three blocks, in this order. Use the brief's E-IDs; if there was no brief, open with an **Assumed brief** (3–6 lines) and audit against it.

**1. Trace table**

| On screen | E-ID | Status |
|---|---|---|
| element or copy string | E2 | OK / CHANGED |
| element with no ID | — | UNREQUESTED |

**2. Flagged elements**

| # | Element | Type (taxonomy) | Recommendation |
|---|---|---|---|
| U1 | … | feature bleed / category prior / engagement nudge / invented copy / padding / style drift / collateral edit | Remove, or Move to proposals (with reason) |

Plus a short **Missing / changed** list for brief items that didn't render as specified.

**3. Fix prompt**, in the tool's idiom (Template E removal variant), listing only the elements to remove or restore. If an intruder has appeared before, add a one-line **Rule to add** for the intruder ledger.

Keep commentary short. The tables are the deliverable.

---

## Worked example

**Brief:** discussion thread screen for a productivity app.
E1 header (back, title, overflow) · E2 original post · E3 replies list · E4 composer. States: default, empty. Out of scope: tasks, banners, badges.

**AI output contained:** the four requested regions, plus a "Your tasks today (3)" card above the thread, an orange "Answer first! 2 questions are waiting" banner, a "Mark as resolved" button in the header, and the composer's placeholder changed to "Share your productivity tip…".

**1. Trace table**

| On screen | E-ID | Status |
|---|---|---|
| Header: back, title, overflow | E1 | OK |
| "Mark as resolved" button in header | — | UNREQUESTED |
| "Your tasks today (3)" card | — | UNREQUESTED |
| "Answer first!" banner | — | UNREQUESTED |
| Original post | E2 | OK |
| Replies list | E3 | OK |
| Composer | E4 | CHANGED (placeholder copy) |

**2. Flagged elements**

| # | Element | Type | Recommendation |
|---|---|---|---|
| U1 | "Your tasks today" card | feature bleed | Remove |
| U2 | "Answer first!" banner | engagement nudge | Remove |
| U3 | "Mark as resolved" button | category prior | Move to proposals: plausible for Q&A threads; user decides |
| U4 | Composer placeholder "Share your productivity tip…" | invented copy | Restore to spec copy |

Missing / changed: empty state for E3 was not rendered.

**3. Fix prompt**

```
Remove these elements and nothing else: the "Your tasks today" card,
the "Answer first!" banner, and the "Mark as resolved" button in the header.
Restore the composer placeholder to "Write a reply…".
Add the empty state for the replies list: [spec].
Keep all other elements, copy, spacing and layout identical.
```

Rule to add: `- Task list / to-dos: not on Discussions` and `- "Answer first" banners: nowhere unless requested`.

Proposal carried forward:
```
P1 | affordance | "Mark as resolved" in thread header | Why: closes the loop for Q&A threads | medium | common category pattern
```
