# Analysis Toolkit

The instruments used between intake and writing. Read at Phases 2–3.

## Contents
- The money map
- The decision inventory
- The issue tree
- Finding the crux
- What is working
- Evidence grading
- Benchmarking without lying
- The value bridge
- Instrumenting a baseline
- Sizing when the data is thin

---

## The money map

Before any opinion, establish where money is actually made and lost. Build three views:

**By source.** Revenue and gross margin split by product, customer segment, and channel. The near-universal finding is that the split is far more concentrated than the owner believes, and that something they are proud of is unprofitable. Look for it.

**By flow.** The path from order to cash, with elapsed time at each stage. Where does cash sit still? Inventory days, receivable days, work-in-progress. Working capital tied up in slow information is the most under-claimed value block in most businesses.

**By consumption.** Where cost is incurred, split into what serves customers and what serves the organisation itself — reconciliation, re-keying, chasing, checking, reporting. The second category is where technology recommendations will land, so quantify it now, in hours and rupees or dollars, not adjectives.

If the business cannot produce these splits, that is a finding: they are steering on a blended average, which means every pricing and investment decision has been made half-blind. Say so in the diagnosis, and put "instrument margin by customer and product" in the initiative register.

---

## The decision inventory

The most valuable table in the engagement, and the source for both the AI layer and the ontology extract.

| Decision | Who decides | Frequency | Inputs used | Info staleness | Cost of getting it wrong | Recorded where |
|---|---|---|---|---|---|---|
| Approve credit exception | Sales manager | ~40/week | CRM export + gut | 3 days | Bad debt or lost order | Nowhere |

Derive four things from it:

1. **Decision latency** — elapsed time from the triggering event to the decision landing in a system of record. Usually dominated by waiting, not thinking, which is why automation claims of "200 hours to 15 seconds" are almost always a queue being removed rather than a computation being sped up. Say which one you are claiming.
2. **Information debt** — decisions made on data older than the decision cycle. A daily decision made on a weekly export is structurally wrong half the time.
3. **Shadow decisions** — the ones made in a spreadsheet or a WhatsApp group and never recorded. These are invisible to any platform and are the reason adoption assumptions fail.
4. **Ontology candidates** — every noun in the Inputs column is a candidate object type; every decision is a candidate action type.

---

## The issue tree

Decompose the crux into a MECE tree: branches that do not overlap and together cover the whole problem.

**Two to five top-line branches, three is best.** Fewer means you have not decomposed; more means the branches overlap and you are listing symptoms.

Convert each leaf into a **hypothesis stated so it could be proven false**, then name the analysis that would test it and the data it needs.

| Hypothesis | What would disprove it | Analysis | Data needed | Verdict |
|---|---|---|---|---|
| Margin erosion is mix, not price | Realised price fell on like-for-like SKUs | Price/mix/volume bridge | 24 months of order lines | |

The falsification column is what stops hypothesis-driven work from becoming a way to skip the diagnosis. Publish a finding only after a genuine attempt to kill it. If you could not test one, say the hypothesis is untested rather than presenting it as a finding.

---

## Finding the crux

The crux is the hardest obstacle between this business and its next level — the one that, if solved, makes several other problems easier, and if unsolved, makes every other fix cosmetic.

Test a candidate crux three ways:

- **Does solving it unlock other problems?** If not, it is a problem, not the crux.
- **Is it the thing the business has been avoiding?** The crux is usually uncomfortable and usually known. Naming it plainly is most of the value.
- **Is it addressable by this reader?** If the crux is "the founder will not delegate" and the reader is the founder, say it. If the reader is the COO, name it as a constraint and route around it honestly.

Write it as one sentence with a number in it where possible. "Two customers carry 61% of revenue and the business has no mechanism for acquiring a third of that size" is a crux. "Growth is challenging" is fluff.

---

## What is working

Give this real analytical effort, not a courtesy paragraph. For each strength, name the mechanism that produces it, whether it is durable or accidental, and what would break it.

This matters for three reasons: the recommendations must not accidentally destroy it; a business with a working engine should be scaled rather than re-engineered; and a reader who sees you understood what they built well will accept the criticism that follows. A report that finds nothing good has usually not understood the business.

---

## Evidence grading

