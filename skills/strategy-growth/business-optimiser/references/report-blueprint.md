# Report Blueprint

The structure, the writing craft, and the skeleton. Read at Phases 5–6.

## Contents
- Architecture and layering
- Writing craft
- Section-by-section spec
- The skeleton
- Building the .docx
- Length calibration

---

## Architecture and layering

Three layers, so that three different readers each get what they need:

1. **The verdict** — one page. Read by the person who authorises spending.
2. **The argument** — roughly 12–20 pages. Read by whoever has to execute it.
3. **The appendix** — unbounded. Read by whoever wants to disprove it.

The layering is not decoration. It exists because a recommendation on page 45 is a recommendation nobody reads, and because a reader who cannot verify your analysis has to take it on faith — which is the opposite of what this report is for.

---

## Writing craft

**Answer first, everywhere.** Minto's pyramid: the governing thought at the top, two to four grouped arguments beneath it, evidence at the base. This applies to the report as a whole *and* to every section within it. Never build to a conclusion.

**Open with SCQA.** Situation (what they already agree with) → Complication (what changed or what is breaking) → Question (the one this report answers) → Answer (the verdict). Four short paragraphs, and the reader is oriented.

**Section headings are findings, not topics.**

| Weak (topic) | Strong (finding) |
|---|---|
| Revenue Analysis | Two customers carry 61% of revenue and both contracts renew in March |
| Technology Assessment | Four of six systems duplicate customer records, costing ~340 hours a year in reconciliation |
| Recommendations | Three moves recover ₹2.4 crore of margin within twelve months |

The **read-through test**: strip everything but the headings and read them in order. They should form a coherent argument on their own. If they do not, the report has no spine — fix the storyline before writing another paragraph.

**The so-what test, per exhibit.** Point at any table or chart and ask "so what?" If the honest answer is another question, it does not belong, or it needs a takeaway line beneath it.

**One message per exhibit, and a source line under every one.** Source, date, and evidence grade. This is not bureaucratic; it is what allows a numerate reader to trust the report without re-doing it.

**Ban list.** "In today's fast-moving landscape." "Leverage synergies." "Best-in-class." Any adjective doing the work of a number. Any statistic without provenance — especially the "70% of transformations fail" figure, whose provenance is circular. Any recommendation without an owner.

---

## Section-by-section spec

### 1. Verdict (one page)
The governing thought in a single sentence, then:
- **The crux** — one sentence, with a number in it
- **Three reasons** — the top-line branches of the issue tree
- **The prize** — risk-adjusted value at stake, with a range and a confidence note
- **The first move** — what to do in the next thirty days, and who owns it
- **What must be true** — the one assumption the whole case rests on
- **What would make this the wrong answer** — the condition under which you would advise against your own recommendation

That last line is unusual and it is the most persuasive thing in the document. A report that names its own failure condition is read as analysis; one that does not is read as a pitch.

### 2. Scope, method and evidence
What was examined, over what period, from what sources, and the evidence grading key. Then the **assumption ledger** from intake, in full. Short — one to two pages — but never omitted: it is what lets the reader calibrate everything that follows.

### 3. The business as it is
The neutral picture, before judgement: the money map (revenue and margin by source, the order-to-cash flow with elapsed times, cost of internal friction), the systems map, and the decision inventory table.

Write this section so the client would sign it as accurate. If they would argue with the description, they will never accept the diagnosis.

### 4. What is working
Named strengths, the mechanism that produces each, whether it is durable or accidental, and what would break it. Two to four items with real analysis behind them, not a courtesy paragraph.

### 5. Diagnosis
The issue tree, then each top-line branch as a subsection: the finding, the evidence with grades, the mechanism (why it happens), and the cost of leaving it alone. Close with the crux, argued rather than asserted.

Include the physical-versus-political-versus-informational separation here. Naming which of the three a problem is prevents the entire report from being spent on the wrong lever.

### 6. The value bridge
Today's number → full potential, block by block. The bridge table with driver, baseline, range, risk adjustment and confidence per block. Cost blocks and growth blocks in separate groups, never summed into one headline. Then the sensitivity line: the single input the model most depends on, and the case where it halves.

### 7. Where technology and AI pay
The opportunity table, sorted by risk-adjusted value. Each row tracing to a decision. The base rates stated honestly. Then the **do-not-do list**, with reasons.

