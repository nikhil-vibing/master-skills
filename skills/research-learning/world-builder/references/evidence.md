# Evidence & Mechanism

Load this when the user asks *why* world-building works, challenges the persona claim, or wants research backing. Be honest where the evidence contradicts popular prompt-engineering folklore.

## Why vocabulary and framing change the output (mechanism)

1. **Autoregression conditions on everything.** The model samples `p(next token | all prior tokens; θ)`. Your prompt's vocabulary, syntax, and supplied facts are prior tokens, so they directly bias the distribution. Change the words and you change the conditional distribution — this is the literal, non-metaphorical reason register matters.

2. **Embedding neighborhoods = training-data clusters.** Tokens and phrases map to vectors; semantically *and sociolectally* similar text clusters together in that space (the model's final layer is literally the token-embedding matrix; logits are dot products against it). Field-native jargon lands you in that field's cluster; mismatched jargon lands you in the outsiders'-discussion cluster. This is the mechanical basis for the user's "you're not a polymath, you're just reading your own kind of people in another field" observation — it is directionally correct.

3. **In-context learning.** At inference the model infers the latent task and register from the prompt and continues coherently, without weight updates — an emergent ability of scale. Examples and native framing are how you specify that latent task.

4. **Attention as retrieval.** The transformer's attention scans the context for related elements and pulls their features forward — mechanically similar to how focused attention makes a thing "loom larger" in human cognition. Whatever you make salient in the prompt is over-weighted in generation.

5. **RLHF sets defaults.** Alignment training installs the "helpful assistant" default voice and its statistical-average answers. Controlled framing's real job is to *override that default* with a bounded world.

## Refining the user's core insight

"Cross-querying domains doesn't make you a polymath — you're reading your own kind of people in another field" is **directionally right**: asking in mismatched vocabulary conditions on the text-cluster where people *like you* discuss the other field, which is a genuinely different and often shallower slice than where that field's experts write. The refinement: it's not *only* register — it's also topic, named entities, and framing. So the fix isn't cosmetic ("sound like a marketer"); it's importing the actual conceptual scaffolding (frameworks, metrics, named methods) that lives in the expert cluster.

## What measurably helps accuracy

- **Supplying source documents + requiring grounded answers** — the single biggest lever against hallucination.
- **Few-shot exemplars** — in-context learning; showing the input→output pattern.
- **Chain-of-thought on genuinely multi-step problems** — with the caveat below.
- **Explicit constraints + permission to say "I don't know."**
- **Prompt specificity** — specific prompts fabricate fewer citations than broad ones.

## The persona-accuracy caveat (the sharp one)

Popular practice says "assign an expert persona to get expert answers." The rigorous evidence says this changes tone, not correctness:

- **Zheng, Pei, Logeswaran, Lee & Jurgens, "When 'A Helpful Assistant' Is Not Really Helpful"** (arXiv 2311.10054; EMNLP Findings 2024) curated 162 personas and evaluated them across 4 LLM families on 2,410 factual questions, concluding personas do not improve performance on factual tasks.
- **Wharton "Prompting Science Report 4: Playing Pretend"** (Basil, Shapiro, Shapiro, Mollick, Mollick & Meincke; arXiv 2512.05858, Dec 2025) found that on hard benchmarks (GPQA Diamond, MMLU-Pro), for five of six models tested no expert persona gave a statistically significant improvement over baseline, and there were nine significant *negative* effects. Domain-mismatched personas sometimes hurt; low-knowledge personas ("layperson," "young child") reliably hurt. The lone exception was Gemini 2.0 Flash with an Engineering-Expert persona.

**Practical takeaway:** use personas for tone/voice and to bias register/vocabulary; do NOT rely on them for correctness. When accuracy matters, replace "you are an expert" with task-specific instructions, real terminology, source grounding, and examples.

**Scope caveat:** these studies tested hard multiple-choice factual benchmarks. Personas may still help creative, strategic, or brand-voice tasks. And the mechanism by which native *vocabulary* helps is distinct from the inert *role label* — don't overgeneralize to "personas are useless." The precise finding is "expert-role labels don't improve factual correctness."

## The chain-of-thought caveat

- CoT gave large gains on older models — Wei et al. (2022) report GPT-3 175B rising from 17.9% to 58.8% on GSM8K with few-shot CoT.
- **Wharton "Prompting Science Report 2: The Decreasing Value of Chain of Thought"** (arXiv 2506.07142, June 2025) finds only marginal gains on modern reasoning models (e.g. o3, o4-mini), a significant *decrease* for Gemini Flash 2.5, and 20–80% longer response times. Use CoT for genuinely multi-step problems; skip it for simple retrieval, and re-test whether it still earns its latency cost on your current model.

## Other honest caveats

- **Priming** is the weakest leg empirically — Kahneman himself acknowledged in 2012 that some priming studies failed to replicate. Rely on the robust framing/anchoring findings, not subtle semantic priming.
- **Copywriting sources** (Collier, Schwartz) are practitioner lore, evidence-by-results, not RCTs. Strong as design heuristics and as an explanation of *why* framing works on minds; they converge with the peer-reviewed cognitive science, but treat their specific claims as heuristics.
- **Model-dependence.** Several pro-persona and pro-CoT results used older models; gains shrink as models improve. Re-test on the current model.
