# Masters and evidence

Who proved what, with sources. Cite these when explaining a recommendation. Claims marked **(unverified)** came from secondary or vendor sources and should be presented with that caveat.

## Contents
1. Foundations: state thinking
2. Design systems
3. Cold start and community seeding
4. Live, creator and community products
5. AI-era products
6. Not yet verified

---

## 1. Foundations: state thinking

**37signals, *Getting Real* (2006)**
- "The Three State Solution": every screen has a regular state, a blank state and an error state.
- Cited by Scott Hurff as the origin of the idea.

**Scott Hurff, *Designing Products People Love* (O'Reilly, 2016); "How to fix a bad user interface"**
- URL: https://www.scotthurff.com/posts/why-your-user-interface-is-awkward-youre-ignoring-the-ui-stack/
- The UI Stack: ideal, empty, error, partial, loading. Consider all five for every screen.
- Missing states produce "Awkward UI", for example a graph that looks odd with only a few data points.
- Start from the ideal state, then design the others.
- "Nothing to see here" says nothing. A good empty state shows what the screen will look like when full, for example a screenshot of the ideal state or stand-in content.
- Examples he praises: Basecamp's stand-in content; Airbnb Wish Lists' simple empty state with one clear CTA; Amazon search, which rarely returns zero and instead shows nearest matches plus which terms didn't match; using the product's own content to teach (a first inbox message explaining the inbox).
- Error copy: be specific and protect user input (he quotes Jef Raskin).
- Loading: avoid blanks that look like empty states (his Apple TV example).

**Kate Kaplan, Nielsen Norman Group, "Designing Empty States in Complex Applications: 3 Guidelines" (September 2021)**
- URL: https://www.nngroup.com/articles/empty-state-interface-design/
- Use empty states to communicate system status, provide learning cues, and give direct pathways to key tasks.
- Do not default to totally empty states: users can't tell whether the page is loading or broken.
- Empty states should be designed intentionally, not left as an afterthought.

**Jen Cardello, Nielsen Norman Group, "Social Proof in the User Experience" (2014)**
- URL: https://www.nngroup.com/articles/social-proof-ux/
- The most significant risk with social proof is the perception that too few people approve.
- In testing, a user dismissed an article because its share count looked low.

**VWO A/B test on Taloon.com (via Wishloop and Website Magazine)**
- Removing social share buttons that mostly showed zero counts produced an 11.9% increase in add-to-cart clicks over a one-week test.
- Caveat: one week, and part of the lift may come from reduced distraction rather than hidden zeros alone.

## 2. Design systems

**Google Material Design (empty states pattern)**
- URL: https://m1.material.io/patterns/empty-states.html
- Avoid completely empty states.
- Use starter content with broad appeal; let users delete it; personalise it where possible.
- Or use dismissible educational content.

**IBM Carbon (empty states pattern)**
- URL: https://carbondesignsystem.com/patterns/empty-states-pattern/
- Classifies empty states by cause: no data, user action, error management (permissions, system, configuration).
- In-depth alternatives: in-line documentation, onboarding, starter content.
- One Carbon version advises keeping the primary CTA in its normal location rather than inside the empty area, so people learn where it lives. This conflicts with Polaris and Primer; see the caveat in `state-taxonomy.md`.

**GitLab Pajamas (empty states pattern; Duo agents and flows)**
- URL: https://design.gitlab.com/patterns/empty-states/
- Empty states exist to drive feature adoption and should carry usage analytics so teams can measure and improve them.
- Empty search results carry no call to action.
- GitLab Duo uses specialised prompts and example interactions as placeholders in AI empty states.

**Shopify Polaris (Empty state component)**
- One primary call to action.
- Be encouraging; never make merchants feel unsuccessful or guilty.
- Explain the benefit and the steps to activate the feature.

**GitHub Primer (empty states)**
- URL: https://primer.style/product/ui-patterns/empty-states/
- Distinguishes "no content yet", "temporarily empty because of the nature of the feature", and "something went wrong". Each needs different copy and a different action.

**Atlassian Design System (empty state messages)**
- URL: https://atlassian.design/foundations/content/designing-messages/empty-state
- A cleared state is a moment to celebrate, add energy and motivate the next task.
- Use imperative CTAs such as "Try" or "Create".

## 3. Cold start and community seeding

**Andrew Chen, *The Cold Start Problem* (2021)**
- New networks tend toward zero without intervention.
- Start with the smallest stable "atomic network"; it is usually smaller and more specific than founders expect.
- Win the "hard side": the minority of users who create most of the value. In a creator community, that is the creator.
- Networks have a tipping point in density. Airbnb's Jonathan Golden described "300 listings, including 100 reviewed listings" as a market's magic number.

**Steve Huffman and Alexis Ohanian, Reddit (reported by VentureBeat and the Daily Dot, 2012)**
- URL: https://venturebeat.com/business/reddit-fake-users
- In Reddit's early days the founders posted from many fake accounts to set the tone and make the site feel alive. Huffman called the day they no longer had to post "magical".
- Coverage at the time framed this as deception. Use it as evidence that seeding works, not as a tactic to copy.

**Circle (community platform)**
- URLs: https://circle.so/blog/community-launch-steps ; https://community.circle.so/c/tutorials/4-onboard-your-members-with-a-start-here-space
- A "Start Here" space: welcome, the community's vision, and a simple first action such as introducing yourself.
- Launch with too few spaces rather than too many; seed each space with conversation starters; build a waitlist.
- Circle's own founding story: a 100-founding-member threshold before launch, which drew 400 applications.

**Carrie Melissa Jones, CMJ Group**
- Lists "launching with an empty content calendar" as a classic community launch mistake.

## 4. Live, creator and community products

**Twitch (offline channel)** **(unverified; third-party creator guides, not Twitch docs)**
- An offline banner (1920×1080 recommended) usually carries the stream schedule and social links.
- Guides report the player prefers a channel trailer or recent VOD over the static banner for non-followers.

**YouTube Premieres**
- Scheduling a premiere creates a public watch page with a countdown, reminders and live chat that starts when the page goes up.
- Vevo's FAQ: the pre-playback countdown defaults to 2 minutes and can be set from 1 to 4 minutes.
- Chat replay is kept afterwards.
- Creator guides warn that a premiere with no audience just adds a countdown to an empty room: use liveness framing only when you have gathered people.

**Clubhouse**
- The home "Hallway" shows an "Upcoming events" strip above live rooms, with a calendar and per-event reminder bells.
- Users and guides described the live hallway as hit or miss; the scheduled layer kept the screen alive.

**Discord**
- Community Onboarding has been required for community servers since March 30, 2023: at least 7 default channels, at least 5 of them open for everyone to chat, plus a Server Guide.
- URL: https://support.discord.com/hc/en-us/articles/11074987197975-Community-Onboarding-FAQ
- Conversation Summaries (AI) were announced March 9, 2023 as an experiment in a limited number of servers; they bundle missed messages into topics.
- URL: https://support.discord.com/hc/en-us/articles/12926016807575-In-Channel-Conversation-Summaries

**Slack**
- Slack AI launched channel recaps and thread summaries in February 2024; a daily digest of followed channels was added later.
- URL: https://slack.com/blog/news/slack-ai-has-arrived

**Graphy (India)**
- Live-class recording is opt-in: the creator enables showing recordings to learners; recordings appear as course content 3–5 hours after the class.
- Classes are scheduled in advance in the Course Builder.

**TagMango (India)** **(partly unverified; vendor pages contradict each other on recordings)**
- Session reminders at 24 hours, 30 minutes and 15 minutes before, on WhatsApp and email.
- During a session, the event appears on every registered attendee's feed with a one-tap Join button.

**Classplus (India)** **(vendor marketing; student-dashboard detail from a low-authority blog)**
- Advertises automatic recordings of live classes and a notifications area for live-class announcements.
- Reported student dashboard split into current or upcoming live classes and recordings.

**Pattern across Indian creator platforms:** WhatsApp reminders plus recordings as course content. The schedule and the archive are the product when nothing is live.

## 5. AI-era products

**Gemini (via Mobbin)**: greeting plus four suggested prompts that show the range of tasks.

**GitLab Duo**: specialised prompts and example interactions as empty-state placeholders.

**Slack AI and Discord Conversation Summaries**: see section 4.

**Meta AI character profiles (Axios, Financial Times, January 2025)**
- Meta launched 28 AI persona profiles in September 2023.
- After a Financial Times interview in January 2025 drew attention to them, users found stereotyped personas (such as "Liv") and discovered they could not block them.
- Meta spokesperson Liz Sweeney said the company had identified the bug affecting blocking and was removing the accounts. Meta deleted all of them.
- Lesson: synthetic "members" destroy trust faster than an empty room does.

## 6. Not yet verified

These were not researched directly. Do not attribute specific patterns to them without checking first: Apple Human Interface Guidelines, Salesforce Lightning, Luke Wroblewski's specific empty-state guidance, Samuel Hulick's specific guidance (Hurff recommends *The Elements of User Onboarding*), Skool, Mighty Networks, Geneva, Substack, Patreon, Strava, Duolingo, Kick, Instagram Live, Zoom, Google Meet, X Spaces.

If the user needs evidence from one of these, search for it before citing it.
