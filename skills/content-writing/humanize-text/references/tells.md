# AI tells and human signals

Last reviewed: October 2026. `scripts/check.py` holds the machine-readable version of these lists. When you update one, update the other.

Word lists go stale fast. Models drop a word once people start mocking it ("delve" fell sharply from 2024 to 2026) and pick up plainer ones ("reframes", "collapses", "persists"). Sentence patterns last much longer, so weight sections 2 and 3 above section 1.

## Contents
1. Vocabulary
2. Stock phrases
3. Sentence patterns
4. Openings and endings
5. Decoration and layout
6. Punctuation and rhythm
7. Human signals to add
8. Surface tricks that don't work

---

## 1. Vocabulary

Replace with the plain word, or cut the word if the sentence works without it. A flagged word isn't always wrong: "vital signs" in a medical note is fine, and "crucial" once in a long technical doc won't sink it. What gives text away is the cluster.

| AI word | Usually means |
|---|---|
| delve, dive into, explore | look at, go through, cover |
| leverage, utilize, harness | use |
| enhance, elevate, bolster | improve, raise, help |
| foster | build, encourage, help |
| crucial, pivotal, vital, paramount | important, or say why it matters |
| robust | strong, reliable, or the actual property |
| seamless, seamlessly | smooth, or "without X", naming the friction |
| holistic, multifaceted | whole, many-sided, or list the sides |
| landscape, realm, space (figurative) | market, field, area, or name it |
| navigate (figurative) | deal with, handle, get through |
| tapestry, testament | cut and say the thing |
| showcase, boasts, features | shows, has |
| unlock, empower | let, help, make possible |
| embark, endeavor | start, try, project |
| underscore | show, make clear |
| transformative, groundbreaking, game-changing, cutting-edge | say what changed and by how much |
| vibrant, bustling, nestled | describe what's actually there |
| streamline | simplify, speed up, cut steps |
| resonate | land, connect, matter to |
| meticulous, intricate | careful, detailed, complicated |
| newer markers: reframes, collapses, persists | fine in a literal sense; watch for them as decoration |

## 2. Stock phrases

Cut these, or rewrite the sentence so it says something specific.

- In today's fast-paced/digital/ever-changing world/landscape/era
- In an era of... / In the realm of...
- It's important/worth noting that...
- When it comes to...
- Plays a crucial/pivotal/key/significant role in
- Serves as / stands as / acts as (say "is")
- A testament to
- At the end of the day
- Let's dive in / Let's break it down / Let's unpack this
- Here's the thing / Here's the kicker
- Unlock your full potential / Take it to the next level
- More than ever / now more than ever
- Whether you're a beginner or a seasoned pro
- Game-changer
- Key takeaways / In conclusion / In summary / To sum up / All in all
- Chatbot leftovers: Great question, Certainly!, I hope this helps, Let me know if you have any questions, Feel free to, Happy to help, As of my last update

## 3. Sentence patterns

These are what experienced readers notice after vocabulary. They survive light paraphrasing, which is why word-swapping humanizers fail.

| Pattern | Example | Fix |
|---|---|---|
| Contrast flip | "It's not just a tool, it's a mindset." / "This isn't about X, it's about Y." | State Y directly. If the contrast matters, give it its own plain sentence. |
| Not only... but also | "not only saves time but also cuts cost" | "saves time and cuts cost", or two sentences |
| Negation run | "No fluff. No filler. Just results." | Say what the thing does. |
| Reveal question | "The result? Retention doubled." | "Retention doubled." |
| Reflexive triad | "fast, reliable, and scalable"; three bullets every time | Use the number of items you have. Two or four is fine. Break parallel phrasing. |
| Stock transitions | Moreover, Furthermore, Additionally, Notably, Importantly | Delete; the order of the sentences already shows the link. Use "and", "but", "so", "also" when a link word is needed. |
| Copula avoidance | "serves as the hub", "boasts three pools" | "is the hub", "has three pools" |
| Elegant variation | the founder, the entrepreneur, the visionary (same person) | Repeat the name. Humans repeat "says"; AI rotates notes/explains/highlights. |
| Hedge stack | "may potentially help to" | Pick one: "may help", "helps" |
| Present-participle tail | "...rising 20%, reflecting strong demand and highlighting..." | Split it. Say what caused what, if the source says so. |
| Faux-depth summary | "This highlights the importance of..." | Cut, or say what the reader should do with the point. |

