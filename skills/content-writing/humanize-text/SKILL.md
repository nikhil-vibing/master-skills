---
name: humanize-text
description: "Rewrite any text so it reads like a real person wrote it, keeping every fact and staying within about 10% of the original word count. Removes the tells readers use to spot AI writing (words like delve, pivotal, crucial, tapestry; 'it's not X, it's Y' flips; reflexive lists of three; 'The result?' reveals; tidy summary endings; bold, headings, emoji and bold-label bullets; em-dash habits; chatbot leftovers) and adds what makes writing feel human: plain verbs, uneven rhythm, the point up front, a clear stance and concrete detail from the source, never invented. Use whenever the user pastes or uploads text and asks to humanize it, make it sound human, natural, less AI, less robotic, less ChatGPT or less corporate, de-slop it, remove the AI tone, or make it sound like them: LinkedIn posts, emails, articles, blogs, essays, captions, web copy, reports, notes, including drafts Claude wrote. Also on /humanize-text or a bare 'humanize this'. For a formatted .docx, rewrite here and use humanize-docx for the file."
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Content & Copywriting"
---

# Humanize text

Rewrite a piece of text so a sharp reader would believe one specific person typed it, while keeping its meaning, every fact, and roughly its length.

Why the approach is built this way: in a 2025 study (Russell, Karpinska and Iyyer, ACL), people who use ChatGPT a lot for writing identified AI-written articles almost perfectly, even after "humanizer" tools had been run on them. Asked how they knew, they mostly pointed to vocabulary (53% of explanations) and sentence structure (36%). Formatting came up in only 15%. So stripping bold and bullets is the easy 15%. The work that matters is in the words and the sentence patterns, and in giving the text things a machine doesn't supply: specifics, a point of view, uneven rhythm. It's also worth doing well because readers trust and like text less once they suspect it was AI-written, and that penalty is hard to undo.

## What done looks like

- Same meaning. Every fact, number, name, quote, link, handle, hashtag and call to action from the original is still there. Nothing is invented.
- Word count within ±10% of the original (aim for ±5%), unless the user asked for a different length.
- Same language, same point of view (I / we / they), same register, unless the user asked to change them.
- No AI vocabulary clusters, stock phrases or tell-tale sentence patterns. No decoration the content doesn't need.
- It reads like one person, not like a template that's been loosened.

## Workflow

### 1. Frame the job

Read the whole text first. Work out:
- **Format and reader**: LinkedIn post, email, article, essay, caption, website copy, report section, notes. Who will read it?
- **Register**: casual, professional, or formal/academic (see the table in step 4).
- **Voice**: whose voice is it? If the user has shared samples of their own writing in this conversation, use them as the model: their sentence length, punctuation habits, contractions, and words they use.
- **Length target**: count the original's words and set the range (±10%).

Don't ask clarifying questions unless the text is missing or genuinely can't be classified. A rewrite they can react to is more useful than a question.

### 2. Diagnose

If code execution is available, save the original to a file and run:

```bash
python scripts/check.py original.txt
```

It lists AI vocabulary, stock phrases, sentence patterns, opening and ending tells, decoration and rhythm. Without code execution, go through `references/tells.md` by eye. Either way, note the three or four habits that most define this text. Those are what to break.

### 3. List what must survive

Before rewriting, note every fact, number, date, name, product, quote, link, handle, hashtag, deadline and call to action. Quoted words stay word-for-word. This list is what you check against at the end, and it keeps the rewrite honest when you start cutting.

### 4. Rewrite the words (this is most of the job)

Rewrite from the meaning rather than editing line by line. Line edits keep the original's skeleton, and the skeleton (the sentence patterns, the symmetry, the order) is a large part of what gives AI text away.

**Lead with the point.** The first sentence carries the most useful or interesting thing in the source: the result, the number, the decision, the ask. AI text tends to build up to it. The first words of each paragraph should carry information too, because that's where scanning readers look.

**Remove** the vocabulary, stock phrases and patterns listed in `references/tells.md`. The ones that matter most:
- contrast flips: "it's not X, it's Y", "isn't just X, it's Y", "not only... but also"
- negation runs: "No X. No Y. Just Z."
- reveal questions: "The result?", "The catch?"
- reflexive groups of three, especially parallel ones
- stock transitions at the start of sentences (Moreover, Furthermore, Additionally, Notably)
- "serves as / stands as / boasts / features" where "is" or "has" works
- warm-up openers and summary endings
- chatbot leftovers (I hope this helps, feel free to, Great question)

**Use plain words.** Say "is", "has", "uses", "says". Call a thing by the same name each time instead of rotating synonyms.

**Make abstractions concrete, from the source.** Where the original says "fostering genuine connections" or "robust communication tools", say what that means in practice, using what the source says or directly implies. If the source has specifics buried in the middle, bring them forward.

**State the stance the source already has.** If the original recommends, believes or warns something, say it plainly in the author's voice: "I think", "I'd cut this", "this is the one to watch". If the source is neutral (a notice, an explainer, a report of facts), keep it neutral and don't add "I".

**Vary the rhythm.** Mix very short sentences with long ones. Don't let three sentences of similar length run together. Let paragraphs be different lengths, including one-liners. Use the number of list items the content has, not three by default.

**End when the point is made.** Close on the last real point, a next step, or the original's call to action in plain words. No recap.

**Never invent.** No new numbers, names, examples, anecdotes, quotes, results, credentials or experiences, however natural they'd make it sound. Invented detail is a factual problem first, and humanizers that add "lived experience" are known to produce made-up people, which careful readers catch.

