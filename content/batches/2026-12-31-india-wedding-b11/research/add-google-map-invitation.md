# Research brief — add-google-map-invitation

Keyword: how to add google map in invitation (row 41, writer I). Date: 2 January 2027.

## Phase 0 — first-party data
Only one facts.md line answers the reader: 48.3% of shared-page views on a phone (all page types, 2026-09-24). Used, labelled as all page types and "under half". No map/wedding figure exists → accepted structural fail.

## Phase 1 — SERP (WebSearch, US index served; "India" added)
| # | Page | Type | Direct answer | Structure / strengths | Errors & gaps |
|---|---|---|---|---|---|
| 1 | support.evite.com map-on-invitation | US maker help | Yes, FAQ | Map auto-added from street address; format "street, city, state"; wrong pin → contact Google or turn map off | US address format; no per-function maps; no manual pin |
| 2 | chungdoi.com wedding-invitation-map | Maker feature page (May 2026) | Yes | Venue once → live map; separate ceremony/reception maps; FAQ | Sales page; no how-to for copying links; no India detail |
| 3 | punchbowl.com add-a-map | US maker | Step list | Address/City/State/Zip → "Get Directions" | Zip-code centric; guest must type start point |
| 4 | invitio.events location-maps | Maker blog, en-IN, May 2024 | Vague | Location block, lat/long, tips: landmarks, parking, contact number | Generic filler ("reduce guest anxiety"), no sources |
| 5 | blog.thedigitalyes.com / mintlify.com | failed (DNS / 410) | — | Search snippet: iframe embed + "Open in Google Maps" fallback + QR | could not be read |
Others: paperlesspost zendesk (banned maker), developers.google.com/maps/countries/india (top-10 page: not cited), Wix Hindi help, ungapped (unrelated), odoo/zoho/lovebird help.

Why they rank: product help pages with exact-match titles; no editorial competitor. Gap: Indian realities (pin vs usable gate, per-function haldi/sangeet/pheras maps, drivers who never open the invite, two-wheelers), hand-built directions links, printed-map value.

## Phase 2 — angle
Only post covering all four ways (invite map field, WhatsApp link, printed QR, website embed) for Indian weddings, with hand-built directions links (two-wheeler mode, place ID, 2,048-char cap), gate pins, driver-ready lines, and a 2026 study on why a static map adds little.
Fan-out: which way to use; copy link on phone; place vs directions link; add map in digital invite; embed on website; does a map picture help; what to write beside the map; test; downsides.
Overlap check: b10 shadi-card-google-map-location (place link vs pin vs DIGIPIN, farmhouse) and b11 wedding-invitation-google-map-rsvp (Plus Codes, RSVP) — avoided their points; Maps URLs doc used here for directions/travelmode/place ID/URL-length, not the cross-platform point b10 made.

## Phase 3 — sources (all fetched 2 January 2027)
- developers.google.com/maps/documentation/urls/get-started — dir action, travelmode=two-wheeler example, place ID "best guarantee", 2,048-char limit, no API key.
- developers.google.com/maps/documentation/routes/coverage-two-wheeled?hl=en — IN listed.
- developers.google.com/maps/documentation/embed/get-started — iframe; q = place name, address, plus code, Place ID; API key.
- europepmc PMC13462025 — Ding, Chan & Saunders 2026, Cognitive Research: Principles and Implications (Springer OA, CC BY). HKU; three VR experiments; final n = 32 (Exp 1), 36 (Exp 3); no benefit from map viewing. Full text read. Labelled outside India, lab/virtual.
Search terms tried: findpapers "digital wedding invitation technology adoption India", "landmark based wayfinding directions India", "sketch maps route directions", "street addressing India geocoding"; Europe PMC "route preview" (PLoS One — journal full in b11, dropped).

## Notes
Sample details (Neelkamal Lawns, Sehore, Gate 2) are labelled samples; Sehore grep-checked unused across b1–b12. One Hindi transliterated chat line: no native-speaker review.

## Phase 8 review (2 January 2027)
- PMC13462025 confirmed: "Does viewing a top-down map facilitate spatial learning from navigation in a virtual environment?" (Cognitive Research 2026, Dept of Psychology, University of Hong Kong) — wayfinding study, not health/ageing. Final sample Exp. 1 = 32.
- Maps URLs page re-read (hl=en): "the place ID is the best guarantee", "URLs are limited to 2,048 characters for each request", "You don't need a Google API key". Place-ID and app-or-browser points cut because b10 shadi-card-google-map-location makes them with the same URL; opening now cites the HK study. Test H2 + 2 FAQs renamed (echoed b10 / venue-location-qr-code-wedding-card).
- Reception PNG vs QR wording corrected (spec lists the QR separately for /reception). Hindi line: no native-speaker review.
