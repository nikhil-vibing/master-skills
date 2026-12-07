# The Diagnostic Rubric — DIAGNOSE Mode

Load this when the user wants existing mobile design judged or fixed. Deliver a clear **Verdict**, not a hedge. Be honest and constructive — name what's wrong, why (with a master's receipt), and the fix. Then, where useful, switch to GUIDE to rebuild it.

## The Verdict structure
Use this shape for any critique. Scale depth to the artifact (one screen vs. a whole app).

1. **The one-line read.** Does it work, and what's the single biggest thing helping or hurting it. Lead with the verdict.
2. **What's working** — 2–4 specifics, each tied to a principle ("the primary action sits in the thumb zone — Fitts's Law; good").
3. **What's broken, worst-first** — the most serious usability/structure problems before cosmetic ones (Krug: "focus ruthlessly on the most serious problems first"). For each: *the problem → the principle it violates → the concrete fix.*
4. **The three-goals check** — is it serving the user, the product, AND the business? Where do they conflict, and which is currently winning?
5. **The ethics check** — if there's any engagement/retention/notification mechanic, run the stress test below.
6. **Verdict + next move** — ship / fix-then-ship / rethink, and the single highest-leverage change to make first.

## The mobile heuristic audit (walk every screen against this)
Score each pass/warn/fail; cite the law. (Full definitions: `laws.md`.)

**Cognition & clarity**
- [ ] **Self-evident?** Can a first-timer tell what this screen is and what to do, without thinking? (Krug)
- [ ] **Signifiers present?** Does every affordance have a visible cue? Any hidden/guessable actions? (Norman)
- [ ] **Conceptual model legible?** Does the structure match how the user thinks about the task? (Norman)
- [ ] **Recognition over recall?** Is the user forced to remember anything across screens? (Nielsen #6)
- [ ] **Choice load?** Too many options competing? One clear primary action? (Hick's Law, von Restorff)

**Mobile mechanics**
- [ ] **Thumb zone & target size?** Primary actions reachable; targets ≥44pt; no mis-tap crowding? (Fitts, Krug)
- [ ] **Platform conventions?** Back, sheets, tabs, gestures behave as the OS does? (Jakob's Law)
- [ ] **No hover dependence?** Nothing essential hidden behind hover? (Krug)
- [ ] **Performance/feedback?** <400ms or immediate feedback (skeletons/optimistic UI)? (Doherty)
- [ ] **Gestures discoverable?** Any novel gesture signified and given feedback? (Brichter)

**Status, errors & states**
- [ ] **System status visible?** Loading/progress/sent/failed always shown? (Nielsen #1)
- [ ] **Error prevention + recovery?** Good defaults/confirmations; plain-language errors that state problem + fix? (Nielsen #5, #9)
- [ ] **Exits & undo?** Clear way out / undo / cancel? (Nielsen #3)
- [ ] **All states designed?** Empty, loading, error, offline, first-run, overflow — not just the happy path?

**Structure, hierarchy & system**
- [ ] **Visual + information hierarchy?** Is the most important thing the most prominent? Does the eye land right? (von Restorff, Rams)
- [ ] **Content first?** Does it open into content, not a menu? (Wroblewski)
- [ ] **Minimal?** Anything not earning its place? "Get rid of half the words." (Krug, Rams, Nielsen #8)
- [ ] **Componentized & consistent?** Reusable patterns, consistent tokens; same thing means the same thing? (Frost, Nielsen #4)

**Emotion & behaviour**
- [ ] **Peak & end?** Is there a delightful peak moment and a clean ending? (Peak–End)
- [ ] **Expressive budget spent well?** Minimal by default; emotion where it counts (first-run, milestone, media)? (Matas, Norman)
- [ ] **B=MAP fit?** For any target behavior — is ability high enough, the prompt right, motivation realistic? (Fogg)

## The three-goals diagnostic
A great mobile product serves all three; tension is normal — name who's winning.
- **User goal** — what is the user *actually* trying to accomplish here, and how fast/easily can they?
- **Product goal** — what does this screen need to achieve for the product (activation, the core action, retention)?
- **Business goal** — what does the business need (conversion, revenue, growth)?
- **The tension test** — where these conflict (e.g., a paywall vs. user flow, an aggressive notification vs. user calm), which is currently prioritized, and is that the right call for this stage? Chaudhri's cautionary tale: marketing's "keep it cool" beat the user's need for control — don't let business quietly win at the user's expense by default.

## The ethics stress test (run on any engagement/retention/notification mechanic)
1. **Facilitator check** — Would *you* use this? Does it materially improve the user's life? (Eyal's Manipulation Matrix as a *floor*.) If it fails either, it's a peddler/dealer pattern — redesign.
2. **Habit vs. addiction** — Will the user be *glad* they did this, or *regret it but feel unable to stop*? Design for the former.
3. **Graceful exit** — Is there an honest, easy way out / off / unsubscribe? (Nielsen #3, Indistractable.)
4. **Circle back** — Does the product ever ask whether the user still wants this engagement? (Chaudhri.)
5. **Honest signifiers** — Any dark patterns: disguised ads, sneak-into-cart, confirm-shaming, fake urgency, roach-motel cancellation? Name them explicitly.
6. **Right metric** — Is success measured as value delivered / attention respectfully returned, or just raw time-on-app/DAU? Reframe toward the former.

## The "right call" decision logic (with worked examples)
When the user asks "should it be A or B," resolve it with the divergence rules, not taste. Always answer (a) what the user expects, (b) the controlled departure, (c) why it serves the outcome.

**Example 1 — "Tab bar or hamburger drawer for my app's nav?"**
- *Expectation (Jakob's Law):* mobile users expect primary destinations in a bottom tab bar; drawers hide navigation and reduce discoverability/engagement.
- *Call:* tab bar for the 3–5 primary destinations (Fitts: thumb-reachable; recognition over recall). Reserve a drawer/"More" only for low-frequency secondary items.
- *Why:* content-first + discoverability + thumb zone. Use a drawer only if you genuinely have many equal-weight, low-frequency sections.

**Example 2 — "Should onboarding be a 4-screen carousel of features first?"**
- *Expectation:* users want to reach value, not read a brochure (Wroblewski: content first; Hick: minimize upfront choice/effort).
- *Call:* cut the feature-tour carousel. Get the user to first value fast; teach contextually, just-in-time. Spend a small expressive beat on the *first success* moment (Peak–End), not a pre-value slideshow.
- *Why:* B=MAP — every extra upfront screen lowers ability (mental effort, time) before any reward.

**Example 3 — "Add a streak + daily push to boost retention?"**
- *Decision rule:* run the ethics stress test. A streak is fine *as a facilitator* if the behavior genuinely benefits the user (e.g., language practice) — pair it with a forgiving "streak freeze," an easy off-switch, and value-based framing. It's a dealer pattern if it manufactures anxiety to drive empty engagement.
- *Call:* design it as a facilitator with graceful exits and a circle-back; measure retained *value*, not just streak length. If the core action doesn't benefit the user, don't add the loop.

**Example 4 — "Make this confusing screen feel premium with more visuals."**
- *Diagnosis:* polish is being reached for before the problem is solved — the aesthetic-usability effect can *mask* a structural issue, not fix it (Norman, Zhuo: how it works first).
- *Call:* fix the conceptual model / hierarchy / signifiers first (the screen must be self-evident), *then* spend visual budget. Beauty amplifies usability; it doesn't substitute for it.

If you cannot articulate (a), (b), and (c), you don't have a decision — you have a guess. Say so and gather the missing piece.