## 4. Openings and endings

Openings that signal a template: In today's..., Imagine..., Picture this..., Have you ever wondered..., Did you know..., Let's talk about..., restating the question, any compliment to the reader.

Open instead with the most useful or most interesting thing in the source: the result, the number, the decision, the ask. Readers decide whether to keep going within seconds and read the first words of each line most closely.

Endings that signal a template: a paragraph starting Overall / In conclusion / Ultimately / In summary; restating the whole piece; an upbeat moral; "the future is bright"; a rhetorical question added only to drive comments.

End instead on the last real point, a next step, or the original call to action in plain words. Stopping a little abruptly is a human trait.

## 5. Decoration and layout

- Bold: none, or one place where the writer would genuinely flag something.
- Headings: none for short pieces. In long pieces where the original had them, keep fewer and use sentence case ("What we changed", not "What We Changed").
- Bullets with bold labels ("**Speed:** ..."): turn into prose.
- Bullets in general: keep only for real lists, such as steps, items or options someone will scan. Plain hyphens.
- Emoji: remove. Never as bullets. On a casual social post where the author used them, one at most.
- Symmetry: equal-length paragraphs and equal-sized sections look generated. Let paragraph length follow the content, including one-line paragraphs.
- Horizontal rules between every section, callout boxes, tables for non-tabular content: remove.

## 6. Punctuation and rhythm

- Em dashes: one per piece at most. Use a full stop, comma, colon or brackets. A typed " - " is fine where a person would use one.
- Exclamation marks: rarely, and never as the default sentence ending.
- Sentence length: mix very short sentences with long ones. Avoid three similar-length sentences in a row. Expert readers name "short choppy sentences and paragraphs" as a human feature and uniform length as a machine one.
- Contractions: use them unless the register is formal or academic.
- Perfect grammar is fine. Do not add errors.

## 7. Human signals to add

These carry more weight than anything you remove.

- **Specifics from the source**: numbers, names, places, dates, tools, quotes. Move them forward and use them instead of abstractions.
- **A stance**: when the source implies a view or recommendation, state it plainly ("I'd cut this", "this part didn't work"). Leave neutral sources neutral.
- **Plain verbs**: is, has, says, does, makes, uses.
- **Concrete meaning**: replace an abstraction with what it means in practice, using what the source says or directly implies.
- **Reasoning**: a "because" or "so" where the source gestures at a cause.
- **Mixed register**: an informal aside inside otherwise professional prose, where the context allows it.
- **Untidy edges**: an abrupt ending, a short paragraph, an aside in brackets.

## 8. Surface tricks that don't work

- Inserted typos and misspellings: they cost credibility and don't fool careful readers.
- Stock casual openers: "ok so", "honestly", "look,", "here's the thing", "real talk". In a study of expert detectors, the one reader who was fooled by AI text was fooled by exactly this kind of surface informality ("just", "actually", contractions). The others weren't.
- Lowercasing everything, removing all punctuation, slang the author wouldn't use.
- Synonym swapping: it replaces one AI register with another and keeps the patterns in section 3.
- Invented anecdotes, people, quotes, numbers or credentials. Humanizers that try to add "lived experience" tend to invent people with titles like "Dr." and "Prof.", which is its own tell and a factual problem.
- A new signature: if every rewrite ends on a one-word sentence or a "Still..." line, that becomes the template. Vary.
