# Quality Gates

Run every check before anything is handed over. A report that fails one of these is worse than no report, because it will be believed.

---

## Gate 1 — Rumelt's four hallmarks of bad strategy

Read the draft looking specifically for each. Any hit is a rewrite, not a tweak.

| Hallmark | What it looks like here | The fix |
|---|---|---|
| **Fluff** | Abstract language creating an illusion of thought: "customer-centric intermediation," "digital-first operating posture" | Replace with the concrete thing. If there is no concrete thing behind it, delete the sentence |
| **Failure to face the challenge** | The report describes symptoms and never names the hard, uncomfortable obstacle | Return to the crux. If the crux is politically awkward, that is usually evidence it is correct |
| **Mistaking goals for strategy** | "Reach ₹50 crore by 2028" presented as a plan | A target is not a strategy. State the obstacle and the approach to overcoming it |
| **Bad strategic objectives** | A long, unranked list of everyone's priorities | Cut to three to five ranked initiatives. If cutting feels impossible, the diagnosis was never sharp enough |

---

## Gate 2 — The read-through test

Strip everything but the headings and read them in order.

- Do they form a coherent argument on their own?
- Is any heading a topic label rather than a finding?
- Does the argument reach the same conclusion as the verdict?

If the headings do not read as an argument, the report has no spine. Fix the storyline, not the prose.

---

## Gate 3 — Evidence integrity

- [ ] Every material number has a source, a date, and an evidence grade
- [ ] Every external number is tagged with whose interest it serves — vendor, vendor-commissioned, analyst, independent, peer-reviewed
- [ ] No vendor claim has been paraphrased into a finding
- [ ] No source has been counted more than once because several places quoted it
- [ ] Modelled figures are labelled as modelled, with assumptions visible
- [ ] Nothing unsourced is load-bearing
- [ ] The "70% of transformations fail" figure does not appear, nor any other round, famous, un-provenanced statistic
- [ ] Benchmarks state their comparability basis and show a quartile, not just an average

---

## Gate 4 — Ownership and executability

- [ ] Every recommendation has a named owner — a person or a role, never "the team"
- [ ] Every initiative has a baseline measured today, a target, a date and an investment figure
- [ ] Every initiative has a kill criterion decided in advance
- [ ] Every initiative has a week-six leading indicator
- [ ] No recommendation requires authority the reader does not have
- [ ] No recommendation violates a constraint recorded in intake
- [ ] Three to five initiatives, ranked. Not eleven

---

## Gate 5 — Financial honesty

- [ ] Cost blocks and growth blocks are separate and never summed into one headline figure
- [ ] Growth blocks name both a mechanism and an elasticity, or they are zero
- [ ] Every block carries a risk adjustment, and the adjustment is visible
- [ ] The adoption assumption is stated explicitly, and the halved case is shown
- [ ] The single most sensitive input is named
- [ ] Headcount reductions are modelled as avoided hires, not redundancies
- [ ] Every benefit has an instrumentation method that could be run before building anything

---

## Gate 6 — The buy-nothing test

Would this report be useful to someone who purchases nothing?

The instrumentation, the baselines, the decision inventory, the kill criteria and the first six weeks should all deliver value at zero platform spend. If the report only works when they buy something, it is a sales document wearing a diagnostic's clothes — rewrite it.

Related: does it include a genuine do-not-do list with reasons? A report with no refusals in it has not made any choices.

---

## Gate 7 — Attribution honesty

- [ ] Where the likely story is that value comes from the organisational reckoning rather than the technology, the report says so
- [ ] Where a vendor does not publish pricing, the gap is stated rather than estimated
- [ ] The report names the claims its author would not stake money on, and what evidence would firm them up
- [ ] Physical, political and informational constraints are distinguished, so nobody buys software to solve a political problem

---

## Gate 8 — The client's eye

Read it once as the client would.

- **Would they sign section 3 as an accurate description of their business?** If they would argue with the description, they will never accept the diagnosis.
- **Does it find something they are proud of, and explain why it works?** A report that finds nothing good has not understood the business, and its criticism will be discounted.
- **Is the criticism specific enough to act on?** "Poor data governance" is an insult. "Four systems hold customer records with no shared key; the match rate is unknown; here is the week of work that would establish it" is help.
- **Is there a sentence in here they will quote to someone else?** Usually it is the crux. If nothing is quotable, nothing is memorable, and the report will not survive its first week.

---

## Gate 9 — Delivery mechanics

- [ ] The `.docx` is in `/mnt/user-data/outputs/` and opens cleanly
- [ ] Real heading styles are used, so the navigation pane works
- [ ] A contents page exists if the report exceeds fifteen pages
- [ ] Source lines sit under every exhibit
- [ ] The ontology artifact is emitted as a separate machine-readable file
- [ ] Both files are presented with `present_files`, report first
- [ ] The assumption ledger appears in full in the appendix

---

## If a gate fails

Fix it before delivery. Do not deliver with a caveat — a caveat about a failed gate is an admission that the report should not be trusted, and the reader will treat the whole document accordingly.

The one exception: **thin evidence is not a gate failure if it is declared.** A report that says plainly "we could not measure X, here is what we assumed, here is what it would cost to find out" is doing its job. A report that quietly guesses is not.