Tag every material claim. Put the tags in the report — visible grading is what separates a diagnostic from an opinion piece.

| Grade | Meaning |
|---|---|
| **Measured** | From the business's own systems, with the query or export named |
| **Stated** | The client said it; not independently verified |
| **Benchmark** | External comparison; source, date and comparability noted |
| **Modelled** | Calculated from assumptions; the assumptions are listed |
| **Unverified** | Plausible but unsourced — flagged, and never load-bearing |

Additional tag for anything external: **who paid for it.** Vendor, vendor-commissioned, analyst firm, independent, peer-reviewed. A vendor case study and a peer-reviewed study are not the same evidence and must not sit in the same sentence unmarked.

Two failure modes to avoid: laundering a vendor number into a finding by paraphrasing it, and counting one source three times because three articles quoted it.

---

## Benchmarking without lying

Benchmarks are persuasive and easy to abuse. Three rules:

- **Comparability first.** Same industry, same size band, same geography, same accounting definition. A gross-margin benchmark that includes freight when the client's does not is worse than no benchmark.
- **Show the quartile, not the average.** "Median 22%, upper quartile 31%, you are at 18%" tells the reader what is achievable and what is exceptional. An average tells them nothing about distribution.
- **State the gap in money, not percentage points.** "Nine points below median" is abstract. "Nine points is ₹2.7 crore a year at your revenue" is a decision.

Where no credible benchmark exists, say so. Inventing one is the fastest way to lose a numerate reader.

---

## The value bridge

The report's financial spine: today's number on the left, full potential on the right, named blocks between them.

For each block record: **driver · baseline (measured today) · plausible range · risk adjustment · risk-adjusted value · confidence.**

Standard blocks, in descending order of how defensible they usually are:

1. **Contracted savings** — licences and systems to be decommissioned, with renewal dates. Contractual, so the highest confidence in the model. Risk factor ~0.8.
2. **Cost to serve** — touches per case × minutes × loaded rate. Risk factor ~0.5, because adoption governs it.
3. **Error and rework** — rework events × cost per event. Risk factor ~0.5.
4. **Working capital** — inventory or receivable days released, valued at cost of capital. Risk factor ~0.4; master-data quality usually binds before the process does.
5. **Cycle time** — where speed changes an outcome, not just a feeling. Risk factor ~0.6.
6. **Avoided hires** — volume growth absorbed without headcount. Model avoided hires, never redundancies: a saving that requires firing people is one the client usually will not execute, and putting it in the model poisons the rest.
7. **Growth** — priced separately, always. Requires a named mechanism (quote turnaround → win rate; churn signal → save rate; price realisation → margin) *and* an elasticity. Without both, this block is zero. Risk factor ~0.2 when named.

Then state, in one line, **the single input the model is most sensitive to** and show the case where it halves. In nearly every engagement that input is adoption — the share of decisions actually made the new way rather than around it. Vendor models set it to 1.0; reality rarely exceeds 0.6 in year one.

---

## Instrumenting a baseline

Every block needs a baseline measured *before* anything is built, or the improvement can never be proven and the initiative dies at the first budget review.

- **Measure from system timestamps, not from asking people.** People underestimate waiting and overestimate working.
- **Sample rather than boil the ocean.** A hundred cases over two weeks beats a year of everything.
- **Record p50 and p90, not the mean.** The tail carries the cost and the escalations; the mean hides them.
- **Write the success threshold down before you start.** A threshold set after the result is not a threshold.

If a baseline cannot be measured in under two weeks, the metric is wrong — pick one that can.

---

## Sizing when the data is thin

Small businesses often cannot produce clean numbers. Do not stall and do not fabricate.

- **Triangulate.** Estimate the same quantity two independent ways — top-down from revenue, bottom-up from transaction counts — and if they disagree by more than 2×, say so and use the lower.
- **Use ranges and carry them through.** A range that survives to the recommendation is honest; a range that quietly becomes a point estimate on page 20 is not.
- **Let precision follow materiality.** Spend the effort on the block that could be 60% of the prize. Do not model a ₹2 lakh line to three decimals.
- **Say what a week of counting would fix.** Often a single week of manual tallying converts the largest modelled block into a measured one, and that is a better recommendation than any software.
