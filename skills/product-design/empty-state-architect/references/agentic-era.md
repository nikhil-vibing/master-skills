# The agentic era: how AI changes empty states

AI makes it cheap to fill empty space. That is both the opportunity and the risk. The test for every AI fill is simple: **does it help people with what's real, or does it pretend something is happening?**

## Contents
1. Patterns that work
2. Pitfalls
3. Disclosure policy
4. States for agentic products themselves

---

## 1. Patterns that work

**Suggested prompts instead of a blank input.**
Gemini greets the user with four prompts that show the range of tasks; GitLab Duo uses specialised prompts and example interactions as empty-state placeholders. In a community or content app: "Ask the community…", "Introduce yourself in one tap", or AI-drafted questions tied to the creator's niche.

**Recaps and digests.**
Slack AI's channel recaps, thread summaries and daily digest, and Discord's Conversation Summaries, turn missed activity into a compact catch-up card. For live products this is the strongest pattern: an auto-generated recap of the last session (key points, chapter links, questions asked) keeps an ended event useful for days and gives the "Catch up" hero something to show.

**Auto-chaptered replays.**
Split recordings into chapters with titles so a 60-minute replay becomes several entry points for the archive and the feed.

**Starter content, approved by a human.**
Material and Carbon both endorse starter content. AI can draft the welcome post, a first-week challenge, FAQ threads and a suggested session calendar, for the creator or admin to edit and publish under their own name.

**Agents that work for the hard side.**
In Andrew Chen's terms the creator or admin is the hard side. An agent that nudges them ("No class this week. 14 members asked about pricing. Schedule a 20-minute Q&A?") fixes emptiness at its source. This is usually worth more than any member-facing fill.

**Personalised "while you were away".**
On return after a gap, show what changed for this person: replies to their posts, new replays in courses they follow, the next event they set a reminder for.

**Smart onboarding.**
Ask a few interest questions, then use them to choose which starter content, replays and prompts appear in the first session.

## 2. Pitfalls

**Fake people.** Meta launched 28 AI persona profiles in September 2023. In January 2025, after a Financial Times interview drew attention to them, users found stereotyped personas and discovered they couldn't block them. Meta said it had found the blocking bug and removed all of the accounts. In a paid community, synthetic members would land worse, because members and creators are paying for real people.

**Fake presence or counts.** Inflated "online now" numbers, fake attendee counts or bot reactions. Users eventually notice, and the trust cost is permanent.

**A fake "live" badge.** Marking pre-recorded content as live without saying so. YouTube Premieres show the honest version: it's clearly labelled as a premiere, with a countdown and real chat.

**Unlabelled AI posts.** Starter posts or recaps that read as if a person wrote them.

**Hallucinated recaps.** A summary that invents points the session never covered. Link each recap point to a timestamp or message so it can be checked.

**Digests that reveal emptiness.** "Here's what happened this week: nothing" is worse than no digest. Skip it below a threshold.

**Notification spam.** AI nudges that fire too often. Cap them and let people tune them.

**Old seeding tactics.** Reddit's founders used fake accounts in 2005, and coverage at the time already framed it as deception. Today's norms, and the Meta episode, make undisclosed synthetic activity a serious trust risk. Seed with the creator's real voice and real founding members.

## 3. Disclosure policy

| Category | Examples | Rule |
|---|---|---|
| Allowed | Suggested prompts, reminders, search suggestions, sorting and ranking, nudges to the creator | No label needed |
| Allowed with a label | Recaps, summaries, chapter titles, AI-drafted posts the creator approved | Mark as AI-generated or AI-assisted; link to sources where possible |
| Never | AI posing as a member, inflated presence or counts, bot reactions, fake "live" status, invented testimonials | Not allowed, whatever the growth pressure |

## 4. States for agentic products themselves

Products where an AI agent does work have their own state stack. This extends Hurff's five states to agentic work (this skill's synthesis, not a published standard):

| State | What it is | Show |
|---|---|---|
| Idle / first use | No tasks yet | Example tasks the agent can do, as one-tap prompts |
| Suggested | The agent proposes work | What it wants to do, why, and approve or dismiss |
| Running | Work in progress | Current step, progress, ability to stop; not just a spinner |
| Waiting for a human | Needs input or approval | What it needs and why, in one place, with a clear action |
| Done | Finished | The result, what changed, and how to undo |
| Partly done | Some steps failed or were skipped | What succeeded, what didn't, and options to retry just the failed part |
| Failed | Couldn't complete | Plain-language reason, what was preserved, retry or alternative |
| Nothing to do | The agent checked and found nothing | Say what it checked and when it will look again, so silence doesn't read as broken |

The last row is the agentic version of "never ship a dead container": an agent that silently does nothing looks identical to an agent that is broken.
