# Social preview: image prompt

`social-preview.jpg` is the picture people see when the repository link is shared on X, LinkedIn, Slack, Discord or WhatsApp. GitHub doesn't read it from this folder. Upload it under **Settings → General → Social preview** (PNG, JPG or GIF under 1 MB; 1280×640 displays best).

**The idea:** the goose from the README banner is the star. It's gigantic, and three of the team stand beside it as if that's normal. The card shows three people and not all eleven, because it's usually seen at phone size.

## Prompt

Attach `assets/banner/banner.jpg` first and `assets/banner/title-reference.jpg` second.

```text
Create a 2:1 social preview card, a bold art-fashion poster that reads instantly as a small thumbnail.

ATTACHED IMAGES
- Image 1 is the style and the cast. Match its hyper-real gouache painting, thick textured clothes, hard light and flat cobalt background. Do not copy its layout or its small name labels.
- Image 2 is the lettering. Match its sharp, uneven, hand-cut paper letter shapes and its warm-white printed grain.

BACKGROUND
One flat field of deep cobalt blue (#1F45C4) with fine paper grain, edge to edge. Nothing else: no green, no hills, no floor.

TITLE, LEFT 58% OF THE CARD
Gigantic hand-cut capitals in warm white (#F3EEE3), stacked in three tightly packed, left-aligned lines:
"NIKHIL'S"
"CREATIVE"
"AGENCY"
All three lines are the same width, so "AGENCY" is the tallest. The title fills the upper three-quarters of the card's height. Nothing overlaps it.

TAGLINE
Directly under the title, one line of small, simple hand-cut capitals in warm white, as wide as the title, straight and easy to read:
"CLAUDE SKILLS FOR DESIGN, BRANDS, ADS & WORDS"

THE GOOSE, RIGHT 38% OF THE CARD
One enormous white goose in narrow red sunglasses, almost as tall as the card, with an orange beak and thick, layered painted feathers. It stands upright, faces left towards the title and looks extremely strict. The bottom edge crops its body.

THE TEAM
Three people from Image 1 stand in front of the goose, cropped at the waist by the bottom edge. They only reach its chest, so the goose looks absurdly large. From left to right:
1. The sea captain in the dark green coat and carousel hat.
2. The tall woman in the pleated orange robe and white collar.
3. The person with the shaved head, round gold glasses and fluffy pink coat.
Keep their faces and clothes as in Image 1. Hands down, no objects. They are deadpan and slightly bored, as if the goose is perfectly normal. Leave clear gaps between their heads.

SAFE AREA
Keep all letters, all faces and the goose's whole head at least 8% away from every edge. Keep the bottom 18% of the card free of text, because apps place a caption there.

LIGHT AND COLOUR
One hard sun from the upper left, with crisp shadows on the figures only. Large, flat areas of cobalt, warm white, forest green, hot orange and candy pink, with small touches of red and brass.

KEEP OUT
No other text, numbers or logos. No gold leaf, black lacquer, temples or border. No outlines, sticker edges, cartoon look, smiles, extra people, extra animals, gradients, glow, blur or watermark.
```

## Run settings

| Model | Setting |
| --- | --- |
| GPT-Image-2.6 Sunburst | `2560x1280`, quality `high` |
| Nano Banana 3 | `16:9`, then crop to 2:1. Add: "Leave extra plain blue at the top and bottom for cropping." |

## Quick fixes

- **Too crowded:** "Remove the three people. Keep only the goose, and make it larger."
- **Misspelled word:** "Change only the lettering. It must read exactly: [text]. Keep everything else the same."

## Checks

- Shrink it to about 400px wide. The title must still be readable and the goose easy to spot.
- Check the spelling of every word.
- Never say how many skills there are.
- Export as a JPEG at 1280×640, under 1 MB.
