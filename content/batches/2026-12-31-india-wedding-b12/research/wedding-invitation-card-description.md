# Research brief — wedding-invitation-card-description (b12 row 48, writer J)

Keyword: wedding invitation card description · intent: create · date: 2 January 2027

## Phase 0
facts.md has no measurement of invitation text (length, language, tone). No first-party figure is forced into the post (accepted fail). The character limits in the post are template facts, not measurements.

## Phase 1 — SERP (WebSearch "wedding invitation card description India", US index)
| # | Page | Notes |
|---|---|---|
| 1 | Wikipedia "Indian wedding card" (redirects to "Indian wedding invitations") | symbols (Ganesh, kalash, swastika), history, cards by religion; multiple-issues banner |
| 2 | paperlesspost.com wording blog | US e-invite maker (banned); wording by event |
| 3 | wikiwand | mirror of #1 |
| 4 | blog.indianweddingcard.com (16 Aug 2019) | printer (banned); claims every Indian invite starts with a religious quote — untrue for couple-hosted/interfaith cards |
| 5 | urbancompany.com wording guide (29 Jun 2018) | 10 decisions + 17 examples; dated, no sources, no length guidance |
| 6, 9 | paperlesspost listings | product pages |
| 7, 8 | urbancompany duplicates | — |
| 10 | weddingwire.in wording for friends | banned portal |

## Phase 2 — gaps
Table stakes kept: the parts of the description and sample wording by tone. Gaps filled:
- working length per format (printed insert / WhatsApp image / link page)
- real character limits per design (Classic 900/700, Shaadi Card 1,500/800, Reception 1,200/700, Premium Hindi 700)
- date and time rule for relatives abroad (weekday + date in words + IST; no numeric date)
- typeface evidence
- keeping the printed card and the link text identical
- which designs allow edits after publishing (Classic, Premium and Royal only; others marked as not confirmed)

Siblings checked for distinct angles:
- included-wedding-invitation (row 50) will take the inserts and enclosures angle
- plantable covers paper
- when-send covers timing
- punjabi covers ceremonies

## Phase 3 — sources (none in the top 10; capcheck shows nothing over cap)
- Vecino et al. 2022, PeerJ Computer Science (europepmc PMC9680897). Full text read. Spain, outside India. 246 volunteers; serif vs sans-serif made no difference to reading speed. Not cited in b1–b12 before.
- Nedeljković, Jovančić & Pušnik 2020, Journal of Eye Movement Research (PMC7963459; MDPI-hosted page read, published by Bern Open Publishing in 2020). Abstract, methods and discussion read. Slovenia, outside India. 84 participants; familiarity with a typeface affects reading speed. Not cited before.
- Wikipedia: Indian Standard Time, for disambiguation only.

Rejected:
- Amjad & Riaz 2020: used in 3 posts and not DOAJ-listed.
- Bangladeshi card study (dufssjournal): used in b1 and b11, same host-naming point.
- Iran JLTR and Jordan CCSE card studies: doubtful publishers.
- WhatsApp HD FAQ: page rendered empty, so dropped.
- ISO 8601 page: returned 403, so dropped.
- Firecrawl not used.

QIDs verified with wbgetentities: Wedding invitation Q1192278, Typeface Q17451, Indian Standard Time Q604055.

## Sample data (grepped across b1–b12, all unused)
- Couple: Dhruvika & Revant
- Parents: Smt. Nirupama & Shri Satbir Sangwan; Smt. Rajbala & Shri Pawan Kadian
- City: Kaithal, Haryana
- Venue: "Saanjh Vatika" (placeholder)
- Dates: Wednesday 19 January 2028 and Monday 31 January 2028 (weekdays computed with Python)
- Bilingual phrase: "Shubh Vivah" / शुभ विवाह only. No native-speaker review.

## Checks
- verify-batch: only "factsUsed has 0".
- ngram: only template-name runs remain.
- Audit 46/4: first-party facts, first-party table column, 2–4 internal links (owner rule), swap test (typeface studies are general).
