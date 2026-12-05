# Research — rose-day-wishes-link-with-name (PLAN row 97)

Keyword / anchor: "rose day wishes link with name". Measured 2026-12-05. Searches used: 1 WebSearch (US).

## Phase 0 — first-party facts
- 38.5% of creators password-protect their page before sharing it (2,000 of 5,199) — measured 2026-09-24
- 48.3% of shared pages are opened on a phone (27,725 of 57,456 views) — measured 2026-09-24
- Average views per created page: 11.1 — measured 2026-09-24 (views, not unique visitors — stated in body)
- Raksha Bandhan 2026 lead-time line (n = 89), used as nearest occasion analogue, disclosed in body
- First-hand product facts from the codebase (not facts.md): share URL = `{subdomain}.subhsandesh.in/{shareId}` or `{SHARE_BASE_URL}/{shareId}` (server `utils/shareUrl.ts`); `shareId = randomUUID()` for Valentine Week pages (`models/ValentineDayPage.ts`); subdomain picker suggests ideas "built from the creator's and the recipient's names" (`auth.controller.ts` suggestSubdomains); subdomain is unique per account.

## Phase 1 — SERP (top 10, US WebSearch)
1. oneindia.com rose-day-wishes — HTTP 403, not read
2. geeksforgeeks.org/?p=1123788 — resolved to GfG homepage, not read
3. indiacsr.in happy-rose-day-messages (read)
4. indiacsr.in/?p=142127 (duplicate of 3)
5. thequint.com rose-day-2020 (read)
6. indiatvnews.com rose-day-2026 (read)
7. fnp.com blog — competitor, not read
8. thequint.com happy-rose-day-2024 (read, substitute for rank 1)
9. newsable.asianetnews.com web story 2024 (read, substitute for rank 2)
10. riyabhorkar.com/?p=31471

| Page | Main points | How written | Why it ranks | What it misses |
|---|---|---|---|---|
| indiacsr (2025) | 75+ messages, quotes, wishes, images | Long list, H2 per format, ~6 min read, list after short intro | Exact "wishes" intent, length | Stale year; no name slot; no link guidance; "Swedish Proverb"/"Unknown" attributions |
| thequint 2020 | 4 wishes, colour meanings | ~300 words, ad-heavy | Domain age/authority | 2020; 4 lines; nothing on names/links |
| indiatvnews 2026 | Date (Sat 7 Feb 2026), what Rose Day is, 6 colours, 50 wishes | Date in para 1, H2s, bullets | Freshest, date answer up top | 2026 date; generic; no name personalisation or safety |
| thequint 2024 | Wishes + WhatsApp/FB status lines | Short intro then bullet lists | Covers "status" sub-intent | 2024; no name slot; no link mechanics |
| asianet web story 2024 | ~15 quote cards | One quote per slide | Web Stories surface | Unsourced "Rumi", "Unknown", duplicated Buscaglia card |

Weak count: 10/10 for this intent — 0 of 10 address a name or a link; 8 of 10 carry a past year (2020–2026) in the title.

## Phase 2 — gap
Table stakes: copyable lines, Rose Day date. Gap: nobody explains how a name gets into a link, who can read it, the fill-in-your-name chain pattern, or how to check a link. Fan-out sub-queries → H2s/FAQs: what is a name link; can forwardees see the name; is the # part sent; why chain pages ask for your name; is it a scam; OTP request; where to report in India; does SubhSandesh put the name in the URL; group sends; Rose Day 2027 date.

Angle: wins by being the only post that maps the five places a name can sit in a link and who can read each, using RFC 3986, a PII-in-URL crawl, a phishing review on likeable lures, and SubhSandesh's random 36-character share code + 38.5% password rate.

Overlap: SERP shares 7 top-10 URLs with rose-day-wishes-link, 6 with rose-day-wishes-with-name-and-photo, 4 with rose-day-wishes-link-free → sharpened sub-intent; avoided link-free's MDN Referer, Cranor policy-reading cost, DPDP, NBER, and its dummy-name test. Batch-1 rose-day-wishes-with-name / -edit / -for-girlfriend-link and Valentine b5 valentine-wishes-with-name checked: no shared H2, FAQ, line or source.

## Phase 3 — sources (all fetched and read)
- Al-Qahtani & Cresci (2022), IET Information Security 16(5), europepmc PMC9349804 — full text XML read. 52-study survey; SMS/WhatsApp phishing lured victims to data-collecting sites; summarises experiment: authority/likability appeals ↑ susceptibility, fear/urgency ↑ detection. CC BY-NC-ND (cite only). Peer-reviewed, OA. Publisher IET (not on banned list; journal not at cap).
- Starov, Gill, Nikiforakis (2016), PoPETs 2016(1):20–33, petsymposium.org PDF — full text read. 100K sites; 423 forms (2.5%) leaked PII via URL query string to 3,573 unique third-party domains, avg 8 per form. Peer-reviewed, OA. Crawl dates 2015.
- RFC 3986 (2005), rfc-editor.org (cap-exempt standard) — §3.4 query, §3.5 fragment separated before dereference, §7.5 URIs logged in history/bookmarks/proxies, §7.6 semantic attacks via userinfo.
- Sanchar Saathi Chakshu (DoT) — call/SMS/WhatsApp suspected fraud reports, within 30 days for action; 1930 helpline. No date.

Tried and dropped: Jagatic et al. 2007 "Social phishing" (CACM) — ACM 403, not read, not cited; Frauenstein & Flowerday 2020 (Computers & Security, Elsevier — banned); WhatsApp forwarding-limits FAQ (JS-only, unreadable); Google Safe Browsing status page (JS-only).
