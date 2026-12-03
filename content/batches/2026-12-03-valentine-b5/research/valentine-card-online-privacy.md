# Research brief — valentine-card-online-privacy

- Keyword: "valentine's day cards online privacy" (anchor: "valentine's day cards online")
- PLAN row 213 · measured 2026-12-03 · 73 days to Sun 14 Feb 2027
- Searches used: 1 WebSearch (US, standard). 0 Firecrawl. No browser tools.

## Phase 0 — first-party data

Relevant facts.md lines (verbatim in `factsUsed`): 38.5% password-protect (2,000 of 5,199); 48.3% phone opens;
11.1 average views per page; 43.5% miss-you senders password-protect. No Valentine-specific usage data exists and
none is implied.

First-hand product behaviour, read in the codebase on 2026-12-03 (flagged in `structuralLimitations`):

| Claim in post | Where in code |
|---|---|
| Share ID is a random UUID (36 chars) | `server/src/models/ValentineDayPage.ts` pre-save `randomUUID()` |
| Share pages are noindex (follow) | `client/lib/seo.ts` `getSharePageMeta` robots `index:false` |
| Valentine's Day preview title "💘 Valentine's Day for {recipient} from {sender}" | `client/lib/seo.ts` TEMPLATE_TYPE_INFO + fallback title |
| Kiss Day previews neutrally: "A little something for you 💌" | `client/lib/seo.ts` NEUTRAL_PREVIEW |
| Photos re-encoded to WebP, ≤1920px, no EXIF written | `server/src/services/mediaProcessor.service.ts` `processImageBuffer` (sharp, no `withMetadata`); called via `loveMedia.sanitizeLovePhotos` from the Valentine controller |
| Password bcrypt-hashed, but plaintext copy kept (`passwordRaw`) for reminders/support | `ValentineDayPage.ts` pre-save; `services/pagePasswordRecovery.ts` |
| Delete removes the page record | `valentineDayPage.controller.ts` `remove` → `findOneAndDelete` |
| Normal Valentine's Day page holds up to 9 photos | `server/src/config/valentineDays.ts` `maxPhotos: 9` |

**Owner flags (deliberately NOT in the post):**
1. `getShared` returns full page content (letter, photo URLs) whether or not a password is set; the gate is enforced client-side via `/verify`. The password therefore does not protect content from anyone who calls the API with the share link. Post says only "a curtain, not a safe".
2. Page delete does not remove uploaded photos from S3; direct image URLs keep working. Post says delete "does not promise to erase every stored copy of an uploaded photo".

## Phase 1 — SERP (top 10, deduplicated from 16 links)

| # | URL | Date | Read? | What it covers | How written | Why it ranks | What it misses |
|---|---|---|---|---|---|---|---|
| 1 | mcafee.com/blogs/?p=84426 | ? | 403 (direct + r.jina.ai) | Snippet: "Share your heart, not your identity" — oversharing partner photos on social | Unread | Security brand authority | Public posting only; unverifiable |
| 2 | csoonline.com 7 ways… | 12 Feb 2018 | Full | 7 tips: dating-site rogues, e-cards as malware (use confirmation codes), spam deals, dating-profile location, disposable email | Numbered H2 list, opinion column, ~1,100 words, no sources | Old IT-press authority, exact words | 8 years stale; recipient-side; nothing on links/previews/photos sent |
| 3 | bitdefender.com mobile valentine apps | 11 Feb 2014 | Full | Valentine Android apps over-request location/contacts/calendar; spam up 10x on 22–23 Jan 2014 | ~500-word news post, 2 charts, no headings | "privacy" + "Valentine" match, syndicated under 4 URLs | 12 years stale; apps, not cards |
| 4 | devolutions.net three threats | 14 Feb 2024 | Full | Fake e-cards, downloadable love songs, shopping deals; "inform your end users" | 3 H2s + bullets for IT admins | Freshest; "Valentine's Day E-cards" H2 | Workplace/recipient framing; no sender checklist |
| 5 | securityinnovationlab…/valentines-data-privacy-risks | 14 Feb 2025 (URL) | 404 | Snippet title only | — | Exact "data privacy" in URL | Dead page |
| 6 | itpro.com Valentine's Day is for cards, flowers and spam | 2009 | Full | Vendor spam warnings round-up | News | Old domain | Stale; no advice |
| 7 | impulsegamer.com ?p=7031 | 2014 (syndicated Bitdefender) | No (syndication) | Same as #3 | — | — | — |
| 8 | trendmicro.com 8 web threats | 12 Feb 2015 | Full | 123greetings malware cards, love-meter apps, adware, FB games | 8 bold H2s | Brand | Stale; recipient-side |
| 9 | getsafeonline.org fake valentine messages | ? | Bot wall (403) | Snippet: fake Valentine messages | — | UK gov-backed charity | Recipient-side |
| 10 | infosecinstitute.com valentines cards | ? | Bot wall | Snippet: cybersecurity cards (awareness) | — | — | — |

