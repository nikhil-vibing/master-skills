# Logo: image prompt

**The mark:** a big capital **M** built from a Japanese gold-leaf folding screen. The four strokes of the M are four screen panels standing open in a zigzag, on a square of black lacquer.

**Why:** the README banner is painted as a gold folding screen (*byōbu*). The logo is the same screen, folded into the letter M for *Master*. The M is the whole logo: no scenery, no second mark.

**Colours:** two tones of burnished gold leaf, black urushi lacquer `#15120F`, and one thin vermilion rim `#C7432F` (the banner's bridge red).

---

## Prompt (Nano Banana Pro, GPT Image 2)

```text
Create a bold, flat logo: a large capital letter M built from a Japanese gold-leaf folding screen, centred on a square of black lacquer.

THE LETTER
The M is the whole logo. It fills about 70% of the square's width and height and is centred. It is made of exactly four tall folding-screen panels joined edge to edge, like a byobu standing open: the first and fourth panels are the M's straight vertical legs, and the second and third panels are its two diagonals, which meet in a sharp point at the bottom centre. All four panels stand on the same baseline and reach the same top line, so the M reads like a four-panel screen opened in a zigzag. Each panel is a slab of burnished gold leaf inside a thin black-lacquer frame, with faint square seams of beaten leaf. The two diagonal panels are a slightly deeper, shadowed gold, so the M looks folded. A few soft, scalloped Genji clouds are embossed in paler gold across the upper part of the panels, running continuously across all four like one painting. The strokes are thick and even, about a fifth of the letter's width each, and the letter is instantly readable as M.

THE GROUND
Black lacquer (#15120F) fills the entire canvas edge to edge, with one thin vermilion line (#C7432F) set in from the edge as a rim. Calm black space all around the M. Nothing else.

STYLE
A flat graphic logo, not a painting or a scene: clean shapes, hard edges, and two tones of gold instead of shading. It must still read as a bold gold M on black at 32 pixels.

KEEP OUT
No other letters, words, scenery, buildings, rivers, bridges, figures or seals. No Mount Fuji, torii, cherry blossom, waves or rising sun. No 3D render, perspective, reflections, glossy highlights, drop shadows or glow. No white margin, no tile edge, no mockup, no watermark.
```

---

## Run settings

| Model | Setting | Notes |
|---|---|---|
| GPT Image 2 | `1024x1024`, quality `high` | Best at keeping the letter geometry exact. First choice. |
| Nano Banana Pro (Gemini 3 Pro Image) | aspect `1:1`, 2K | Richer gold-leaf surface. The Gemini app adds a sparkle mark in the bottom-right corner, so retouch it out. |

Generate 4 to 8 versions and judge them at 32px. Keep the one whose M stays solid and readable when shrunk.

## Checks (Paul Rand method)

| Test | Result |
|---|---|
| 16–32px favicon | Pass. A gold M on black. The clouds and seams vanish, which is fine. |
| One colour | Pass. The M silhouette carries it. |
| Reversed | Pass. A black M on gold also works. |
| Naive viewer | "A gold M." Closer up: "a folding screen shaped like an M." |
| Cliché check | Pass. |
| Distinctiveness | Good. The panel frames and gold leaf set it apart from a typeset M. |

## Iteration ladder (one change at a time)

1. **Too much painting.** Say: "Remove everything painted on the panels except plain gold leaf and faint embossed clouds."
2. **Doesn't read as a screen.** Say: "Make the black-lacquer frames around each panel more visible, and add small hinge marks where the panels meet."
3. **Too thin or font-like.** Say: "Make all four panels wider and equal in width, so the M is heavier and blockier."
