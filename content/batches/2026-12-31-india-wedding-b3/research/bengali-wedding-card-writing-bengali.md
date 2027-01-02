# Research brief — bengali-wedding-card-writing-bengali

Keyword: **bengali wedding card writing in bengali** (PLAN row 21, writer E). Intent: wording. Date: 31 December 2026.

## Phase 0 — first-party data
facts.md (above the manual marker, measured 2026-09-24). Relevant: 48.3% phone views (27,725 of 57,456) → Bengali must render on phones; 38.5% password use (2,000 of 5,199) → home address on a shared card. Not relevant: 90.9% publish rate, 11.1 average views (all-template average, not a wedding figure). No wedding- or language-specific measurement exists. Result: 2 facts → honest structural fail.

## Phase 1 — SERP (WebSearch, 31 Dec 2026; tool serves a US index, not google.co.in)
| # | URL | Type |
|---|---|---|
| 1 | weddingwire.in/wedding-tips/bengali-wedding-cards--c1609 | portal article (Dec 2020) |
| 2 | craftyartapp.com/templates/p/xLyePMFR-… | template listing |
| 3 | craftyartapp.com/wedding-card-bengali/templates | tool/listing page |
| 4 | craftyartapp.com/templates/p/tRepg4L0-… | template listing |
| 5 | weddingwire.in/wedding-invitations/bengali-wedding-card--e229011 | vendor listing |
| 6 | craftyartapp.com/templates/p/SYXn8APm-… | template listing |
| 7 | qpidindia.in/bengali-wedding-card-ideas | photographer blog ([2023]) |
| 8 | kingofcards.in/blog/?p=111929 | 404 on fetch |
| 9 | threebestrated.in/bengali-wedding-cards-… | directory listing |
| 10 | seemymarriage.com/?p=158415 | 404 on fetch |

### Top 5 read in full
| Page | Words / structure | Direct answer | Data / dates | Format | Why it ranks | Errors & gaps |
|---|---|---|---|---|---|---|
| WeddingWire c1609 | 1,289 words; 4 H2s (Art, Motif, Colour/Fabric, The Right Words) | wording only in last H2 | published 27 Dec 2020, never updated | Article schema, byline, images | portal authority, exact title match | two English samples only; a Tagore-attributed line with no work named (not in *Sadhana*, Project Gutenberg); no Bengali script or transliteration; no structure of the card |
| CraftyArt templates page | 2,746 words, tool page + template grid | none | 2025 page | FAQ, WebApplication/AggregateOffer schema | template volume, keyword stuffing | one Bengali phrase; 'free' next to upgrade prompts; no card blocks; vendor |
| Qpidindia | 1,217 words; 13 numbered design ideas | none | title year-stamped [2023] | images, phone-number CTA | Kolkata relevance | no wording at all; stale year; photographer upsell |
| ThreeBestRated listing | 587 words | none | — | LocalBusiness schema, reviews | local directory | a printer listing; no wording |
| WeddingWire c75 (A–Z wording) | 3,064 words; Hindu/Christian/modern templates + FAQ | wording templates mid-page | 2019, modified Sept 2024 | FAQ, Article schema | depth, authority | nothing Bengali; no transliteration; generic |
(kingofcards and seemymarriage were 404, so c75 and ThreeBestRated replaced them.)

## Phase 2 — gap analysis
- Table stakes: what to include (names, parents, date, time, venue), sample lines in two tones, mention of Bengali + English, digital option.
- Gap: nobody writes Bengali script, explains kalyaniyo/kalyaniya, the Prajapati invocation or its butterfly double meaning, a block-by-block structure, or the Unicode/legacy-font problem that breaks Bengali on phones.
- Stale data: WeddingWire 2020; Qpidindia [2023].
- Fan-out: what goes on a Bengali card; why Prajapati/butterfly; wording by sender; how to type Bengali; which functions/dates; digital version; when printed wins.
- Angle (batchMeta.angle): only post with dictionary-checked Bengali words per block, sender-sorted original lines, and the Unicode fix tied to the 48.3% phone share.

## Phase 3 — sources (all fetched 31 Dec 2026, default Node UA)
- Samsad Bengali-English Dictionary (Sailendra Biswas) on DSAL, University of Chicago (cap-exempt reference): প্রজা (~পতি: creator, Brahma, the butterfly, p. 673); শুভ (auspicious, p. 951); বিবাহ (marriage, p. 765); নিমন্ত্রণ (invitation, p. 577); কল্যাণ (কল্যাণীয় / fem. কল্যাণীয়া, p. 213). Also checked, unlinked: নমঃ (p. 556), বিনীত (p. 762), সাদর (p. 1003), আশিস (p. 130).
- Unicode code chart U0980.pdf: "Bengali Range: 0980–09FF", Unicode 18.0 (cap-exempt).
- Scholarly search (findpapers): 'Bengali Hindu marriage ritual', 'wedding invitation cards genre analysis', 'Bengali script reading orthography', 'eastern Indian wedding rituals'. Only on-topic hit: Islam, M., 'Sociological Observation of Bangladeshi Wedding Invitation Cards' (University of Dhaka, Samajik Biggan Patrika vol. 18, dated Dec 2024, published 10 Nov 2025) — read, but not DOAJ-listed, already used in b1 for inviter shares and language split, and reserved for rows 22 and 24 under the 2-post URL cap. → scholarly item fails structurally.
- Not cited: every top-10 page; WeddingWire's Tagore line (no source).

## Templates (wedding-template-spec.md)
Premium (5 functions, 20 photos, ornament Ganesha/Lotus/Rings/None, Hindi on/off), Royal (8 functions, 40 photos, Shri Ganesh off switch), Floral (8 functions, Blush Pink/Champagne/Powder Blue), Royal Indian Wedding (6 fixed un-renameable presets, no RSVP), Luxury Reception Night (max 4 parts, PNG 1080×1350), Animated Shaadi Card (PNG always carries the Ganesh line). Headings English/Hindi only; typed text stays as typed; RSVP email + dashboard/CSV; ?to=Name one at a time; no PDF.

## Notes
Lines are original transliterations: no native-speaker review. Example dates Friday 23 April 2027 / Sunday 25 April 2027 weekday-checked by script; not muhurat.

## Phase 8 review (31 Dec 2026)
Samsad entries and Unicode 18.0 chart re-fetched: exact. Rewrote invocation, typing and three FAQs + two H2s to avoid prajapati-symbol / bangla-biyer overlap; RSVP email line now mentions hourly digest. Structural fails unchanged (facts < 3, no DOAJ paper, first-party column, internal links).
