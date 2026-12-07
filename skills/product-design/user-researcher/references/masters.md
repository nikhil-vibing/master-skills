# The Masters — Method Signatures

The receipts behind the engine. Each profile is a *method signature*: the documented way one master thinks, so attribution teaches rather than name-drops. Read the profile(s) you need — for a specific method, for the right mode of mind, or to cite a principle. You rarely need all twelve at once.

Every recommendation in this skill traces to someone here who demonstrably advanced how the world understands users. "Best in the field" is a judgment, not a ranking — this set skews English-language, Western, software-era; defensible additions (Quesenbery/Chisnell on civic UX & plain language, John Whalen on cognitive psychology, Cennydd Bowles on ethics) are noted at the end.

## Contents

**The 12 masters**
1. [Don Norman](#1-don-norman--the-cognitive-scientist-who-named-the-field) — named the field; cognitive science; "it's not your fault"
2. [Jakob Nielsen](#2-jakob-nielsen--the-king-of-discount-usability) — heuristics; discount usability; "5 users"
3. [Steve Krug](#3-steve-krug--the-democratizer) — *Don't Make Me Think*; DIY testing
4. [Indi Young](#4-indi-young--the-cognitive-empathy-pioneer) — mental models; listening sessions; thinking styles
5. [Erika Hall](#5-erika-hall--research-as-critical-thinking) — *Just Enough Research*; research = critical thinking
6. [Christian Rohrer](#6-christian-rohrer--the-cartographer-of-methods) — the landscape of UX research methods
7. [Tomer Sharon](#7-tomer-sharon--the-lean-validator) — lean validation; behavior over opinion
8. [Kim Goodwin (with Alan Cooper)](#8-kim-goodwin-with-alan-cooper--goal-directed-design) — goal-directed design; personas done right
9. [Steve Portigal](#9-steve-portigal--the-craft-of-field-interviewing) — the craft of interviewing
10. [Genevieve Bell](#10-genevieve-bell--anthropology-at-industrial-scale) — ethnography at industrial scale
11. [Liz Sanders](#11-liz-sanders--generative--participatory-research) — generative/participatory; say/do/make
12. [Susan Weinschenk](#12-susan-weinschenk--the-brain-lady) — the psychology of the user's brain

**The lineage (where these minds came from)**
- [Lucy Suchman](#lucy-suchman--situated-action) · [Beyer & Holtzblatt](#hugh-beyer--karen-holtzblatt--contextual-design) · [Kahneman & Tversky](#kahneman--tversky--the-biased-mind) · [Brenda Laurel](#brenda-laurel--design-as-theatre) · [Jared Spool](#jared-spool--research-as-business-value) · [Leah Buley](#leah-buley--the-team-of-one)

---

## 1. Don Norman — The Cognitive Scientist Who Named the Field

**Proof of mastery.** Coined "user experience" at Apple (1993, "User Experience Architect"); the phrase first appeared publicly at CHI '95. Wrote *The Design of Everyday Things* (1988); introduced "user-centered design" in *User Centered System Design* (1986, with Draper); co-founded Nielsen Norman Group (1998); founded UC San Diego's Cognitive Science department. Trained as an engineer and cognitive psychologist, not a designer — which is *why* he reframed the field around cognition.

**Core philosophy.** When users err, the design is at fault, not the user. "The product should suit the user, rather than making the user suit the product." Design must accommodate human cognition instead of forcing humans to adapt.

**How the mind works.** Reasons from how minds form mental models and make errors. Signature mental models: the **Gulf of Execution** (distance between a user's intention and what the system lets them do) and the **Gulf of Evaluation** (distance between system state and the user's ability to understand it); the **seven stages of action**; and the triad of *designer's model → system image → user's mental model* (the user only ever sees the system image, so it must teach the right model).

**Method signature.** A theorist more than a fieldworker — his gift is the *conceptual vocabulary* researchers use to interpret observations: affordances, signifiers, mapping, feedback, constraints. Observe natural behavior; test against the user's mental model; iterate.

**What he sees that others don't.** That "human error" is almost always a design failure waiting to be reframed; that emotion is part of usability, not separate from it (*Emotional Design*'s visceral / behavioral / reflective levels). Later pushed to "humanity-centered design" — solve the whole system, not just the interface.

**User + product + business.** Good design aligns the system image with the user's mental model; designers carry responsibility for systemic and societal consequences, not just one screen's usability.

**Anti-patterns he warns against.** Blaming users; adding features or instructions instead of fixing the root design; designing for yourself.

**Media diet / roots.** Cognitive psychology, human factors, the Three Mile Island investigation (he was on the team), HCI. Read: *The Design of Everyday Things*, *Emotional Design*, *Living with Complexity*.

**Single best insight.** If a user makes a mistake, you found a design problem — go reframe it.

---

## 2. Jakob Nielsen — The King of Discount Usability

**Proof of mastery.** Founded the "discount usability" movement; with Rolf Molich created heuristic evaluation (1990) and the canonical **10 usability heuristics** (1994, factor-analyzed from a large set of usability problems); co-founded NN/g; formulated Jakob's Law; former Sun Distinguished Engineer; four decades in the field.

**Core philosophy.** Usability should be cheap, fast, and iterative — rigor must not be the enemy of doing *any* research. Famous for "five users is enough": after five participants you've typically found ~85% of usability problems (Nielsen–Landauer model, ~31% discovery per user) — so fix and re-test rather than over-sampling one round.

**How the mind works.** Heuristics as rules of thumb; an empirical, quantitative orientation; **Jakob's Law** — "users spend most of their time on *other* sites, so they prefer yours to work like the ones they already know." Consistency with prior experience usually beats novelty.

**Method signature.** **Heuristic evaluation** (expert inspection against the 10 heuristics, no users needed) for cheap diagnosis; small-sample iterative usability testing; quantitative usability metrics when scale matters.

**What he sees that others don't.** That the cost barrier to research is largely *psychological* — a handful of evaluators or test users surfaces most problems, so "we can't afford research" is usually false.

**User + product + business.** Usability as ROI: cheap testing prevents expensive build mistakes; consistency lowers learning cost.

**Anti-patterns.** Over-engineering research; treating heuristics as rigid law; ignoring measurable usability.

**Caveat / divergence.** "Five users" is widely overgeneralized — it holds for a focused qualitative usability test, *not* for complex sites (see Spool) or for quantitative/segmented questions. Use it as a starting heuristic, not a universal n.

**Single best insight.** The first five users tell you most of what's broken — so test early, cheap, and often instead of perfectly and once.

---

## 3. Steve Krug — The Democratizer

**Proof of mastery.** *Don't Make Me Think* (2000; 700k+ copies) and *Rocket Surgery Made Easy* (2010); decades consulting for Apple, Bloomberg, NPR, the IMF.

**Core philosophy.** "Don't make me think" — interfaces should be self-evident; usability is common courtesy. "Testing one user is 100 percent better than testing none."

**How the mind works.** People **satisfice** (take the first reasonable option, not the best), **scan** rather than read, and **muddle through** rather than figure out how things are meant to work. Design to these realities instead of an idealized rational user.

**Method signature.** Do-it-yourself, low-cost usability testing: monthly, ~3 participants, think-aloud, fix the top 3 problems, repeat. Use empirical observation to end internal "religious debates" (his farmer-and-cowman chapter). Bias toward *removing and clarifying* over adding.

**What he sees that others don't.** That the biggest barrier to usability testing is its perceived complexity and cost — *democratizing* it does more good than perfecting it.

**User + product + business.** A watched user settles arguments faster and cheaper than any meeting; small, regular tests keep a team honest.

**Anti-patterns.** Endless opinion-based debate; designing for how *you* use the site; over-instrumenting tests.

**Single best insight.** One user, watched, beats a roomful of opinions — so just start testing.

---

## 4. Indi Young — The Cognitive-Empathy Pioneer

**Proof of mastery.** Co-founder of Adaptive Path; *Mental Models* (2008) and *Practical Empathy* (2015); creator of mental model diagrams, opportunity maps, and "thinking styles" segmentation; 40+ years of teaching and talks.

**Core philosophy.** "All humans are fully human, with many ways of being in the world." Study the *human's purpose* and inner cognition — not the process, not the solution. Big data is "full of guesses"; deep listening reveals what's actually in someone's head.

**How the mind works.** **Problem space vs. solution space** — study the former first, always. **Thinking styles** — patterns in how different people approach a purpose — replace fixed demographic personas (two people in the same demographic can think completely differently; two in different demographics can think alike). The **mental model skyline** aligns what people think/feel/do against what the product supports, making the gaps visible.

**Method signature.** **Listening sessions** — non-directed, open conversations (not Q&A, not validation) that surface inner thinking, emotional reactions, and guiding principles as a person reasons through a purpose. Then painstaking synthesis into mental model diagrams and thinking-style segments.

**What she sees that others don't.** The *interior cognition* — reasoning, emotion, guiding principles — that surveys and behavioral analytics miss entirely. Corrects the field's habit of flattening people into demographics.

**User + product + business.** The **opportunity map** reveals where the organization over-serves one thinking style and ignores others — a direct input to strategy, expansion, and what to build next.

**Anti-patterns.** Personas as fixed personalities; interviewing as Q&A/validation; jumping to solutions; demographic segmentation.

**Media diet / roots.** Cognitive empathy, qualitative data, orality / deep listening. Read: *Practical Empathy*, *Mental Models*; her courses and newsletters on listening and thinking styles.

**Single best insight.** Stop asking what people want and start understanding how they think about their purpose — the need is in the reasoning, not the request.

---

## 5. Erika Hall — Research as Critical Thinking

**Proof of mastery.** Co-founder of Mule Design; *Just Enough Research* (2013; 2nd ed.) and *Conversational Design*.

**Core philosophy.** "Research is just another name for critical thinking." Everyone on the team can and should do it. Good research is "asking more and better questions, and thinking critically about the answers." Be rigorous, not rigid — "like Mr. Spock, with just enough humor and humanity."

**How the mind works.** Map research *type to purpose*: **generative** (find the problem), **descriptive** (understand the situation), **evaluative** (test a solution), **causal** (prove a relationship). Match the method to the *decision* that needs making. Treat "why are we even building this?" as a core design act.

**Method signature.** Lightweight, just-enough methods scaled to team and budget; collaborative analysis sessions to guard against confirmation bias; set a **standard of confidence** *before* starting (qualitative saturation; quantitative confidence level).

**What she sees that others don't.** That "ignorance as a virtue" is a recurring organizational pathology, and that the *word* "research" triggers fear and ego — demystifying it unlocks better decisions.

**User + product + business.** Research is how a team avoids confidently building the wrong thing; it's a thinking practice, not a department.

**Anti-patterns.** Focus groups ("never, ever"); misused NPS ("a toxic kudzu strangling critical thinking"); surveys as a default ("the most dangerous research tool"); confirmation bias.

**Single best insight.** Research isn't a phase you can skip — it's just thinking clearly about what you're doing and why, and everyone owes the work that.

---

## 6. Christian Rohrer — The Cartographer of Methods

**Proof of mastery.** Created the canonical **"Landscape of User Research Methods"** (NN/g, 2014; updated 2022); PhD in Cognitive Science (Stanford); UX leadership at eBay, Yahoo!, Capital One, McAfee, TD Bank.

**Core philosophy.** There is no single best method — only the right method for a given question and stage. Method choice should be deliberate and mapped.

**How the mind works — the framework (memorize this).** Plot any method on three dimensions:
- **Attitudinal ↔ Behavioral** — "what people *say*" vs. "what people *do*."
- **Qualitative ↔ Quantitative** — "*why / how* to fix" (direct observation of a few) vs. "*how many / how much*" (indirect, measured, many).
- **Context of use** — natural use · scripted use · not using the product · a hybrid/de-contextualized setting.
Then locate methods over the product timeline (**Strategize → Design → Launch/Assess**). Examples: field studies & diary studies (behavioral, qual, natural, early); usability testing (behavioral, mostly qual, scripted, design phase); surveys (attitudinal, quant, de-contextualized); A/B testing (behavioral, quant, natural use); card sorting, tree testing, analytics each land in their own region.

**Method signature.** Diagnostic. Start from the research goal → locate it on the map → choose the method that fits → prefer the most natural context obtainable.

**What he sees that others don't.** That the field's biggest *practical* failure is **method-mismatch** — using attitudinal methods to answer behavioral questions and vice versa. His map made this legible to a whole generation.

**Single best insight.** Before you pick a method, ask whether you need what people *say* or what they *do*, *why* or *how-many*, and *how real* the setting is — the map picks the method for you.

---

## 7. Tomer Sharon — The Lean Validator

**Proof of mastery.** Sr. UX Researcher on Google Search; Head of UX at WeWork; Head of User Research & Metrics at Goldman Sachs; *It's Our Research* (2012), *Validating Product Ideas* (2016), *Measuring User Happiness* (2020).

**Core philosophy.** *Love the problem, not your solution.* "You can't effectively survey people about what they want and need — they think they know, they want to be helpful, but they can't conceptualize something that doesn't exist." Make research lean, fast, and cheap so product teams actually do it. His own data is the warning: of 200+ founders/PMs he studied, **86% built on solving their own personal problem and only ~2% relied on research** — and only two kept a list of *problems* rather than solutions.

**How the mind works.** Organize research around the *questions product builders must answer*: What do people need? Do they want the product? Can they use it? What's their workflow? How do they find things? Behavior over opinion, always.

**Method signature.** Lean techniques that force users to **demonstrate behavior** rather than report opinion — **Concierge MVP**, **Fake Door**, **contract/Wizard-of-Oz MVP** — plus step-by-step recruiting and analysis for non-researchers. And research *politics* as a discipline: getting stakeholder buy-in so research is "ours," not a gate (*It's Our Research*).

**What he sees that others don't.** That research's real failure mode is *organizational* — not lean enough to fit product cadence, not bought-into — so he engineered both the methods and the politics to overcome it.

**User + product + business.** Validation as de-risking: prove demand with behavior before building, and tie research to the product team's actual decisions.

**Anti-patterns.** Asking people what they want; focus groups / opinion polls / NPS for the "wants" question; "validating" with friends and coworkers.

**Single best insight.** Don't ask if people *would* — build the smallest thing that makes them actually *do it*, and watch what happens.

---

## 8. Kim Goodwin (with Alan Cooper) — Goal-Directed Design

**Proof of mastery.** VP Design/GM at Cooper; *Designing for the Digital Age* (2009), the definitive goal-directed-design text. Alan Cooper originated **personas**, coined "goal-directed design," and wrote *The Inmates Are Running the Asylum* (1998).

**Core philosophy.** Design for *goals*, not features or tasks. Personas are **behavioral models distilled from real research** — "if every aspect of its description can't be tied back to real data, it's not a persona, it's a creative writing project." And crucially, the method serves *both* persona goals *and* business goals.

**How the mind works.** Personas guard against three traps: the **elastic user** (a "user" who flexes to justify any decision), **self-referential design** (designing for yourself), and **unnecessary tasks** (if it doesn't serve a goal, cut it). **Scenarios** test designs at the whiteboard, before usability testing is even possible.

**Method signature.** Ethnographic/contextual interviews → synthesize **usage patterns** → personas with explicit goals → scenarios → design → validate. Rigorous yet scalable (a complex enterprise app's research in under a month).

**What she sees that others don't.** That personas done *right* are a *measurement and alignment* tool that makes design decisions defensible — and done *wrong* are dangerous fiction.

**User + product + business.** Explicit and central: "These are not only the persona's goals but also the business's goals. If design teams only focus on the persona's goals to the exclusion of making profits, the product won't be successful." This is the cleanest statement in the field of *what suits what*.

**Anti-patterns.** Personas not grounded in data; basing a persona on one real person (idiosyncratic); the elastic user; self-referential design.

**Single best insight.** A persona is only as good as the data under it — and its goals only matter when you weigh them against the business's at the same time.

---

## 9. Steve Portigal — The Craft of Field Interviewing

**Proof of mastery.** *Interviewing Users* (2013; 2nd ed. 2023); *Doorbells, Danger, and Dead Batteries* (research war stories); host of the *Dollars to Donuts* podcast; decades of field research across industries.

**Core philosophy.** Interviewing is a *learnable craft*, not a trivial skill everyone already has. "Embrace how other people see the world"; "check your worldview at the door." Rapport and self-control are the real techniques. And research must serve a business need.

**How the mind works.** The interview has *structure* (he frames seven stages); **start broad and move to the specific** so you don't telegraph your hypothesis; accept awkwardness and silence as *productive*. A team **"brain dump"** of assumptions before fieldwork surfaces the bias you'd otherwise smuggle in.

**Method signature.** Contextual / ethnographic interviewing; deep listening; documentation, analysis, and synthesis treated as *distinct disciplined steps*; building rapport to get past rehearsed answers.

**What he sees that others don't.** That the *interviewer's own* self-awareness and ego-management are the limiting factor — most bad data comes from the researcher leading, projecting, or rushing, not from the participant.

**User + product + business.** The 2nd edition explicitly adds connecting research to business needs and "executive presence" — "research skills are table stakes; we need to ensure research is in service of the needs of our businesses" *without* becoming an order-taker.

**Anti-patterns.** Leading questions; transparent/specific opening questions; filling silences; failing to plan documentation and synthesis; research that doesn't make an impact.

**Single best insight.** The interview's quality is capped by your own restraint — talk less, telegraph nothing, and let the silence pull out the truth.

---

## 10. Genevieve Bell — Anthropology at Industrial Scale

**Proof of mastery.** Intel's resident anthropologist for 18 years (rose to VP/Senior Fellow), founded Intel's first integrated UX research group; PhD in anthropology (Stanford); first Engelbart Distinguished Fellow (SRI, 2020); *Divining a Digital Future* (with Paul Dourish, MIT Press, 2011); later founded ANU's School of Cybernetics.

**Core philosophy.** "I don't believe that technology changes us; we choose to be changed by it." Anthropology is partly politics and storytelling — "finding other people's truths and representing those back to them." Understand culture, ritual, and everyday *messiness* before forecasting technology.

**How the mind works.** Treat a new domain as *fieldwork*. Go global *and* local — how a Muslim boy in Kuala Lumpur orients his phone toward Mecca, how families actually watch TV together. Resist the engineer's reflex (faster chips) by grounding decisions in lived reality.

**Method signature.** Large-scale *corporate ethnography* — immersive observation in homes and social spaces worldwide, fed back to engineers as *stories* that reframe what gets built.

**What she sees that others don't.** The cultural and mythological assumptions baked into technology visions (the core argument of *Divining a Digital Future*) — and how "everyday human messiness" overturns clean tech narratives.

**User + product + business.** Moved Intel's product strategy (e.g., low-power Atom chips for text-on-phone markets; smart TV) by translating cultural insight into market and architecture decisions — proof that ethnography drives the roadmap, not just the UI.

**Media diet / roots.** Cultural anthropology, design ethnography (her 1999 "Design Ethnography" with Salvador & Anderson), the Xerox PARC corporate-ethnography tradition, cybernetics. Watch: her TED talks and Boyer Lectures.

**Caveat.** Her later academic-leadership tenure ended in public controversy (ANU Vice-Chancellorship, resigned Sept 2025) — noted for completeness; it doesn't diminish her foundational research contribution.

**Single best insight.** Technology doesn't have a future on its own — culture decides what people will actually do with it, so study the culture first.

---

## 11. Liz Sanders — Generative & Participatory Research

**Proof of mastery.** Founder of MakeTools; *Convivial Toolbox* (with Pieter Jan Stappers, 2012); pioneer of **generative design research**; PhD in experimental psychology + BA in anthropology; professor at Ohio State.

**Core philosophy.** People are "experts of their experiences" and should *co-create*. Tap **tacit** (known but unspoken) and **latent** (subconscious, pre-verbal) needs that observation and interviews alone can't reach.

**How the mind works — say / do / make.** Saying (interviews) and doing (observation) are *not enough*; **making** (generative tools) reveals what people can't articulate. Generative research explores *what to design*; traditional research explores *how to design it*. "Always go one or two steps bigger" to frame the exploration.

**Method signature.** Participatory **co-creation workshops**; **generative toolkits** (collages, mapping, making exercises); the trio of **probes, toolkits, and prototypes** as three ways into "making." Future-oriented, front-end-of-design.

**What she sees that others don't.** That the most valuable needs are *pre-verbal* — accessible only when you give people creative tools to express what they cannot say or even consciously know.

**User + product + business.** Generative work de-risks the *fuzzy front end* — it tells you what's worth building before anyone specs a feature.

**Single best insight.** People can't tell you their deepest needs — but give them something to *make*, and they'll show you.

---

## 12. Susan Weinschenk — "The Brain Lady"

**Proof of mastery.** PhD in psychology; *100 Things Every Designer Needs to Know About People* (and *100 More*), *Neuro Web Design*, *How to Get People to Do Stuff*; CEO/Chief Behavioral Scientist at The Team W.

**Core philosophy.** "Designing without understanding what makes people act the way they do is like exploring a new city without a map." Apply peer-reviewed psychology and neuroscience *directly* to design decisions.

**How the mind works.** Reason from cognitive/perceptual research and translate it into design takeaways: peripheral vision drives where central vision looks; people hold ~4 items in working memory; confirmation bias shapes what users notice; people satisfice and click happily as long as each step gives the right scent of information; the need to belong is "wired into our brains."

**Method signature.** Synthesize the research literature into *actionable, cited heuristics*; behavioral-science-informed design and persuasion.

**What she sees that others don't.** The *unconscious, biological* drivers of behavior that surface-level usability misses — why people act, beneath what they'll tell you.

**User + product + business.** Behavioral science as a design and persuasion lever — designing *with* how the brain works rather than against it.

**Media diet / roots.** Behavioral psychology, neuroscience, human factors. Read: *100 Things…*, *How to Get People to Do Stuff*.

**Single best insight.** Most behavior is unconscious — design for the brain people actually have, not the rational one they think they have.

---

# The Lineage — Where These Minds Came From

The masters didn't appear from nowhere. These six (and the fields behind them) are the intellectual roots; cite them when you want to show *why* a principle is load-bearing.

## Lucy Suchman — Situated Action
Xerox PARC anthropologist; *Plans and Situated Actions* (1987); ACM SIGCHI Lifetime Research Award (2010). Her proposition: **human action is *situated* — improvised from context — not the execution of a pre-formed plan.** "Plans are resources for situated action, but do not in any strong sense determine its course." Her video studies of users (including PARC's own scientists) struggling with a Xerox copier brought ethnography to engineers and gave HCI its intellectual license to *observe what people actually do in context*. (The popular "big green button" origin story is a documented myth — the real contribution is the situated-action critique.) **Why it matters:** this is the deep root under "Say ≠ Do" and "go to the context."

## Hugh Beyer & Karen Holtzblatt — Contextual Design
Turned ethnography into a *repeatable industry method*. **Contextual Inquiry** + **Contextual Design**, built on the **master/apprentice model** (the user is the master craftsperson; you apprentice to watch real work) and four principles — **context, partnership, interpretation, focus**. Holtzblatt developed it at Digital Equipment Corp in the 1980s to "fit the time and resource constraints of engineering." **Why it matters:** the practical bridge from anthropology to a method a product team can actually run; the source of work models and journey modeling.

## Kahneman & Tversky — The Biased Mind
Heuristics-and-biases program; prospect theory; **System 1 / System 2** (*Thinking, Fast and Slow*, 2011). Gave UX its model of the *irrational, biased, satisficing* user. NN/g cites Kahneman directly (e.g., grounding first-impression guidance in fast/automatic System 1 vs. slow/effortful System 2). **Why it matters:** the foundation under Weinschenk, under "Say ≠ Do," and under every design that accounts for cognitive bias. *Caveat:* several priming studies failed to replicate (acknowledged by Kahneman in 2012); the core two-system framework and major biases remain well-supported — treat single studies skeptically.

## Brenda Laurel — Design as Theatre
*Computers as Theatre* (1991); *Design Research: Methods and Perspectives* (2004). Brought dramatic theory, engagement, and a *pluralistic* view of qualitative/cultural design-research methods. **Why it matters:** legitimized engagement and narrative as design concerns, and method-pluralism as a stance — there is no one right way to know the user.

## Jared Spool — Research as Business Value
Founded UIE (1988); co-founded Center Centre. Champion of UX education and of the argument that research's job is to make the organization "the world's foremost experts on their users." **"The $300 Million Button"** (UIE, 2009): replacing a "Register" wall with a "Continue" guest-checkout option lifted purchases 45% — ~$15M the first month, ~$300M the first year. Also challenged the "five users is enough" rule for *complex* sites ("nowhere near enough"). **Why it matters:** the clearest case that research and design decisions are business decisions — and a corrective to over-applying small-n rules.

## Leah Buley — The Team of One
*The User Experience Team of One*. Democratized practice for *solo* practitioners and small teams: lightweight methods, the "alternative close" for winning buy-in, principles over process, "bring people on the journey with you." **Why it matters:** the playbook for doing real research with no budget, no team, and skeptical stakeholders — i.e. most real situations.

---

## Defensible additions (noted, not profiled)
Space, not merit, kept these out of the deep dive. Reach for them when relevant: **Whitney Quesenbery & Dana Chisnell** (usability, civic UX, plain language — *A Web for Everyone*, *Storytelling for User Experience*); **John Whalen** (*Design for How People Think* — cognitive psychology in UX); **Cennydd Bowles** (*Future Ethics* — ethics and research); **Nancy Dougherty** and the behavioral-design lineage. **Alan Cooper** and **Brenda Laurel** are design figures who *shaped* research rather than researchers per se — included for their influence on how research is framed (personas; design-research methods).
