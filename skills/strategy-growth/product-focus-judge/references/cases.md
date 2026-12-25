# Case sheets

Short sheets for the products behind the patterns. Use them for receipts, and when the business being judged resembles one.

Evidence is dated December 2026. Figures marked (reported) came from founder interviews or secondary write-ups and are directional. Check a number with a web search before repeating it as current, or say when it dates from.

Contents: Wispr Flow, Granola, Spotify, Google Pay India, Gemini on Android, shorter cases, counter-cases, what the thesis gets wrong, primary sources.

---

## Wispr Flow: speak instead of type, in any app

- **Trigger and surface.** Hold a key (Fn on Mac), speak, release; text lands in whatever field has focus. The visible product is a small floating pill.
- **Budget.** 700 ms from end of speech to finished text: under 200 ms recognition, under 200 ms LLM, 200 ms network. Larger models are deployed only inside that budget.
- **Metric.** Zero edit rate: the share of dictations needing no edit.
- **Research.** The CEO ran the first 500 onboarding calls himself, about 30 minutes each, watching faces and mouse movement. One finding: users thought it only worked inside the Flow app, so onboarding was rebuilt around dictating into apps they already use.
- **Refusal and pivot.** Three years on a silent-speech wearable, dropped on July 18, 2024; team went from about 40 to 5. Lesson stated by the founder: you cannot sell hardware for a behaviour people have not adopted yet.
- **Feature two.** Notetaker (bot-free meeting recording) shipped August 2026, about two years after Flow, reusing the personal dictionary and context.
- **Hard layer.** Moving from fine-tuned third-party models to proprietary speech models aimed at noisy and code-switched speech, including Hinglish returned in romanised script.
- **Platform order.** Mac, then Windows, then iOS keyboard, then Android.
- **Proof.** $280M Series B at a $2B valuation (August 2026); 70% retention over 12 months (founder to press, November 2025).
- **Thin evidence.** Exact model vendors, revenue and conversion figures are reported second-hand. Reviewers argue latency alone is not a moat, since local models on recent hardware are comparable; the gap is cleanup quality, personalisation, cross-platform reach and habit.

## Granola: your own meeting notes, enhanced

- **Trigger and surface.** Starts from the calendar and detects calls; the surface is a plain notepad the user types in. The summary is ready the moment the meeting ends.
- **Insight.** People want their own notes made better, not a transcript and not a bot thinking for them.
- **Reliability choice.** Captures system audio and the mic instead of sending a bot, so it works in any meeting tool and in person.
- **Refusals.** No bot. Never stores audio. No manager access to employees' notes. Not an always-on wearable for social life. About half of built features cut in the stealth year.
- **Trust signals.** AI text in grey beside the user's black text; a zoom-in showing why a line was written; an optional virtual-camera watermark so other participants know.
- **Metric.** One dot-plot (users by sign-up date against meetings per day) on a TV, the only dashboard for the year before launch. A team dot-plot was added later to watch spread inside companies.
- **Method.** A year in stealth, each user onboarded by hand, separate builds shipped to single users, no launch or landing page before fit.
- **Feature two.** Notes, then shared folders, then chat across meetings, then Spaces and agent access. The expansion followed a pull signal: agent access became its fastest-growing chart.
- **Proactivity rule.** No new inbox of tasks. Pre-meeting briefs are the model: delivered at the trigger, not as a to-do list.
- **Brand.** Rebrand by Ragged Edge, February 2026: handwritten identity and an earthy green against generic AI aesthetics; biggest download day followed. The first identity took a few days.
- **Proof.** $125M Series C at $1.5B (March 2026).
- **Thin evidence.** No published revenue or user counts. Early retention figures are second-hand.

## Spotify: play the right audio, anywhere

- **Lesson.** "One feature" can sit on a very large organisation as long as every team's output shows up through one familiar container (the playlist, the home feed) and not through new screens. Podcasts and audiobooks were absorbed into that same surface.
- **Discover Weekly.** Began as a hack project. Data showed users spent more time in editorial playlists than on the personalised discovery page, so personalisation was delivered in the playlist format users already understood, on a Monday rhythm. Judged on reach, depth and week-over-week retention.
- **Experimentation.** Over 10,000 experiments a year across 300+ teams. 42% are rolled back after guardrail metrics catch regressions; the win rate is about 12% and the "learning rate" 64%. A high rollback rate is normal, not failure.
- **Rituals.** Discover Weekly weekly, Wrapped yearly: scheduled moments that turn background data into something shareable.
- **Proof.** 788M monthly users, 306M subscribers (Q3 2026 filing).

## Google Pay India (Tez): pay a person or shop instantly

