# The 13 patterns

How to use this file: for each pattern, read the mechanism, ask the diagnostic questions of the business in front of you, match what you find against the signals, then score 0-3. "Typical moves" and "typical cuts" feed sections 5 and 6 of SKILL.md.

Contents

- Layer A. The job: patterns 1-3
- Layer B. Trust: patterns 4-6
- Layer C. Focus: patterns 7-9
- Layer D. Durability: patterns 10-13
- Strategic choices (choose A when, B when)
- Anti-patterns
- Pre-build checklist

---

## Layer A. The job

### 1. Borrow an existing trigger

**Mechanism.** Bind the product to a moment that already happens in the user's day, so the prompt is free and the motivation is already there. Creating a new habit is the expensive path.

**Evidence.** Wispr Flow: holding a key at the moment you were about to type. Granola: a meeting starting on the calendar. Google Pay: needing to pay a person. Gemini: long-pressing the power button. Spotify's Discover Weekly: Monday morning. Counter: Limitless/Rewind captured everything with no sharp trigger or work job, and was absorbed by Meta.

**Ask.**
- What is the user doing in the ten seconds before they use this?
- Does that moment happen without the product, and how often?
- Does the product appear at that moment by itself, or must the user remember to open it?

**Strong signals.** Usage clusters around an external event. Users describe it as "when X happens I just...". No reminder notifications are needed.

**Weak signals.** Retention depends on push notifications. Users say "I forget it exists". The team cannot name the moment.

**Typical moves.** Name the trigger and rebuild entry around it (hotkey, calendar hook, share sheet, payment intent, widget). If no natural trigger exists, admit the product is a manufactured-trigger type and design that deliberately.

**Typical cuts.** Home dashboards, feeds and "discover" tabs that exist to give users a reason to open the app.

### 2. Live where the user already is

**Mechanism.** The value shows up inside the user's own tools, not inside your app. Integration is the product: accessibility APIs, system audio, keyboards, virtual cameras, checkout flows.

**Evidence.** Wispr Flow works in every text field on Mac, Windows, iOS and Android. Granola captures system audio so it works in Zoom, Meet, Slack huddles and in person. UPI became a payment method inside Google Play. Cursor forked the editor developers already used, so the habit moved over with nothing to relearn.

**Ask.**
- List every place the job happens. In how many is the product present?
- Does the user have to leave their work and come to you?
- Which platform would you need next, and in what order?

**Strong signals.** Most usage happens outside the product's own window. Users cannot say what the app's main screen looks like.

**Weak signals.** Copy-paste between the product and where the work lives. "Open the app, then..." in the onboarding.

**Typical moves.** Build the missing integration surface before any new capability. Pick platform order by where the seed users are and where the deepest hooks exist (both Wispr and Granola went Mac first).

**Typical cuts.** In-app editors, viewers and workspaces that duplicate a tool the user already has.

### 3. Time-to-value in seconds, on the user's own work

**Mechanism.** The first success must happen fast and in the user's real context, because that is where the "aha" lives.

**Evidence.** Wispr found some early users believed Flow only worked inside the Flow app. The real "aha" was seeing it work in Gmail and Slack, so onboarding was rebuilt to get people dictating into apps they already use as fast as possible.

**Ask.**
- How long from install to the first real result?
- Does that first result happen on a demo or on the user's own work?
- How many permissions, settings or choices sit before it?

**Strong signals.** First success inside a minute. One permission screen that explains itself.

**Weak signals.** Sign-up walls, tutorials, sample data, empty states that ask the user to configure something.

**Typical moves.** Cut onboarding to the single path that produces a real result. Defaults instead of settings.

**Typical cuts.** Setup wizards, preference screens, tours, templates shown before first use.

---

## Layer B. Trust

### 4. A latency or reliability budget treated as the spec

**Mechanism.** Write the number down and design every layer to fit inside it. Edits and failures destroy trust faster than features build it.

**Evidence.** Wispr's budget is 700 ms from end of speech to finished text: under 200 ms for speech recognition, under 200 ms for the LLM, 200 ms for the network, and it deploys larger models only inside that same budget. Granola chose system audio over a bot mainly so it would always work, in any meeting tool or in person.

