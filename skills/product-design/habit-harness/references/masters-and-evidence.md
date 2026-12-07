# Masters, Science and Evidence

Read this when the user wants the "why", citations, or ammunition to persuade stakeholders (founders, clients, developers) to keep a convention.

## Contents
1. The masters and their core ideas
2. Shared patterns across the masters
3. The cognitive science underneath
4. Evidence table (with dates)
5. Caveats on the evidence
6. Source links for re-verification

---

## 1. The masters and their core ideas

**Jakob Nielsen / Nielsen Norman Group**
- **Jakob's Law (2000):** users spend most of their time on other sites, so they expect yours to work like the ones they already know. Conventions used by most sites become burned into users' brains, and you deviate "on pain of major usability problems". Nielsen applies this explicitly to mobile apps too.
- *"End of Web Design" (2000):* standardised sites do more business. Think "shopping cart" and blue links.
- **Eye-tracking:**
  - F-pattern scanning (2006, 232 participants), reaffirmed in 2017 including on mobile. It is one of several patterns (spotted, layer-cake, commitment) and appears mainly with unformatted text. It is mirrored in RTL.
  - Horizontal attention leans left: 80% of viewing time goes to the left half.
- **Icons:** universal icons are rare, so label them.
- **Hamburger icon:** recognisable top-left with three equal lines, but "not foolproof or universally understood", especially for less tech-savvy users (Kate Kaplan, 2025).
- **Logos:** a centred logo made users 6× as likely to fail to reach the homepage in one click. A top-left logo produced 89% higher brand recall than a right-side logo (39% vs 21%, 128 users).

**Don Norman: *The Design of Everyday Things***
- **Affordances vs signifiers.** On screens, most "affordances" are *learned* signifiers: underlines, raised buttons, chevrons, sheet grabbers.
- **Three models:** the designer's model, the system image and the user's mental model. Users only see the system image, and conventions are the cheapest way to make it match a model they already hold.
- **Gulfs of execution and evaluation.** Ticks, spinners and colour close the "did it work?" gulf. Where no natural mapping exists, standardise: a known arbitrary standard beats an unknown "better" one.

**Steve Krug: *Don't Make Me Think***
- Users scan, satisfice and muddle through. Conventions are "your friends". Innovate only when you have a clearly better idea that needs no learning.
- **The trunk test.** On any page, can the user tell the site, the page, the major sections, their options, where they are, and how to search?

**Alan Cooper: *About Face***
- **Idioms beat metaphors.** Scrollbars, hamburgers, pull-to-refresh and swipe-to-archive have no real-world analogue, but "good idioms need to be learned only once".
- **Design for perpetual intermediates.** Conventions let them carry skill from one product to the next.

**Luke Wroblewski: *Mobile First*, *Web Form Design***
- Design for the constraints of the small screen first.
- For forms: labels on top, inline validation, the right keyboard for the input, and fewer fields.

**Steven Hoober: how people hold phones**
- The 2013 study had 1,333 observations (780 touching the screen). Grips: one-handed 49%, cradled 36%, two-handed 15%. Of one-handed use, 67% was right thumb and 33% left. People switch grips constantly.
- Josh Clark later formalised the "thumb zone".

**Jon Yablonski: *Laws of UX***
- Jakob's, Fitts's, Hick's and Miller's laws.
- Doherty threshold: keep responses under about 400 ms.
- Tesler's law: move complexity into the system.
- Aesthetic-usability effect, peak-end rule, von Restorff effect (make the primary CTA distinct), goal-gradient and Zeigarnik effects (progress bars, streaks).

**Baymard Institute: large-scale e-commerce UX benchmarks**
- Average documented cart abandonment is 70.22% across 50 studies (updated September 2025).
- Top addressable reasons: extra costs 40%, forced account creation 18%, long or complicated checkout 17%.
- The average US checkout shows 23.48 form elements (14.88 fields), against an ideal of 12–14 elements (7–8 fields).
- Better checkout design could lift conversion by 35.26%, about $260B in recoverable orders across the US and EU.

