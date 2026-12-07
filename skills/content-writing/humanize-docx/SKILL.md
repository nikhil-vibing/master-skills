---
name: humanize-docx
description: "Transform polished, over-formatted Word documents into raw, human-feeling documents that read like a real person typed them. Trigger whenever the user says 'humanize', 'make it look human', 'raw version', 'no formatting', 'field notes', 'make it feel typed', 'less corporate', 'less AI', 'remove polish', 'rough draft feel', 'like I wrote it', 'like someone just opened a doc and typed', 'no cover page', 'no fancy formatting', 'strip formatting', 'casual doc', 'notes style', or any variation asking to make a .docx feel authentic, handwritten, unpolished, or like personal notes rather than a generated report. Also trigger when user provides a formatted .docx and asks to 'redo it' or 'simplify it' in a more natural way. This skill applies to BOTH creating new humanized documents from scratch AND converting existing polished documents into human-feeling ones."
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Content & Copywriting"
---

# Humanize DOCX Skill

## Purpose

Takes a polished, AI-looking, over-formatted Word document and transforms it into something that reads like a real person opened a blank doc and started typing — field notes, not a report.

## When to Use

- User has an existing .docx that looks too corporate/AI/polished and wants it humanized
- User asks for a document to be written in a raw, unformatted, personal style
- User says things like "make it look like I wrote it" or "less AI" or "like field notes"
- User wants to strip a document of formatting, headers, cover pages, tables, and color
- User wants a document that feels authentic for sending to someone they have a personal/advisory relationship with (not a client pitch)

## The Humanization Ruleset

Follow ALL of these rules. They are the difference between "slightly less formatted" and "actually feels human."

### 1. STRIP — What to Remove

| Remove | Why |
|--------|-----|
| Cover page / title page | Real notes don't have cover pages. Start typing on line 1. |
| Headers and footers | Nobody adds headers to quick notes |
| Page numbers | Same — feels like a report |
| Table of contents | Too structured |
| ALL tables | Replace every table with inline text, dashes, or numbered lists typed out |
| ALL colored text | Black only. No accent colors, no blue links, no colored headings |
| ALL shading / cell backgrounds | Plain white background everywhere |
| Bold-colored headings | Replace with plain bold or CAPS or just a line break and a new thought |
| Bullet points (styled) | Replace with typed dashes (—) or just run-on sentences |
| Horizontal rules / decorative lines | Replace with typed dashes: ————————— |
| Brand names in footer | Nobody signs their quick notes with a brand |
| "Prepared by" / "Date" / "Confidential" blocks | Too formal |
| Consistent spacing | Vary it. Real typing has uneven gaps. |

### 2. ADD — What Makes It Feel Human

| Add | How |
|-----|-----|
| Uneven spacing | Vary paragraph spacing randomly between 4pt and 16pt. Some sections cramped, some with breathing room. Never uniform. |
| Conversational interjections | "ok so", "here's the thing", "this one's interesting", "honestly", "the big one:", "now here's where it gets bad" |
| First-person voice | "I scrolled through...", "I noticed...", "I'd fix...", "What I'd do:" |
| Thinking out loud | "I don't have their analytics so I'm estimating here", "not sure about this one but", "this needs validation" |
| Run-on thoughts | Some paragraphs should be 4-5 sentences without breaks, like someone brain-dumping |
| Short punchy lines | Some thoughts should be ONE line. Just a statement. Then move on. |
| Typed separators | Use —————————————— or --- or just blank lines. Never styled horizontal rules. |
| Casual transitions | "Moving on.", "Now the form.", "ok next section:", "This is the big one." |
| Imperfect structure | Don't follow a perfect outline. Jump between sections naturally. Circle back if needed. |
| Hedging and uncertainty | "probably", "likely", "I think", "hard to say without data but" |
| Emotional reactions | "This is catastrophic.", "That's actually pretty good.", "This one surprised me." |

### 3. TYPOGRAPHY — The Font and Format Rules

| Setting | Value | Why |
|---------|-------|-----|
| Font | Calibri (Word default) | It's what you get when you open a new doc |
| Size | 11pt (Word default) | Same |
| Color | Black only | No colored text anywhere |
| Bold | Use sparingly for section headers only | Like a person would bold a topic before writing about it |
| Italic | Almost never | Maybe once for emphasis |
| Underline | Never | |
| Headings (styled) | NEVER use Heading 1/2/3 styles | Real notes don't use Word heading styles |
| Line spacing | 1.15 (Word default) | |
| Margins | Default Word margins | Don't customize |
| Paragraph spacing | RANDOM — mix of 0pt, 4pt, 6pt, 8pt, 12pt, 16pt | This is the key to the human feel |

### 4. STRUCTURE — How to Organize

The document should feel like this mental model:

```
[Person sits down]
[Opens new Word doc]
[Types a title — just the topic, nothing fancy]
[Maybe a date or one-line context]
[Starts writing what they found, section by section]
[Sometimes writes a lot, sometimes just a line]
[Uses bold or CAPS to mark new topics]
[Ends abruptly when they're done — no conclusion, no sign-off, no footer]
```

