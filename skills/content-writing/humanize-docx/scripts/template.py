#!/usr/bin/env python3
"""
humanize-docx template script

Usage: Copy this template, replace the content calls with your actual content,
and run to generate a humanized .docx file.

This template sets up all the correct defaults (Calibri 11pt, black only,
no heading styles, variable spacing) so you just focus on writing content.
"""

from docx import Document
from docx.shared import Pt, RGBColor

doc = Document()

# ─── Strip to bare defaults ───
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)
style.font.color.rgb = RGBColor(0, 0, 0)
style.paragraph_format.space_after = Pt(0)
style.paragraph_format.space_before = Pt(0)
style.paragraph_format.line_spacing = 1.15

# NEVER touch heading styles. We don't use them.
# NEVER set any color other than black.
# NEVER add headers, footers, or page numbers.


def t(text, space_after=6, space_before=0, bold=False, size=11):
    """
    The only function you need. Just types text into the doc.
    
    Args:
        text: What to type
        space_after: Points of space after this paragraph (VARY THIS — 2 to 16)
        space_before: Points of space before (usually 0, sometimes 6-10 before new sections)
        bold: True for section headers only
        size: 11 for body, 13-14 for the title on line 1 only
    """
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.font.name = 'Calibri'
    run.font.color.rgb = RGBColor(0, 0, 0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    return p


def gap(pts=12):
    """Add empty breathing room. Use between major sections."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(pts)


# ═══════════════════════════════════════
# START WRITING HERE
# ═══════════════════════════════════════

# Title — just the topic, slightly bigger
t('Your Title Here', bold=True, size=13, space_after=4)
t('One line of context — who, what, when', space_after=2)
t('Date', space_after=16)

t('---', space_after=12)

# Dive right in
t('Opening line that sounds like you sat down and started typing. No formal intro, no "this document presents." Just start.', space_after=14)


# Section — just bold text, not a heading style
t('FIRST SECTION', bold=True, space_after=8, space_before=8)

t('What you observed. Write it like you\'re telling a friend.', space_after=4)

t('Problem: What\'s wrong with it and why it matters. Be specific. Use numbers if you have them.', space_after=10)

t('What I\'d do: The fix, written casually. "I\'d remove X and replace it with Y."', space_after=6)


gap(4)


t('SECOND SECTION', bold=True, space_after=6, space_before=10)

t('Another observation. Some sections are long — 3-4 paragraphs of thinking. That\'s fine. Let the thought run.', space_after=6)

t('And sometimes a section is just one line.', space_after=14)


# Separator between major parts
t('—————————————————————————', space_after=10)
t('SUMMARY / WHAT TO DO FIRST', bold=True, space_after=8, space_before=6)
t('—————————————————————————', space_after=12)

t('1. First thing to fix. Why and how.', space_after=6)
t('2. Second thing. Keep it practical.', space_after=6)
t('3. Third thing. End with the easiest win.', space_after=14)


# Casual closer
gap(6)
t('—', space_after=4)
t('That\'s it. Happy to talk through any of this.', space_after=4)


# ─── Save ───
output_path = '/mnt/user-data/outputs/humanized_output.docx'
doc.save(output_path)
print(f'Done: {output_path}')