**Ask.**
- What is the number (ms, success rate, delivery time)? Is it written anywhere?
- Which layer breaks it most often?
- Which features cost latency or reliability on the core path?

**Strong signals.** The team quotes the number. Regressions against it block releases.

**Weak signals.** "It's usually fast." Features that add a network call or a model call to the core path with no measured cost.

**Typical moves.** Set a per-stage budget. Make the core path's failure rate a release gate.

**Typical cuts.** Anything on the hot path that is not the job: extra model passes, sync steps, animations that delay the result.

### 5. One unforgiving trust metric

**Mechanism.** Measure whether the user trusted the output untouched, not raw accuracy or usage. One number lines the whole team up on the moment that creates the habit.

**Evidence.** Wispr scores itself on zero edit rate: the share of dictations needing no edit at all, stricter than word error rate. Granola ran its whole pre-launch year on one dot-plot (users by sign-up date against meetings per day) on a TV, which mostly replaced funnels and DAU. Spotify judged Discover Weekly on reach, depth and week-over-week retention.

**Ask.**
- What single number means "the user trusted the result and moved on"?
- Is it on a wall, or buried among twenty dashboard tiles?
- Would a new feature be killed for hurting it?

**Strong signals.** Everyone on the team gives the same answer to "what is our number?".

**Weak signals.** DAU, sign-ups, sessions or "engagement" as the headline metric before fit.

**Typical moves.** Define the untouched-output metric. Before fit, replace analytics with a dot-plot of users against core actions per day.

**Typical cuts.** Features that lift a vanity metric and leave the trust metric flat or worse.

### 6. Ambient, honest feedback

**Mechanism.** Small signals that the system is live and that show which content is machine-made. They let users stop checking, which is the real productivity gain.

**Evidence.** Wispr's floating pill and waveform show the mic is live and hearing you. Granola shows AI-written text in grey beside the user's own black text, lets users zoom in on why a line was written, and offers a virtual-camera watermark so other people know it is running. Wispr names "communicating uncertainty" (telling users what to review) as an open design problem.

**Ask.**
- What does the user fear at the moment of use (is it recording, did it send, was it charged, is this right)?
- What signal answers that fear without a dialog?
- When other people are affected, do they know?

**Strong signals.** Users act on output without re-checking it. Indicators are small, constant and truthful.

**Weak signals.** Confirmation dialogs doing the job of indicators. AI output that looks identical to the user's own. Hidden capture.

**Typical moves.** Add a live indicator at capture, a visual split between human and machine content, a "why" affordance, a consent signal for third parties.

**Typical cuts.** Modal confirmations, success screens and toasts that interrupt instead of informing. Do not cut indicators as "decoration": they are core.

---

## Layer C. Focus

### 7. Refusal as strategy

**Mechanism.** Say no to the obvious feature, in public. It keeps the surface small and creates a trust story a competitor cannot copy without changing their business model.

**Evidence.** Granola refused meeting bots (even when investors called that crazy), refused to store audio, refuses manager access to employee notes, and cut about half its built features in stealth. Wispr dropped a three-year hardware effort on July 18, 2024 and went from about 40 people to 5. Counter: bot-based notetakers (Otter, Fireflies) are commercially large but now carry consent and litigation costs from the design they did not refuse.

**Ask.**
- What has this team said no to that customers asked for?
- Which feature exists because one customer or investor wanted it?
- What refusal would make users trust the product more?

**Strong signals.** A short public list of things the product will not do, with reasons.

**Weak signals.** A roadmap that is a list of requests. "We support that too."

**Typical moves.** Write three refusals and publish them. Remove the feature whose only defence is "someone asked".

**Typical cuts.** Growth mechanics that annoy non-users (auto-joining bots, auto-emails to participants), surveillance features, data kept "because it might be useful".

### 8. Founder-run, observational research

**Mechanism.** The people deciding watch real users directly, looking at behaviour and faces, not surveys. This finds the friction users cannot put into words.

**Evidence.** Tanay Kothari personally ran Wispr Flow's first 500 onboarding calls on Google Meet, about half an hour each, watching faces and mouse movement; the rule he drew was to protect what repeatedly delights and remove what repeatedly confuses. Granola spent a year in stealth onboarding every user by hand and shipping separate builds to individual users. Discover Weekly was pushed quietly to all Spotify employees before launch.