#### Opening (first 3-5 lines)
- Line 1: What this is about (bold, slightly bigger, or just typed)
- Line 2: One-line context (who it's for, what site, etc.)
- Line 3: Maybe a date
- Line 4: A short separator (--- or blank line)
- Line 5: Dive right in. "ok so I went through..." or "Here's what I found."

#### Body (the bulk)
- Alternate between:
  - **Observation paragraphs** — "The page has X. It shows Y."
  - **Problem callouts** — "Problem: this is wrong because Z"
  - **Fix suggestions** — "Fix: do A instead of B"
  - **Thinking-out-loud** — "I don't have data on this but my guess is..."
  - **Short reactions** — "This is the biggest issue on the whole page."
- Section breaks are just a bold line or CAPS text, not styled headings
- Some sections are 3 paragraphs, some are 1 line. Vary it.

#### Closing (last 3-5 lines)
- A typed separator (———)
- One line summarizing what matters most
- "Happy to walk through any of this on a call." or similar casual closer
- NO sign-off block, no brand, no "Prepared by"

### 5. CONTENT TRANSFORMATION — How to Rewrite

When converting a polished document:

| Polished Version | Humanized Version |
|-----------------|-------------------|
| "Executive Summary: This document presents a comprehensive..." | "ok so I went through the entire site. Here's everything I found." |
| "[CRITICAL] Issue #1: Form field count exceeds..." | "The form has 10 required fields. That's the #1 conversion killer on the site." |
| "Expected Impact: +100-200% form completion rate" | "This alone could double or triple form completions." |
| "Recommendation: Implement a multi-step qualification flow" | "What I'd do: Make the form a 2-step thing. Step 1 captures their phone number. Step 2 is optional extra info. Even if they skip step 2, you have the lead." |
| "Phase 1: Quick Wins Sprint (Week 1-2)" | "WEEK 1 — do these immediately, like this week:" |
| Severity tags like [CRITICAL] [HIGH] | Drop the tags. Just say "this is the big one" or "this needs to be fixed today" |
| Tables with data | Write it as sentences: "Right now they're probably getting ~75 apps from 5000 visitors. With the fixes that could be 250." |
| "Pursuant to our analysis of the conversion funnel..." | "I looked at the whole funnel. Here's where it breaks:" |

### 6. IMPLEMENTATION — Python Code Pattern

Use `python-docx` with these exact settings:

```python
from docx import Document
from docx.shared import Pt, RGBColor

doc = Document()

# Strip to defaults
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)
style.font.color.rgb = RGBColor(0, 0, 0)  # Black only
style.paragraph_format.space_after = Pt(0)
style.paragraph_format.space_before = Pt(0)
style.paragraph_format.line_spacing = 1.15

# NEVER use heading styles. Use this helper:
def t(text, space_after=6, space_before=0, bold=False, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.font.name = 'Calibri'
    run.font.color.rgb = RGBColor(0, 0, 0)  # Always black
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    return p

# For blank spacing gaps
def gap(pts=12):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(pts)
```

#### Spacing Variation Pattern

This is critical. Never use the same spacing twice in a row. Rotate through these:

```python
# Use VARIED spacing — this is what makes it feel real
t('Title of the section', bold=True, space_after=8)
t('First observation about this section.', space_after=4)
t('The problem with this is...', space_after=10)
t('Here is another point that matters.', space_after=6)
gap(4)  # breathing room
t('Now a completely different thought.', space_after=8)
t('Short reaction.', space_after=14)  # extra gap before next section
t('NEXT SECTION', bold=True, space_after=6, space_before=10)
```

The variation doesn't need to be random — just don't make it uniform. Mix small gaps (2-4pt) with medium (6-8pt) with large (12-16pt).

### 7. QUALITY CHECKLIST

Before delivering, verify:

- [ ] No cover page or title page
- [ ] No headers or footers
- [ ] No page numbers
- [ ] No tables anywhere (all converted to inline text)
- [ ] No colored text (everything is black)
- [ ] No styled headings (Heading 1/2/3) — only bold plain text
- [ ] No bullet point styles — just dashes or numbered text
- [ ] Font is Calibri 11pt throughout
- [ ] Spacing varies between paragraphs (not uniform)
- [ ] First-person voice used throughout
- [ ] Conversational interjections present (ok, so, here's the thing, etc.)
- [ ] Opens with diving right in, not a formal introduction
- [ ] Ends abruptly or casually, not with a formal conclusion
- [ ] No brand names, sign-offs, or "Prepared by" blocks
- [ ] Reads like someone sat down and typed for 30 minutes straight

### 8. EDGE CASES

- **If the source doc has important tables with data**: Convert to typed-out comparisons. "Right now they're at X. With changes, it'd be Y. That's a Z% improvement."
- **If the source has many severity ratings**: Drop the formal tags. Use natural language: "this is the big one", "minor but worth noting", "fix this today"
- **If the source has a proposal/pricing section**: Convert to casual suggestions: "What I'd charge for this:" or "Here's what I'd need to take this further:"
- **If the user wants BOTH polished and humanized versions**: Create the polished one first using standard docx skill, then humanize it as a second file
- **If the source material is very long (20+ pages polished)**: The humanized version should be shorter. Cut redundancy, merge sections, drop anything that reads like filler. Real notes are concise.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
