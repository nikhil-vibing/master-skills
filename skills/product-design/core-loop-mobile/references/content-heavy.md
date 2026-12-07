# Content-Heavy Apps

For reading, news, read-later, learning, community/social feeds and catalogs. Sections A–K are topic guidance; section L has short playbooks per app type.

## Contents
- A. Reading ergonomics on small screens
- B. Hierarchy and scannability
- C. Feed and list design beyond the card list
- D. Density: dense vs airy
- E. Progressive disclosure
- F. Search, filtering and discovery
- G. Media inside text-heavy screens
- H. Navigating large libraries
- I. Save, bookmark, resume
- J. Reducing "wall of text"
- K. Typography system for reading-first apps
- L. Playbooks by app type

---

## A. Reading ergonomics on small screens

| Parameter | Recommendation | Basis |
|---|---|---|
| Body size | 17pt iOS / 16–18sp Android default; user-adjustable | Apple HIG Body 17pt; M3 Body Large 16sp |
| Line height (reading) | about 1.4–1.6× | Practitioner consensus; layouts must survive 1.5× (WCAG 1.4.12) |
| Measure | ~40–60 characters per line on phone portrait; cap ~66–75 on tablet with a max-width column | Baymard 50–75; Bringhurst 45–75, 66 ideal; Dyson & Haselgrove (2001) 55 cpl best for comprehension; EC component library 40–60 on mobile |
| Paragraph spacing | about 0.75–1× body size; no first-line indents on screen | Convention; must survive WCAG's 2× override |
| Alignment | Left-aligned, ragged right; no justification in narrow columns | Justification creates rivers at narrow measures |
| Margins | 16–24pt sides; tablets use a centered max-width column | Platform layout margins |
| Reading modes | Light, sepia, dark; font choice; size; line spacing; scroll vs paged | Kindle, Apple Books, Readwise Reader all offer these |

**Practical note on measure.** A phone in portrait usually lands around 35–45 characters per line at 17pt with normal margins. The risk on phones is making it *worse* with huge margins or oversized type; the bigger risk overall is tablets and landscape, where text runs 100+ characters unless you cap the column. Check with `scripts/measure_estimate.py`.

**Evidence caveat.** Line-length research is mixed: several studies found longer lines read *faster* while mid-length lines were *comprehended and preferred* better. NN/g found people understand simple text on phones as well as on desktop but slow down on difficult text (2016); an older 2011 study measured complex-content comprehension on an iPhone-sized screen at 48% of desktop. The design response is to cut working-memory load: structure, chunking, summaries and persistent context.

## B. Hierarchy and scannability

- **Front-loaded headlines plus a dek** (one summary line) so the list alone answers "is this worth opening?"
- **One consistent metadata row** (source, author, time, reading time, progress) in a smaller, lower-contrast style that still passes 4.5:1.
- **In-article structure as navigation:** a subhead every 3–5 paragraphs, pull quotes, key-takeaway boxes, and a table of contents in a sheet for long reads.
- **Summaries for hard content** (Readwise's Ghostreader, Inshorts' fixed-length format). They help most where mobile reading slows down: difficult text.

## C. Feed and list design beyond the card list

| Pattern | Best for | Example |
|---|---|---|
| Editorial river (lead story, compact rows, section breaks) | News, magazines | Apple News, NYT |
| Dense text rows (no image or small trailing thumbnail) | Read-later, RSS, triage | Instapaper, Readwise Reader inbox |
| Masonry / image grid | Visual discovery | Pinterest |
| Full-bleed single item, swipe | Snackable summaries, short video | Inshorts, Reels/TikTok |
| Threaded conversation | Community, discussion | Threads, Reddit |
| Path / map | Learning progression | Duolingo |
| Spec list view | Spec-driven catalogs | Baymard's list-view guidance |
| Two-column product grid, 3+ thumbnails | Visually driven catalogs | Baymard, NN/g |

**Rules**
- Choose the layout by **what users judge items on**: image, headline or specs. Baymard found 23% of benchmarked sites use grids for spec-driven products where a list works better.
- Make the **whole row the hit area**, with clearly distinct secondary targets. Baymard found mobile users confused by multiple hit areas inside one list item.
- Use **at most two card variants** per feed.

## D. Density: dense vs airy

- **Dense** suits expert, repeat and triage work (inboxes, RSS, trading, spec catalogs). Users scan and compare, so more items per screen means less scrolling. NN/g noted grid views let people see more products at once.
- **Airy** suits immersion and decisions (reading view, article detail, onboarding, checkout).
- Default to **dense index, airy detail**, optionally with a compact/comfortable toggle for power users. Density follows the task, not the brand. (Practitioner heuristic.)

## E. Progressive disclosure

- List item summary → detail view → deep metadata in a sheet or expandable section.
- **Sheets** (detents on iOS; bottom sheets on Android) for secondary information without losing the reading position.
- Long-press / context menus for power actions (save, share, mute source), mirrored as VoiceOver/TalkBack custom actions.
- Reader settings (type, theme, spacing) behind a single "Aa" control.

## F. Search, filtering and discovery

