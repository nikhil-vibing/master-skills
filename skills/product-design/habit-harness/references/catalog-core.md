# Core Conventions Catalogue (2026)

These are the cross-category habits almost every digital product has to respect. Each entry says what users expect, which products trained the habit, the evidence where it exists, and what goes wrong if you break it.

## Contents
1. Iconography
2. Colour semantics
3. Feedback and system status
4. Navigation and layout
5. Spacing and touch targets
6. Gestures
7. Forms and login
8. Search
9. Onboarding, permissions and notifications
10. Loading, empty, error and offline states
11. Desktop and keyboard

---

## 1. Iconography

**Rule:** NN/g calls only a few icons universal: home, print, and the magnifying glass for search. Everything else needs a text label or an unmistakable position. Never give a known icon a new meaning. That creates negative transfer: in one case NN/g documented, a three-line icon opened a list instead of a menu and users misread it.

| Icon | Expected meaning | Trained by | Notes / risk |
|---|---|---|---|
| 🔍 Magnifier | Search | Google, every OS | Universal. Put it in the top bar or top-right. |
| 🏠 House | Home | Browsers, tab bars | Universal. Leftmost bottom tab. |
| 🔔 Bell | Notifications | Facebook, YouTube, LinkedIn | Pair with a red badge count that clears when viewed. |
| ❤️ Heart | Like, favourite or wishlist | Instagram, X, TikTok; retail wishlists | Social apps read it as a public "like", commerce apps as a private "save". Pick one meaning per product. |
| ⭐ Star | Rating, favourite | Amazon reviews, Gmail | Rating stars under product cards are near-universal. |
| ⚙️ Gear | Settings | OS settings | Don't use it for "tools" or "customise this item". |
| 🛒 Cart / 👜 Bag | Shopping basket | Amazon; fashion retail uses the bag | Top-right on web, with an item-count badge. |
| ☰ Hamburger | Main menu | Facebook-era side drawers | Recognised at top-left with three equal lines, but not universally. Hidden navigation cut discoverability almost in half (NN/g 2016). Avoid it on desktop. |
| ⋮ Kebab / ⋯ Meatball | More actions | Android (⋮); iOS and web (⋯) | Widely recognised. Don't hide *key* actions behind it. |
| Share | Open share sheet | iOS: square with up arrow. Android: three connected nodes | Use the platform-native glyph. |
| ➕ Plus | Add, create, add to cart | Android FAB, Instagram create, Blinkit/Zepto ADD | In commerce, "ADD" turns into a − 1 + stepper in place. |
| ✏️ Pencil | Edit, compose | Gmail compose, notes apps | Strong. |
| 🗑 Trash | Delete | Desktop metaphor | Pair with red and with Undo. |
| 👤 Avatar / silhouette | Profile, account | Social apps | Top-right on web; rightmost tab on mobile. |
| ➤ / ↑ Send | Send message | Telegram, iMessage, ChatGPT | Right of the input. In AI tools it becomes Stop ■ while generating. |
| 💾 Floppy disk | Save | Office suites | A pure idiom that is fading as auto-save spreads. |
| 🎤 Mic | Voice input, voice note | WhatsApp, Google voice search | Hold-to-record in chat. Google found mic plus sparkle best signals AI voice. |
| 📎 Paperclip | Attach | Email, WhatsApp, AI tools | Strong. |
| 🔖 Bookmark | Private save | Browsers, Instagram save | Different from a public like. |
| ✨ Sparkle | AI feature | Google (used since 2016, standardised 2023), Microsoft, Adobe | Recognised as "AI" *in context* (Google research with 2,000 participants in 8 countries). Ambiguous out of context: some users read it as favourite or new. Always pair it with a label. |
| 👁 Eye | Show/hide password | Login forms | Inside the right edge of the password field. |
| ↻ Circular arrow | Refresh, retry, regenerate | Browsers, AI tools | Fine next to explicit text. |
| ⬇ Down arrow into tray | Download | Browsers, OS | Strong. |
| 🔒 Padlock | Secure, private, locked | Browsers, fintech | Trust signal near payment forms. |

## 2. Colour semantics

