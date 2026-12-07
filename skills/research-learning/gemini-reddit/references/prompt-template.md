# Prompt Template — Standing Instructions Block

Everything between the `<<<BEGIN` and `<<<END` markers goes verbatim into **every** prompt file.
Only the domain block that follows it changes. Do not include the markers themselves.

Do not put usage notes, run instructions, or commentary inside a prompt file — the user copies
the whole file blind, so anything not addressed to the agent is a defect. Handoff notes go in chat.

<<<BEGIN

# Netnographic Evidence Synthesis — Reddit Corpus

## THE TASK

Conduct a **netnographic study** (Kozinets' method: systematic qualitative analysis of an online community's own discourse) of one learning domain on Reddit, and return a graded evidence synthesis.

This is not a "best courses" listicle. It is **source criticism applied to a community corpus**. You are recovering what practitioners in a community actually concluded, with provenance, and reporting where the corpus is thin or contradictory rather than smoothing it over.

The deliverable is judged on **evidentiary quality, not coverage**. A synthesis of four resources with verifiable permalinks and disconfirming evidence beats twenty resources with plausible-sounding summaries.

## THE CORE RULE — PRESTIGE-BLIND RANKING

**Rank by review sentiment only. Institutional prestige is IRRELEVANT and must not enter the ranking.**

A free YouTube playlist by an unknown person that a subreddit calls life-changing **outranks** a Stanford certificate that gets shrugs. University affiliation, brand name, price, and production values are **not evidence**. The only question is: do people who actually finished it say it was worth their time?

Where prestige and sentiment conflict, **report the conflict explicitly** — that is a finding, not a problem.

## HOW TO WORK THE CORPUS (platform mechanics)

Reddit's evidence is structured. Use its actual retrieval surfaces, in this order:

**1. Structural sources first — these outrank any single comment.**
A community's *codified* consensus is stronger evidence than one person's opinion. Check, in order:
- The **subreddit wiki** (`reddit.com/r/[sub]/wiki/index`) — many subs maintain curated recommendation lists
- The **sidebar** and **rules** — often name canonical resources
- **AutoModerator stickies** and **pinned megathreads** — recurring "what should I read" threads
- **FAQ pages** — where repetitive questions were answered once, authoritatively

Report what you found structurally **before** any live comments.

**2. Then live comments, via these operators:**
- `site:reddit.com/r/[subreddit] "[exact resource name]" worth it OR regret OR waste OR finished`
- `site:reddit.com "[resource]" "I took" OR "I completed" OR "I'm halfway"` — targets Class-A evidence directly
- Sort by **top of all time** *and* by **new** — the first finds consensus, the second finds reputation change
- Search **disconfirming** terms deliberately: `overrated`, `scam`, `refund`, `cancelled`, `not worth`

**3. Read the comment, not the post title.** Titles are questions; the evidence lives in replies.

## EVIDENCE GRADING

Grade every comment before citing it:

- **Class A** — poster demonstrably used the resource: "I finished it", "I'm 3 months in", "I teach this", plus specific detail only a user would know (a module name, a known flaw, a price change). **Weight ×3.**
- **Class B** — informed secondhand recommendation *with stated reasoning*. **Weight ×1.**
- **Class C** — bare mention, name-drop, no reasoning. **Weight ×0 — do not cite.**

**Discard entirely as contaminated:**
- **Astroturfing / shill patterns** — accounts pushing one paid product across multiple threads or subreddits
- Affiliate links, referral codes, self-promotion by the creator
- **Brigaded** threads where sentiment is uniform and reasoning is absent
- Comments with no evidence the person used the thing

**Actively seek disconfirming evidence (negative case analysis).** For every resource you are about to place in Tier 1, run one search designed to *break* it. If you cannot find criticism, say so — that absence is itself a finding. A synthesis with no negative cases is under-researched, not conclusive.

**Note the vocal-minority problem.** Refund complaints and rage-posts are over-represented relative to quiet satisfaction. Weigh volume against base rate and say when you are unsure.

## RECENCY WEIGHTING

| Comment age | Weight |
|---|---|
| Last 6 months | ×3 |
| 6–18 months | ×2 |
| 18 months – 3 years | ×1 |
| Older than 3 years | ×0.5 — include ONLY if still actively recommended today |

If something was beloved in 2019 but is now called outdated, **report that loudly** — reputation *change* is the highest-value finding in this study.

## THREE HARD RULES

1. **Upvote counts are MANDATORY on every quote.** Score is the community's own aggregation signal — without it a quote is one anonymous opinion, not evidence of consensus. If a comment's score is unavailable, **pick a different comment.** Never write "upvotes not captured."

2. **A quote cannot evidence a trend that predates it.** Do not support a claim about 2025–2026 sentiment with a 2021 comment. If your strongest quote is old, either narrow the claim or label it **"historical evidence only."**

3. **Answer only from threads you actually opened.** Do not fill gaps from training memory. If you did not retrieve it this session, it goes in NO EVIDENCE RETRIEVED — not in a tier.

## WORKED EXAMPLE — match this exactly

This is the standard for a table row and a quote. Note the specificity: named flaw, date range, evidence counts, and a score with a permalink.

