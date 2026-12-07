# Intake Protocol

The report is worth exactly what the intake is worth. Everything here exists to get a complete, corrected picture of the business before any analysis begins.

## Contents
- Operating rules
- The seven slot groups
- The completeness gate
- The assumption ledger
- Reading documents instead of asking
- Batch scripts

---

## Operating rules

**Batch of five.** Ask about five questions per round. One at a time is slow and makes the user feel interrogated; a thirty-question form gets abandoned. Five is the size a person answers in one sitting.

**Tap where possible.** Use `ask_user_input_v0` for anything enumerable — stage, industry, systems in use, who makes a decision, budget band. Ask the open-ended items in the prose alongside the tool call: their actual numbers, their most expensive recurring decision, what they have already tried.

**Reflect back between batches.** After each round, write three or four lines describing what you now believe about the business, and invite correction. This surfaces misunderstandings while they are still cheap and it visibly earns trust — the user sees you listening rather than collecting.

**Ask about the business, not about the answer.** "What would you like the report to recommend" is not intake. "Walk me through what happens between an order arriving and cash landing" is.

**Never ask what you can infer or look up.** If they have said they run a 40-person D2C brand on Shopify, do not ask whether they have an ERP. If their industry has known benchmarks, search for them rather than asking the user to supply them.

**Follow the money and the pain.** When an answer contains a number that seems off, or a sigh ("we just deal with it"), that is the thread to pull. The most expensive recurring decision made on bad or slow information is usually found in an aside, not in an answer.

---

## The seven slot groups

Each group must reach the depth described before the gate passes. Order matters — start with what the business *is* so later questions land in context.

### 1. Identity
What it sells, to whom, where, at what scale, under what legal and regulatory frame. Age of the business. Ownership (founder-run, PE-backed, family, public). Headcount and its shape.
*Why it matters:* determines which benchmarks apply, which regulations bind, and how much political capital exists to force change.

### 2. Money
Revenue and its trend. Gross margin. Operating profit or EBITDA, or the closest equivalent they track. Cash position and burn or generation. Revenue concentration — top customer, top five, top product. Pricing model. Working capital shape: inventory, receivables, payables.
*Why it matters:* this is the denominator for every claim in the report. If they will not share exact figures, take bands — a band is enough to size a prize.
*If they don't know their gross margin by product or customer, that is itself a finding, and often the most valuable one in the report.*

### 3. Motion
How a customer is found, won, served, retained, billed and — where relevant — lost. Sales cycle length and conversion. Churn or repeat rate. Delivery or fulfilment path. Support load. Where the motion breaks or backs up.
*Why it matters:* the value bridge's growth blocks all live here, and so do most cycle-time gains.

### 4. Machine
Systems of record, named: ERP, CRM, accounting, warehouse, helpdesk, HRIS, whatever runs the core. Where the real numbers live versus where the official ones live. How many spreadsheets sit between systems, and who maintains them. What integrates with what. What data exists but is never used.
*Why it matters:* the ontology extract is built from this, and the gap between the official system and the spreadsheet of record is where most operational truth hides.

### 5. Decisions
The recurring operational decisions: what gets decided, by whom, how often, on what information, how stale that information is, and what a wrong decision costs. Push for at least five. Then ask which one they would most like to stop making by hand.
*Why it matters:* this is the single most important group. The technology layer and the ontology extract are both derived from it. If intake is going badly, spend the remaining budget here.

### 6. Constraints
Capital available for change. Headcount and skills, especially whether anyone can build or maintain software. Data residency and compliance limits. Contractual lock-ins and renewal dates. Physical constraints — capacity, lead times, licences. Political ones — who would have to agree, and who will not.
*Why it matters:* constraints decide which recommendations are real. A recommendation that violates a constraint is a fantasy with a Gantt chart.

### 7. Ambition
What "won" looks like in twelve months and in three years, in numbers. Their appetite for disruption on a scale from "do not break anything" to "rebuild it." Their time horizon and their exit intent, if any.
*Why it matters:* the same business gets a different report depending on whether the owner wants to sell in two years or hand it to their children.

---

## The completeness gate

Score each group **0 / 1 / 2**: 0 = not covered, 1 = partial, 2 = enough to write on.

Proceed to analysis when **Money, Machine and Decisions are all at 2**, and no group is at 0.

Those three are load-bearing: Money is the denominator, Machine is the substrate, Decisions is the subject. Identity, Motion, Constraints and Ambition at 1 are survivable with assumptions clearly recorded.

If the user pushes to skip ahead ("just give me the report"), do not refuse — instead say plainly what the report will and will not be able to say without those slots, offer to proceed on stated assumptions, and put the gaps at the top of the assumption ledger. Their time is theirs to spend.

---

## The assumption ledger

Maintain this from the first unanswered question and reproduce it verbatim in the report appendix.

| # | Slot | What we don't know | What we assumed | Effect if wrong | How to close it |
|---|---|---|---|---|---|
| 1 | Money | Gross margin by SKU | Blended 34% applied uniformly | Value bridge block 2 could swing ±40% | One week of order-line export |

Two properties make it useful rather than decorative: **effect if wrong** tells the reader which assumptions actually matter, and **how to close it** turns each one into a task. A ledger that only lists unknowns is an apology; one with those two columns is a work plan.

---

## Reading documents instead of asking

If the user uploads anything — P&L, management accounts, a data export, an org chart, process docs, a CRM report, previous consultant decks — read it first and use intake to fill only what the documents do not answer. Then confirm what you extracted rather than asking again.

A previous consultant's deck deserves particular attention: what it recommended, what actually happened, and why the gap. That gap is usually the real diagnosis.

---

## Batch scripts

Adapt the wording; keep the shape. Each batch mixes tappable and open questions.

**Batch 1 — Identity and shape.** Industry; stage/age; ownership; headcount band; and in prose: "In one or two sentences, what does the business actually sell, and to whom?"

**Batch 2 — Money.** Revenue band; growth direction; whether they track gross margin by product/customer; revenue concentration; and in prose: "Roughly what does the P&L look like — revenue, gross margin, operating profit? Bands are fine."

**Batch 3 — Motion and machine.** How customers are acquired; systems in use (multi-select); where the real operating numbers live; how many people maintain critical spreadsheets; and in prose: "Walk me through what happens between an order arriving and cash landing."

**Batch 4 — Decisions.** In prose, and this is the batch that earns the report: "What are the five decisions your team makes over and over — and for each, who makes it, how often, and what are they looking at when they make it?" Then tappable: which one is most expensive to get wrong; how stale the information usually is; whether the decision is recorded anywhere other than someone's head.

**Batch 5 — Constraints and ambition.** Budget band for change; whether anyone in-house can build and maintain software; hard constraints (multi-select: compliance, data residency, contracts, capacity, politics); appetite for disruption; and in prose: "What does winning look like in twelve months, in numbers?"

Five batches is the normal case. Add a sixth if the decision inventory came back thin — never proceed on a thin decision inventory, because the two most valuable sections of the report are built from it.