Weak in top 10: 10 of 10 (off intent and/or stale/dead). AI Overview / featured snippet: none exposed by the tool.

## Phase 2 — gap analysis

- Table stakes: be careful with links in cards you receive; limit public sharing about a partner; e-cards as a risk.
- The gap: no page is written for the **sender**. Nobody covers chat link previews, photo EXIF/GPS, password limits, shared phones / partners living with family, or what deletion removes. No current dates, no data newer than 2024.
- Fan-out → H2/H3: who can open an online card link; does the preview reveal the sender; do photos reveal location; is a password secure; what if their phone is shared; forwarding/screenshots; partner who doesn't live with you; what deleting removes; which sending method is most private; when not to send online.
- Angle: wins by being the only post that gives the sender a sourced privacy checklist (link, preview text, EXIF, password honesty, shared phones, deletion) using 38.5% / 48.3% first-party numbers plus a code-level account of what SubhSandesh pages strip and keep.
- Cannibalisation: 0 shared top-10 URLs with any priorOverlap post or sibling on disk. Avoided reusing the ogp.me source and FAQ framings in how-to-create-a-valentines-day-surprise-online and happy-valentines-day-online-card.

## Phase 3 — sources (all fetched)

| Source | Type | Subject test | Date | What we use |
|---|---|---|---|---|
| firstmonday.org/…/7860 (Venema & Lobinger) | Peer-reviewed, OA, full text read | Yes — couples' photo-sharing norms | 2017-07-03 | n=34 interviews, N. Germany, Apr–Jun 2015; trust, confidentiality, consent fundamental; image-makers held responsible for re-sharing |
| developers.google.com noindex doc | Primary technical doc | Yes — link discoverability | updated 2025-12-10 | noindex keeps page out of results if crawlable |
| support.apple.com/en-us/102515 | Primary vendor doc | Yes — camera location | 2026-05-20 | Camera can use GPS/Wi-Fi/cellular location with permission |
| support.google.com/photos/answer/6153599 | Primary vendor doc | Yes — photo location metadata | undated | camera-added location can't be removed in Google Photos; Photos estimates locations |
| signal.org/blog/i-link-therefore-i-am | Primary vendor blog | Yes — link previews | 2019-02-06 | previews optional, removable with X before sending |

findpapers queries: "photo metadata EXIF location privacy social media"; "unlisted shared link URL privacy capability";
"couples sharing photos privacy romantic partners digital". Rejected: Arthroplasty Today 2019 (Elsevier), Visual
Communication 2025 (SAGE), Frontiers in Human Dynamics 2025 (Frontiers), Springer 2014 location-metadata paper
(paywalled). Wikipedia: 0 body links; sameAs verified via API (Q37587, Q456632, Q196465, Q19718090, Q20007086).
capcheck 2026-12-03: no banned URLs, no domain at cap; support.google.com at 2 in b5.
