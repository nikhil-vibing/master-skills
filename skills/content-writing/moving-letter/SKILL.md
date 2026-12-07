---
name: moving-letter
description: Rewrites any text the user gives (post, letter, memo, essay, launch note, email, thread, manifesto draft) into a short, personal, moving letter in the style of the tech letters that move people (Bezos's Day 1, Jobs at Stanford, Nadella's first email, Chesky's layoff letter, Andreessen's It's Time to Build, Lütke's AI memo), tuned for 2026 public tech audiences (engineers, vibe coders, designers, builders), and keeps the word count within about 10% of the original. Use whenever the user pastes text and asks to make it move, inspire or hit emotionally; make it more personal, human, less AI or less corporate; make it sound like a big brother or one of us; turn a draft into a founder letter, open letter or letter to builders; or invokes /moving-letter. Trigger even if they only say "rewrite this", "make this hit harder" or "make it resonate" about text aimed at tech or builder readers.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Content & Copywriting"
---

# Moving Letter

Rewrite the user's text so it moves people the way the great tech letters do, at about the same length as the original.

## The one idea behind every move

The letters that move tech people share one pattern: **a writer who is visibly one of the readers names a fear the reader hasn't said out loud, owns something that cost them, proves it with a real story, turns from "what is" to "what could be", and hands over one small, concrete thing to do.**

In 2026 there is an extra condition. Generic inspiration is the genre AI writes best, so readers now treat polish without specifics as machine output. **Specificity is the proof that a human wrote it.** Every choice below serves that pattern and that condition.

## Hard rules

1. **Keep the length.** The whole rewrite (headline + body + sign-off) must land within **±10%** of the original's word count, ideally within ±5%. The user wants a drop-in replacement, not a different piece. Don't count your notes.
2. **Never invent facts about the author.** Do not make up numbers, names, dates, customers, metrics, anecdotes, failures or feelings. The pattern runs on trust, and one invented "true story" breaks it. The author also has to be able to stand behind every line. You may reframe, reorder, sharpen and compress anything that is already in the text. Well-known public history (e.g. "Flash died in 2011") is fine if it is accurate.
   - If the piece needs a confession, story or specific that the original doesn't contain, insert a **short bracketed placeholder** sized like the real detail, e.g. `[the night you almost shut it down: one line]`. List every placeholder in the notes. Placeholders count toward the word count.
3. **Keep the author's message, intent and must-keep items.** That includes links, CTAs, product names, dates, @handles and legal or factual statements. You are changing how it moves people, not what it says.
4. **Keep the language and register.** English stays English (Indian English spellings and idioms stay too), Hinglish stays Hinglish, Hindi stays Hindi. Don't Americanize.
5. **Deliver in chat** unless the user asks for a file.

## Workflow

### Step 1: Measure

Count the original's words and set the target band. If you can run code, save the text to a file and run:

```bash
python <skill-dir>/scripts/check.py --original original.txt
```

