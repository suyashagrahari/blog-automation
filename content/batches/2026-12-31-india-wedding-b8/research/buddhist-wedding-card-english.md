# Research brief — buddhist-wedding-card-english (row 21, writer E)

Keyword: "buddhist wedding card in english" · intent: wording · date: 1 January 2027

## Phase 0 — first-party data
facts.md (above the manual marker, measured 2026-09-24): 48.3% phone views (27,725 of 57,456); 90.9% of started pages published; 38.5% password-protect. All platform-wide. No wedding or Buddhist segment exists in facts.md — honest structural fail on "first-party table column"; no figure invented.

## Phase 1 — SERP (WebSearch, US index served; "India" added)
| # | Result | Type |
|---|---|---|
| 1 | wikipedia.com — Indian wedding card | encyclopaedia |
| 2 | paperlust.co (page 1173) | product grid |
| 3 | celebrare.in/wedding-card/buddha | product page |
| 4 | paperlust.co (page 905) | product grid |
| 5 | wedmegood.com — Indian wedding card matter in English (16 Oct 2023) | wording list |
| 6 | wedmegood.com AMP | duplicate |
| 7 | wikiwand.com — Indian wedding card | mirror |
| 8 | wikipedia.com — Indian wedding | encyclopaedia |
| 9 | urbancompany.com/ar — wording guide | wording guide |
| 10 | paperlesspost.com — Indian wedding invitation wording | wording guide (US) |
Also seen: culturalindia.net Buddhist wedding (13), theknot.com Buddhist vows (14), telford.gov.uk PDF, tring.co.in Buddhist wedding card (16).

Top 5 on-intent read in full (ctx_fetch_and_index):
| Page | Structure / length | Direct answer | Why it ranks | Errors / gaps |
|---|---|---|---|---|
| celebrare.in Buddha cards | product grid + ~400 words of generic "Buddhism emphasises mindfulness" copy | none | exact-match "Buddha wedding card" page, product intent | no wording, no structure, sales copy (discount codes) |
| wedmegood.com (2023) | H2 per style (Traditional, Cultural blend, Modern…), italic sample blocks | first sample after ad intro | domain authority | nothing Buddhist; samples have no hosts, functions or reply line |
| paperlesspost.com | long US guide, Hindu-centred, mentions mandalas as Hindu/Buddhist | buried | authority | no Buddhist wording; US stationery framing |
| tring.co.in | 50+ one-paragraph messages, sections for Marathi, Hindi, "Jai Bhim" cards | list after long intro and lead form | exact-match title, volume of lines | lines generic and repetitive ("divine presence of Lord Buddha"), no structure, no sourced text, no dates |
| culturalindia.net | ritual essay (Khachang, Nangchang, trays, Mangal Sutta) | first para | age/authority | Himalayan customs only; ignores Ambedkarite Buddhists (Maharashtra), unsourced dowry claim, no invitation help |

## Phase 2 — gap analysis
Table stakes: sample wording in English; a Buddhist opening; Jai Bhim variant. Gaps: no card structure; no wording by host; no exact sutta quotation with reference; no note that digital templates add Ganesh by default; no template comparison; no legal note. Fan-out: what to write at top; Jai Bhim on card; Buddhist verse for card; who hosts; avoid Hindu symbols; Marathi/Pali lines; RSVP; printing; legal validity.
Angle: see batchMeta.angle.

## Phase 3 — sources (all fetched 1 January 2027)
1. Menšíková T (2023), Journal of Global Buddhism (DOAJ, double anonymous peer review) — full PDF read. Fieldwork Mumbai + rural Maharashtra autumn 2017; 5 narrative interviews + 2 group interviews. Used: photo of Ambedkar beside Buddha at home; 22 vows included refusing to worship Hindu deities. Not about weddings — used only for the opening-line section.
2. SuttaCentral DN 31 (Sujato) — dn31:30.1–30.2 quoted exactly (via the bilara API JSON for the same page).
3. SuttaCentral Snp 2.4 Mangala Sutta (Sujato) — snp2.4:6.1–6.2 Pali + English quoted exactly.
Dropped: indiacode.gov.in Hindu Marriage Act page (JavaScript-gated for plain fetch) — Act named without quoting, not linked. kp1 (Namo tassa) avoided: already used by sibling buddhist-wedding-invitation-video-maker-online-free.
findpapers "religious minority marriage rituals India" returned nothing on Buddhist Indian weddings; "Ambedkarite Buddhist marriage ceremony Maharashtra" surfaced the JGB paper (used) and Religio 2025 (same author; not in DOAJ).
Wikidata QIDs verified via wbgetentities: Q748, Q1192278, Q231690, Q3358757, Q5766344.

## Template facts (wedding-template-spec.md)
Premium: 5 functions, 20 photos, Hindi ≤700, ornament Ganesha/Lotus/Rings/None, neutral note without Ganesha, no download. Elegant: 5 functions, 12 photos, English ≤900, Hindi ≤700, Shri Ganesh off by default (window then shows "॥ शुभ विवाह ॥"). Pampas & Peony: 8 functions, 40 photos, English 1500/Hindi 700, Shri Ganesh switchable, no live download. Reception: 4 parts, gallery 24, English 1,200/Hindi 700, no religious elements, 1080×1350 PNG. RSVP email + dashboard/CSV, no WhatsApp; ?to= one at a time.

## Audit notes
No regional-language lines of my own (only the spec's "॥ शुभ विवाह ॥" and SuttaCentral Pali) — no native-speaker review needed beyond that; recorded. Sample date Sunday 21 February 2027 (weekday computed).

## Phase 8 review (1 January 2027)
Re-verified DN 31 30.1-30.2 and Snp 2.4 6.1-6.4 via the SuttaCentral bilara API, and the JGB full text. Cut 90.9% (forced) and a "most cards are read on phones" claim that contradicted 48.3%; renamed H2/H3s/FAQ that duplicated b6/b7/b8 posts; softened the 22-vows FAQ.
