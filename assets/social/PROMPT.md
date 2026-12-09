# Social preview: image prompt

GitHub shows this image whenever the repository link is shared on X, LinkedIn, Slack, Discord or WhatsApp. Upload it under **Settings → General → Social preview**. GitHub's requirements: PNG, JPG or GIF under 1 MB; 1280×640 displays best.

**Layout:** the logo and the name are read first, and a thin strip of the banner world shows what's inside.
- **Left:** the gold folding-screen **M** (the logo).
- **Right:** the name, one line on what it is, and the categories.
- **Bottom:** a slim gold-leaf strip of the banner's city of creative workshops.
- **Ground:** black lacquer with a thin vermilion rim, the same as the logo.

**Safe zone:** keep the logo and text about 100px from every edge, because platforms crop the borders slightly differently.

---

## Prompt (GPT Image 2, first choice)

```text
Create a 2:1 social preview card for an open-source project called Creative Master Skills. It must read clearly as a small thumbnail in a social feed.

LAYOUT
The whole card is deep, flat black urushi lacquer (#15120F), with one thin vermilion line (#C7432F) running around it, set in from the edge. Keep the logo and all text at least 100 pixels from every edge.

LOGO, LEFT
On the left, about 45% of the card's height and vertically centred in the space above the bottom strip, is the project's logo: a large capital M built from a Japanese gold-leaf folding screen. Its four strokes are four panels standing open in a zigzag: the outer two are straight vertical legs, and the inner two are diagonals meeting in a sharp point at the bottom centre. Each panel is burnished gold leaf inside a thin black-lacquer frame, the two diagonal panels are a slightly deeper gold so the M looks folded, and faint embossed Genji clouds run across all four panels.

TEXT, RIGHT
To the right of the logo, left-aligned, three lines:
1. The title "Creative Master Skills", large, in an elegant high-contrast Japanese Mincho-style serif, warm ivory-gold (#EFE3C2).
2. Beneath it, smaller, in the same typeface in soft ivory: "Agent Skills for Claude, built on the methods of proven masters"
3. Beneath that, in small, widely spaced capitals in muted gold: "PRODUCT · WORKFLOW · BRAND · ADVERTISING · CONTENT · STRATEGY · RESEARCH"

PANORAMA STRIP, BOTTOM
Along the bottom of the card, inside the vermilion rim, runs a slim band about a quarter of the card's height: a miniature gold-leaf folding-screen panorama of a city of creative workshops seen from above, in the Momoyama style. Scalloped gold clouds divide it into small districts, and roofs are lifted off to show tiny figures at work: printers pulling woodblock prints, artisans holding phones, a storyteller showing picture cards, painted theatre signboards, and boats at a merchants' quay. At the centre stands a five-roofed library tower beside a small vermilion arched bridge, over a blue river (#2E4F8F) that runs the length of the band. The strip is quieter than the logo and the text: fine detail, low contrast, a texture of activity.

STYLE
Flat, graphic and refined, like Japanese lacquerware and folding-screen painting: hard edges, mineral colours, two tones of gold, no photographic lighting. Strong contrast: gold and ivory on black.

KEEP OUT
No other text, numbers, logos or watermarks. Spell every word exactly as written above. No Mount Fuji, torii gate, cherry blossom, great wave or rising sun. No 3D render, glossy highlights, gradients, drop shadows, glow or mockup.
```

**Art-only version (to set the text yourself):** replace the TEXT section with "Leave the right side of the card above the strip as calm, empty black lacquer for text to be added later."

---

## Run settings

| Model | Setting | Notes |
|---|---|---|
| GPT Image 2 | `1280x640`, quality `high` | Native 2:1, and the most reliable at rendering text. First choice. |
| Nano Banana Pro / Nano Banana 2 | `16:9`, then crop to 2:1 | No 2:1 option. Use the art-only version and add the text afterwards. |

**For consistency, attach references.** Upload your final logo image and `assets/banner/banner.jpg`, then add this to the prompt: "Use the first image exactly as the logo. Use the second image as the style for the bottom strip."

**Export:** a JPEG at 1280×640, quality about 85, stays well under GitHub's 1 MB limit.

## If you set the text yourself

| Line | Font (Google Fonts, free) | Size at 1280×640 | Colour |
|---|---|---|---|
| Creative Master Skills | Shippori Mincho B1, bold | 64–72px | `#EFE3C2` |
| Agent Skills for Claude, built on the methods of proven masters | Shippori Mincho, regular | 26–28px | `#E8DFC9` |
| PRODUCT · WORKFLOW · BRAND · ... | Shippori Mincho, medium, letter-spaced | 15–16px | `#B8975A` |

## Checks

- **Thumbnail test:** shrink it to about 400px wide. The M and "Creative Master Skills" must still be readable; the strip can blur into texture.
- **Spelling:** check every word. Image models sometimes drop or swap letters.
- **No counts:** the card never says how many skills there are.
