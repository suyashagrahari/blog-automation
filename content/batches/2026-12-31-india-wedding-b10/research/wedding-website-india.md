# Research brief — wedding-website-india ("wedding website india")

Writer B, batch 2026-12-31-india-wedding-b10, written 1 January 2027.

## Phase 0 — first-party data
- Used: 48.3% of shared-page views on a phone (all page types, 2026-09-24) — opening; 38.5% of creators add a password (2,000 of 5,199) — privacy section.
- Not used: 90.9% publish rate and 11.1 average views (would be forced; not wedding-specific). No wedding-specific figure exists in facts.md. factsUsed = 2 (accepted structural fail).

## Phase 1 — SERP (WebSearch, US index served, 2027-01-01; query already names India)
| # | Page | Type | Notes |
|---|---|---|---|
| 1 | weddingwire.in/website | builder landing | "free" template, RSVP synced to guest list, WedShoots album; no how-to content |
| 2 | weddingsutra.com/about-us | about page | off-intent |
| 3 | weddingwire.in/wedding-website | builder landing | duplicate of #1 |
| 4 | manyavar.com blog (12 Nov 2024) | fashion-brand blog | H2s: why you need one / how to create / tips for content / get set go; ~1,500 words; generic, Western (registry page), no functions, no WhatsApp, no Hindi |
| 5 | sfcc-prod.manyavar.com | mirror of #4 | — |
| 6 | yourstory.com 2016 | startup roundup | HTTP 403 — not read; ten years stale |
| 7 | zola.com couple page | off-intent | — |
| 8 | fiverr.com gig | freelancer listing | product |
| 9 | paperlesspost.com Indian grid | product grid | competitor (never cite) |
| 10 | hostinger.com/in-hi/wedding-website | hosting pricing | Hindi page; ₹139–549/month plans; generic builder |

Top 5 read in full: WeddingWire landing, Manyavar post, WedMeGood "WedSites" guide (20 Mar 2016, position 11 — the only Indian how-to), Hostinger page. YourStory 403; Entrepreneur piece 404.

What they do well (table stakes): list of pages (story, details, RSVP, FAQ), mobile-friendly design, password tip (WedMeGood), travel/hotel info, countdown.
Errors/gaps: Manyavar is template-Western (registry, one venue); WedMeGood tool list dates from 2016; nobody compares printed card vs image vs link; nobody covers multiple functions with Maps pins per event, WhatsApp sending, Hindi, relatives abroad, shared phones, or a case where a website is the wrong choice; no sources.

## Phase 2 — angle
Wins by being the only page that builds the site around how relatives open it (48.3% phone share; 2026 UP study on shared phones), with a card/image/link table, a password plan quoting DPDP Act s.3(c)(i) and an honest limits section.
Fan-out H2s: what to show; card vs image vs link; steps; which design; password/privacy; how relatives open it; what to write; when not to use one.

## Phase 3 — sources (all fetched 1 January 2027)
1. DPDP Act 2023 s.3 — https://indiacode.gov.in/handle/123456789/512133 (India Code DSpace API; www host fails). Quote: "personal data processed by an individual for any personal or domestic purpose". Statute, cap-exempt.
2. Taluja, Sarangi et al., PLOS ONE 21(7), 28 July 2026 — https://europepmc.org/article/PMC/PMC13411880. Full text (CC BY). 101 cognitive interviews (44 men, 57 women), rural Badaun and Jaunpur, UP; all men and 81% of women owned phones, remaining 11% used someone else's/shared phone; cites NFHS-5 42% of rural UP women own phones. Peer-reviewed OA (scholarly item). Also used by sibling invite-relatives-marriage-whatsapp for a different point.
3. The Open Graph protocol — https://ogp.me/ (standard, cap-exempt): four required properties og:title, og:type, og:image, og:url — used for the link-preview advice. (A WhatsApp Blog post was used in an earlier draft and removed: blog.whatsapp.com reached its 3-post domain cap and is more relevant to the sibling WhatsApp row.)
Tried and dropped: WhatsApp Help Center broadcast-list page (JS-only, no text); HKS Misinformation Review 2020 (political groups — fails subject test); Jordanian online-invitation study (CCSE publisher, doubtful); Hungarian quarantine-weddings paper (off-region); Gerontologist 2026 review (care/health framing — excluded under lesson 17).

## Template facts used (wedding-template-spec.md)
Elegant: jharokha, 5 functions, 12 photos, English 900 / Hindi 700. Premium: 20 photos, 5 story moments, ornament Ganesha/Lotus/Rings/None. Royal: 8 functions, 40 photos. Palace Door: PNG 1080×1350 with names, date, venue, function list; 3 themes; 8 functions. Animated Shaadi Card: painted window, marigold toran, PNG with QR, voice-note blessings. Reception: 4 parts, ballroom, RSVP always on. All: EN/Hindi only, no PDF, no guest-list upload, no open tracking, RSVP by email + dashboard/CSV, no MP3 upload. "Edit after publishing" is not claimed for any named template (lesson 16c).

## Audit notes
Sample names/city/date: Meher and Aniket, Nagpur, Sunday 18 April 2027 (weekday checked by script); Rehana aunty. ngram: 0 shared 8-grams after rewrite. No native-script lines.

## Phase 8 review (1 January 2027)
- PMC13411880 re-read (PMC HTML): 101 cognitive interviews, 44 men + 57 women, Badaun and Jaunpur; "All the men and 81% of the women ... the remaining 11% used someone else's phone or shared a household phone"; NFHS-5 42% rural women. Matches. Sibling invite-relatives uses it for the call-preference quotes (different point).
- DPDP Act s.3(c)(i) checked against the Gazette PDF (MeitY host): exact. India Code handle 512133 confirmed as s.3 via the DSpace API.
- ogp.me sentence reworded (8-gram shared with b9). Regional-page note clarified (fixed headings only). Sample date moved off 18 April 2027 (used in 20+ sister posts) to Sunday 31 October 2027. Overlapping H2/FAQs renamed.
