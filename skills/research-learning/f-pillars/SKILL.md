---
name: "f-pillars"
description: "Finds the few big ideas (in Charlie Munger's sense) that carry a field, plus the best verified books, free MIT, Harvard, Oxford or Yale lectures, YouTube playlists and articles to learn them. Use when someone names a field and wants its fundamentals, pillars, core ideas, mental models or a learning path."
license: "MIT. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing)."
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Research & Learning"
---

# F-Pillars

Input: a field ("behavioural economics", "supply chain", "typography"). Output: the ranked big ideas that hold the field up, each written so it can be used on a real decision, and a short shelf of checked resources to learn them from.

The value is in the narrowing. Anyone can list thirty concepts. The user wants the few that make the other twenty-five easy, and proof that they were chosen rather than guessed.

## What counts as a big idea

Work from what Munger actually said, because the popular version is wrong. In his 1994 USC talk he said 80 or 90 models **across all fields together** carry about 90% of the load, and only a handful of those carry very heavy load. He never said each field has 2 to 5 ideas that explain 80 to 90% of it.

So:

- Expect 5 to 12 pillars per field, ranked, with the heaviest 3 marked. Let the evidence set the number.
- Never put a percentage on how much of the field a pillar "explains". Nobody has measured that. Give a rank and a reason.
- A big idea is a principle that explains, predicts and travels to other fields. It is not a tool, a tactic, a framework's brand name or a trend.
- Credit each idea to the most basic field it comes from (Munger's "full attribution" rule). If a marketing idea is really psychology, say so. This shows the user which ideas they get for free in the next field.

## Pipeline

```
1 FRAME      field, purpose, target level
2 MASTER     run the master skill to find who really knows this field
3 LONGLIST   20 to 40 candidate ideas from independent sources
4 NARROW     test, merge, cut, rank
5 ORDER      flat list or prerequisite chain
6 CARDS      write each pillar so it can be used
7 SHELF      find and check the resources
8 STOP LINE  how much is enough
9 CHECK      then deliver
```

**Quick mode** ("just list them"): 3 masters, top 5 pillars, one line and one question each, 5 resources. **Full mode** is the default.

If the session limits web lookups, split them roughly evenly between steps 2, 3 and 7. Step 7 is the one that tends to get starved, and it is where wrong links come from.

## 1. Frame

Write one line: the field, what the user wants it for, and the level they need. If they did not say, assume level 3, "able to decide" (see step 8), say so, and carry on.

Ask a question only when the field name has two real meanings ("design", "security") or is so wide that the answer would be useless ("science"). Then offer 3 or 4 narrower cuts. One question, not an interview.

## 2. Master research, always first

Invoke the `master` skill with the Skill tool (it may be listed with a prefix, such as `research-learning:master`) before writing down a single idea. Starting from your own memory gives the average textbook answer. Starting from the people who shaped and used the field gives the load-bearing one.

Pass it a brief like this:

> Context: [field], studied for [purpose]. Goal: identify the few principles this field rests on. Find 4 to 6 masters in these groups: (a) people who founded or reshaped the field, (b) its best teachers, (c) practitioners who used its ideas to win something measurable, (d) one serious critic of the field. For each: what they treat as fundamental, in their own work, and what they say beginners waste time on.

How to run it inside this skill:

- Use its DECODE, DISCOVER, STUDY and EXTRACT phases. Skip its roster confirmation and PAUSE. The user asked for finished pillars, and the roster appears in the output, where they can object to it.
- Keep its filters: proven, documented, transferable, diverse.
- What you need back is its **consensus** (candidate pillars), its **divergence** (candidate frontier topics) and its named sources.

If the master skill is not available, do the same four phases yourself with web search and say that you did.

## 3. Longlist

Add to the masters' consensus from sources that did not copy each other:

1. Contents pages of 3 or more standard textbooks, at least one of them free.
2. 2 or more university syllabi.
3. How experts sort problems. Experts group problems by underlying principle, beginners by surface features (Chi, Feltovich and Glaser, 1981), so the categories practitioners use are strong candidates.
4. A concept inventory or a standard exam, if the field has one. These test what teachers think must not be missed.
5. The problem that created the field. The founding question usually points at the heaviest idea.

Aim for 20 to 40 candidates. Next to each, note how many independent sources treat it as central.

## 4. Narrow

This is the core of the job. Go through the candidates in this order.

**Merge.** Two names for one idea become one entry.

**Remove what is not an idea.** Tools, formulas, software, job tasks and brand-name frameworks come out. If a framework holds a real principle, keep the principle and drop the name.

**Separate the frontier.** If experts from rival schools still argue about it, it is not a pillar. Put it in a short "still being argued" list so the user recognises the debate and does not build on it.

**Test what is left.** Score 0, 1 or 2 on each:

| Test | Ask |
|---|---|
| Reach | How much of the field does this explain? |
| Load-bearing | Take it out. Do other ideas stop making sense? |
| Prediction | Does it tell you something you could check? |
| Agreement | Do rival schools accept it? |
| Durability | Has it survived decades of attack, or is it new and fashionable? |
| Travel | Does it explain something outside this field? |
| Shift | Does learning it change how everything else in the field looks? |

An idea scoring 0 on Load-bearing or Agreement is out, whatever its total. The scores are a thinking aid. Do not present them as measurements; present the rank and the one reason behind it.

**Rank by load** and mark the top 3.

**Keep the cut list.** Show 5 to 8 of the strongest ideas that did not make it, with a reason of a few words each. It is the best evidence that narrowing happened, and it lets the user overrule you.

## 5. Order

Decide which shape the field has:

- **Flat** (economics, design, marketing): pillars can be learned in almost any order. Give the order by load.
- **Chain** (physics, mathematics, much of engineering): later pillars cannot be reached without earlier ones. Give the chain, name the gatekeepers (calculus, linear algebra) and say honestly what can be understood in words alone and what cannot.

## 6. Pillar cards

```
[rank]. NAME  (home field if borrowed)
In plain words      one sentence a 12-year-old could follow
Why it is true      the cause, step by step
Holds when          the conditions it needs
Breaks when         a known failure, with a real case
In this field       one concrete example, with a number where possible
Somewhere else      one example from a different field
Question to ask     the single question it puts in your head
Pulls against       the pillar or habit it conflicts with
Evidence            who established it: strong, mixed or thin
Learn it here       the exact chapter, lecture or article from the shelf
```

Three lines matter most. **Why it is true**, because people feel they understand things they cannot explain (Rozenblit and Keil, 2002), and writing the mechanism exposes that. **Somewhere else**, because ideas rarely carry over to a new situation unless the learner has compared examples from different settings (Gick and Holyoak, 1983). **Breaks when**, because most expensive mistakes come from a sound model used outside its conditions.

## 7. The shelf

### Rules

- **No link from memory.** Every resource must have been opened, or seen in live search results, in this session. Never guess a YouTube playlist ID or a course URL. If something could not be checked, leave it out or mark it "not checked".
- **Say what is really there.** Many famous course pages hold only slides and notes. MIT OpenCourseWare pages list "Learning Resource Types"; look for "Lecture Videos" before calling anything a lecture course. (MIT 15.810 Marketing Management, for example, has notes and assignments and no lecture videos.)
- **Take the newest good version.** Universities re-record courses, and the old playlist often says "view newer version" in its description.
- **Look at the famous universities first, then rank by learning value.** The user asked for MIT, Harvard, Oxford and similar, so search them. Order the final list by how well real learners say it teaches, and put a lesser-known source above a famous one when it is better. If no top university has a good free course on the field, say that plainly.
- **Free before paid**, each tagged Free, Free to audit or Paid. Only legal sources, no pirated PDFs.
- **Fewer is better.** 8 to 12 items in total. A list of forty is a way of not choosing.

### Finding YouTube playlists

Search with results limited to youtube.com if the search tool allows it, using the course name, the lecturer and "playlist". Playlist pages often cannot be read in full, so confirm the title, lecturer and year from the search result, and link the official course page beside it.

### Where to look first

| Source | Good for |
|---|---|
| MIT OpenCourseWare (ocw.mit.edu) and MIT Learn | Sciences, engineering, economics, some management |
| Open Yale Courses (oyc.yale.edu) | Humanities, economics, psychology, physics |
| Harvard (pll.harvard.edu and its YouTube channels) | Statistics, computer science, public courses |
| Oxford podcasts (podcasts.ox.ac.uk), Stanford Online | Philosophy, mathematics, AI, engineering |
| NPTEL and SWAYAM | Full IIT and IIM lecture series, strong for technical and management subjects |
| CORE Econ, OpenStax, LibreTexts, The Feynman Lectures | Free full textbooks |
| Stanford Encyclopedia of Philosophy, survey papers | Careful overviews of one idea |
| Learner reviews: Class Central, Goodreads, forums | Checking whether it really teaches |

Reddit usually cannot be opened directly. If learner opinion would change the ranking, offer to run the `gemini-reddit` skill if it is available.

### Shelf layout

```
START HERE     1 item, the single best first step, and why
CORE TEXT      1 or 2 books: which chapters, which to skip
LECTURES       2 or 3 courses or playlists: university, lecturer, year, video or notes
ARTICLES       3 to 5, each tied to one pillar
PRACTICE       problem set, exam, concept inventory or real exercise
CRITIC         1 item that argues against the field's favourite ideas
```

Each line: title, author, link, Free or Paid, rough time, which pillars it teaches, one reason to pick it. Every pillar must be covered by something. If one is not, say so.

## 8. The stop line

| Level | You can | Test |
|---|---|---|
| 1 Literate | Follow a popular explanation | Say each pillar in one line from memory |
| 2 Conversant | Question a practitioner usefully | Explain each mechanism aloud without notes |
| 3 Able to decide | Make and judge decisions in your own work | Argue the opposite side well; used on 3 real decisions |
| 4 Professional | Do the work unsupervised | Others rely on or pay for it |

State which level the user needs and which pillars and resources get them there. Then give the stop signal: new material mostly repeats what they know, and more detail would not change a decision. Mark any time estimate as an estimate.

For fields that punish shallow knowledge (medicine, law, structural safety, tax, borrowed money, security), say that level 2 is the target for a non-professional and that real decisions go to a qualified person.

## 9. Output

```
# [Field]: the ideas that hold it up
The short version    heaviest 3 pillars in 3 sentences
The pillars          ranked table: pillar | in plain words | question to ask
Cards                one per pillar
Order to learn       flat or chain, with gatekeepers
What was cut         5 to 8 near misses and why
Still being argued   2 to 4 live debates
The shelf            checked resources
Where to stop        level, test, stop signal
First week           3 to 5 small actions, one on a real decision of the user's
Margin note          masters studied, weakest pillar, what could not be checked
```

This is something the user will come back to, so deliver it as a document if the session can make one, with the short version in the reply. In quick mode, answer in the reply.

For two or more fields, run each separately, then add one table of the pillars they share. Shared pillars are the ones worth learning first.

### Check before sending

- Did the master research run before the longlist?
- Would removing each pillar really damage the field?
- Is any pillar a tool, a trend or a brand name in disguise?
- Is every link checked this session, and labelled video, notes or book correctly?
- Is there any invented percentage or quote?
- Can each question be asked of a decision the user faces this week?

## Example of narrowing: microeconomics

- "Prices as signals" and "supply and demand": merged.
- "Cobb-Douglas function": cut, a tool.
- "Porter's five forces": brand name. The principle underneath, that profit attracts competition unless something blocks it, stays.
- "How far minimum wages cost jobs": moved to still being argued.
- "Incentives": kept near the top. Remove it and half the field stops predicting anything. Credited jointly to psychology.
- "Opportunity cost": kept, heavy load. Question to ask: what is the best thing I am not doing because I am doing this?

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · MIT License*
