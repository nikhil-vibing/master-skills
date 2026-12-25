---
name: "marketing-engineer"
description: "Runs marketing as one connected system to scale a product, sell it and build the brand. Sets up a \"marketing brain\", mines real customer language, turns one proven idea into a tracked campaign across every channel (founder posts, video, search and AI answers, landing pages and free tools, ads, signal-based outbound, partners, onboarding and retention email), then measures by idea and decides keep, change or stop. Built on Greg Isenberg's \"How to Become a Marketing Engineer\" plus the methods of Dunford, Wiebe, Moesta, Hormozi, Balfour, Sharp, Binet and Field. Use whenever someone asks for a marketing plan or strategy, go-to-market or launch plan, how to get customers, leads or signups, how to scale or grow a product, a campaign, positioning or messaging, an offer, a channel plan, a 90-day plan, a marketing audit, why marketing isn't working, how to show up in ChatGPT or AI answers, how to use AI agents for marketing, or how to cut churn, even if they only say \"help me market this\" or \"how do we sell this\"."
license: "MIT. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing)."
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Strategy & Growth"
---

# Marketing Engineer

Most marketing fails for a boring reason: every channel is doing its own thing. The ad promises one thing, the site says another, the sales deck is a year old, and nobody can say which idea actually brought in a paying customer. Adding more AI tools makes this worse, because each tool knows nothing about what the others did.

This skill treats marketing as **one system**. Everything reads from the same place (what customers say, and what actually happened), one idea at a time is built for every place a customer might meet it, each idea carries one ID so results can be traced, and what is learned after the sale changes what gets said before it.

The backbone is Greg Isenberg's textbook *How to Become a Marketing Engineer* (X post, 23 Dec 2026). It is strong on the system and thin on three things most products also need: how to build an offer people want, how to know when to scale, and how to build a brand. Those are filled in from practitioners with documented results. `references/sources.md` lists every source and how far to trust each number.

## The system in one picture

```
                       FIND CUSTOMERS
   content   search/AI   site+tools   ads   outbound   partners
       \         |           |         |       |          /
        +--------+-----------+---------+-------+---------+
        |   ONE IDEA  .  ONE ID  .  ONE BRIEF            |
        |   reads from the BRAIN (what we know)          |
        |   and the DATA (what actually happened)        |
        +--------+-----------+---------+-------+---------+
       /         |           |         |       \
   onboarding  activation  retention  email   referrals
                       KEEP CUSTOMERS
   every channel reports back to the middle; the next idea starts there
```

Five layers, built and debugged **from the bottom up**:

| Layer | What it holds | When it is missing |
|---|---|---|
| 5. Measure | What worked, what to do next | Decisions by opinion |
| 4. Channels | Where customers meet the product | Nothing reaches anyone |
| 3. Agents | The work, done on a schedule | Everything is manual and slow |
| 2. Brain | What the company knows, in short text files | Output is generic and off-voice |
| 1. Data | What actually happened, in one place | Numbers get guessed |

When output is bad, the cause is usually one layer below where the symptom shows. Generic copy is a brain problem. A wrong number is a data problem. Fix the lower layer before touching the prompt.

## Ground rules, and why they exist

