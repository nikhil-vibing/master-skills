# The Technology and AI Layer

How to assess where technology and AI actually pay, without becoming a vendor brochure. Read at Phase 4.

## Contents
- The governing principle
- Base rates to write against
- The opportunity table
- Where value actually shows up
- The five patterns that survive
- The do-not-do list
- Sequencing and the domain rule
- Kill criteria
- Where the tech section must be honest

---

## The governing principle

**The unit of analysis is a decision or a task, never a tool.** Iansiti and Lakhani's contribution is that the AI-centric firm industrialises decision-making — so an opportunity is defined by the decision it changes, not by the software category it belongs to.

Bad: "Adopt an AI agent platform to improve operations."
Good: "The credit-exception decision — 40 a week, two people, made on a three-day-old CRM export — becomes a governed action with the customer's live exposure attached, decided same-day, logged, and reviewable."

The second version can be costed, baselined, assigned an owner and killed if it fails. The first cannot be any of those things, which is why it will still be in the deck a year later.

Every opportunity in the report therefore traces back to a row in the decision inventory. If it does not, it is a solution looking for a business.

---

## Base rates to write against

Write the technology section knowing what the population actually achieves, and tell the client these numbers. They are the reason the report will be trusted.

| Finding | Source | Grade |
|---|---|---|
| ~95% of enterprise GenAI pilots showed no measurable P&L impact against $30–40B of spend; ~5% produced significant value | MIT NANDA, *The GenAI Divide: State of AI in Business 2025* (Jul/Aug 2025); base of ~150 leader interviews, ~350 employee surveys, 300 public deployments | Independent institution, small n, success definition contested — direction credible, precision not |
| 39% of organisations report any enterprise-level EBIT impact from AI, and most of those report under 5%; roughly two-thirds are not yet scaling | McKinsey, *The State of AI* (Nov 2025) | Independent firm, self-reported survey |
| Workflow redesign is the strongest discriminator among high performers, who are ~3× more likely to have redesigned workflows | McKinsey, same survey | Self-reported; correlation, not proven causation |
| Over 40% of agentic AI projects forecast to be cancelled by end-2027, on escalating cost, unclear value and inadequate risk controls | Gartner press release, 25 June 2025 | Analyst forecast — directional |
| Externally-sourced solutions reached production materially more often than internal builds | MIT NANDA, as above | Same caveats |

Two conclusions follow, and both belong in the report:

- **The base rate of failure is high and the causes are known.** That is not a reason to avoid AI; it is the reason to be specific. Name which known cause your plan avoids.
- **Precision is not available.** Quote these as direction, never as a spreadsheet input.

And the standing ban applies: never use the "70% of transformations fail" figure. Its provenance is circular and a peer-reviewed review found the underlying assumption baseless.

---

## The opportunity table

One row per candidate. Sort by risk-adjusted value, not by excitement.

| # | Decision or task it changes | Mechanism (what specifically gets better) | Value block it feeds | Evidence grade | Build/buy | Year-1 cost | Adoption risk | Kill criterion |
|---|---|---|---|---|---|---|---|---|

Notes on the columns that get skipped:

- **Mechanism** must survive the question "and then what?" twice. "Better forecasting" → and then what? → "less safety stock" → and then what? → "₹40 lakh of working capital released." If the chain breaks before it reaches money or time, the row comes out.
- **Adoption risk** is high whenever the incumbent method is a spreadsheet the user controls, when the new way is slower for the individual even if faster for the company, or when the person who benefits is not the person who does the work.
- **Kill criterion** is the condition under which this is abandoned, decided now while everyone is calm.

---

## Where value actually shows up

Ordered by how reliably it appears across the evidence:

