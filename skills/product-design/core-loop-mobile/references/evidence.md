# Evidence, Sources and Caveats

Use this to judge how strongly to state a claim. Research compiled September 2026.

## Hard specs and documented guidance
| Claim | Source |
|---|---|
| iOS text styles (Body 17pt, Caption 2 11pt, etc.), Dynamic Type sizes, New York serif | Apple Human Interface Guidelines; Apple Fonts page |
| Liquid Glass reserved for the navigation layer floating over content | Apple HIG / iOS 26 guidance |
| M3 type scale (Body Large 16sp/24) | Material 3 type scale (secondary sources consistent; verify on m3.material.io) |
| M3 motion physics: spring tokens, spatial vs effects, fast/default/slow, expressive vs standard schemes | m3.material.io motion docs |
| 44×44pt targets (iOS); 48×48dp with 8dp spacing (Material) | Apple HIG; Material accessibility guidance |
| Contrast 4.5:1 / 3:1; non-text 3:1 | WCAG 2.x SC 1.4.3, 1.4.11 |
| Resize text to 200% | WCAG SC 1.4.4 |
| Text spacing overrides (1.5×, 2×, 0.12×, 0.16×) | WCAG SC 1.4.12 |
| 24×24 CSS px minimum target | WCAG 2.2 SC 2.5.8 |

## Research
| Finding | Source | Notes |
|---|---|---|
| 0.1s / 1s / 10s response-time limits | NN/g, Jakob Nielsen | Long-standing, widely replicated |
| Skeletons for full-page loads under ~10s; progress bars beyond 10s | NN/g, Skeleton Screens 101 | |
| Simple text understood equally on mobile; difficult text slows readers | NN/g, Reading Content on Mobile Devices (2016) | |
| Complex content comprehension on iPhone-sized screen 48% of desktop | NN/g (2011) | Older method; direction consistent with 2016 |
| 49% one-handed, 36% cradled, 15% two-handed; frequent grip changes; content moved to center before tapping | Steven Hoober, 1,333 observations (UXmatters / A List Apart, 2013) | Field observation, pre-large-phone era |
| Grid vs list by product type; 23% of sites use grids for spec-driven products; distinct hit areas in mobile lists; 3+ thumbnails | Baymard Institute | E-commerce benchmark research |
| Infinite scroll makes refinding content hard | NN/g | |
| Line length: 50–75 cpl (Baymard), 45–75 with 66 ideal (Bringhurst), 55 cpl best comprehension (Dyson & Haselgrove 2001), 40–60 on mobile (EC component library) | Various | Research is mixed; longer lines sometimes read faster |

## Vendor research (state as company-reported)
| Claim | Source | Caveat |
|---|---|---|
| Material 3 Expressive: 46 studies, 18,000+ participants, key elements spotted up to 4× faster; up to 87% preference among 18–24-year-olds; older users as fast as younger ones | Google Material Design blog; Google Design research write-up | Not peer-reviewed; full data not public |
| Flighty delay prediction "before the airline announces" / "up to 6 hours" earlier | Flighty help center and website | Company claims |

## Expert critique (not controlled studies)
- NN/g, "Liquid Glass Is Cracked, and Usability Suffers in iOS 26" (Raluca Budiu, October 2025): content obscured by glass, text over images and over text, motion for its own sake, crowded smaller targets versus ~1cm × 1cm targets with ~0.4cm spacing. Apple has since adjusted Liquid Glass, so check current behavior.

## Editorial / case evidence
- Apple Design Awards: Flighty (2023, Interaction), CapWords (2025, Delight and Fun), iA Writer (2025 Interaction finalist), Speechify (2025 Inclusivity), Taobao (2025 Interaction, Vision Pro), Guitar Wiz (2026 Inclusivity), Tide Guide (2026 Visuals and Graphics), Moonlitt (2026 Interaction). These are editorial judgments, not usability data.
- Apple "Behind the Design: Flighty": offline-before-takeoff design and the "boringly obvious" goal.
- Readwise docs and App Store listing: paged scroll rationale, document chat, per-category offline.

## Practitioner opinion (label it when used)
- Reading line height 1.4–1.6×; paragraph spacing 0.75–1×.
- Motion durations (100–200ms micro, 250–400ms navigation, up to ~500ms large surfaces); loader thresholds (~300ms–1s).
- "Dense index, airy detail"; carousel skepticism; at most two card variants per feed.
- The generic-tells list (from AI-generator reviews such as 2026 Google Stitch reviews and landing-page slop audits like Adrian Krebs' April 2026 analysis of 1,590 Show HN pages).
- The redesign order (blockers → states and speed → tokens → loop → craft).
- The app-type playbooks in `content-heavy.md`.

## Not verified
- Body text at about 53pt (≈310%) at AX5 (secondary sources only).
- Indian app examples (CRED, Zepto, Inshorts) and several classic examples (Things, Instagram, Kindle): drawn from general product knowledge.

## Origin of the six-step landing-page framework
No creator or video matching the exact six steps was found. The advice matches the 2025–26 "anti-AI-slop" design-prompt genre (avoid Inter, avoid purple gradients, commit to a bold direction). Treat it as practitioner opinion.