**Apple Human Interface Guidelines and Google Material Design: the trainers of billions**
- Touch targets: 44 pt (Apple) and 48 dp (Material).
- iOS patterns: tab bar, back chevron, edge swipe.
- Android patterns: bottom navigation, system back, FAB, snackbars.
- Material's 8 dp grid is the source of the 4/8-pt spacing systems now used almost everywhere.

**Nir Eyal (*Hooked*) and BJ Fogg (Behavior Model)**
- **Fogg: B = MAP.** Behaviour happens when motivation, ability and a prompt converge. Conventions raise ability at no cost.
- **Eyal: the Hook Model** (trigger → action → variable reward → investment). The Manipulation Matrix asks whether a hook serves the user's own goals.

**Others**
- **Susan Weinschenk** (*100 Things Every Designer Needs to Know About People*): peripheral gist processing, social cues, loss and progress.
- **Jared Spool:** "intuitive" means a small gap between current knowledge and target knowledge. The "$300 million button" story (removing forced registration) is anecdotal.
- **Bruce Tognazzini** (*First Principles of Interaction Design*): consistency with user expectations, Fitts's law, latency reduction.
- Also: **Josh Clark** (*Designing for Touch*), **Jenifer Tidwell** (*Designing Interfaces*), **Kara Pernice** (NN/g's 2017 F-pattern update), and **Tuch & Bargas-Avila** (prototypicality research).

## 2. Shared patterns across the masters
1. Convention beats novelty unless the gain is large and self-evident.
2. Innovate on the core value; conventionalise everything else.
3. Platform first, ecosystem second, brand third.
4. Position is part of meaning.
5. Label anything that isn't universal.
6. Give instant, conventional feedback (response within about 0.1 s, 1 s or 10 s, depending on the task).
7. Design for thumbs and for scanning.
8. Test locally: age, literacy, language and region change which habits exist.
9. New conventions take years and many products to form.

## 3. The cognitive science underneath

| Mechanism | What the science says | Design implication |
|---|---|---|
| Habit and automaticity | Wood, Quinn & Kashy (2002): roughly a third to a half of everyday behaviours are habitual (43% in one diary study, 35% in another). Lally et al. (2010): automaticity took a median of about 66 days to form (range 18–254). | Moving "send" or "refresh" breaks automaticity and causes slips. |
| Schema theory (Bartlett, Rumelhart) | People store generic frameworks and fill gaps with defaults | Match the category schema (product page, chat, feed, bank). |
| Prototypicality (Tuch et al., 2012) | 119 screenshots; low complexity and high prototypicality drove appeal at 50 ms, and even at 17 ms | Looking like your category is a trust signal. |
| Mere-exposure effect (Zajonc, 1968) | Repeated exposure increases liking | Familiar patterns feel trustworthy before use. |
| Cognitive load (Sweller; Miller; Cowan) | Working memory holds about 4 chunks | Novel UI spends memory that belongs to the user's task. |
| Transfer of learning (Thorndike) | Skills transfer through shared elements | Shared icons, gestures and placement give competence on day one. |
| Recognition over recall (Nielsen heuristic #6) | Recognising is easier than remembering | Visible navigation, labels, recent searches, suggested prompts. |
| Negative transfer | Old habits intrude on new tasks ("familiarity becomes interference") | Never reuse a known icon, colour or gesture for a new meaning. |

## 4. Evidence table

| Finding | Number | Source (date) |
|---|---|---|
| Hidden vs visible navigation | Discoverability cut almost in half; longer tasks; tasks rated harder | NN/g (2016; 179 participants, 6 sites) |
| Centred vs left logo | 6× more one-click home failures | NN/g (14 retail sites) |
| Logo placement and recall | 39% vs 21% recall (left vs right) | NN/g (128 users) |
| Left-side attention | 80% of viewing time on the left half | NN/g (2017) |
| Prototypicality | Prototypical, simple sites judged more appealing at 17–50 ms | Tuch et al., *IJHCS* 70(11), 2012 |
| Cart abandonment | 70.22% average; extra costs 40%, forced account 18%, long checkout 17% | Baymard (Sept 2025) |
| Password friction | 47–48% abandoned a purchase over a forgotten password | FIDO Alliance (2025) |
| Passkeys | About 5B in use; 90% awareness; 75% enabled | FIDO Alliance (2026) |
| AI chat scale | 900M weekly active users | OpenAI (Feb 2026) |
| UPI | 24.51B transactions, ₹29.82 lakh crore in Aug 2026 | NPCI (Sept 2026) |
| India internet | 958M active users; 57% rural; 44% have used AI features | IAMAI–Kantar (Jan 2026) |
| Indic language | 98% access Indic content; 57% of urban users prefer regional languages | IAMAI–Kantar (2024 report) |
| India mobile OS | Android 92.79% (web page-view share) | StatCounter (Aug 2026) |
| Streak habit | 15.4M streak revivals in one event; 58.7M daily active users | Duolingo Q2 2026 letter |
| Audio payment trust | 82 lakh Paytm Soundbox devices | Paytm (Sept 2023) |
| Quick-commerce | Blinkit 273.9M orders in a quarter; Zepto 2.3M+ orders a day | Eternal Q4 FY26; Zepto draft prospectus (June 2026) |
| Snap 2018 redesign | Petition with 1.2M+ signatures; −6.1% close, about $1.3B lost in a day | Change.org; Bloomberg / CNN Money (Feb 2018) |
| Guest checkout | "$300 million button" | Jared Spool (anecdotal) |

## 5. Caveats on the evidence
- **Some foundational data is old:** Hoober 2013, NN/g hidden navigation 2016, logo studies 2016–17. The direction has been reaffirmed, but exact percentages may have moved.
- **Some figures are secondary or anecdotal:** the 20M+ soundbox merchant estimate, unofficial "1B ChatGPT weekly users" claims, and the Spool button story.
- **Some metrics are imprecise:** WhatsApp India's "500M+" is a long-standing round number, and StatCounter measures page views, not devices.
- **Confounded event:** Snap's February 2018 drop coincided with a Citi downgrade.
- **Conventions evolve.** Re-audit yearly and test locally. Hong Kong and mainland China differ on red and green; urban and rural India differ on language preference.

## 6. Source links for re-verification
- Jakob's Law: https://jakobnielsenphd.substack.com/p/jakobs-law
- End of Web Design: https://www.nngroup.com/articles/end-of-web-design/
- Hamburger menus and hidden navigation: https://www.nngroup.com/articles/hamburger-menus/
- Hamburger recognisability (2025): https://www.nngroup.com/articles/hamburger-menu-icon-recognizability/
- Icon usability: https://www.nngroup.com/articles/icon-usability/
- Sparkle icon problem: https://www.nngroup.com/articles/ai-sparkles-icon-problem/
- Google's sparkle research: https://design.google/library/ai-sparkle-icon-research-pozos-schmidt
- Centred logos: https://www.nngroup.com/articles/centered-logos/
- Logo placement and recall: https://www.nngroup.com/articles/logo-placement-brand-recall/
- Text scanning patterns: https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/
- Horizontal attention: https://www.nngroup.com/articles/horizontal-attention-original-research/
- OK-Cancel button order: https://www.nngroup.com/articles/ok-cancel-or-cancel-ok/
- Prototypicality (Tuch et al.): https://research.google.com/pubs/archive/38315.pdf
- Thumb zone: https://www.smashingmagazine.com/2016/09/the-thumb-zone-designing-for-mobile-users/
- FIDO State of Passkeys 2026: https://fidoalliance.org/wp-content/uploads/2026/05/The-State-of-Passkeys-Global-Consumer-and-Workforce-Report-1.pdf
- Duolingo Q2 2026 letter: https://investors.duolingo.com/static-files/3c8277ee-bc94-4f5d-9b77-0db3e46f88b8
- India mobile OS share: https://gs.statcounter.com/os-market-share/mobile/india
- Colour and culture ("Up or Down?"): https://www.researchgate.net/publication/256252646_Up_or_Down_How_Culture_and_Color_Affect_Judgments
- Snap 2018 stock drop: https://techcrunch.com/2018/02/22/snap-stock-sinks-as-kylie-jenner-says-she-doesnt-use-snapchat-anymore
- WhatsApp Pay in India: https://techcrunch.com/2024/12/31/india-lifts-whatsapp-payment-curbs/
- Paytm Soundbox: https://paytm.com/blog/investor-relations/paytm-soundbox-deployed-every-6-seconds/