**Ask.**
- When did a founder or lead last watch a new user use this, live?
- How many such sessions in the last month?
- Which feature decision came from an observation, and which from a guess?

**Strong signals.** The team can describe specific users and specific moments of confusion.

**Weak signals.** Research means a survey or an analytics review. Decisions cite "users want".

**Typical moves.** A standing cadence: five to ten live sessions a week, watched by a decision-maker. Ship variants to single users.

**Typical cuts.** Features nobody has watched a user succeed with.

### 9. Sharp seed segment, horizontal job

**Mechanism.** The job is one almost everyone has; the first users are a dense, influential, high-frequency group who talk to each other. Word of mouth flows from the people others copy.

**Evidence.** Granola started with VCs and founders (many meetings, high influence). Wispr started with Silicon Valley technologists, then pushed deliberately toward non-technical users and India, whom its founder calls the most loyal. Google Pay began as Tez, built by the Next Billion Users team for India specifically.

**Ask.**
- Who are the first 100 users, by name or type? Do they know each other?
- Is the job wide while the first segment is narrow, or are both narrow (a niche tool), or both wide (nobody in particular)?
- Does the product spread inside a group without marketing?

**Strong signals.** Growth is mostly organic and comes in clusters.

**Weak signals.** "Everyone is our user." Paid acquisition before any cluster has formed. Features built for a segment the product does not have yet.

**Typical moves.** Pick one dense group and onboard all of them personally. Broaden only after a cluster retains.

**Typical cuts.** Segment-specific features, modes and landing flows for audiences not yet won.

---

## Layer D. Durability

### 10. Own the hard layer once the commodity layer levels out

**Mechanism.** Use third-party components to reach fit fast, then build the one layer that caps your core metric and that others cannot easily buy.

**Evidence.** Wispr moved from fine-tuned third-party models toward its own speech models built for noisy and code-switched speech (Hinglish is a named design case), because off-the-shelf accuracy capped zero edit rate. Spotify built its own experimentation platform and later sold it. Granola stays multi-vendor on models but owns capture and context. Zepto and Blinkit: the app is commodity, the dark-store network is the moat.

**Ask.**
- If a platform owner shipped 80% of this tomorrow, what would this business still own?
- Which bought component now limits the trust metric?
- Is the team building its own stack before fit (too early)?

**Strong signals.** A named asset that improves with use: corrections, context, a network, an operations footprint.

**Weak signals.** The only difference from competitors is a prompt or a UI. Or the reverse: custom infrastructure before anyone retains.

**Typical moves.** Before fit, buy everything. After fit, build exactly the layer the metric is capped by.

**Typical cuts.** Home-grown infrastructure that is not the differentiator.

### 11. Brand and craft as the differentiator

**Mechanism.** In a category where the underlying capability is a commodity, a distinct and human identity makes the product memorable and signals taste.

**Evidence.** Granola's rebrand by Ragged Edge (launched February 2, 2026: a hand-drawn "g", a script from the co-founder's handwriting, an earthy green set against the bright palettes of AI brands) produced its biggest download day. Wispr's restrained black-and-white identity does a similar job. Note Granola's first identity was thrown together in a few days: brand came after fit, not before.

**Ask.**
- Would a user recognise this with the logo removed?
- Does it look like every other product in the category?
- Is a brand project being used to avoid fixing layers A to C?

**Strong signals.** Users talk about how it feels. The identity takes a position against the category.

**Weak signals.** Template visuals. Or a polished brand on a product that does not retain.

**Typical moves.** After fit, commit to one distinct direction and apply it to the few surfaces users actually see.

**Typical cuts.** Decorative screens and marketing surfaces inside the product.

### 12. Expand along the same data, not into new jobs

**Mechanism.** The second feature reuses the asset the first one built, so activation is cheap and the moat deepens.

**Evidence.** Wispr shipped Notetaker about two years after Flow, after reporting 70% twelve-month retention, and it reuses the personal dictionary and context. Granola went from single-player notes to shared folders, chat across meetings, then Spaces and agent access; the trigger for the expansion was a pull signal (agent access became its fastest-growing chart). Spotify absorbed podcasts and audiobooks into the same home feed and playlist container.

