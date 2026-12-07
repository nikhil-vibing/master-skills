# Platform and Regional Habit Layers

Conventions stack in layers: **platform → region → audience**. Get the lower layer right before you tune the upper one.

## Contents
1. iOS vs Android vs web vs desktop
2. Right-to-left languages
3. India
4. China
5. US and Europe
6. Age and digital literacy
7. Default habit donors by region and audience

---

## 1. iOS vs Android vs web vs desktop

| Area | iOS | Android | Web | Desktop app |
|---|---|---|---|---|
| Back | "‹ Back" chevron top-left, plus edge swipe | System back gesture or button | The browser back button must work, so don't break history | Alt+← / Cmd+[ |
| Primary navigation | Bottom tab bar | Bottom navigation (3–5 destinations) or navigation drawer | Top nav bar; hamburger only on mobile web | Menu bar and sidebar |
| Create action | "+" in the tab or nav bar | FAB, bottom-right | "New" / "+" button | Ctrl/Cmd+N |
| Dialog button order | Cancel on the left, primary on the right | Confirm on the right | Match the majority OS of your users | Windows puts OK first; macOS puts OK last |
| Share icon | Square with an up arrow | Three connected nodes | Web Share API, or copy link | — |
| Overflow menu | ⋯ | ⋮ | Either | Right-click |
| Touch target | ≥44 pt | ≥48 dp | ≥24 CSS px minimum; 44 recommended | Smaller is acceptable |
| Transient feedback | Banners and HUD, haptics | Snackbars and toasts | Toasts | Notifications |
| Selection controls | Switches, segmented controls, wheel pickers | Switches, chips, Material pickers | Native inputs | Native OS controls |
| Window controls | — | — | — | macOS: top-left traffic lights. Windows: top-right – □ × |

**NN/g's principle:** following the platform convention matters more than optimising any single dialog. Users carry the whole OS's habits into your app.

## 2. Right-to-left languages (Arabic, Hebrew, Urdu, Persian)
- **Mirror:** navigation order, back and forward arrows, progress direction, carousels, sliders, list chevrons, and the logo position (top-right). The reading pattern becomes a mirrored F.
- **Don't mirror:** media playback controls, clocks, phone numbers, numerals in most contexts, brand logos, or icons that depict real-world objects with a fixed orientation.
- Test mixed-direction text, such as English brand names inside Arabic sentences.

## 3. India: a distinct habit ecosystem

Scale and devices:
- **Internet users:** IAMAI–Kantar (released January 2026) counts 958M active users, 57% of them rural, and 44% have used AI features.
- **Android-first:** Android had 92.79% of India's mobile OS web traffic in August 2026 (StatCounter; this is page-view share, not installed base). Design for low-to-mid-end devices, limited RAM, patchy 4G and aggressive battery optimisers.

Habits that are **expected by default in India**:

| Habit | What it means for design | Trained by |
|---|---|---|
| **UPI and QR everywhere** | "Scan any QR" as a top-level entry; "Pay with any UPI app" picker; UPI PIN keypad; green tick plus sound; UPI at every checkout | Google Pay, PhonePe, Paytm; NPCI 24.51B transactions in Aug 2026 |
| **OTP for everything** | OTP login, OTP-verified payments, OTP at delivery handover; auto-read and autofill mandatory; resend countdown | Banks, e-commerce, delivery apps |
| **WhatsApp-first** | "Share on WhatsApp", order updates and OTPs over WhatsApp, WhatsApp support; users think in WhatsApp's UI patterns | WhatsApp: 500M+ Indian users (a long-standing round figure); NPCI lifted WhatsApp Pay's user cap in Dec 2024 |
| **Vernacular and Hinglish** | Language choice at onboarding; microcopy in Hinglish or regional languages; search that tolerates transliteration; line-height and font sizes that suit Indic scripts | IAMAI–Kantar 2024 report: 98% of users access Indic-language content; 57% of *urban* users prefer regional languages |
| **Voice** | Mic in every input; voice notes; Indic voice search | WhatsApp, Google |
| **Audible payment confirmation** | Spoken amount confirmations (merchant side); sounds matter | Paytm Soundbox (82 lakh devices by Sept 2023) |
| **Quick-commerce grammar** | 10-minute ETAs, +/− steppers, sticky cart bar | Blinkit, Zepto, Instamart |
| **Value signals** | MRP strikethrough plus % off, COD, "No-cost EMI", cashback and scratch cards, coupons field | Flipkart, Amazon India, Meesho, Google Pay |
| **Data-light and resilient** | Lite apps, PWAs, compressed images, offline states, small APK size, resumable uploads | Low-end Android reality |
| **Short vertical video** | Reels and Shorts are the default video formats (TikTok has been banned since 2020) | Instagram, YouTube |
| **Pincode and address habits** | Pincode-based delivery check; landmark field in addresses | E-commerce |

