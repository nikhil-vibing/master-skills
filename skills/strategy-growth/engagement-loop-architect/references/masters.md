# The Masters of Engagement and Habit Design

Use this file to explain *why* a mechanic works and to trace a recommendation back to the person who established it. Cite the master by name in answers; it makes advice checkable.

## Contents
1. Frameworks table
2. The seven patterns the masters agree on
3. Insider admissions
4. How to use each master in practice
5. Reading list

---

## 1. Frameworks table

| Authority | Core model | What it means for a designer |
|---|---|---|
| **B.F. Skinner** (operant conditioning) | Reinforcement schedules. *Variable-ratio* schedules (reward after an unpredictable number of actions) produce the highest, most extinction-resistant response rates. | Unpredictable rewards beat predictable ones. This is the root of feeds, likes, loot and pull-to-refresh. |
| **Wolfram Schultz** (Schultz, Dayan & Montague, *Science*, 1997) | Dopamine neurons encode **reward prediction error**. They fire to better-than-expected outcomes, and with learning the response shifts to the *cue* that predicts reward. | Novelty and surprise drive learning more than reward itself. The notification sound becomes the hook. |
| **Kent Berridge & Terry Robinson** (incentive salience; *American Psychologist*, 2016) | Dopamine mediates **"wanting"** (incentive salience), not **"liking"** (pleasure), which runs on smaller opioid-linked hotspots. | Explains "I keep scrolling though I'm not enjoying it." Wanting can grow while liking stays flat. |
| **BJ Fogg** (Stanford Persuasive Technology Lab; *Tiny Habits*, 2019) | **B = MAP**: a Behavior happens when Motivation, Ability and a Prompt converge. There are three prompt types: *Spark* (boosts motivation), *Facilitator* (boosts ability), *Signal* (a reminder when both are high). | Motivation is unreliable, so design for ability (less friction) and well-timed prompts. |
| **Nir Eyal** (*Hooked*, 2014; *Indistractable*, 2019) | **Hook Model**: Trigger → Action → Variable Reward (Tribe / Hunt / Self) → Investment. External triggers train internal ones. Also the **Manipulation Matrix**. | A habit forms when an internal state (boredom, loneliness, FOMO) becomes attached to the product. The matrix is the ethical check. |
| **Natasha Dow Schüll** (*Addiction by Design*, 2012) | Slot machines produce the **"machine zone"**: continuous, rapid, low-stakes play that dissolves time. Near-misses and "losses disguised as wins" help keep players in it. | Continuity, and the absence of pauses, matters as much as rewards. Autoplay and auto-advance are zone machines. |
| **Adam Alter** (*Irresistible*, 2017) | Six ingredients of behavioral addiction: compelling goals, unpredictable feedback, a sense of progress, escalating difficulty, unresolved tension (cliffhangers), and social connection. He also stresses the **absence of stopping cues**. | Remove stopping cues and people keep going. Put them back ("caught up") and trust rises. |
| **Anna Lembke** (*Dopamine Nation*, 2021) | The pleasure–pain balance: repeated high-reward stimulation shifts the baseline toward craving and dysphoria. | Explains tolerance, and why a binge ends in flatness rather than satisfaction. |
| **Tristan Harris, Aza Raskin / Center for Humane Technology** | The "race to the bottom of the brainstem"; phones as slot machines; "Time Well Spent". | Align metrics with users' *reflective* goals. Raskin, credited with popularizing infinite scroll, later wrote that optimizing for ease of use is not the same as optimizing for the user. |
| **Harry Brignull** (darkpatterns.org, 2010; *Deceptive Patterns*, 2023) | A taxonomy of deceptive UI: confirmshaming, roach motel, nagging, forced continuity, disguised ads, sneaking, and more. | This is the vocabulary regulators use (DSA Art. 25, the proposed Digital Fairness Act). Name patterns precisely. |
| **Yu-kai Chou** (Octalysis) | Eight core drives: Meaning, Accomplishment, Empowerment, Ownership, Social Influence, Scarcity, Unpredictability, Loss & Avoidance. The top drives are "white hat" (make people feel good and in control); the bottom ones are "black hat" (create urgency). | Black-hat drives work fast but create resentment and burnout. Lead with white-hat drives and use black-hat ones sparingly. |
| **Andrew Chen** (*The Cold Start Problem*, 2021) | Network effects run through five stages: the Cold Start Problem (solved by building an **atomic network**, the smallest self-sustaining network), the Tipping Point, Escape Velocity, Hitting the Ceiling, and the Moat. There are acquisition, engagement and economic network effects, and a "hard side" of the network (the scarce users, such as creators or hosts, who do disproportionate work). | A community is only as sticky as its smallest self-sustaining cluster. Win one dense group first. |
| **Brian Balfour, Casey Winters / Reforge** | **Growth loops**: the output of one cycle is the input to the next (content loops, invite loops, reply loops). | Loops compound while funnels leak. Design the output of each action to feed the next user's trigger. |
| **Robert Kraut & Paul Resnick** (*Building Successful Online Communities*, MIT Press, 2012) | Evidence-based design claims on starting communities, recruiting and socializing newcomers, **identity-based vs bond-based commitment**, encouraging contribution, and regulating behavior. | The strongest academic basis for community retention (see `community-loops.md`). |
| **Jonathan Haidt** (*The Anxious Generation*, 2024) | A phone-based childhood drives the teen mental-health decline. Recommends no smartphones before high school and no social media before 16. | The most-cited harm thesis, and heavily contested (see `evidence.md`). Useful for understanding the regulatory mood. |
| **Daniel Kahneman & Amos Tversky** (prospect theory) | **Loss aversion**: losses loom larger than equivalent gains. | The mechanism behind streaks and "don't lose your progress." |
| **Leon Festinger** (social comparison theory, 1954) | People evaluate themselves by comparing with others. | The mechanism behind follower counts, leaderboards and like counts, and behind their harms. |
| **Bluma Zeigarnik** (Zeigarnik effect) | Unfinished tasks stay more accessible in memory than finished ones. | The mechanism behind unread counts, open threads and "someone replied." |

