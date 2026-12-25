# Research, positioning and the offer

Read this for anything about what to say, who to say it to, or what to sell. Everything made later inherits the quality of this step.

## 1. Collect the language

The aim is exact sentences, not summaries. Joanna Wiebe (Copyhackers) built conversion copywriting on this: the message is found in customer research and review mining, then organised, rather than written from inside your own head.

| Source | What to pull out |
|---|---|
| Sales calls | The sentence they use for the problem, before we taught them our words |
| Support tickets | Where they got stuck, and what they expected to happen |
| Lost deals | The real reason, and what would bring them back |
| Competitor reviews | What they were promised and did not get |
| Forums and communities | How they describe it when no vendor is listening |
| Refunds and cancellations | Which promises to stop making |

**Instruction to give a research pass:** copy the exact sentences where a person describes the problem, add the source file or link beside each, and drop any quote that cannot be found word for word. That last rule matters: a tidied-up quote is a paraphrase, and a quote with no source will eventually turn out to be invented.

Expect the first pass to lean on one talkative customer. Correct it three or four times and save the corrections in `customers.md`.

If there are no customers yet, mine 100 to 200 reviews of the alternatives people use today, plus community threads. For Reddit specifically, hand off to `gemini-reddit`, since Claude's crawler cannot read it.

## 2. Understand why people switch (Moesta)

Bob Moesta and Chris Spiek's four forces explain why a good product still loses. A buyer moves only when the two forces pushing forward outweigh the two holding back:

```
PUSH of the current situation   +   PULL of the new solution
                 must be greater than
ANXIETY about the new thing     +   HABIT of the present
```

Sort the collected quotes into these four buckets. Most marketing works only on pull (features and benefits). The cheaper wins are often on the other side: naming the push at the moment it hurts, and removing anxiety (will it work for me, how long to set up, what if I am wrong) and habit (the spreadsheet that mostly works). No push means no switch, however much someone says they like the product.

When customers can be interviewed, reconstruct one real purchase as a timeline: first thought, what they tried, what nearly stopped them, the moment they decided. One story with dates beats ten opinions.

## 3. Turn quotes into angles, and choose

An **angle** is one reason to buy, for one kind of person. A product will soon have dozens. Score each from 1 to 5 on three questions and multiply (Isenberg's method):

| Question | 1 | 5 |
|---|---|---|
| How often do we hear it? | Once | In most conversations |
| Can we prove it? | Only by saying so | A recording, screen or number we can show |
| Is it new for us? | We have run it to death | Never used |

Multiplying rather than adding means a zero-ish score on proof sinks the angle, which is the intent. A frequently heard angle with no proof is the most tempting trap in marketing.

Present the top five as a table with the source quote beside each, so the user can see the evidence and overrule the ranking.

## 4. Positioning (Dunford)

April Dunford's method starts from what the customer would do if the product did not exist, because attributes are only "unique" relative to that. Work through her components in this order:

1. **Competitive alternatives.** What they would really use instead, including doing nothing, hiring someone, or a spreadsheet.
2. **Unique attributes.** What we have that those alternatives lack.
3. **Value, with proof.** What those attributes let the customer do. Group into two or three themes.
4. **Who cares most.** The customers who value those themes far more than everyone else.
5. **Market category.** The frame of reference that makes the value obvious.
6. **Relevant trend** (optional). Only if it truly makes the product more urgent now.

Then compress to four lines the whole team can repeat (the four-line format is Isenberg's):

```
It is for            [the specific person and situation]
Today they           [what they do now, and what it costs them]
With us              [what changes, concretely]
They believe it because  [the proof they can check themselves]
```

**Test it:** show the four lines to five real customers. If they correct a word, use their word. If they cannot repeat it back, it is not done. Revisit roughly every six months or after a big market change.

Signs the positioning is the actual problem (not the leads): prospects compare you to the wrong thing, sales calls spend the first ten minutes explaining what it is, and customers describe the value better than the website does.

## 5. The offer (Hormozi)

An angle needs a next step that is easy to say yes to. Alex Hormozi's value equation gives four levers:

```
            dream outcome  x  perceived likelihood it will work
value  =  ------------------------------------------------------
                time delay  x  effort and sacrifice
```

Anyone can inflate the top line with a bigger promise. The stronger and more honest work is on the other three:

- **Likelihood:** proof, guarantees, showing the math, letting them try it on their own data.
- **Time delay:** get a first result inside the first session or the first day.
- **Effort:** do the setup for them, import their data, remove fields and steps.

Write the offer as one sentence with one action: what they get, how fast, and what removes the risk. Record every offer and its limits in `offers.md` so no draft promises something the business cannot deliver.

For high-touch or "contact us" products the offer is the first conversation: say what they will leave that call with.

## 6. From quote to something usable

A quote alone is raw material. It becomes a campaign only with proof and an offer behind it:

```
QUOTE (their words)  ->  ANGLE (one reason, one person)  ->  PROOF (they can check it)  ->  OFFER (one next step)
```

If any box is empty, filling it is the next task. Then move to `campaign-builder.md`.

## Output for a positioning request

1. Reading taken and evidence used (how many quotes, from where; say plainly if it is thin).
2. Forces map: push / pull / anxiety / habit, with one quote each.
3. Top five angles with scores and source quotes.
4. Positioning components, then the four lines.
5. The offer sentence.
6. What to test with five customers, and every `[PROOF NEEDED]`.