**Skip the surface tricks.** Don't add typos, slang the author wouldn't use, lowercase-everything, or stock casual openers like "ok so", "honestly", "here's the thing", "look,". They fool careless readers and nobody else, and they turn into a new template. A casual word is fine where the author would actually use it.

Match the register:

| Register | Typical texts | Contractions | First person | Asides and fragments |
|---|---|---|---|---|
| Casual | social posts, captions, Slack, personal blog | yes | if the original has a person behind it | yes, sparingly |
| Professional | emails, reports, proposals, website copy, docs | mostly | if the original has it | occasional |
| Formal | academic writing, legal, official notices | rarely | only if the original has it | no |

### 5. Rewrite the layout

Treat decoration as something the content has to earn:
- No bold, or one place the writer would genuinely flag.
- No headings in short pieces. In long pieces (roughly 600+ words) whose original had headings, keep fewer and use sentence case.
- Turn bold-label bullets ("**Speed:** ...") into prose. Keep plain hyphen lists only for real lists people will scan: steps, items, options.
- Remove emoji. On a casual social post where the author used them, one at most, never as bullets.
- One em dash per piece at most. Use full stops, commas, colons or brackets instead.
- Keep hashtags, handles and links from the original, in the same place (end of post for social).

### 6. Match the length

The user wants a drop-in replacement: the same slot, the same post limit, the same page space. Cutting padding usually shrinks AI text by 10–30%, so the length has to be won back on purpose.

Honest ways to add words, all drawn from the source:
- unpack an abstract claim into what it means concretely
- spell out the reasoning ("because...", "so...") the source only gestures at
- state the stance or recommendation the source implies
- bring forward and explain a detail the original buried
- turn a vague invitation into a specific one ("any feedback" becomes "tell me if one of these is the wrong bet")

If you're over the range, cut the weakest sentence, not the specifics.

If the source is so thin that reaching the range would mean inventing material, stop at the closest honest length and say so in one line. A slightly short, true rewrite beats a padded or invented one.

### 7. Check and fix

```bash
python scripts/check.py original.txt rewrite.txt
```

The report gives the word-count drift against the target range, numbers/quotes/links that went missing, numbers that appeared from nowhere, leftover tells, decoration and rhythm, then a TO FIX list. Fix and re-run until the word count is in range and the fact check is clean. Use judgment on vocabulary flags: "vital signs" in a medical note is fine, and a spelled-out number swapped for digits is not an invented fact.

The script only catches invented numbers. Invented examples, anecdotes and causes slip in more easily, because they're exactly what makes text feel human. So do a provenance pass: for every sentence that says something concrete, point to the part of the original it came from. If you can't, cut it or rewrite it from what the source actually says. (When this skill was tested, the first draft of a rewrite gained a vivid little story about a naming mix-up between designers and developers. The source only said they "finally spoke the same language". The story had to go.)

Then read the rewrite once as a skeptical reader who uses ChatGPT every day. Does any line sound like it could have come from any company or any person? Fix that line.

Without code execution, count words by hand (or estimate per paragraph) and use the TO FIX items above as a checklist.

### 8. Deliver

Give the rewrite ready to paste, with no preamble like "Here's the humanized version". Then one short line:

*Words: 109 → 118*

Optionally, one more line, only when it's useful: the single place where a real detail from the user (a number, a name, what actually happened) would make the piece land harder, or a note that the length came in short because the source was thin. Don't list every change unless the user asks.

When the input contains several separate texts, rewrite each one separately with its own word count.

For long texts (over ~2,000 words), work section by section, keep a running word count, and run the check on each section and on the whole.

If the text arrived as a .docx or PDF, extract it, rewrite it here, and if the user wants a file back, use the humanize-docx skill (or the docx skill with default styles) for the file layer.

## Don't repeat yourself across rewrites

If every rewrite opens on a number, has a three-word sentence in the middle and ends on a short call to action, that shape becomes the new tell. Let the content decide the shape. Vary openings, paragraph patterns and endings from one rewrite to the next.

## Language

Keep the original's language. For non-English text, apply the structural rules (lead with the point, cut patterns and decoration, vary rhythm, don't invent) and skip the English word lists. For Hinglish or other code-mixed text, keep the mix as the author wrote it.

## Limits worth being honest about

- This is about how the text reads to people. AI detectors are probabilistic, misfire on plain human writing (especially non-native English), and change constantly, so don't promise any detector score. If the user asks for one, say the rewrite is aimed at human readers and no score can be guaranteed.
- It's for voice and readability, not for hiding AI use where disclosure is required (graded coursework, some journals and contracts). If that's clearly the request, say so in a sentence and offer the readability rewrite with the user making their own disclosure.
- The word lists date quickly. `references/tells.md` and `scripts/check.py` were last reviewed in October 2026. Sentence patterns change more slowly than vocabulary.

## Reference files

- `references/tells.md`: the full catalogue: vocabulary with plain replacements, stock phrases, sentence patterns with fixes, openings and endings, layout, punctuation and rhythm, human signals to add, and surface tricks to avoid. Read it on every run where you can't use the script, and whenever you're unsure whether something is a tell.
- `references/examples.md`: three verified before/after rewrites (social post, work email, neutral article paragraph) with word counts and notes on what changed and what was left alone. Read the closest one when you're unsure how far to push a register.
- `scripts/check.py`: the checker described in steps 2 and 7.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
