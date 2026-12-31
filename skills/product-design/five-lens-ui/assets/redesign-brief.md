# Redesign brief: <screen name>

<!-- For a builder agent or a developer. Fill every line with a value. If a line reads like an
     opinion ("cleaner", "premium"), replace it with a number, a role or a position. -->

**App and platform:**
**Stack and token file:**
**Source:** <file path, frame link or screenshot>
**Job of this screen, in one sentence:**
**Read first:** … **then:** … **then:** …
**Primary action:** (only one)
**Glass dial / Light dial:** … / … because …

## Keep exactly as is
- Features:
- Copy:
- Brand (colours, typeface, icons):

## Layout, top to bottom
| # | Block | What's in it (real content) | Space above | Padding inside | Surface level |
|---|---|---|---|---|---|
| 1 | | | | | base / raised / floating / overlay |

Screen margin: system · Smallest phone supported: … · Behaviour at wide sizes: …

## Text
| Element | Role | iOS style | Android role | Weight | Colour role |
|---|---|---|---|---|---|

Sizes on screen: … (4 at most)

## Colour roles used
| Role | Light | Dark | Used for | Contrast on its surface |
|---|---|---|---|---|

## Light
Levels used: … · Shadow tokens: … · Dark-mode separation: …
Ambient source (only with the light dial at 2): colour from … · centre … · strength light/dark … · ends before …

## Glass
| Surface | iOS | Android | Fallback |
|---|---|---|---|

## Changes from the current screen
| Lens | Now | Change to | Why |
|---|---|---|---|

## Not in this brief (suggestions, don't build)
-

## Accept when
- [ ] Squint test: "<element>" is read first
- [ ] One filled primary action
- [ ] No raw spacing, size or hex values
- [ ] 4 sizes or fewer on screen
- [ ] Targets at least 44 pt / 48 dp
- [ ] Contrast passes in light and dark, worst case
- [ ] Largest text: nothing essential clipped
- [ ] Glass only on: … ; solid fallback present
- [ ] One shadow direction, 4 levels or fewer