| Colour | Learned meaning | Trained by | Exceptions / notes |
|---|---|---|---|
| Green | Success, paid, confirmed, online, "go", price up (West) | Traffic lights; Google Pay, PhonePe and Paytm success screens; WhatsApp | A green tick for success is the global payment convention. |
| Red | Error, destructive, urgent, notification badge, price down (West) | iOS badges, form errors, delete buttons | **Mainland China flips this: red means up, green means down.** Hong Kong follows the Western convention; Japan, Taiwan and Korea commonly use red for gains. Research ("Up or Down? How Culture and Color Affect Judgments") shows the colour shifts financial judgements. |
| Amber / yellow | Warning, pending, caution | Traffic lights, OS alerts | Pending payments, "processing". |
| Blue | Links, interactive, primary action, trust, "you" | Early-web blue links, iOS tint, banks | Blue ticks mean read (WhatsApp). The blue dot means you on a map. |
| Grey | Disabled, secondary, inactive | Every OS | Never grey out things that are actually clickable. |
| Dark mode | Follows the OS setting automatically | iOS 13 and Android 10 (2019) | Users expect auto-follow plus a manual override. |
| Cultural notes | White can signal mourning in parts of East Asia; red signals luck and celebration in China | — | Test celebratory and warning palettes locally. |

**Accessibility rule:** colour must never be the only signal (WCAG 1.4.1). Pair it with an icon, text or shape. Colour-vision deficiency affects roughly 1 in 12 men.

## 3. Feedback and system status

Nielsen's response-time limits are the backbone here:
- **Under 0.1 s** feels instant; no indicator is needed.
- **Around 1 s** keeps the user's flow; show a subtle cue.
- **Around 10 s** is the limit of attention; show determinate progress and allow cancel.
- Yablonski's **Doherty threshold** suggests keeping interactive responses under about 400 ms.