---

## 2. The seven patterns the masters agree on

1. **Unpredictability beats certainty.** Skinner's variable ratio, Schultz's prediction error, Eyal's variable reward, Schüll's slot machine and Chou's Unpredictability drive all describe the same thing.
2. **Friction decides behavior more than motivation does.** Fogg's Ability, Eyal's Action and Alter's cliffhangers all make the next unit effortless.
3. **External prompts train internal triggers.** Notifications build the habit; later, boredom or loneliness fires it with no ping at all.
4. **Stopping cues are the real battleground.** Alter, Schüll and Raskin all identify the removal of natural endpoints as the hidden accelerant.
5. **Social feedback is the most potent human reward**, especially for adolescents (Sherman et al., 2016; Parker's admission).
6. **Stored value creates lock-in.** Eyal's Investment, Chou's Ownership and Chen's network effects all describe accumulated followers, karma, streaks and relationships.
7. **Loss looms larger than gain.** Kahneman & Tversky, operationalized as streaks, and Chou's "Loss & Avoidance" drive.

When a recommendation rests on one of these seven, say so. When it contradicts one, you need a very good reason.

---

## 3. Insider admissions (use as evidence of intent, with tier)

- **Sean Parker**, Facebook's first president (Axios, Nov 2017): the founding question was how to consume as much of users' time and attention as possible. Likes and comments deliver "a little dopamine hit" in "a social-validation feedback loop," exploiting "a vulnerability in human psychology." *Tier: documented public statement.*
- **Chamath Palihapitiya**, former Facebook VP of user growth (Stanford GSB, 2017): "The short-term, dopamine-driven feedback loops that we have created are destroying how society works." *Tier: documented public statement.*
- **Aza Raskin** (X/Twitter, 2019): "One of my lessons from infinite scroll: that optimizing something for ease-of-use does not mean best for the user or humanity." *Tier: documented.* Caveats: his inventorship is disputed (Microsoft filed an infinite-scroll patent application in Feb 2006), and the widely quoted "200,000 human lifetimes wasted per day" is a rhetorical estimate whose primary source is hard to confirm.
- Internal company documents (TikTok's "260 videos", Snap's "impossible to unplug", Meta's "we're basically pushers") are in `app-teardowns.md` and `risk-and-regulation.md`, tiered as **alleged** because they come from plaintiffs' filings.

---

## 4. How to use each master in practice

| Situation | Reach for | Question to ask |
|---|---|---|
| Users don't do the key action | Fogg (B=MAP) | Is it motivation, ability, or a missing or badly timed prompt? Fix ability first. |
| Users do it once and never return | Eyal (Hook) | Which stage is missing: no variable reward, or no investment to load the next trigger? |
| The feature feels compulsive or manipulative | Eyal's Manipulation Matrix, Brignull, Chou (white vs black hat) | Would you use it yourself? Does it improve lives? Which drive is it pulling? |
| Sessions run too long and users feel regret | Alter, Schüll, Harris | Where are the stopping cues? What would "caught up" look like? |
| The community is empty | Chen (atomic network), Kraut & Resnick | What is the smallest group that could sustain itself? Does every newcomer get a reply? |
| Growth is flat despite acquisition | Balfour/Winters (loops) | Does each user's action create a trigger for another user? |
| "Is the dopamine stuff real?" | Schultz, Berridge, Lembke (and `evidence.md`) | Prediction error and wanting, yes. "A like is a dopamine hit" is a metaphor, not a measurement. |

---

## 5. Reading list

- B.F. Skinner. *Science and Human Behavior* (1953).
- Nir Eyal. *Hooked: How to Build Habit-Forming Products* (2014); *Indistractable* (2019).
- BJ Fogg. *Tiny Habits* (2019); the Fogg Behavior Model at behaviormodel.org.
- Natasha Dow Schüll. *Addiction by Design: Machine Gambling in Las Vegas* (2012).
- Adam Alter. *Irresistible* (2017).
- Anna Lembke. *Dopamine Nation* (2021).
- Harry Brignull. *Deceptive Patterns* (2023).
- Yu-kai Chou. *Actionable Gamification* (2015).
- Andrew Chen. *The Cold Start Problem* (2021).
- Robert Kraut & Paul Resnick. *Building Successful Online Communities* (MIT Press, 2012).
- Jonathan Haidt. *The Anxious Generation* (2024), read alongside Candice Odgers' review in *Nature* (March 2024).
- Kent Berridge & Terry Robinson. "Liking, wanting, and the incentive-sensitization theory of addiction," *American Psychologist* (2016).
- Center for Humane Technology resources (humanetech.com).
