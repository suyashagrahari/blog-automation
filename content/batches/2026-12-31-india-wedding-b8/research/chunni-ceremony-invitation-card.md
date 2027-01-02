# Research brief — chunni ceremony invitation card (row 26, writer F)

## Phase 0 — first-party data
facts.md read (not regenerated). No wedding- or chunni-specific measurement exists. Used, with "all page types" framing: 48.3% phone views; 38.5% password use; 11.1 average views per page (all measured 2026-09-24).

## Phase 1 — SERP (WebSearch, 1 January 2027, US index served; India index not selectable)
| # | URL | Type |
|---|---|---|
| 1 | paperlesspost.com/blog/indian-wedding-invitation-wording | US stationery blog, 18 Jan 2024 |
| 2 | perniaspopupshop.com/wedding-encyclopedia/punjab/chunni-ceremony | apparel retailer explainer |
| 3 | wikipedia.com/wiki/Indian_wedding_card | redirect to "Indian wedding invitations" |
| 4 | zazzle.com.au haldi invitation | product |
| 5 | paperlesspost.com/cards/category/indian-wedding-invitations | product listing |
| 6 | zazzle.com.au haldi pre-wedding | product |
| 7 | zazzle.ca sangeet/mehndi | product |
| 8 | azafashions.com chunni ceremony 2026 (amp) | apparel retailer blog |
| 9 | azafashions.com same | duplicate |
| 10 | zazzle.com.au haldi floral | product |

### Top 5 read
| Page | Words | Structure / where answer sits | Why it ranks | Errors and gaps |
|---|---|---|---|---|
| Paperless Post | ~2,100 | H2s by function (Sangeet, Mehndi, reception); answer mid-page | domain authority, format match "invitation wording" | no chunni at all; Hindu-only schedule; "12:15am — Dwar Pooja" typo; tells Kolkata guests to take "Grab" (not operating in India); US RSVP habits |
| Pernia's Pop-Up Shop | ~900 of content | H1 blocks: ceremony, significance, fashion, jewellery | exact-match "chunni ceremony", retailer authority | no invitation guidance; title year-stamped "2027"; outfit upsell; no Sikh vs Hindu Punjabi nuance |
| Wikipedia Indian wedding invitations | ~960 | Features, symbols | Wikipedia authority | tagged for missing citations; nothing on pre-wedding function cards |
| Zazzle haldi product | ~290 | product specs | marketplace authority | no chunni design, no wording |
| Aza Fashions | — | — | exact-match title | HTTP 403 to a plain fetch; not read, not worked around |

## Phase 2 — gap analysis
- Table stakes: what the chunni is; who brings the chunni; card basics (names, date, venue, RSVP).
- Gap: nobody writes chunni wording; nobody says who signs the card; no send-by timing; no format comparison; no Punjabi lines with meanings; no honest limits of links.
- Fan-out: who sends it; what to write; Punjabi wording; printed vs WhatsApp; when to send; one invite for chunni + wedding; PDF/print.
- Angle: see batchMeta.angle.

## Phase 3 — sources (fetched)
1. V&A IS.476-1883 (collections.vam.ac.uk/item/O453743/) — phulkari, probably head covering, Amritsar c.1881–82; "made ... especially for ceremonial wear at weddings and festivals". Domain now at cap 3.
2. Lemeshkina, Vostok (Oriens) 2024 no. 3, pp. 197–209 (vostokoriens.jes.su) — RAS journal, peer-reviewed, Russian full text free online, NOT in DOAJ. Faridabad fieldwork Dec 2016: chunni richly decorated, may be passed down generations; printed cards carry couple's names, date and invitees' names; abstract: news of takhts banning lehengas or purchase of invitation cards.
3. Wikipedia "Punjabi wedding traditions" — entity link only.
Dropped: JASS 2024 Punjabi wedding-songs paper (sibling sikh-wedding-invitation-songs already makes the same point); SGPC Rehat Maryada PDF (URL at cap 2); India Code (TLS failure to plain fetch); Aza (403).
Searches tried (Europe PMC, Crossref, DOAJ): religious minority marriage rituals India; Sikh wedding Anand Karaj; Punjabi wedding rituals/songs; phulkari; dupatta veil Punjab — no DOAJ/EPMC on-topic paper.

## Dates checked (script)
Sunday 7 February 2027; send window 24–28 January 2027; reminder Friday 5 February 2027; reply-by 31 January 2027 (Sunday).

## Phase 8 review (2027-01-01)
- Forced facts: cut 38.5% password and 11.1 views/page; kept 48.3% phone views (labelled all page types) for the phone-first layout advice. factsUsed < 3 is an accepted fail.
- Vostok (Oriens) 2024, Lemeshkina, removed: the same paper (DOI 10.31696/S086919080031128-7) is cited by gurudwara-wedding-rituals (journal URL) and anand-karaj-explanation-card (doi.org URL), which capcheck does not pair; a third post would break the 2-post cap.
- Replaced by Myrvold K., "Wedding Ceremonies in Punjab", Journal of Punjab Studies 11:2 (2004), full-text PDF read via pdftotext: chunni among the groom's side's betrothal gifts; sahi-chithi letter proposing date and guest count; mangni direction varies by community. Also cited by jago-invitation-card-online-free for a different point (jago timing): URL now at cap 2. Not in DOAJ.
- Wikipedia "Punjabi wedding traditions" re-read: chunni chadana = groom's family gives the bride a chunni symbolising acceptance; "red" and "often after the Roka" were unsupported and removed.
- V&A O453743 re-read via API: quote exact.
- H2s/FAQs renamed to remove near-duplicates with navjote, shagun, timing and sister batches.
