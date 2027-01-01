# Research — qr-code-wedding-invitation-rsvp

Keyword: qr code for wedding invitation rsvp · Writer E · 2027-01-01

## Phase 1 — SERP
WebSearch "qr code for wedding invitation rsvp India" (US index served; India not selectable, "India" added), 1 January 2027.

| # | Page | Type | Notes |
|---|---|---|---|
| 1 | paytm.com/blog QR codes for wedding invitations | fintech blog | HTTP 404 on fetch; could not be read |
| 2 | scanova.io/blog/?p=2285 | generator blog | resolves to the blog index (latest posts incl. "QR code hosting" and "expiry trap") |
| 3 | qrcode-tiger.com/hi/… (read English version) | generator tutorial | 6 steps; suggests URL/Video/Location/File/Landing/Menu codes; "File QR code – guest list"; "run a test scan" |
| 4 | zazzle.co.uk RSVP card with QR | product page | not on-intent for reading |
| 5–6 | qrcode-tiger bn / pa | same tutorial, other locales | duplicate |
| 7 | qr-code-generator.com/occasions/weddings | generator landing | aimed at wedding planners; Event QR, Video QR, gallery; dynamic-code tracking pitch |
| 8 | chococraft.in QR wedding invitations Gurgaon | printer/retailer blog (Feb 2026) | hybrid card + dynamic code; FAQ: older relatives → "Scan to RSVP or call/email us"; unsourced 0.8 inch minimum size |
| 9 | theknot.com | banned publisher | back of card placement |
| 10 | jotform.com/blog/wedding-qr-code | form tool | HTTP 410 gone |
| + | uniqode.com QR codes for wedding RSVP | generator blog | static vs dynamic; claims dynamic tracking lets you see "who has viewed your invitation" |

Top 5 read in full: QR Tiger (EN), QR Code Generator weddings, ChocoCraft, Uniqode, Scanova (index only). Paytm 404 and Jotform 410 could not be read.

Why they rank: generator domains with huge authority and locale duplication; format match (how-to steps). None is Indian editorial.

Errors / gaps: dynamic "tracking" implies per-guest tracking (it is aggregate scans); "File QR for guest list" is a privacy risk; no one explains where replies land or per-function head counts for Indian multi-function weddings; unsourced print size; no password / late-reply handling; no fallback for elders beyond one FAQ line.

## Phase 2 — Gap and angle
Table stakes: generate code, what it links to, test, placement, fallback.
Gap: the form behind the code (fields, per-function counts), reply destinations (email, digest, CSV), reply-by behaviour, password trap, per-family codes via ?to=.
Angle: see batchMeta.angle.
Fan-out: how to make RSVP QR; do guests need an app; where replies go; per-function RSVP; front or back; elders; reply-by; change RSVP; per-family codes; password.

## Phase 3 — Sources (all fetched 1 January 2027)
- Apple iPhone User Guide (iOS 27) — scanning steps. Subject: the scanning behaviour.
- Sancar 2025, PeerJ Computer Science (DOAJ, CC BY), Europe PMC REST full text — 4,593 real-world unreadable codes; Turkey; tests software not people (stated in post).
- FTC consumer alert, 6 Dec 2023 (US) — "inspect the URL before you open it".
- Dropped: Wiktionary RSVP (b1 already used it for the same definitional point); DPDP Act 2023 (indiacode.gov.in TLS/bot gate, MeitY PDF 404 — not quoted); Emily Post (403).
- No ₹ printed-card comparison: only vendor listings carry prices (barred).

First-party: 38.5% password (all page types), 48.3% phone views (all page types). No wedding/RSVP measurement exists.
Sample: Pankhuri & Arjav, Sambalpur, Thursday 27 January 2028, reply by Monday 10 January 2028 (weekdays computed with `date`; names/city/dates grep-checked unused across b1–b12).