1. **Removing waiting, not thinking.** Most decision latency is queue, not computation. Automating a handoff usually beats automating a judgement.
2. **Reconciliation and re-keying.** Any place a human moves data between two systems is a cost line with no customer on the other end.
3. **Exception handling at volume.** Where 80% of cases are routine and 20% need judgement, routing is worth more than deciding.
4. **Document and unstructured work.** Extraction, summarisation, drafting and classification — the most mature and least glamorous category, and often the fastest payback.
5. **Detection before the fact.** Churn signals, credit risk, quality drift, stockouts — valuable only if someone is empowered to act on the signal same-day. If not, it is a dashboard.
6. **Revenue mechanisms.** Quote turnaround where speed changes win rate; price realisation where better data changes the number; win-back where a signal is actionable. Real, but always priced separately and risk-adjusted hard.

---

## The five patterns that survive

From the population that got value rather than the population that piloted:

- **Buy the substrate, build the logic.** Externally-sourced tooling reaches production more often. Build the object model and business rules — nobody sells those. Buy the platform underneath.
- **Pick unglamorous, high-volume, measurable work.** The demo that gets funded is customer-facing; the initiative that survives is back-office.
- **Redesign the workflow, do not decorate it.** A copilot bolted onto an unchanged process produces individual time savings that never aggregate into a P&L number.
- **Cap the cost of every run at the gateway.** Per-interaction cost rises as systems get more capable. Budget enforcement belongs in the architecture, not in a monthly invoice review.
- **Constrain the machine architecturally.** Deterministic rules around the model, a bounded set of permitted actions, schema validation before execution, and a human approval gate on anything that changes financial or structural state. This is the most strongly corroborated engineering finding in the domain.

---

## The do-not-do list

Every technology section includes an explicit list of things this business should *not* do, with reasons. It is the most credible part of the section and it is where a reader decides whether to trust the rest.

Standard candidates:

- **Anything with unattended write access to a system of record** without a deterministic gate and a named human approver.
- **A platform purchase whose benefit pool is under 3× its fully-loaded three-year cost** on the client's own measured baselines.
- **An enterprise-wide data or ontology programme** before one workflow has been proven end to end.
- **A model or agent pointed straight at a raw production schema.** Column names carry no business meaning; the system will confidently invent metrics.
- **Buying software to settle a political dispute.** If two departments will not agree on a definition, a platform will encode the disagreement at higher cost. Name the arbiter instead.
- **Rebuilding something that works** because it is unfashionable. A spreadsheet with one owner and no ambiguity is fine.

---

## Sequencing and the domain rule

**One domain to production, then the next two named.** Pilot sprawl across many functions is the documented way to spend a budget and change nothing. Depth in one domain produces a reference the organisation can copy.

Within the data and AI stack, the order is fixed:

```
clean pipelines → entity resolution (stable global IDs, measured match rate)
→ the object model → the semantic/metric layer → agents
```

Attempting an ontology on unresolved entities is the documented catastrophic pattern. Attaching agents before the semantic layer is the second one.

---

## Kill criteria

Include these verbatim, adapted to the client. Being willing to conclude "do not build this" is what makes the rest of the report believable.

1. No single workflow can be named with a measured baseline.
2. The match rate on the primary entity across the two most important systems is unknown, or too low to fix in this phase.
3. The binding constraint is physical or political. Software will render the bottleneck beautifully and not move it.
4. No named owner with meaningful allocated time for at least twelve months after launch.
5. Benefit pool under 3× fully-loaded three-year cost on measured baselines.
6. No source system will accept a write — in which case this is a reporting project, and reporting costs a fraction as much.
7. Below roughly five core systems and ten people making the decision, the right answer is a small relational schema and a simple internal tool, not a platform.

---

## Where the tech section must be honest

Three admissions that cost nothing and buy enormous credibility:

**The attribution problem.** When a business spends heavily and the numbers improve, the improvement often came from the reckoning the spend forced — cleaning master data, naming owners, standardising vocabulary — not from the software. Where that is the likely story here, say so and offer the cheaper path: do the reckoning directly and re-evaluate the platform in six months with real data.

**Vendor pricing opacity.** Several enterprise platforms in this category do not publish list pricing. Where that is true, state the gap rather than estimating it, and make "obtain a quote" a task with an owner.

**What you would not stake money on.** Close the section with the claims you would not bet on and what evidence would firm each one up. A report that grades its own confidence is read more carefully than one that does not.
