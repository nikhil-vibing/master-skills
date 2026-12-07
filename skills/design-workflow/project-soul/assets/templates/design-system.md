# Design System — [Project Name]

<!--
The deterministic layer. The agent should never GUESS a value that lives here.
If they have Figma with variables → connect the Figma Dev Mode MCP instead; live tokens beat a snapshot that drifts.
If they have code → extract from code. Code is the truth.
If they have neither → propose, and say clearly that it's PROPOSED, not decided.
-->

## Color
Neutrals are tinted **[warm / cool]**. Never pure #000 or #fff.
One accent. A second accent is a failure of nerve.

| Token | Value | Use |
|---|---|---|
| `color.bg` | `[value]` | page background |
| `color.surface` | `[value]` | cards, panels |
| `color.text` | `[value]` | body |
| `color.text.muted` | `[value]` | secondary |
| `color.border` | `[value]` | hairlines |
| `color.accent` | `[value]` | THE accent — used sparingly |
| `color.accent.hover` | `[value]` | |

<!-- Prefer OKLCH for perceptually even scales. Semantic names, not literal (color.action.primary, not blue-500). -->

## Typography
| Role | Family | Size / Line-height | Weight | Tracking |
|---|---|---|---|---|
| Display | `[family]` | `[px/rem]` | | negative at large sizes |
| Heading | | | | |
| Body | | `16px / 1.6` | | |
| Small | | | | |
| Mono | | | | |

- Max **2** typefaces.
- Line length: 60–75 characters.
- Display sizes get optical letter-spacing. Defaults are a tell.

## Space
Base unit: `[4px / 8px]`. Scale: `[4, 8, 12, 16, 24, 32, 48, 64, 96]`. One scale — no arbitrary values.

## Radius / Border / Elevation
- Radius: `[values, and where each applies]`
- Border: `[width, color token]`
- Elevation: `[shadow tokens — or state that depth comes from borders/color, not shadows]`

## Motion
- Durations: `[e.g. 150ms micro, 300ms transitions, 500ms+ reserved]`
- Easing: `[curve]`
- What animates at all: `[be restrictive — motion on interaction, not on scroll]`
- **`prefers-reduced-motion` is always respected.**

## Components
[If a real library exists: name it, and say USE IT — don't reinvent it.]
[If Code Connect / Figma MCP is set up, say so here.]