1. **Brain before output.** Read the product's marketing brain before writing anything. If there isn't one, build a thin one first (`references/brain-setup.md`). Without it the work will be fluent and interchangeable with a competitor's, which is the failure the user is trying to escape.
2. **Customer words beat our words.** The best headline already exists in a sales call, a support ticket or an angry review. Copy it exactly and note where it came from. Paraphrasing sands off the part that made it land.
3. **No proof, no campaign.** An angle that cannot be shown (a recording, a screen, a before and after, a number) is a claim. Park it until proof exists.
4. **Never invent evidence.** No made-up customers, quotes, logos, metrics or testimonials, including AI "customers" with a story. Where proof is missing write `[PROOF NEEDED: what would prove this]`. Fake and AI-generated testimonials are banned under the US FTC rule in force since October 2024, and one invented number discredits every real one beside it.
5. **One idea, one ID, everywhere.** Each campaign idea gets a short ID (for example `C007`) that travels in the link, the ad name, the page URL and the CRM. If a deal has no ID, record it as "unknown" rather than guessing.
6. **Free first, paid second.** Use free channels to find which first line people care about, then pay to show the winner to more people. Paying to discover a hook is the expensive way round.
7. **People approve what leaves the building.** Anything that publishes, sends or spends is drafted and held for a person. The brain is the same: suggest changes, and let a person save them, otherwise one bad guess becomes company policy.
8. **Say how good the evidence is.** Separate measured findings from vendor case studies and from opinion. Search before quoting any platform behaviour, benchmark, model name or price, because these move every few months.

## Step 0: route the request

Work out which job this is, then read only the reference it needs.

| The user wants | Mode | Read |
|---|---|---|
| "Set up marketing for X", first session on a product, or output keeps coming out generic | **Setup** | `references/brain-setup.md` |
| Positioning, messaging, ICP, "what should we say", an offer, pricing angle | **Research and position** | `references/research-positioning.md` |
| A campaign, a launch, "market this feature", "one idea for every channel" | **Campaign** | `references/campaign-builder.md` |
| One channel: content, SEO or AI answers, landing page, free tool, ads, cold outbound, partners | **Channel play** | `references/channel-plays.md` |
| Onboarding, activation, churn, retention email, referrals | **Keep** | `references/lifecycle-retention.md` |
| Brand building, awareness, "make us known", distinctiveness | **Brand** | `references/brand-building.md` |
| What is working, attribution, budget, "are we ready to scale", which agents to build | **Measure and scale** | `references/measure-and-scale.md` |
| "Audit our marketing", "why isn't this working" | **Audit** | this file, then whichever layer is weakest |
| "Give me a plan", "90 days", "where do I start" | **Plan** | `references/measure-and-scale.md` (90-day section) |

If the request spans several modes, run them in the order of the core workflow below. Ask at most the two or three questions whose answers change the output (what the product is, who buys it, what proof exists). Otherwise state assumptions at the top and keep going.

## The core workflow

```
QUOTE  ->  ANGLE  ->  PROOF  ->  OFFER  ->  BRIEF + ID  ->  CHANNELS  ->  MEASURE  ->  back to QUOTE
```