The expected feedback patterns:
- **Success = green tick or checkmark animation.** Trained by Google Pay, PhonePe, Paytm and Apple Pay. A text-only confirmation makes people retry, double-pay or screenshot as proof.
- **Message status ticks (WhatsApp).** One grey tick = sent, two grey = delivered, two blue = read. Typing indicators ("…"), online dots and "last seen" are read unconsciously.
- **Skeleton screens** (Facebook, LinkedIn) reduce perceived wait for content. Spinners are fine for short actions. For payments, state it plainly: "Processing — don't press back."
- **Toasts or snackbars with Undo** (Gmail's "Undo send") are preferred over "Are you sure?" dialogs for reversible actions. Keep confirmation dialogs for destructive, irreversible ones.
- **Haptics** (iOS Taptic) for confirmations, toggles and long-press menus.
- **Sounds.** The Apple Pay chime and WhatsApp's send "whoosh". In India, **spoken payment confirmation** is a merchant habit. The Paytm Soundbox launched in 2019, speaks 11 languages, and had 82 lakh (8.2 million) devices deployed by September 2023; PhonePe, BharatPe and Google Pay followed. An industry estimate (secondary) puts soundbox-type devices at 20 million+ merchants in 2024.
- **Badges.** A red dot or count on the tab or icon; clear it when the user views the item.
- **Progress indicators** for multi-step flows (checkout, onboarding, KYC). Goal-gradient and Zeigarnik effects make visible progress motivating.

## 4. Navigation and layout

| Convention | What users expect | Evidence / trainer |
|---|---|---|
| **Bottom tab bar on mobile (3–5 tabs)** | Home leftmost, Profile rightmost, labelled icons | iOS, Material Design, Instagram, WhatsApp; the thumb zone |
| **Back** | iOS: "‹" chevron top-left plus edge swipe. Android: system back gesture. Web: the browser back must work | Breaking back history is one of the most hated patterns |
| **Logo top-left, linking home** | Clicking the logo returns to the homepage | Centred logo → 6× more one-click home failures. Top-left logo → 89% better brand recall than right-side (39% vs 21%). NN/g |
| **Search at the top** | Header search field, or a magnifier icon | Google, Amazon |
| **Utility cluster top-right (web)** | Cart, account, notifications | Amazon. When something is missing from its expected place, NN/g sees an exhaustive "I can't believe it's not there" hunt. |
| **Sticky header / sticky CTA** | Navigation or "Add to cart" stays visible while scrolling | Mobile commerce |
| **Bottom sheets** | Slide up from the bottom; drag the grabber down to dismiss | Google and Apple Maps, Uber, the iOS share sheet |
| **FAB (floating action button)** | The primary create action, bottom-right | Material (Gmail, Keep). On iOS, prefer a "+" in the tab or nav bar. |
| **Breadcrumbs** | Where you are in a hierarchy (web, e-commerce, docs) | Web and Baymard benchmarks |
| **Footer** | About, Contact, Help, Privacy, Terms, social links | The web at large |
| **Scanning patterns** | Text-heavy pages are scanned in an F-pattern; sparse landing pages in a Z-pattern; mirrored for RTL | NN/g eye-tracking (2006, reaffirmed 2017). 80% of viewing time goes to the left half. |
| **Primary vs secondary buttons** | Filled = primary; outlined or text = secondary; the destructive action is red | Every design system |
| **Dialog button order** | Follow the platform: Windows puts OK first; macOS and iOS put the primary action last (right) | NN/g: platform consistency beats local optimisation |

## 5. Spacing and touch targets

- **Minimum touch target sizes:**
  - Apple HIG: 44×44 pt.
  - Material Design: 48×48 dp, with 8 dp spacing.
  - WCAG 2.2: at least 24×24 CSS px (2.5.8, AA), with 44 px recommended (AAA).
- **An 8-pt spacing grid (4 pt for fine steps)** came from Material and is now near-universal. Consistent rhythm reads as "professional" and "prototypical".
- **Thumb zone.** Steven Hoober's 2013 study (1,333 observations) found 49% of users holding the phone one-handed, 36% cradled and 15% two-handed, and people change grip constantly. Josh Clark formalised this as the "thumb zone". Put frequent actions in the bottom half, and put rare or destructive ones out of easy reach.
- **Reachability.** Users now expect bottom-anchored primary actions: tab bars, sticky CTAs, bottom sheets, chat inputs.

## 6. Gestures

**Rule:** every gesture needs a visible alternative (WCAG 2.5.1 and discoverability). Keep screen edges free of custom swipes that conflict with system back or home.

| Gesture | Meaning | Trained by | Notes |
|---|---|---|---|
| Pull to refresh | Reload a list or feed | Tweetie/Twitter (Loren Brichter), later absorbed into iOS | Expected on any refreshable list. |
| Swipe left or right on a row | Delete, archive, mark read | iOS Mail, Gmail, Mailbox | Colour-code it (red = delete) and offer undo. |
| Swipe right on a message | Reply or quote | WhatsApp, Instagram DMs | The chat baseline. |
| Pinch | Zoom | iPhone (2007) | Never disable zoom on the web. |
| Double-tap | Like (Instagram, TikTok) or zoom (photos, maps) | Instagram | One meaning per content type. |
| Long-press | Context menu, reactions, preview | iOS, WhatsApp | Low discoverability; use for accelerators only. |
| Vertical swipe on full-screen video | Next clip | TikTok → Reels → Shorts | Action rail on the right; caption at the bottom-left. |
| Tap the edges of a Story | Next or previous. Hold = pause. Swipe down = exit. Swipe up = reply or link | Snapchat (2013), Instagram Stories (2016) | A ring around an avatar = unseen. |
| Infinite scroll | Continuous feed | Facebook, Pinterest | Use pagination or "Load more" for goal-directed search results and anything with a footer. |
| Swipe right / left on a card | Accept / reject | Tinder (2012) | A convention break that became a convention. |
| System gesture navigation | Back from the edge; home by swiping up from the bottom | iPhone X (2017), Android 10 (2019) | Don't place competing gestures on the edges. |
| Drag handle (six dots / ≡) | Reorder | iOS lists, Notion, Trello | Show the handle; don't rely on long-press alone. |

## 7. Forms and login

- **Visible labels above fields**, not placeholder-only. Placeholders vanish on typing and hurt recall (Wroblewski, NN/g).
- **Inline validation** when the user leaves a field, with the error text next to the field in red plus an icon.
- **Input-appropriate keyboards:** numeric for OTP, amounts and phone; email keyboard for email.
- **Show/hide password** with an eye icon inside the field.
- **OTP.** Auto-read and autofill (iOS "From Messages", Android SMS Retriever), a "Resend in 0:30" countdown, and 4–6 separate boxes or one field with auto-advance. Essential in India, where OTP is used for login, payment and delivery handover.
- **Social sign-in.** "Continue with Google / Apple" placed above email and password.
- **Passkeys and biometrics** (Face ID, fingerprint) as the fast path.
  - FIDO Alliance 2026: about 5 billion passkeys in use, 90% consumer awareness, 75% have enabled one somewhere.
  - FIDO 2025: 48% of the top 100 websites offered passkeys, and 47–48% of consumers had abandoned a purchase because of a forgotten password.
  - Always offer a fallback.
- **Magic links** (Slack, Notion) are an accepted passwordless pattern for work tools.
- **CAPTCHA:** a checkbox or invisible check beats image puzzles.
- **Controls:**
  - Toggle switch = takes effect immediately.
  - Checkbox = multi-select, or a setting applied on Save.
  - Radio buttons = single choice among a few options.
  - Dropdown = single choice among many.
  - Birthdate = typeable fields, not a scrolling calendar.
- **Required vs optional.** Mark the minority, and cut optional fields ruthlessly. Baymard: the average US checkout shows 23.48 form elements, against an ideal of 12–14.

## 8. Search

- The search field goes at the top, with a magnifier. "/" or Cmd/Ctrl+K focuses it on desktop.
- **Autocomplete and suggestions** as the user types; **recent searches** with a × to delete each; **voice search** via the mic.
- **Spelling tolerance** ("Showing results for…"), synonyms and vernacular or transliterated queries (Hinglish in India).
- **Filters and sort.** Bottom sheet on mobile, left sidebar on desktop, applied filters shown as removable chips.
- **Never a dead-end "no results".** Offer suggestions, related categories and spelling fixes.
- **Command palettes (Cmd/Ctrl+K)** are an expected power-user habit in SaaS (Slack, Linear, Notion, GitHub).

## 9. Onboarding, permissions and notifications

- **Onboarding carousels:** at most three screens, dot indicators, "Skip" at the top-right. Better still, show value first and ask for signup later.
- **Permission priming.** Explain *why* in a native-looking pre-prompt before the OS dialog for notifications, location, contacts or camera. Ask in context, at the moment of need.
- **Push notifications** deep-link to the exact item. Badges clear on view. Users now expect per-category controls.
- **Empty states:** one line explaining the screen and one clear CTA ("No messages yet · Start a chat").
- **Coach marks and tooltips** for genuinely novel interactions only; one per screen; dismissible.

## 10. Loading, empty, error and offline states

These are general-knowledge conventions that match established platform guidelines.
- **Loading:** a skeleton for content, a spinner for short actions, a progress bar for long or known-length tasks, optimistic UI for likes and sends.
- **Error:** say what happened, why, and what to do, in plain language near the source. Offer "Retry". Red plus an icon.
- **Offline:** a banner at the top or bottom ("You're offline"), cached content still visible, actions queued with a visible pending state. Important for patchy networks (India, rural users).
- **Success after long tasks:** an explicit completion state. The peak-end rule says endings shape memory, so make success moments satisfying.

## 11. Desktop and keyboard

- **Universal shortcuts:** Ctrl/Cmd + C, V, X, Z, S, F, P, A. **Esc** closes modals and menus.
- **In chat and AI inputs, Enter sends and Shift+Enter adds a new line** (Slack, WhatsApp Web, ChatGPT).
- Right-click context menus, drag-and-drop upload zones ("Drop files here"), and hover states.
- A hand cursor on clickable items, underlined links in body text, tooltips on icon-only buttons, visible focus rings for keyboard users.
- **Window controls:** top-left on macOS (red/yellow/green), top-right on Windows (– □ ×).
- **Tab order** follows visual order, and forms submit on Enter.
