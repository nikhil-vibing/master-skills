# Setup: the marketing brain and the data underneath it

Read this when starting on a product for the first time, or when output keeps coming out generic.

## Why this comes first

An agent with no context writes the average of the internet. The brain is the written version of what a good new hire would need in week one. It is deliberately small: short text files that a person can read in ten minutes and correct in two. Examples teach more than adjectives, so the files hold real artifacts (emails that worked, lines that were rejected) rather than descriptions like "friendly but professional".

## The folder

Copy `assets/marketing-brain/` into the project and fill it in. Eight files. The first six follow Isenberg's textbook; `proof.md` and `ideas.md` are added here because proof and idea tracking are where most campaigns break.

| File | Holds | Good enough when |
|---|---|---|
| `start-here.md` | Who we are, what matters this quarter, what not to touch | A stranger could say what the product is and who it is for |
| `customers.md` | Who stays, who leaves, and why, in their words | It names a specific person and situation, with quotes |
| `offers.md` | Prices, plans, guarantees, and promises we are allowed to make | No draft can promise something the business cannot deliver |
| `voice.md` | Five pieces we love, five we rejected, one line on why for each | Someone could sort a new draft into "us" or "not us" |
| `opinions.md` | What the founder believes that others in the category do not | Each opinion would cost something to hold |
| `failed.md` | What was tried and did not work, with the reason | The same dead idea stops being proposed |
| `proof.md` | Every usable proof: recordings, screens, numbers, named customers, with permission status | Each claim in a draft can point to a line here |
| `ideas.md` | The idea ledger: ID, angle, quote, status, result | Any deal can be traced to an idea, or marked unknown |

Three lines per file on day one is fine. A thin, true brain beats a thick, invented one.

## Fastest way to fill it

1. Ask the founder (or whoever knows the customers best) to talk for twenty minutes: what the product is, who buys, why they nearly did not, what annoys them about competitors, what was tried. A recording or transcript works. If neither exists, run the interview in chat using the questions below.
2. Sort what they said into the eight files.
3. List what is missing, file by file, as questions. Do not fill gaps with plausible guesses. A blank is useful; a guess gets treated as fact later.
4. Have them correct it. Expect the first pass to over-weight whoever talked most, so save the corrections.

**Interview questions**
- In one breath, what is it and who is it for?
- Describe the last customer who signed up. What was happening in their week?
- What do people use instead today? Include "nothing" and "a spreadsheet".
- What do customers say right before they buy? Right before they leave?
- What can we honestly promise? What have we promised that we should stop?
- Paste five emails or posts you are proud of, and five you would never send. Why?
- What do you believe about this market that most people in it would argue with?
- What have you tried that flopped?
- What proof do we have that we are allowed to show?

## The save rule

Agents propose edits to the brain. A person accepts them. Present proposed changes as a short diff ("add to `failed.md`: ...") at the end of the work rather than rewriting files silently. The brain is the one place where a wrong line multiplies into every future output.

## The idea ID

Give every campaign idea a short ID the moment it is chosen, and use that same string everywhere it travels. Otherwise the ad, the email and the page all end up with different names and nobody can tell which idea won the customer.

| Place | How the ID appears |
|---|---|
| Links | `utm_campaign=C007` |
| Ad name | `C007_<format>_<version>` |
| Landing page | a URL that carries it, e.g. `/for/<segment>?c=C007` |
| Form | a hidden field passing the ID into the CRM |
| CRM deal | a "first idea" field |
| Notes and briefs | the ID in the title |

Pick a prefix and number scheme once and never reuse a number. If a deal arrives without an ID, the value is "unknown". An agent must not infer it.

## The data layer, sized for a small team

The principle: copy the data from each tool into one place on a schedule, and have agents read from that one place. They should talk to the ad platform or the email tool only when they have something to send. When an agent queries five tools live it hits rate limits and has to match customers across systems from memory, which is where invented numbers come from.

Size it to the team:

- **Solo or tiny team:** one spreadsheet or a small hosted database, updated by export or a simple sync. That is enough to start.
- **Growing team:** a proper warehouse with hourly syncs, and connectors so agents can query it.

Start with four things only: a coding agent, one database, the analytics already in use, and one channel that already works.

**The first table to build** is one row per idea per month: idea ID, spend, new customers, and margin from those customers in their first 60 days. From it:

```sql
select idea,
       sum(spend)                                   as spend,
       sum(new_customers)                           as customers,
       sum(margin_first_60d) / nullif(sum(spend),0) as payback
from   idea_results
where  month = :month
group  by idea
order  by payback desc;
```

Payback above 1.0 means the money came back within 60 days. If only one thing gets finished this month, it should be this table, because every later decision reads from it.

## Check that the brain works

Ask for the same piece (say, an email to a customer) twice: once with the brain loaded and once without. If the two are hard to tell apart, the brain is too abstract. Add real examples to `voice.md` and real quotes to `customers.md` and run it again.