### 8. The ontology extract
The layer definition (which kind of ontology this business needs), the entity-resolution position with a measured or measurable match rate, the competency questions, the object/link/action types, the security model, the build sequence, and a pointer to the emitted artifact file.

### 9. Guiding policy
The chosen approach in a few sentences — and what the business is deliberately saying no to. Rumelt's point is that a policy without refusals is a wish. Name at least two things not being done, and why.

### 10. Initiative register
Three to five initiatives, ranked. Each with:

| Field | Why it's there |
|---|---|
| Name and one-line description | |
| Owner (named person or role) | Without this, a third to a half of recommendations are never operationalised |
| Baseline, measured today | Otherwise improvement can never be proven and the initiative dies at the first budget review |
| Target and date | |
| Investment (money and people) | |
| Dependencies | |
| Kill criterion | Decided now, while everyone is calm |
| Week-six leading indicator | The cheapest exit available |

### 11. The first 90 days
Week by week. Week one is competency questions and baseline instrumentation, never modelling or buying. Name the one thing that must be in production by day 90 and the two metrics that prove it — an outcome metric and an **adoption** metric. A workflow that improves cycle time while adoption sits at 20% has not worked; it has built a good tool that people are routing around.

### 12. Risks and where the evidence is thin
Two parts. The risk register (risk, likelihood, impact, mitigation, owner). Then the honest register: the claims in this report you would not stake money on, and what evidence would firm each one up.

### 13. Appendix
Full data tables, the calculation workings, the sources list with dates and grades, the intake record, the competency questions in full, and the ontology artifact. The appendix exists so the reader can verify rather than trust.

---

## The skeleton

```
[Business Name] — Business Optimisation Review
Prepared [date] · Prepared for [reader and role] · Basis: [what this is built on]

1  VERDICT
   1.1 The crux
   1.2 Three reasons
   1.3 The prize
   1.4 First move
   1.5 What must be true
   1.6 What would make this the wrong answer

2  SCOPE, METHOD AND EVIDENCE
   2.1 What was examined      2.2 Evidence grading key      2.3 Assumption ledger

3  THE BUSINESS AS IT IS
   3.1 Money map      3.2 Order-to-cash flow      3.3 Systems map      3.4 Decision inventory

4  WHAT IS WORKING

5  DIAGNOSIS
   5.1 Issue tree      5.2–5.4 Branch findings      5.5 The crux, argued

6  THE VALUE BRIDGE
   6.1 Bridge      6.2 Blocks in detail      6.3 Sensitivity

7  WHERE TECHNOLOGY AND AI PAY
   7.1 Principle      7.2 Opportunity table      7.3 Base rates      7.4 Do not do

8  THE ONTOLOGY EXTRACT
   8.1 Which layer      8.2 Entity resolution      8.3 Competency questions
   8.4 Objects and links      8.5 Actions      8.6 Security      8.7 Build sequence

9  GUIDING POLICY (including what we are not doing)

10 INITIATIVE REGISTER

11 THE FIRST 90 DAYS

12 RISKS AND WHERE THE EVIDENCE IS THIN

APPENDIX
```

Every numbered heading gets rewritten as a finding sentence before delivery. The skeleton above is the scaffold, not the final headings.

---

## Building the .docx

Read `/mnt/skills/public/docx/SKILL.md` before generating anything.

- Build section by section rather than in one pass; long documents assembled in a single generation lose structural discipline midway.
- Write to `/mnt/user-data/outputs/`, and emit the ontology artifact as a separate file beside it.
- Present both with `present_files`, report first.
- Restrained formatting: real heading styles so the navigation pane works, tables for anything comparative, a source line under every exhibit, page numbers, and a contents page for anything over fifteen pages.
- No decorative imagery. Seriousness is communicated by structure and sourcing, not by design.

---

## Length calibration

| Business shape | Target |
|---|---|
| Solo or micro (under ~10 people) | Verdict + 6–10 pages + short appendix. Long reports for small businesses are a self-indulgence |
| SME (10–200) | Verdict + 12–20 pages + appendix |
| Mid-market and above | Verdict + 20–35 pages + full appendix |

If the analysis is thin, write the short version and say why — do not pad. A ten-page report that names the crux beats a forty-page one that does not.