1. **Quote.** Gather exact customer sentences from calls, tickets, lost deals, competitor reviews, forums and refunds. Details in `references/research-positioning.md`.
2. **Angle.** Turn a quote into one reason to buy for one kind of person. Score each angle 1 to 5 on three questions and multiply: how often do we hear it, can we prove it, is it new for us. An unprovable angle stays low however popular it is.
3. **Proof.** Name the specific artifact that proves the angle. If none exists, getting it is the next task, not the campaign.
4. **Offer.** One clear thing to do next, shaped so the buyer believes it will work, soon, without much effort (Hormozi's value equation).
5. **Brief + ID.** One page every channel works from: the quote, the person, the proof, the offer and the ID. Template in `assets/campaign-brief.md`.
6. **Channels.** Rebuild the idea for each place rather than pasting one message everywhere, because each channel has a different job. Free channels in week one, paid in week two.
7. **Measure.** One table, one row per idea, across all channels, next to the money it brought in. Decide: keep, change or stop.
8. **Loop.** Put cancel reasons and lost-deal reasons next to the idea's ID. If customers from one idea keep leaving, the promise was wrong, so retire the angle.

## The three goals the skill serves

**Sell the product** is steps 1 to 5 done well: real language, a position buyers recognise, proof, and an offer that is easy to say yes to. Most "we need more leads" problems are really "nobody can tell what this is or why to believe it" problems.

**Scale the product** only works once the earlier fits hold. Check that customers stay (retention flattening, the Sean Ellis 40% "very disappointed" test) before pouring in traffic, then scale by volume of genuinely different ideas, by loops that feed themselves, and by payback rather than cheap signups. See `references/measure-and-scale.md`.

**Build the brand** is the long game the textbook mostly skips: being thought of in buying situations, looking and sounding like nobody else, and saying one thing consistently for years. It is built by the same system (one idea everywhere is brand consistency), plus distinctive assets and broad reach. See `references/brand-building.md`.

## Audit mode

Score each layer 0 to 3, bottom up, and stop digging at the first layer scoring 0 or 1, because fixes above it will not hold.

| Layer | 0 | 3 |
|---|---|---|
| Data | Numbers live in separate tools, nothing joins | One table: idea, spend, customers, margin |
| Brain | Nothing written down | Short files, real examples, kept current by a person |
| Agents | All manual | Readers run alone, makers reviewed, movers limited in code |
| Channels | One channel, or many saying different things | One idea rebuilt per channel, same promise end to end |
| Measure | Vanity metrics | Payback by idea, with a keep / change / stop decision |

Then check the chain for one recent campaign: is there a real quote behind it, proof, one offer, one ID, a page that finishes what the ad started, and a first-week path to value? Report as: verdict in two sentences, the scorecard, the three fixes in order, and what to stop doing.

## Output formats

Match the format to the ask. A quick question gets a direct answer. For the standard deliverables use these shapes.

**Campaign pack**
```
# [ID] [idea name]
Reading taken: [assumptions]
1. The brief: quote (with source) / person / proof / offer / ID
2. Channel table: channel | what gets made | its job there | draft
3. 14-day sequence: free first, paid from the winning hook
4. Tracking: link tag, ad naming, page URL, CRM field
5. Decision rules: what makes this keep, change or stop
6. Proof gaps: every [PROOF NEEDED] in one list
```

**90-day plan**
```
Where you are (five-layer score)  ->  the one constraint
Days 1-30 foundation  |  Days 31-60 first idea, every channel  |  Days 61-90 measure, second idea, automate
Each block: what gets built, who approves, what number says it worked
```

**Positioning** uses the four-line format in `references/research-positioning.md`.

Keep deliverables scannable: tables for comparisons, short paragraphs for reasoning. End substantial work with a short **Margin note**: which methods were applied and from whom, where the advice departs from them for this product, and what evidence is weak.

## Working with other skills

This skill decides *what to say, where, and how to know it worked*. When a piece needs craft, hand the brief to the specialist skill if the session has it, and do the work inline if it does not.

| Need | Hand to |
|---|---|
| Deeper research on a field's proven practitioners | `master` |
| Reddit and community language (Claude cannot crawl Reddit) | `gemini-reddit` |
| Full copy deck from the brief | `copywriter` |
| More ideas, or judging an idea | `ad-idea-engine`, `creative-mind` |
| Ad scripts and AI video prompts | `d2c-story-ads`, `ad-director-new` |
| LinkedIn posts, platform playbooks, creator scripts | `linkedin-scripter`, `content-engineer`, `storyteller-engine` |
| Visual identity and brand idea | `brand-builder-v2`, `ragged-edge-method`, `art-director` |
| Retention loops inside the product | `engagement-loop-architect` |
| Whether the product itself is focused enough to market | `product-focus-judge` |
| Landing page design | `design-transformer`, `frontend-design` |

Always pass the brief and the ID along, so the specialist output still belongs to the same idea.

## Lines not to cross

- No fake reviews, invented customers, or AI "customer" stories. An AI presenter may explain the product; an AI person may not claim to have used it.
- Label AI-generated people and scenes where the platform requires it.
- No automatic replies in communities and no bulk templated cold email. Draft, verify the address, and let a person send. Remove existing customers and opt-outs first.
- A limit that matters goes in the tool's permissions (a key that cannot spend), not in a prompt asking the agent to behave.
- Show the product with real screens and recordings. Never let an image model invent the interface.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · MIT License*
