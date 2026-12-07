# Why AI Adds Things Nobody Asked For

Use this when the user asks *why*, or needs to explain the problem to a team or client. Keep explanations short and practical; the point is to justify the workflow, not to lecture.

## The causes

**1. Pattern-matching to the category.** Nielsen Norman Group tested AI prototyping tools on a real project and found they drift toward the most common solution for a category, not the most fitting one for the context. The word "profile" produced social-media-style profiles; a detailed prompt still got an unrequested progress module. A task list on a discussion screen in a "productivity app" is the same mechanism.

**2. Unspecified space gets filled.** NN/G also found that broad prompts let tools assume requirements and generate more elements than needed, producing cluttered, repetitive layouts. Whatever the brief doesn't pin down, the model decides for you.

**3. It's a known default, not a glitch.** Anthropic's prompting docs note that recent Claude models tend to over-engineer and build in things that weren't requested, and recommend saying explicitly to change only what's asked. OpenAI's GPT-5.2 guide says the model may produce more than the minimal UX spec and recommends explicitly forbidding extra features. Figma's Make help center says specificity makes the model less likely to add features you didn't intend.

**4. Long chats degrade.** Laban et al. ("LLMs Get Lost in Multi-Turn Conversation", Microsoft Research/Salesforce, 2025) found large average performance drops when a task is revealed over many turns instead of in one fully specified prompt. Models lock onto early assumptions and over-rely on them. Iterative design chats are exactly this situation.

**5. More context isn't always better.** Chroma's 2025 "Context Rot" report found model performance degrades as input length grows. If the whole app's PRD sits in context, every feature in it is a candidate to appear on every screen.

**6. Helpfulness pressure.** Anthropic's sycophancy research (Sharma et al.) shows models trained on human feedback lean toward what raters like. That research covers agreement and flattery, not UI specifically; the link to "add more to look complete" is an inference, though practitioners describe it often.

**7. Rules are guidance, not guards.** Cursor staff have described project rules as strong guidance injected into the prompt rather than enforced guarantees, and users report adherence dropping after context compression. Figma Make and v0 users report edits spreading beyond the selected element. So the workflow always includes an audit.

## What this implies

| Cause | Countermeasure in this skill |
|---|---|
| Category pattern-matching | Specific out-of-scope list naming category intruders |
| Unspecified space | Element inventory with E-IDs and a content spec |
| Over-eager default | Approval gate: suggestions listed, not built |
| Long chats | One screen per chat; delta prompts; revert instead of stacking fixes |
| Context bloat | Product context capped at 1–2 sentences; per-feature briefs in scoped files |
| Helpfulness pressure | A legitimate outlet for ideas (proposals with source tags) |
| Rules leak | Separate audit pass in a fresh session; intruder ledger |

## Evidence quality, honestly

The strongest design-specific evidence is NN/G's evaluation, which covered one project. Vendor guidance (Anthropic, OpenAI, Google, Figma, Vercel, Lovable, Cursor) is consistent but describes recommended practice, not measured results. The academic findings are about LLMs in general, applied to design tools by analogy. The combined workflow is a synthesis of all of these, not a tested protocol, so treat it as a strong default and adjust it to what works in the user's own tools.
