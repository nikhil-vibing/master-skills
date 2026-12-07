# Evidence: What the Science Supports, What's Contested, What to Hedge

Read this before quoting a statistic or making a neuroscience claim. The field is full of confident folklore; getting the tiers right is what makes advice trustworthy.

## Contents
1. Neuroscience and psychology: claim status
2. The Haidt–Odgers debate
3. Deactivation experiments
4. Metrics and business incentives
5. Claims to hedge or avoid
6. How to phrase uncertain claims

---

## 1. Neuroscience and psychology: claim status

| Claim | Status | Source |
|---|---|---|
| Dopamine neurons encode reward prediction error | **Well supported** | Schultz, Dayan & Montague, *Science* (1997); decades of replication |
| Dopamine = pleasure | **Wrong / oversimplified.** Dopamine drives "wanting" (incentive salience); "liking" runs on smaller opioid/hedonic hotspots | Berridge & Robinson, *American Psychologist* (2016) |
| Variable-ratio reinforcement produces persistent responding | **Well supported** (animal and gambling research) | Skinner; Schüll |
| Likes activate adolescent reward circuitry | **Supported (lab fMRI, small samples).** Teens viewing their own photos with many likes showed nucleus accumbens activation and were more likely to like photos shown with many likes, including risky ones. Cognitive-control regions were less active when viewing risky photos. | Sherman et al., *Psychological Science* 27(7), 2016 (n=32); follow-up in *Child Development* (n=61, ages 13–21) |
| Each like is a measurable "dopamine hit" | **Pop-science shorthand.** No study measures dopamine release per notification in people using apps; fMRI BOLD in reward regions is an indirect proxy. | Inference from the above |
| Loss aversion drives streak behavior | **Supported** (behavioral economics + company A/B data) | Kahneman & Tversky; Duolingo blog |
| Removing stopping cues extends sessions | **Supported** (behavioral research; the slot-machine literature; companies' own design choices) | Alter; Schüll |
| Social media *causes* the teen mental-health decline | **Contested** | Haidt (2024) vs. Odgers (*Nature*, 2024) |
| Deactivation improves well-being | **Mixed, but a real signal** (see §3) | Allcott et al. (2020); Meta's "Project Mercury" (alleged) |

**Useful framing:** "dopamine hit" is fine as a metaphor. The accurate version is: *unpredictable social rewards and the cues that predict them drive wanting and learning through dopamine prediction-error signals; this makes checking behavior persistent even when it isn't pleasurable.*

---

## 2. The Haidt–Odgers debate

- **Haidt** (*The Anxious Generation*, 2024): a phone-based childhood is a major cause of the post-2012 rise in teen anxiety and depression.
- **Candice Odgers** (*Nature* review, 29 Mar 2024) argues the claim that digital tech is "rewiring" children's brains and causing an epidemic of mental illness isn't supported by the science. Large searches for big effects found a mix of no, small and mixed associations, and most data are correlational.
- **Haidt's reply:** he contests the correlation-vs-causation criticism and points to experimental and natural-experiment evidence.
- **Bottom line for designers:** population-level causation is unsettled. But the companies' own files document that compulsive-use design *exists*, is *intended*, and correlates with self-reported harm, and that is the standard regulators and juries applied in 2026. Design decisions don't need to wait for the causal debate to end.

---

## 3. Deactivation experiments

- **Allcott, Braghieri, Eichmeyer & Gentzkow, *American Economic Review* 110(3), 2020:** four weeks off Facebook raised subjective well-being. Life satisfaction improved by about 0.12 SD, anxiety by about 0.10 SD and depression by about 0.09 SD, which is roughly 25–40% of the effect of standard psychological interventions.
- **Meta's "Project Mercury"** (per MDL plaintiffs, *alleged*): a week off Facebook lowered depression, anxiety, loneliness and social comparison. The study was reportedly not published.

---

## 4. Metrics and business incentives

- **What gets optimized:** DAU/MAU ("stickiness"), sessions per day, session length, time spent, D1/D7/D30 retention, notification CTR, creator posting frequency.
- **Reference points:**
  - Duolingo reported DAU/MAU of 34.7% in its Q4 2024 shareholder letter; Q2 2026 figures (58.7M DAU / 140.6M MAU) imply about 42%.
  - Discord claims 90M+ DAU (company-reported).
- **How metrics shape design:** if time spent is the north star, every design review favors autoplay, infinite feeds and more notifications, because each wins its own A/B test. The EU findings describe exactly this dynamic.
- **Internal evidence of intent** (*alleged*): Meta (2016), "the top priority for the company in 2017 is teens" and teens are "crucial to driving overall time spent"; TikTok, younger users perform better across most engagement metrics, and the screen-time tool's success was partly measured by public trust rather than reduced use.
- **The structural problem:** ad revenue scales with attention, so well-being features that cut time spent cut revenue. Subscription and outcome-based models (communities, courses, cohorts) align better with healthy loops, which is a real advantage worth pointing out to community builders.

---

## 5. Claims to hedge or avoid

| Claim | Status | How to handle |
|---|---|---|
| Instagram deliberately withholds likes to release them in bursts | **Unverified; Instagram publicly denied it** | Mention only as an allegation, and say it was denied |
| Aza Raskin invented infinite scroll | **Disputed** (Microsoft's Feb 2006 patent application) | Say "credited with popularizing" |
| Infinite scroll wastes "200,000 human lifetimes per day" | **Rhetorical estimate; primary source unconfirmed** | Avoid, or label it clearly as Raskin's rhetorical estimate |
| TikTok hooks users in 260 videos / 35 minutes | **Alleged**: TikTok's internal "habit" metric as characterized by Kentucky investigators, not a clinical addiction threshold | Quote with that framing |
| Meta's settlement was $X from Y states | **Figures conflict** ($17–18B; 29–51 states) | Give the range or cite a specific outlet |
| Duolingo "3.6× more likely to complete the course", "streaks boost engagement 60%" | **Circulating without clear primary sourcing** | Don't use; stick to Duolingo's own blog numbers |
| MEE6 gives 15–25 XP per message | **Community-reported** | Label as community-reported (the level formula is official) |
| Discord "S-1" user figures | **No public S-1 exists** | Use the company newsroom figures, labeled |
| EU found TikTok/Meta in breach | **Preliminary findings** | Always say "preliminarily" |
| KOSA is law | **False as of Sept 2026** | Give the current status and the date |

---

## 6. How to phrase uncertain claims

- **Documented:** "Duolingo reports that…", "a jury found…"
- **Alleged:** "According to the Kentucky AG's complaint (which TikTok disputes)…"
- **Research:** "A small fMRI study (n=32) found…"
- **Contested:** "Researchers disagree: Haidt argues…, Odgers counters…"
- **Unverified:** "A widely repeated but unverified claim holds…, which the company denied."