**The feature-two gate.** All three must hold: (a) the core habit retains, (b) the new feature reuses the same data or trigger, (c) a pull signal already exists.

**Ask.**
- Does the proposed feature use what the core already collects?
- Are users or other tools already bending the product toward it?
- Does it need a new behaviour, a new surface and a new audience at once?

**Strong signals.** The new feature needs no new onboarding.

**Weak signals.** "Our users also need..." for a different job. A second feature started to rescue a first that does not retain.

**Typical moves.** Park the second feature until the gate passes. When it passes, deliver it through the existing surface.

**Typical cuts.** Adjacent products, extra tabs, anything that asks for two behaviour changes at once (Wispr's hardware asked for voice and a new device together).

### 13. Subsidised habit, then taper (situational)

**Mechanism.** Money or rewards to get the first transactions done, where switching cost is near zero. It works, and it invites copycats and regulators, so it must be tapered on purpose.

**Evidence.** Tez launched with scratch cards worth up to ₹1,000 and a weekly ₹1 lakh draw. Critics called it the weaponisation of cashbacks, a state lottery law forced fixed coupons in Tamil Nadu, and rewards later shrank to a few rupees and brand coupons. Google Pay is the design reference for UPI apps and still number two by volume (about 32% against PhonePe's 45% in October 2026), which shows subsidy plus design did not beat merchant reach.

**Ask.**
- Is the reward buying the first use, or renting every use?
- What happens to retention when it stops?
- What is the regulatory exposure?

**Typical moves.** Reward only the first transaction. Set the taper schedule before launch.

**Typical cuts.** Ongoing cashbacks, points and streak bribes that have become the reason to use the product.

---

## Strategic choices

These are not right or wrong. Recommend one side with the condition attached.

| Choice | Option A | Option B | Rule |
|---|---|---|---|
| Client tech | Cross-platform shell (Granola; Wispr on Windows) | Native (Wispr on Mac and iOS) | Shell when iteration speed across platforms matters most and OS hooks can live in native modules. Native when idle footprint and system depth are the product. |
| Models | Multi-vendor, routed (Granola) | Proprietary (Wispr's speech models) | Buy when the model is not your differentiator. Build when your trust metric is capped by off-the-shelf accuracy. |
| Data posture | Never store the raw data (Granola: no audio) | Store and learn (Wispr: cloud recognition, personalisation kept on device) | Minimise when the data is socially sensitive, such as other people's voices. Learn when the data is the user's own and directly improves their output. |
| Monetisation | Free plus subsidy (Tez) | Freemium with a quota on the core habit (Wispr, Granola) | Subsidise only when the rails are free and network effects exist. Otherwise meter the core habit. |
| Scope | Stay narrow and deepen | Expand into a suite or context layer | Expand when users or agents pull existing data into new uses. |
| Go-to-market | Bottom-up individual use | Enterprise layer on top | Add enterprise once usage is visibly spreading inside companies. |

## Anti-patterns

- Asking for two behaviour changes at once.
- Growth mechanics that annoy people who are not users. These now carry legal risk as well as brand cost.
- Storing sensitive data because it might be useful later.
- Adding a screen for each new capability instead of folding it into the existing surface.
- Analytics theatre before fit.
- Building only for the early-adopter crowd and never reaching the other 95%.
- A rebrand, a second feature or custom infrastructure used to avoid fixing the job, the trigger or the first-run success.
- Treating reach from a default slot as proof of love (Gemini's billion monthly users sit beside lower time per user than ChatGPT).

## Pre-build checklist

Use these when the user is judging something not yet built.

1. What existing moment triggers use, and how many times a day?
2. Where else does this job happen that a single app cannot reach?
3. What is the latency or reliability budget, and which layer will break it?
4. What will be refused, publicly?
5. What will users fear, and what ambient signal answers it?
6. Which platform owner could ship 80% of this, and what will be owned that they will not?
7. Who are the first 100 users, and who will onboard them personally?
8. What single metric means "the user trusted the output"?
