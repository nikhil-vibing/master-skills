# Text Smells Catalogue

Use this during audits. Each smell has a detection hint, a before/after, and the principle behind the fix. The script `scripts/text_audit.py` detects some of these automatically (marked **[script]**); the rest need a visual check.

## Contents
- A. Headers and hierarchy (1–3)
- B. Content and data (4–8)
- C. Inputs and forms (9–11)
- D. Feedback and state (12–16)
- E. Navigation and actions (17–20)
- F. Onboarding and empty screens (21–23)
- G. Aesthetic defaults (24–25)

---

## A. Headers and hierarchy

**1. Subtitle repeats the title.**
Detect: a heading followed by a smaller line restating it.
Before: "Your Orders" / "View and manage all of your orders here"
After: "Orders"
Why: hierarchy through contrast; Krug's happy talk.

**2. Section headings over every block.**
Detect: every group has a heading even when content is self-identifying.
Before: "Recent Activity" heading above a list of timestamped rows.
After: remove the heading, or reduce it to a small overline label if the screen has several groups.
Why: format and context identify content (Refactoring UI).

**3. "Important:" / "Note:" / "Tip:" prefixes.** **[script]**
Before: "Note: Changes are saved automatically."
After: a small "Saved" indicator with a check that appears after edits.
Why: importance through contrast and state, not labels.

## B. Content and data

**4. A paragraph inside every card.**
Detect: cards with more than one line of body text.
Before: card with title, three-line description, "Learn more" link.
After: thumbnail, one-line title, one metadata chip ("12 min"), whole card tappable.
Why: people read ~20% of words (NN/g).

**5. `Label: value` pairs.** **[script]**
Before: "Status: Active", "Price: $19.99", "Bedrooms: 3"
After: green badge "● Active", "$19.99" in bold, "3 bedrooms"
Why: "Labels are a last resort" (Refactoring UI).

**6. Stats written as sentences.** **[script: long sentence with numbers]**
Before: "You have completed 3 out of 5 lessons this week, great job!"
After: progress ring with "3/5" inside; a small flame or streak icon.
Why: data-ink ratio (Tufte); Apple Activity rings.

**7. Trend described in words.**
Before: "Your spending increased by 12% compared to last month."
After: amount in large type, "▲ 12%" chip in the warning role, sparkline.
Why: visual comparison scans faster than prose.

**8. Lists of features or benefits as bullet text.**
Before: five bullet points explaining what a plan includes.
After: a compact comparison with check icons, or icon + 1–3 word rows.
Why: recognition over recall; scannability.

## C. Inputs and forms

**9. Helper text under every field.**
Before: "Enter your email address so we can send you updates" under an email field.
After: label "Email", placeholder "name@example.com", keyboard type set to email. Help appears only on error.
Why: format and input type carry meaning.

**10. Instructions explaining how to use a control.** **[script]**
Before: "Tap the button below to select your preferred date."
After: a date chip that opens a picker; the chip looks tappable.
Why: signifiers replace instructions (Norman, Krug).

**11. Vague or colour-only errors.**
Before: red border only, or "Invalid input."
After: red border + error icon + "Use at least 8 characters."
Why: WCAG 1.4.1; errors are where words must stay.

## D. Feedback and state

**12. "Success!" dialogs.** **[script]**
Before: modal "Your changes have been saved successfully!" with an OK button.
After: button morphs into a check, row updates, light haptic; optional brief toast "Saved".
Why: feedback close to the action (Saffer).

**13. "Loading, please wait…"** **[script]**
Before: centred spinner with text.
After: skeleton matching the final layout.
Why: perceived speed; no reading needed.

**14. Status as a coloured word only.**
Before: "Pending" in orange text.
After: orange badge with clock icon + "Pending".
Why: WCAG 1.4.1; NN/g colour + icon study.

**15. Confirmation of the obvious.**
Before: "You are now viewing your profile."
After: delete it; the screen title and content already say so.
Why: Krug.

**16. Error screens that apologise at length.**
Before: "Oops! Something went wrong. We're really sorry for the inconvenience. Our team has been notified…"
After: illustration, "Couldn't load feed", "Retry" button.
Why: cause + action; brevity except where clarity requires words.

## E. Navigation and actions

**17. Several equal-weight buttons.**
Before: three filled buttons in a row.
After: one filled primary; others tonal, outlined or text.
Why: one primary action per screen; Hick's law.

**18. Long button labels.** **[script]**
Before: "Click here to continue to the next step"
After: "Continue"
Why: buttons are verbs, 1–3 words.

**19. Icon-only navigation.**
Before: a tab bar of five unlabelled icons.
After: icon + short label on every tab.
Why: NN/g icon usability; Norman.

**20. Hamburger hiding core sections.**
Before: all main sections behind a menu icon.
After: bottom tab bar with 3–5 core destinations.
Why: LukeW; Redbooth +65% DAU.

## F. Onboarding and empty screens

**21. Feature-tour carousels.**
Before: four slides of illustration + paragraph describing features.
After: drop straight into the core task with a gentle inline hint on the first action; ask for sign-up after value is shown.
Why: Duolingo gradual engagement (~20% DAU lift).

**22. Welcome copy.** **[script]**
Before: "Welcome to AppName! We're so excited to have you here."
After: the user's first useful screen.
Why: Krug's happy talk.

**23. Empty state with a long explanation.** **[script]**
Before: "You don't have any items yet. To add an item, tap the plus button in the top right corner of the screen."
After: illustration, "No saved places yet", button "Add place".
Why: empty states are first impressions (Refactoring UI); one CTA.

## G. Aesthetic defaults

**24. Undirected generic look.**
Detect: purple or indigo gradient on white, everything in rounded cards, permanent dark mode, gradient backgrounds, icon-card grids.
Fix: name an aesthetic direction and ban the defaults explicitly.
Why: distributional convergence (Anthropic).

**25. Timid, even palette.**
Detect: many colours at similar weight, no clear accent.
Fix: one accent for the primary action and key state; neutrals elsewhere; semantic roles for status.
Why: colour as meaning, 60-30-10 as a starting ratio.

---

## Audit output format

| # | Smell | Where | Replace with | Why |
|---|---|---|---|---|

Lead with the two or three fixes that remove the most text or fix the biggest hierarchy problem. Include a before/after word count when you have one.