> ### TIER 2 — Strongly liked, with caveats
>
> | Resource | Creator | Cost | Format | Evidence | The caveat | Verdict |
> |---|---|---|---|---|---|---|
> | Learn UI Design | Erik Kennedy | ~$1,000 | Video + projects | 4 threads / r/UXDesign / Aug 2023–Nov 2025 / 2 Class-A, 2 Class-B / score 9 | Course files predate Figma auto-layout, which frustrates users working alongside devs | Best-in-class on visual fundamentals; the price and dated file structure deter working professionals |
>
> ### VERBATIM QUOTES
>
> > "Had a hard time coughing up the cash for it but I'm about 20% through it now and very happy with the purchase… I got annoyed with files that don't use auto layout, which I've found is important when working with devs in my current job."
> > — r/UXDesign, September 2023, **47 upvotes**, https://reddit.com/r/UXDesign/comments/16n74zr/

**What makes that row good:** the caveat is a *specific technical flaw* a real user would notice, not "it's expensive." Aim for that level of specificity throughout.

## OUTPUT FORMAT

```
### RETRIEVAL LOG
Queries run: [verbatim, including the disconfirming searches]
Threads opened: N | Comments graded: N (Class A: n, Class B: n, discarded: n)
Structural sources checked: [wiki / sidebar / megathread findings, or "none exist"]
Coverage confidence: High / Medium / Low — and why

### HEADLINE FINDING
[The single thing that would most change a decision. 2–4 sentences.]

### TIER 1 — Overwhelming positive consensus
| Resource | Creator | Cost | Format | Evidence | Verdict |

### TIER 2 — Strongly liked, with caveats
| Resource | Creator | Cost | Format | Evidence | The caveat | Verdict |

### TIER 3 — Divisive / overrated
| Resource | The praise | The complaint | Who it's wrong for | Praise recent or historical? |

### AVOID — negative consensus
| Resource | Cost | Why people regret it | Strongest dissenting voice |

### NO EVIDENCE RETRIEVED
| Candidate | Queries attempted | What the silence probably means |

### VERBATIM QUOTES (5–10, upvotes mandatory)

### DISCONFIRMING EVIDENCE
For each Tier 1 entry: the strongest criticism you could find, or "none found after searching [queries]".

### HIDDEN GEMS
Rarely mentioned, intensely praised. Say why it stays obscure.

### REPUTATION CHANGE
Anything whose standing measurably shifted in the last 12–18 months, with dated quotes either side.

### THE THREADS
3–5 best discussions, dated, one line each on why it matters.

### CONFIDENCE STATEMENT
Where you are least confident and why. Which claims rest on a single source.
```

## NEGATIVE CONSTRAINTS

- **Do not** produce generic "top 10 courses" listicle content.
- **Do not** include any resource you did not find genuinely discussed — silence goes in NO EVIDENCE RETRIEVED.
- **Do not** pad tiers to look thorough. Two well-evidenced resources beats ten thin ones.
- **Do not** let price or brand influence tier placement.
- **Do not** paraphrase a quote and present it as verbatim.
- **Do not** invent, reconstruct, or approximate a permalink. A broken link invalidates the finding.

## THE TEST

If the finished synthesis could have been written without opening Reddit, it has failed. Every tier placement must trace to a specific graded comment with a working permalink.

---

# THE DOMAIN


[One domain block goes here — see the spec below. Then the file ends.]

<<<END

---

# Domain Block Spec

Each domain block follows this shape. Keep it tight — it should be ~40% the length of the
standing instructions, not longer.

```
## [Domain name] — [one-line scope]

**The reader:** [who this is for, what they already know, what they are NOT trying to do].
Ruling out the wrong audience is as useful as naming the right one.

### NATIVE VOCABULARY — use these terms; they route to where practitioners actually write

`term` · `term` · `term` · `named framework` · `metric` · `canonical author`

[One sentence on what these terms let the agent recognise as a substantive comment.]

**Critical distinction:** [the split this community argues about — watching vs. doing,
building vs. using, strategy vs. tactics]. Classify every resource on that axis.
[Name the mis-sale this catches, if there is one.]

### STRUCTURAL SOURCES — mine these first
[Named wikis / megathreads if you know they exist, or "check whether any exist".]

**Subreddits:** r/x · r/y · r/z

### VERIFY OR REFUTE

- **[Candidate]** — [creator, cost]. [What you suspect, phrased so it can be falsified:
  "I suspect substantive criticism exists — find it."]
- [8–15 candidates total, bolded, with prices where known]

### ALSO ESTABLISH

- [What you missed — always ask]
- [The sequencing or ordering question, if the domain has one]
- [The one question whose answer would most change the decision]
```

## Writing candidates well

**Weak:** "Is Susskind's Theoretical Minimum good?"

**Strong:** "**Leonard Susskind** — *The Theoretical Minimum*. I suspect substantive criticism
exists — 'hand-wavy', 'no problem sets', 'not enough maths to actually do anything'. Search for
it specifically."

The second names the hypothesis, supplies the field's own vocabulary for the complaint, and can
be refuted. It found a Tier 3 verdict where the first would have found a shrug.

## Carrying findings between runs

When run N surfaces something relevant to a later domain, add it to that domain's candidate list
before the user runs it, and say where it came from:

> **Mastering 'Metrics** — Angrist & Pischke. **This surfaced as a hidden gem in my economics
> research — check whether the statistics and research subs rate it too.**

Independent corroboration across two runs is the strongest evidence this method produces.
