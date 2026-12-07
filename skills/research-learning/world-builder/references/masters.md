# The Masters Behind the Method

Load this when the user wants the lineage, wants to go deeper on a master, or wants the human-persuasion parallels. The method is a blend of two camps — a Varun-Mayya-style crossover between people who engineer prompts and people who engineer minds.

## Camp A — Prompt engineers & AI builders

- **Andrej Karpathy** (OpenAI founding member; former Tesla AI director). Reframed prompting as **"context engineering"** — "the delicate art and science of filling the context window." Describes LLMs as jagged, amnesiac "ghosts summoned from a vast ocean of human text": capability spikes near data-rich domains and craters elsewhere. Best insight: the prompt's job is to point the ghost at the right patch of that ocean.

- **Riley Goodside** (first Staff Prompt Engineer, Scale AI). Treats prompts **as code** — "we write essays and treat them as code" — discovered empirically ("try many, take whichever works"). Best insight: prompting is scaffolding over the model's context.

- **Simon Willison** (co-creator of Django; leading applied-LLM practitioner voice). Best insight: feed the model comprehensive documentation and context — "write good documentation first and the model may build the matching implementation from that alone." Context, not cleverness, is the lever.

- **Elvis Saravia** (DAIR.ai; Prompt Engineering Guide). Canonical decomposition of a prompt into **instruction, context, input data, output indicator**. Best insight: prompting is a systematic, debuggable discipline.

- **Anthropic** (prompt- and context-engineering docs). Structure with XML tags, multishot examples, give the model time to think, allow "I don't know," and the **"right altitude"** principle: avoid both brittle hardcoded logic and vague high-level guidance. Best insight: "find the smallest set of high-signal tokens that maximize the likelihood of your desired outcome." (Note the tension: vendor docs still advocate role prompting, which the accuracy literature complicates — see `evidence.md`.)

- **The empirical-skeptic camp** (Zheng et al.; Mollick/Meincke et al. at Wharton; Sander Schulhoff's "The Prompt Report"). The evidence base that disciplines the folklore. Schulhoff's summary: role prompts may help tone/style but have little to no effect on correctness.

## Camp B — Persuasion, writing & world-building minds

- **Varun Mayya** (entrepreneur; the source video, "Best Skill to Learn in 2026"). Thesis: writing is **applied psychology** — the goal is not what you want to say but what the reader actually reads; a vague prompt "produces generic output because the model fills gaps with defaults, while a detailed prompt creates a clear universe with rules the AI can operate inside." Uses the viral Soham Parekh cold email as a "psychological program" that shapes the reader's mental state before the ask. Best insight: **writing well and prompting well are the same underlying skill.**

- **Robert Collier** (*The Robert Collier Letter Book*, ~1931). **"Always enter the conversation already taking place in the customer's mind."** For prompting: don't build a context from scratch — locate and join the one that already exists in the corpus.

- **Eugene Schwartz** (*Breakthrough Advertising*, 1966). Mass desire cannot be created, only **channeled**; match the message to the market's awareness and sophistication stage. For prompting: the receiver's state determines how the message must be structured.

- **Robert Cialdini** (*Pre-Suasion*, 2016). **Pre-suasion** — "what we present first changes the way people experience what we present next." Framing, anchoring, priming, first impressions are one family. For prompting: whatever the prompt makes salient is over-weighted downstream.

- **Daniel Kahneman** (*Thinking, Fast and Slow*). **Framing effects and anchoring** are robust and replicated; System 1 builds a coherent story from whatever cues are salient (WYSIATI). For prompting: the model confabulates coherence from whatever the prompt makes salient.

- **Brandon Sanderson** (Sanderson's Laws of Magic). Ability to resolve conflict with a "power" is proportional to how well the reader understands its rules; **limitations are more interesting than powers.** For prompting: explicit rules and constraints make output trustworthy; vague systems produce deus-ex-machina hand-waving — the LLM's default-filling failure mode.

- **George Saunders** (*A Swim in a Pond in the Rain*, 2021). A story is a series of **expectation/resolution** moments; each line narrows the path. This is in-context learning described from the humanities side.

## The consensus (non-negotiables of controlled framing)

1. The receiver is never blank — **enter the context that already exists** (Collier, Schwartz, Karpathy; embedding neighborhoods).
2. **What you present first governs what is read next** (Cialdini, Kahneman, Saunders; autoregression).
3. **Explicit rules and limits beat open-ended latitude** (Sanderson, Anthropic; negative constraints).
4. **Concreteness and examples outperform abstraction** (Collier, Saunders; few-shot / in-context learning).
5. **Iterate against a defined standard** (Anthropic evals; Goodside "try many").

## The map (human persuasion → prompting, one-to-one)

- Enter the existing conversation (Collier) → use the field's native vocabulary so you condition on the expert cluster, not the outsider cluster.
- Channel existing desire (Schwartz) → don't fight the model's priors; steer them with register and framing.
- Pre-suasion / what comes first (Cialdini) → front-load the constraints and context that should dominate the answer.
- Hard rules create stakes (Sanderson) → explicit + negative constraints suppress default-filling.
- Expectation/resolution + concreteness (Saunders) → few-shot examples specify the latent task.