- **Design decisions.** Payments grouped per person like a chat thread, because research showed users think of paying as a string of interactions with a person. "Cash Mode" paired phones over inaudible audio, because only 16-18% of Indian phones had NFC. The design goal was to be as simple as cash.
- **Subsidy.** Scratch cards up to ₹1,000 and a weekly ₹1 lakh draw at launch; later tapered to small amounts and coupons under regulatory and economic pressure.
- **Distribution.** Built on UPI with four partner banks, preinstalled on some budget phones, later a payment method inside Google Play.
- **Reality check.** Number two in UPI: 32.09% of October 2026 volume against PhonePe's 45.34%, and falling. It is the design reference, not the market leader. PhonePe won on merchant reach and execution.
- **Thin evidence.** No India user figure disclosed since 2019. When and why rewards were cut has no primary source.

## Gemini on Android: ask the AI from anywhere on the phone

- **Mechanism.** Owns the OS trigger: the power button and the wake phrase now open Gemini, replacing Assistant from September 2026.
- **Lesson.** A default slot delivers reach at once (1 billion monthly users, August 2026) but reach is not love: reported time per user is about 100 minutes a month against roughly 215 for ChatGPT.
- **Why it matters to a small product.** This is the platform-absorption threat. A single-job startup has to own something the platform will not: reach across platforms, a data loop, a trust posture, a brand.

## Shorter cases (mechanisms only; metrics not re-verified)

- **Superhuman.** Keyboard-first speed for email triage; founder-led onboarding calls were the original activation flow.
- **Linear, Raycast.** Speed, shortcuts and opinionated defaults as the brand. Raycast's global hotkey is the desktop cousin of Wispr's held key.
- **Cursor.** Forked the editor developers already used, so the habit transferred with nothing to relearn.
- **Shazam.** One button over a large fingerprinting backend; ended up inside the operating system through acquisition.
- **Duolingo, Strava.** No natural external trigger, so they manufacture one with streaks, segments and social obligation. The costlier path.
- **Zepto, Blinkit.** One promise (ten minutes) on top of dark stores and demand forecasting. Interface is commodity; operations are the moat.
- **Calendly, Cal.com.** Every shared link brings in a new user.
- **Stripe.** The API is the single feature; developer experience is the brand.

## Counter-cases

- **Limitless / Rewind.** "Remember everything you saw and heard." Always-on capture with no sharp trigger and no specific work job. Acquired by Meta in December 2025; hardware sales stopped and capture was switched off. Shows patterns 1 and 4 failing together.
- **Otter, Fireflies.** Bot-based meeting transcripts. Commercially large, so this is not a story of failure. But the bot design now carries consent problems and lawsuits, and the job served ("record the meeting") is different from Granola's ("help me think and remember without changing the room"). Shows the cost of not refusing.
- **Wispr's own hardware.** Asked for two behaviour changes at once: speaking instead of typing, and wearing a new device. The software layer spread without it.

## What the thesis gets wrong

Keep these in view so the judgment does not oversell.

- None of these products is a monopoly. Google Pay is second. Otter has more users than Granola. Wispr and Granola now ship each other's core features (Notetaker against free voice typing).
- Gemini's scale rests on being the default.
- What lasts is not the feature. It is: an owned trigger with presence across platforms that no single platform owner will match; a proprietary data or accuracy loop; a trust posture competitors cannot adopt without breaking their model; and brand.
- Design did not beat distribution in UPI.

## Primary sources for going deeper

- Sahaj Garg, "Technical challenges and breakthroughs behind Flow", Wispr blog: https://wisprflow.ai/post/technical-challenges
- Tanay Kothari, "Our Series B, and what it means for you", Wispr blog: https://wisprflow.ai/post/series-b
- Tanay Kothari, "How Wispr Flow found PMF through a pivot", Product Hunt: https://www.producthunt.com/p/wisprflow/how-wispr-flow-found-pmf-through-a-pivot
- Platformer interview with Chris Pedregal: https://www.platformer.news/granola-chris-pedregal-interview/
- Granola blog, "How to evolve a product": https://www.granola.ai/blog/how-to-evolve-a-product
- Granola blog, "Start with a dot-plot": https://www.granola.ai/blog/dot-plot
- Spotify Engineering, separate stacks for personalisation and experimentation: https://engineering.atspotify.com/2026/1/why-we-use-separate-tech-stacks-for-personalization-and-experimentation
- Johnson and Newett, "From Idea to Execution: Spotify's Discover Weekly": https://www.slideshare.net/MrChrisJohnson/from-idea-to-execution-spotifys-discover-weekly
- Google Developers Blog on Google Pay's rebuild: https://developers.googleblog.com/google-pay-picks-flutter-to-drive-its-global-product-development/
