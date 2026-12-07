# The Applied Physics — Laws, Heuristics & Models

The lookup layer. When you need the exact principle to apply or cite, it's here. These are the "physics" the masters converge on — absorb wholesale; they don't go out of fashion.

## Table of Contents
1. The consensus non-negotiables (what (nearly) all masters agree on)
2. Norman's core vocabulary
3. Nielsen's 10 Usability Heuristics
4. The Laws of UX (Yablonski)
5. Behaviour models: Fogg's B=MAP & Eyal's Hook Model
6. Atomic Design hierarchy (Frost)
7. Rams's 10 Principles of Good Design
8. Mobile-specific applied rules

---

## 1. The consensus non-negotiables
The principles that recur across the craft, leadership, and foundation lineages. Attribution shown so you can teach with receipts.

1. **Design is how it works, not how it looks.** (Zhuo, Norman, Brichter, Rams.)
2. **Respect the human cognitive blueprint.** (Norman, Nielsen, Krug, Yablonski, Fogg.)
3. **Reduce, prioritize, simplify.** (Wroblewski, Rams, Krug, Nielsen, Matas.)
4. **Iterate relentlessly with feedback.** (Norman, Nielsen, Krug, Zhuo, Chaudhri, Matas. Partial dissenter: Brichter tuned by feel without user testing — exceptional, not a license to skip testing.)
5. **Consistency & conventions lower cognitive load.** (Nielsen/Jakob's Law, Frost, Yablonski.)
6. **Make the right action obvious and provide feedback.** (Norman, Brichter, Nielsen.)
7. **Prototype to "feel it."** (Matas, Brichter, Zhuo, Norman.)
8. **Tie design to outcomes and the three goals — ethically.** (Zhuo, Wroblewski, Eyal, Chaudhri.)

---

## 2. Norman's core vocabulary
The words you reason *with* — most "confusing UI" problems are a missing one of these.
- **Affordance** — a possible action between a user and an object (a button *can* be pressed). A property of the relationship, not the object alone.
- **Signifier** — the perceivable *cue* that communicates the affordance (the visual that says "press me"). Missing signifiers are the #1 cause of "I didn't know I could do that."
- **Mapping** — the relationship between controls and their effects; good mapping is spatial/natural (slider up = more).
- **Feedback** — immediate, informative response to every action ("what just happened?"). See Nielsen's "visibility of system status."
- **Constraints** — physical/logical/cultural limits that prevent error and narrow choices.
- **Conceptual model** — the user's mental model of how the system works; the design must make a legible one. Mismatch = confusion.
- **The three emotional levels** — **visceral** (first-impression appearance), **behavioral** (the feel of use), **reflective** (the meaning/story afterward). Design consciously for all three.
- **"Attractive things work better"** — positive affect makes users more tolerant and more creative in problem-solving (the mechanism behind the aesthetic-usability effect).

---

## 3. Nielsen's 10 Usability Heuristics (1994)
The default audit checklist. In DIAGNOSE mode, walk a screen against all ten.
1. **Visibility of system status** — always show what's happening (loading, progress, sent/failed).
2. **Match between system and the real world** — use the user's language and familiar concepts, not internal jargon.
3. **User control and freedom** — clearly marked exits, undo, redo, cancel ("emergency exits").
4. **Consistency and standards** — same word/action means the same thing; follow platform conventions (Jakob's Law).
5. **Error prevention** — prevent problems before they happen (confirmations, constraints, good defaults) over good error messages.
6. **Recognition rather than recall** — make options/actions visible; don't force memory across screens.
7. **Flexibility and efficiency of use** — accelerators/shortcuts for experts that stay invisible to novices.
8. **Aesthetic and minimalist design** — no irrelevant/rarely-needed information competing with the relevant.
9. **Help users recognize, diagnose, and recover from errors** — plain-language errors that state the problem *and* the fix.
10. **Help and documentation** — ideally unnecessary, but when needed, searchable and task-focused.

Method note: a **heuristic evaluation** by 2–5 reviewers against this list catches ~60% of issues cheaply.

---

## 4. The Laws of UX (Yablonski)
Psychology principles mapped to interface decisions. Cite the law, then the move it implies.
- **Jakob's Law** — users spend most time in *other* apps and expect yours to work the same way. *Move:* default to convention; break it only deliberately and with feedback.
- **Fitts's Law** — time to acquire a target is a function of distance and size. *Move:* make tap targets large (≥44px) and place primary actions in the thumb zone.
- **Hick's Law** — decision time grows with the number/complexity of choices. *Move:* reduce options, chunk, progressively disclose; one primary action per screen.
- **Miller's Law** — people hold ~7 (±2) items in working memory. *Move:* chunk content; don't make users carry state in their head.
- **Postel's Law (Robustness)** — be liberal in what you accept, conservative in what you output. *Move:* accept messy input (any phone format), give clear consistent output; design tolerant forms.
- **Peak–End Rule** — people judge an experience by its peak and its end, not the average. *Move:* engineer a delightful peak moment and a clean ending; spend "expressive budget" here.
- **Aesthetic–Usability Effect** — users perceive attractive design as more usable and are more forgiving of minor issues. *Move:* polish matters — but never as a substitute for actual usability.
- **Von Restorff (Isolation) Effect** — the item that differs most is the most remembered. *Move:* make the single most important action visually distinct.
- **Tesler's Law (Conservation of Complexity)** — every system has irreducible complexity; someone must bear it. *Move:* absorb complexity into the product so the user doesn't carry it (smart defaults, automation).
- **Doherty Threshold** — productivity soars when system response is <400ms. *Move:* keep interactions under ~400ms or show immediate feedback (optimistic UI, skeletons); perceived performance is craft.

---

## 5. Behaviour models — use ethically (see the Guardrail in SKILL.md)

### Fogg's Behavior Model — **B = MAP**
A behavior occurs only when **M**otivation, **A**bility, and a **P**rompt converge at the same moment.
- **Ability is usually the cheapest lever** — make the behavior easier rather than trying to pump motivation (which fluctuates). Ability chain: **Time, Money, Physical Effort, Mental Effort, Routine** — the weakest link caps ability.
- **Three prompt types**, matched to where the user sits:
  - **Spark** — when ability is high but motivation is low (raise motivation).
  - **Facilitator** — when motivation is high but ability is low (make it easier).
  - **Signal** — when both are high (a simple reminder). *Most teams over-send Signals and wonder why conversion is flat.*
- **Tiny Habits** — shrink the behavior comically small, anchor it to an existing routine, let it compound. Troubleshoot order: prompt → ability → motivation.

### Eyal's Hook Model
**Trigger → Action → Variable Reward → Investment**, looping.
- **Trigger** — external (notification, icon, email) graduates to internal (an emotion/routine the product becomes associated with).
- **Action** — the simplest behavior in anticipation of reward (apply Fogg here: easy beats motivating).
- **Variable Reward** — unpredictable reward (rewards of the tribe / the hunt / the self) sustains engagement; "leave them wanting more."
- **Investment** — the user puts in data/content/effort/social capital, which loads the next trigger and increases stickiness.
- **Manipulation Matrix** (the *ethical floor*, not ceiling): *Would I use it myself? Does it materially improve the user's life?* → facilitator / entertainer / peddler / dealer. **Design only as a facilitator.** A *habit* = the user is glad; an *addiction* = the user regrets it but can't stop.

---

## 6. Atomic Design hierarchy (Frost)
A mental model for structuring UI into reusable components — **not a sequential process**.
- **Atoms** — foundational elements: labels, inputs, buttons, icons, color/type tokens.
- **Molecules** — small functional groups: a search field + button; an input + label + error.
- **Organisms** — distinct sections: a header, a card, a tab bar, a feed row.
- **Templates** — page-level skeletons showing content structure (no real content).
- **Pages** — templates filled with real, representative content; where you test whether the system holds up.
Practice: the labels serve *communication*, not dogma. Pair with **design tokens** (color, spacing, type, radius, motion) and a component catalog (Storybook) so a change to one component is visible across all screens. Don't design atoms in isolation and hope they cohere — move between part and whole.

---

## 7. Rams's 10 Principles of Good Design
The taste bedrock. Good design:
1. is **innovative**; 2. makes a product **useful**; 3. is **aesthetic**; 4. makes a product **understandable**; 5. is **unobtrusive**; 6. is **honest**; 7. is **long-lasting**; 8. is **thorough down to the last detail** ("Care and accuracy in the design process show respect towards the user"); 9. is **environmentally friendly**; 10. is **as little design as possible** ("Weniger, aber besser" — less, but better).

---

## 8. Mobile-specific applied rules
The roster's principles, translated to the phone.
- **One eyeball, one thumb** (Wroblewski) — design for divided attention and one-handed reach. Primary actions in the bottom thumb zone; top corners are for low-frequency actions.
- **Tap targets ≥44pt/48dp**, with spacing to prevent mis-taps (Fitts + Krug).
- **Content first, navigation second** (Wroblewski) — launch into content, not a menu of options.
- **Respect platform conventions** (Jakob's Law) — iOS HIG vs. Material; back behavior, sheets, tab bars, system gestures. Don't fight the OS.
- **No hover** — touch has no hover state; never hide essential affordances behind it (Krug, 3rd ed.).
- **Design every state** — empty, loading (skeletons/optimistic UI for the Doherty Threshold), error, offline, first-run, and "too much data." Apps break in the states people forget to design.
- **Gestures need signifiers + feedback** — a novel gesture must be discoverable and show what's happening (Brichter's pull-to-refresh lesson).
- **Performance is craft** — 60fps, <400ms response or immediate feedback (Brichter; Doherty).
- **Notifications are a contract** — every engagement loop needs a graceful exit and a "circle back" (Chaudhri); a Signal without value erodes trust (Fogg).