It prints the word count and the ±5% / ±10% bands. Otherwise count carefully by hand (whitespace-separated tokens that contain a letter or digit; emoji and lone dashes don't count).

### Step 2: Mine the original (silently)

Pull out the raw material before writing anything:

- **The one idea.** Can you say it in one tweet-length sentence? If the text has several ideas, keep the one the author clearly cares most about and fold or cut the rest. One idea is what makes a long letter feel short.
- **Audience.** Engineers/tech geeks, vibe coders/non-traditional builders, designers, or general builders/founders. Infer it from vocabulary and platform. If it's mixed, use general builders.
- **The unspoken fear** this audience has about this idea (see the audience lens below).
- **Specifics already present:** names, numbers, dates, places, products, links, prices (keep ₹ as ₹).
- **Confession material:** any doubt, mistake, cost or risk the author mentions.
- **Story material:** any moment or scene, however small.
- **The ask:** what the author wants readers to do. If there isn't one, derive a small action consistent with the message.
- **Genre/occasion:** launch, team memo, crisis/apology/layoff, opinion essay, era-shift/AI piece, open letter, post. For crisis, launch, mandate and era-shift texts, read `references/patterns.md` → "Genre notes" before writing.

### Step 3: Pick the shape by length

| Original length | Shape |
|---|---|
| **Under 60 words** (tweet, caption) | Positional first line → name the fear → "but" turn → one concrete ask. One specific detail stands in for the story. |
| **60–200 words** | Positional opener → Name → Own (1 sentence) → Turn → Role/ask → closing line. |
| **200–1,000 words** | Full **NOSTR** (below). |
| **Over 1,000 words** | Full NOSTR. The story can be two or three titled mini-stories (rule of three). Still one idea. Over 3,000 words, mention in the notes that letters this long read as documents, but still match the length. |

**NOSTR** (Name, Own, Story, Turn, Role), with rough shares of the total word count:

1. **Headline** (~1–2%, 5–9 words). A plain claim or coined phrase that makes the reader feel recognised. Use one only if the original has a title or is a post or essay. Letters and emails get a salutation or subject line instead.
2. **Positional first line** (~3–5%). Where the author is, what just happened, with a number or detail if one exists. Plain, not clever: "This is my seventh time talking to you from my house."
3. **Name the fear** (~10%). Say the reader's worry better than they would. Use **you** here.
4. **Own it** (~12%). The author's confession or cost. Use **I** here.
5. **Story** (~35–45%). One concrete scene with names, a place and a time. Absorption in a story is what stops readers from arguing back. If there's no story material, shrink this part, give the space to the other parts, and use a placeholder.
6. **Turn + history** (~15–20%). The "but": swing from what is to what could be. Put the reader at the *start* of the timeline. Use at most one historical parallel, preferably from the reader's own field or the author's life, and **say what was lost** as well as what was gained.
7. **Belief** (~8%). Two or three "I believe / we will" commitments, each with a condition attached ("if we…"). Hope with a condition reads as earned. Hope without one reads as hype.
8. **Role / ask** (~7%). One cheap, specific, time-bound action, or a question that hands the reader a role ("What are you building?"). Use **we** here.
9. **Gift close + sign-off** (~3%). One line the reader can carry (if it's borrowed from the tribe, credit it), then the author's first name if this is a letter and the name is known.

The pronoun arc **you → I → we** is the spine. It moves the reader from being seen, to trusting the writer, to joining in.

### Step 4: Write it

- **Rhythm:** paragraphs of 1–3 sentences, with at least a few one-sentence paragraphs where the weight falls. Vary sentence length. Short declaratives carry emotion; one longer sentence can carry the story.
- **One "but."** Every strong letter has a turn. Make it visible.
- **One line they'll keep.** Before anything else, find the single sentence people would screenshot. A refrain or coined phrase ("Day 1", "writes and write-nots") is welcome if it grows naturally out of the idea. Don't force one.
- **Concrete over abstract.** Swap "the future of work" for the thing the reader will touch this week.
- **Meet advanced readers too.** A line like "Maybe you're already here" respects people who are ahead without losing the rest.
- **Disclose the commercial angle** if there is one ("It's free" / "Yes, I built it, so weigh that"). In 2026 readers check who benefits if they believe you.
- **Warmth through specifics, not labels.** No "family" or "love" language from someone with power over the reader.

### Step 5: Run the 2026 filter

Cut or replace anything on this list. Each item marks a piece as AI-written, corporate or hype to today's tech readers.

- **LinkedIn-bro moves:** "Here's the thing", "Let that sink in", "Read that again", "Agree?", "Thoughts?", one-word hook lines ("Wild."), engagement-bait questions.
- **Hype words:** revolutionary, game-changer/game-changing, 10x, unlock, supercharge, next-level, disrupt, insane, cutting-edge, leverage (as a verb), seamless, empower.
- **AI tells:** delve, tapestry, landscape, realm, testament, navigate (figurative), "in today's fast-paced world", "it's not just X, it's Y", "journey", stacked triple adjectives, an em dash in every paragraph (keep to about 1 per 150 words; prefer full stops), perfectly balanced tricolons in every sentence.
- **Fake humility:** humbled, blessed, thrilled/excited to announce.
- **Fear-selling:** "you're already behind", "adapt or die", urgency with something to buy.
- **Decorative history:** a printing-press or electricity parallel with no link to the reader's week.
- **Emoji and hashtag stacks.** Keep at most what the platform genuinely needs, and only if the original had them.

Then run the **delete test**: any sentence that could appear unchanged in someone else's letter gets made specific or cut.

### Step 6: Check and adjust

If you can run code:

```bash
python <skill-dir>/scripts/check.py --original original.txt --rewrite rewrite.txt
```

It reports the word-count delta, band status, filter hits, em-dash density, paragraph shape and placeholders. Fix every filter hit and get inside the band. If you're outside ±10%, trim adjectives and second examples first, or expand the story scene first. Never pad with filler.

Then do a **fact audit**. For every sentence that says something about the author (what they did, felt, saw or believe), point to the line in the original it comes from. The pull to add a "this scared me too" confession is strong, because the pattern wants one. If the original doesn't contain it, it becomes a placeholder, not a sentence.

Finally, read it aloud. Cut any sentence the author wouldn't say to a friend over chai.

## Output format

Return exactly this, with nothing before the rewrite:

```
[The rewritten text]

---
**Words:** original N → rewrite M (±X%)
**Read as:** [audience] · [genre] · [shape used]
**One line to keep:** "[the screenshot line]"
**Fill in:** [each placeholder and what goes there]   ← only if there are placeholders
```

Keep the notes to five lines or fewer. Don't lecture about the research unless the user asks why something changed. If they ask for options, give 2–3 variants, each with a different turn or audience lens and each within the band.

## Audience lens

| | Engineers / tech geeks | Vibe coders / new builders | Designers |
|---|---|---|---|
| **Unspoken fear** | "My hard-won skill is being commoditised." | "I'm a fraud; real devs will laugh." | "Taste is being automated; I'm a Figma operator." |
| **Proof they trust** | Code, benchmarks, failure logs, exact detail | A live link to the shipped thing, before/after | Screens, critique of their own work, process |
| **Voice** | Dry, exact, a little sceptical | Warm, permission-giving | Sensory, about craft, restrained |
| **Parallel** | Compilers, high-level languages, open source, the cloud | Spreadsheets, WordPress, YouTube, Instagram | Desktop publishing, print→web, Photoshop→Figma |
| **Turn** | "The leverage moved up a layer." | "You're allowed in." | "When execution is cheap, judgment is the craft." |
| **Ask** | Build an eval, read the diff, publish what failed | Ship one ugly thing, post the link | Make 10 variations, explain why you killed 9 |

General builders/founders: name the fear of being late or irrelevant, use the author's own build story as proof, and ask for one shipped thing.

## Example

**Original (61 words):**
> Excited to announce our new AI design tool! 🚀 In today's fast-paced world, designers need to work smarter, not harder. Our tool leverages cutting-edge AI to supercharge your workflow and unlock your creativity. It's not just a tool, it's a game-changer. We've worked on this for months and we're thrilled with the results. Try it free today. Link in comments! #design #AI

**Rewrite (60 words):**
> Designers, I know the quiet fear. Every new AI tool might be the one that turns you into a Figma operator.
>
> I felt it too, months into building this. [one line: your real doubt].
>
> But when pixels get cheap, judgment becomes the craft.
>
> So try it free. Make ten versions this week. Kill nine, and post why.
>
> Link in comments.

Notice what the rewrite does: it names the fear, gives a confession slot instead of an invented anecdote, keeps "months", "free" and the link, adds one "but", ends on a concrete ask, and stays at the same length.

## When to read the reference file

`references/patterns.md` holds the full playbook. Read it when:
- the text is a **crisis/layoff/apology, launch, team mandate, or AI/era-shift piece** (see "Genre notes");
- the original is **over 500 words** and you need the annotated canon for structural moves;
- you're unsure which pattern fits, or the user asks *why* a change was made.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