- **Search is a destination.** On iOS 26 it's a dedicated tab or bottom-placed field; make it one tap from anywhere. Show recents, suggestions and scopes (Articles / Authors / Topics / My Library).
- **Filters:** chips for the top 3–5 facets, a full filter sheet for the rest, visible applied-filter state, and a live count on the button ("Show 24 results").
- **No results:** echo the query, relax filters, suggest nearby content.
- **Discovery vs retrieval:** keep a recommendation feed *and* a user-controlled chronological or Following view. Don't force the algorithm on people.

## G. Media inside text-heavy screens

- Reserve image space with fixed aspect ratios so nothing shifts; add captions and alt text.
- Tap an inline image to open it full-screen with pinch zoom and swipe-to-dismiss, as a shared-element transition from its inline position.
- Video: no autoplay with sound, captions on by default in feeds, respect Low Data Mode, picture-in-picture for long-form.
- Audio: a persistent mini-player; text-to-speech with highlight following the spoken word (Readwise Reader and Speechify treat listening as a first-class mode).

## H. Navigating large libraries

- A **Library** tab with system views (Continue, Saved, Downloaded, Finished) plus user collections, tags or folders.
- Sort and view choices that **persist per view**.
- **Restore scroll position** when the user goes back from a detail view (Baymard stresses returning users to their place in the list).
- **Infinite scroll** is fine for feeds, but NN/g warns infinite lists make content hard to refind because they lack landmarks. Add date headers and "You're caught up" markers; use paging or "Load more" for goal-oriented lists and search results.

## I. Save, bookmark, resume

- One-tap save on every item (swipe action plus a visible icon), with an optimistic state change and an undo toast.
- Auto-resume to the exact position, and show progress on list items ("62% · 7 min left").
- Saved items available offline by default; let users choose which categories stay offline (Readwise Reader does).
- Highlights and notes that export. Annotation is where reading apps build long-term value.

## J. Reducing "wall of text"

Replace helper paragraphs with:
- **Icons plus short labels** for categories and actions (icon-only only for universal glyphs).
- **Data visualization** for anything quantitative (Flighty's timeline, Tide Guide's charts, progress rings).
- **State badges and chips** (New, Updated, Downloaded, 3 unread) instead of sentences.
- **Tables and key-value rows** for specs.
- **Summaries on top** (TL;DR, bullets) with "Read full" disclosure.

For a full screen-level treatment, use visual-first-ui if installed.

## K. Typography system for reading-first apps

A minimal, scalable set, each mapped to a Dynamic Type / sp style and tested at AX sizes:

| Style | Use |
|---|---|
| Display | Brand face; article titles, section fronts |
| Title / Headline | List item titles |
| Body-Reading | The reading face; user-adjustable; 17pt base |
| Body-UI | System face for controls and chrome |
| Meta | 13–15pt; source, time, reading length |
| Caption | 12–13pt; image captions |
| Label | Buttons, tabs, chips |
| Mono / Tabular | Numbers, code, data |

Keep the reading face separate from the UI face so readers can change their typography without breaking the interface.

## L. Playbooks by app type

These are practitioner syntheses of the guidance above; adapt them rather than applying them literally.

**News / magazine**
- Loop: open → scan the river → read → save or share.
- Signature moment: the lead story and the reading view (typography, images, resume).
- Key screens: Today river, article view, sections, saved, search.
- Watch for: autoplaying video, interstitials inside articles, identical cards for every story weight, no "caught up" end.

**Read-later / long-form reader**
- Loop: save from anywhere (share sheet) → triage inbox → read → highlight → review.
- Signature moment: save-from-share-sheet speed and the highlight gesture.
- Key screens: inbox (dense rows), reader, highlights/notes, library views, reader settings.
- Watch for: lost scroll position, slow share-extension saves, no offline, highlights that can't be exported.

**Learning**
- Loop: open → continue where I left off → one lesson unit → feedback → progress.
- Signature moment: the answer-feedback beat (sound, haptic, animation) and visible progress.
- Key screens: path/home with a single "Continue", lesson, results, review/practice, profile/progress.
- Watch for: instructions instead of affordances, streak guilt, lessons that can't pause and resume mid-unit, feedback that only uses color.

**Community / social feed**
- Loop: open → catch up → react or reply → post.
- Signature moment: the reaction and the compose flow (thumb-reach, fast, forgiving drafts).
- Key screens: feed (with Following/Latest), thread, compose, notifications, profile, search.
- Watch for: purely algorithmic feed with no chronological option, reply chains that lose context, no drafts, notifications with no content.

**Catalog / marketplace**
- Loop: search or browse → compare → detail → save or buy.
- Signature moment: filter-and-compare speed and a fast, clear checkout or status tracker.
- Key screens: search/browse (list vs grid by product type), filter sheet, product detail, saved/cart, order status.
- Watch for: grid for spec-driven products, fewer than 3 images per item, unclear hit areas, lost list position after back, filters without result counts.

**Utility / data (status apps)**
- Loop: glance → understand status → act if needed.
- Signature moment: the status display itself, extended to widgets and Live Activities.
- Key screens: status/home, detail timeline, alerts settings.
- Watch for: sentences where numbers or a timeline should be, stale data with no timestamp, no offline behavior.