**Default habit donors for Indian mass-market users:** WhatsApp, YouTube, Instagram, a UPI app (PhonePe or Google Pay), and Flipkart, Amazon or Blinkit.

## 4. China
- **Super-apps (WeChat, Alipay)** with mini-programs instead of separate downloads. Users expect services *inside* a host app.
- **"Scan" (扫一扫) as a top-level action.** QR is used for payments, adding friends, menus, logging into desktop apps and ticketing.
- **Red means up / festive / lucky;** green means down on market screens. Red-envelope (红包) payments are a social ritual.
- **Dense home screens** with many icon entry points are normal, not "cluttered".

## 5. US and Europe
- **Card-first payments,** with Apple Pay and Google Pay wallets and BNPL (Klarna, Afterpay) at checkout.
- **Email-first identity,** magic links and "Continue with Apple / Google". Higher iOS share in the US.
- **Europe:** GDPR and ePrivacy consent banners. Users (and regulators) expect "Reject all" to be as easy as "Accept all", granular toggles, and no pre-ticked boxes.
- **Accessibility expectations** are high and legally backed: the ADA in the US and the European Accessibility Act in effect since June 2025.

## 6. Age and digital literacy
- **Older and low-literacy users** need text labels on icons, visible navigation, and explicit buttons instead of hidden gestures. NN/g notes the hamburger is still unreliable for less tech-savvy audiences. Voice input and familiar icons help; hidden gestures and icon-only UIs hurt.
- **Gen Z and Gen Alpha** default to vertical video, camera-first creation, Stories, and searching *inside* social apps (TikTok and Instagram as search engines). They tolerate gesture-heavy UIs.
- **First-generation users** (for example rural India) learned the internet through WhatsApp, YouTube and UPI apps. Mirror those three apps' patterns closely.
- **Professionals in SaaS** expect keyboard shortcuts, Cmd/Ctrl+K, bulk actions and dense tables.

## 7. Default habit donors (when the user hasn't named any)

| Audience | Likely habit donors |
|---|---|
| Indian mass market | WhatsApp, YouTube, Instagram, PhonePe/Google Pay, Flipkart/Amazon/Blinkit |
| Indian urban Gen Z | Instagram, YouTube, Snapchat, Spotify, Zepto/Blinkit, BGMI/Discord |
| US consumers | iMessage, Instagram, TikTok, Amazon, Gmail, Apple Pay |
| Global creators | Instagram, YouTube, TikTok, CapCut, Canva, Discord |
| Knowledge workers | Gmail/Outlook, Slack/Teams, Notion, Google Docs, ChatGPT, Linear/Jira |
| China | WeChat, Alipay, Douyin, Taobao, Meituan |
| Communities and creators' audiences | Discord, WhatsApp groups/Communities, Telegram, Instagram broadcast channels, Reddit |

These defaults are reasonable assumptions, not research findings. Confirm them with the user or with user research whenever the answer matters.
