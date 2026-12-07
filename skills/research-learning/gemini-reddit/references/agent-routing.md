# Agent Routing — Who Can Actually Read Reddit

## The verdict

**Gemini Deep Research.** It was tested head-to-head against ChatGPT on identical briefs during the run that produced this skill, and returned dense, graded, well-sourced syntheses where ChatGPT returned vague summaries.

| Agent | Reddit access | Use it? |
|---|---|---|
| **Gemini Deep Research** | Licensed (~$60M/yr Google–Reddit deal) | **Primary.** Best structured long-form output |
| **Reddit Answers** (native, on reddit.com) | It *is* Reddit | **Second pass.** Sourced solely from Reddit content — ideal for spot-checking 5–6 specific claims. Cannot take a long structured prompt |
| **ChatGPT Deep Research** | Licensed (~$70M/yr OpenAI–Reddit deal) | Fallback only. Same brief produced markedly weaker output |
| **Perplexity** | **Contested** — Reddit is suing it for scraping; a NY federal judge declined to dismiss the DMCA claims | **Avoid** |
| **Claude (you)** | **Blocked.** `allowed_domains: ["reddit.com"]` returns a hard API error | Cannot retrieve. This is why the skill exists |

## Licensing volatility — recheck this

These deals move, and the routing depends on them. As of **July 2026**, Reddit was in renewal talks over the Google agreement and had internally discussed restricting AI training access. If a user reports Gemini suddenly returning thin Reddit evidence, the deal status is the first thing to check — search for it rather than assuming this file is current.

## The handoff script

Give this in chat. **Never inside a prompt file.**

> Use **Gemini Deep Research**. One file per session — paste the whole file, nothing else.
> Run them in this order: [list]. Paste each result back here as it arrives.
>
> If a run comes back thin on quotes, append: *"Search site:reddit.com directly and quote
> comments verbatim with links, dates and upvote counts."* That forces live retrieval instead
> of trained-in knowledge.

## Known failure modes

**Silent truncation.** Gemini hits a retrieval budget ceiling and abandons later sections without saying so — an 8-domain prompt returned 3 domains and dropped 5. It announced this only in a buried scope note. **Count the domains in every return.** This is why one file per session is a hard rule.

**Wrong-artifact returns.** A user once supplied an exported research file that was entirely unrelated to the brief — a different topic altogether. Before analysing any returned file, confirm it actually answers the prompt you wrote. If it doesn't, say so plainly and ask for a re-export rather than trying to salvage it.

**Trained-in answers.** If a return has few permalinks, few upvotes, and reads like a summary of general knowledge, the agent answered from memory rather than retrieving. Push back and request the direct-search variant above.

**Name collisions.** Search terms that collide with unrelated products generate heavy noise — "Reforge" is also a Stable Diffusion UI, which contaminated one run until manually filtered. When a candidate has an ambiguous name, say so in the domain block and specify the disambiguating context.

## What the user should expect

- **10–30 minutes** per Deep Research run
- Returns are long — 2,000–5,000 words per domain is normal and good
- Five domains is roughly an afternoon, not a sitting
- Encourage pasting results one at a time rather than batching; it lets you carry findings into later runs (Step 7)
