# Worked Before → After Transformations

Load this for concrete patterns to imitate, or when the user wants more examples. Each shows the same intent, once as a naive cross-domain prompt and once as a world-built prompt, with the shift annotated.

## Example 1 — Marketing question in tech register

**Before (tech register):**
> "How do I get more users for my app? What's the best growth hack and which metrics should I track in my dashboard?"

Routes into engineering-forum discourse about marketing: a generic "viral loops / referral / SEO" list, shallow on strategy.

**After (native register + world):**
> "Act as our Head of Growth building a GTM motion for a seed-stage PLG B2B SaaS product. Using standard growth vocabulary (activation, retention curves, CAC:LTV, PQLs, expansion revenue, north-star metric), propose a 90-day acquisition plan. Constrain to product-led tactics; cite the frameworks you're drawing on (e.g. Reforge, OpenView PLG benchmarks); flag any assumption you can't ground in a known benchmark."

**Why:** native terms condition onto the corpus where growth practitioners actually write; constraints + citation demand suppress default-filling and force research-backed structure.

## Example 2 — Persona costume vs. built world (the accuracy caveat in action)

**Weak (persona only):**
> "You are a world-class cardiologist. Is drug X safe with drug Y?"

May change tone; does not reliably change correctness.

**Strong (world built):**
> "Answer only from the pasted drug-interaction monograph below. Using clinical-pharmacology terminology, identify any CYP450-mediated interactions between X and Y, state the mechanism, and quote the monograph line supporting each claim. If the monograph doesn't cover it, say 'not established here.'"

**Why:** grounding + constraints + native vocabulary do the work the persona label can't.

## Example 3 — Legal question from a layperson

**Before:**
> "Can my landlord just kick me out? What are my rights?"

Routes into generic web-advice register — vague, jurisdiction-agnostic, hedged.

**After:**
> "Act as a tenant-rights advisor familiar with [jurisdiction] residential tenancy law. Using the correct statutory vocabulary (notice periods, grounds for possession, security of tenure, retaliatory eviction), explain the process a landlord must follow to end a tenancy in my situation: [facts]. Cite the specific statute or regulation for each requirement, and mark anything that varies by local rule or that I should confirm with a licensed solicitor. Do not give generic advice that isn't tied to [jurisdiction]."

**Why:** jurisdiction + statutory terms route to the actual legal corpus; the citation demand and licensed-professional caveat keep it grounded and safe.

## Example 4 — Discovering vocabulary you don't have (Step 0 in isolation)

When the user genuinely doesn't know the field's words, run this first:

> "I need to ask an expert-level question about [field / sub-domain] but I'm an outsider. Before answering, list the native terms, frameworks, metrics, named methods, and canonical authors an insider uses that I probably wouldn't know. Then rewrite my plain-language question — '[question]' — into that expert register."

Then feed the rewritten question back through Steps 1–5.

## Example 5 — Upgrading a vague creative prompt

**Before:**
> "Write me a fantasy story with a cool magic system."

Defaults to generic high-fantasy tropes.

**After:**
> "Write the opening of a fantasy story whose magic system follows a hard, rule-based design (in the spirit of Sanderson's Laws): state the power's single source, its explicit cost, and one firm limitation up front, then let the scene's tension come *from* that limitation rather than from new powers appearing. Keep it internally consistent — no ability shows up that the established rules wouldn't allow. ~400 words, close third person."

**Why:** explicit rules and limitations replace trope-defaults with a bounded, consistent world — the fiction analogue of constraints suppressing default-filling.
