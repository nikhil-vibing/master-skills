# Measure, scale and plan

Read this for questions about what is working, budget, readiness to scale, which agents to build, and for any 90-day plan.

A note on sourcing: the X post showed pages 1 to 12 of Isenberg's 14-page textbook. The last two chapters ("Measure it, then let it run" and "Your first 90 days") were not in the post. Their titles are known; their contents are not. This file is built from what the first twelve pages say about measurement, plus the named practitioners. Do not attribute the 90-day plan below to Isenberg.

## 1. Measure by idea, not by channel

Channel reports answer "how did ads do?". The useful question is "which idea brought in customers who paid and stayed?". That needs the idea ID on everything (`brain-setup.md`) and one table.

**The idea ledger** (`ideas.md` plus the data table):

| ID | Angle | Spend | Customers | 60-day margin | Payback | Early churn | Decision |
|---|---|---|---|---|---|---|---|

- **Payback** = profit from new customers in their first 60 days, divided by what was spent to get them. Above 1.0, the money is back. Pick a window that fits the product's sales cycle and keep it constant.
- **Early churn** per idea catches the angle that sells well and disappoints.
- **Decision** is one of keep, change, stop, with a date.

A cheap signup that never pays is not a win. Read cost per signup together with payback, never alone.

**Weekly memo.** One page, same shape each week: what ran, what the ledger says, one thing learned about customers, the decision for each live idea, what a person needs to approve. Numbers come from the data layer. Any number that cannot be sourced is written as "unknown".

**Reading results honestly.**
- Decide in advance how many signups are needed before believing a result.
- Small samples swing. Ask whether the result would change the decision; if not, stop analysing.
- Last-click reports flatter the final touch. The ID traces the first idea a customer came in on, which is closer to what caused the sale. Add a free-text "how did you hear about us?" and have a person read it.
- Brand work will not show in a two-week window (`brand-building.md`). Review it quarterly.

## 2. Are we ready to scale?

Scaling a product people leave makes the losses larger. Check in this order.

**Do customers stay?**
- *Sean Ellis test.* Ask active users how they would feel if they could no longer use the product. Ellis found that companies with 40% or more answering "very disappointed" tended to grow, and those below struggled. He calls it a leading indicator, not proof. Below 40%, study the "very disappointed" group and reposition toward them before spending more.
- *Retention curve.* It should flatten rather than fall to zero.

**Do the four fits hold?** Brian Balfour's framework says product-market fit alone is not enough. Four things have to fit each other:

| Fit | Question |
|---|---|
| Market-product | Does the product solve a real problem for a defined market? |
| Product-channel | Is the product shaped for the channel it grows through? (Products are built to fit channels; channels do not bend to products.) |
| Channel-model | Does the price support the channel? A low-price product cannot fund a sales team; a high-price one rarely sells through a viral loop. |
| Model-market | Are there enough customers at this price to reach the revenue goal? |

If one is off, more marketing will not fix it. Say so plainly, and if the issue is the product's focus, hand off to `product-focus-judge`.

**Is there a loop?** Balfour, Winters, Kwok and Chen argue that compounding growth comes from loops, where the output of one cycle becomes the input of the next, rather than from a funnel that needs refilling. Draw the product's loop:

- *Content loop:* customers or the team create pages, which rank or get cited, which bring new customers.
- *Referral loop:* a customer gets value, shares an artifact or invite, which brings a new customer.
- *Paid loop:* a customer pays, margin funds more ads, which bring new customers. Works only when payback is short.
- *Sales loop:* revenue funds outbound capacity, which closes more revenue.

Pick the one or two the product naturally supports and pour effort there. Most products do not have all four.

**Then scale the inputs:** more genuinely different ideas per month (see the ad math in `channel-plays.md`), more entry points covered, more partners, more budget behind ideas whose payback is proven.

## 3. Agents: what to hand over and how far to trust it

Three kinds of agent, three levels of trust:

| Kind | What it does | Trust |
|---|---|---|
| Readers | Go through calls, reviews, tickets, rankings, results | Let them run alone |
| Makers | Draft pages, posts, ads, emails, tools | A person reads everything before it goes out |
| Movers | Send, publish, pause, spend | Narrow permissions, enforced in the tool |

Telling an agent "always ask me first" is a request. A key that cannot spend money is a limit. Put the limit in the permission.

Build in this order, each on a schedule:
1. A weekly research reader (new quotes into `customers.md`, proposed for approval).
2. A results reader (fills the ledger, writes the weekly memo).
3. A content maker (ideas first, drafts after a person picks).
4. A page and tool maker (proposes a change, person reviews a preview).
5. Movers last: ad uploads switched off, pause rules as scripts, emails held for approval.

When an agent gives a bad answer, look one layer down (brain or data) before rewriting its prompt.

## 4. A 90-day plan

Synthesised for a small team starting from scattered tools. Adjust the pace to capacity, and keep the order, because each block depends on the one before.

**Days 1-30: foundation**
- Score the five layers (audit table in SKILL.md).
- Build the brain folder, thin but true.
- Set the ID scheme and add the hidden field to forms and the CRM.
- Stand up the one ledger table, even if by manual export.
- Run the research pass: 20 calls or 200 reviews. Sort by the four forces.
- Score angles, write the four positioning lines, test them with five customers.
- Fix the most common first-14-day problem.
- *Worked if:* a stranger can read the brain and say what the product is, and any new deal can be traced to an idea or marked unknown.

**Days 31-60: first idea, every channel**
- Write the brief for the top angle that has proof.
- Run the two-week sequence: ten hooks free, then page and tool, then paid behind the winner, then outbound and partner kit.
- Set up the lifecycle triggers with stop conditions and the "it is working" summary.
- Start the weekly memo.
- Begin tracking the 50 buyer questions in AI assistants.
- *Worked if:* one idea has a ledger row with real spend, customers and an early read on payback, and there is a written keep, change or stop.

**Days 61-90: measure, second idea, automate**
- Decide on idea one. Record the reason either way.
- Launch idea two from the next angle, reusing what the first one taught.
- Put readers on a schedule. Keep makers reviewed. Add movers only with permission limits.
- Run the Sean Ellis question and the four-fits check before raising spend.
- Do the brand basics: asset inventory, entry-point list, a broad-reach lane.
- Ask the last ten customers who they consulted before buying, and build for whoever comes up twice.
- *Worked if:* two ideas are comparable in one table, the weekly memo writes itself from real data, and there is a reasoned answer to "should we spend more?".

**What to cut if time is short:** keep the brain, the ID, the ledger and one idea in two channels. Drop everything else before dropping those.
