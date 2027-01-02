# Research brief — wedding card rate list (row 1, writer A)

## Phase 0 — first-party data
facts.md (above the manual marker, measured 2026-09-24) has no wedding, printing or card-cost figure. Used: 48.3% of shared pages opened on a phone (all pages, said so). Not used: 38.5% password, 90.9% published, 11.1 average views (none answers a printing-cost reader). factsUsed = 1 → accepted structural fail.

## Phase 1 — SERP (WebSearch "wedding card rate list India", US index served, 1 Jan 2027)
| # | Result | Type |
|---|---|---|
| 1–3, 5, 7, 8 | m.indiamart.com category listings (wedding cards, invites, customised, luxury, box, party) | marketplace |
| 4, 6, 9 | wedmegood.com vendor directory (filters) | portal (banned) |
| 10 | vishakhacollections.com How Much Do Wedding Cards Cost in India | seller blog |
| below 10 | vishakhacollections.com Shadi Card Design Price Guide; livechennai.com Wedding Cards Price in Chennai | seller blog; local directory |

Top 5 read in full (ctx_fetch_and_index): IndiaMART wedding cards; WedMeGood Delhi NCR; Vishakha cost breakdown; Vishakha price guide; LiveChennai table.
- IndiaMART: product tiles, per-piece prices, GSM/inserts, ratings. Ranks on marketplace authority + exact "price" intent. No guidance, no date.
- WedMeGood: 540 vendor cards, "starting price per card" bands, minimum orders, many "on request". Ranks on portal authority. Filter duplicates fill 3 slots.
- Vishakha (cost): H2s "What decides the cost", then price bands each linking to its own collections. Cost drivers list is the one useful element (table stake). Seller content.
- Vishakha (price guide): overlapping bands that differ from the same seller's other post; "printed cards preferred for close relatives".
- LiveChennai: one undated table of price ranges by community; no method, no source.

Table stakes: cost drivers (paper, printing, inserts, finishes, quantity). Errors/gaps: inconsistent, undated ranges; no per-card vs per-100 explanation; no minimum-order/setup logic; no GST/proof/delivery lines; all size the order by guest not household; nothing on which guests need paper vs a link.

## Phase 2 — gap and angle
Angle: the only page that decodes any printer's rate list (7 itemised lines, offset setup cost, household worksheet) without quoting a seller's prices. Fan-out: what does a rate list include; how many cards for N guests; why small orders cost more; does price include GST; how to compare shops; print vs link. Original element: household worksheet + print/link split table.

## Phase 3 — sources
- ICTACT J. Management Studies 11(3) 2025, Brindha & Mariappan, Sivakasi wedding-card stores, 150 respondents, convenience sampling — ABSTRACT ONLY; DOAJ-listed, double anonymous peer review (DOAJ API). Sister batches b4/b10 used it for other points.
- Wikipedia Offset printing (plates + setup cost; small jobs go digital) and Grammage (gsm) — entity use.
- Tried and failed (1 Jan 2027): India Post tariff pages (HTTP 503), indiacode.gov.in Consumer Protection Act 2019 (TLS error on www; script shell on bare host), consumeraffairs.nic.in (timeout), GST Council / PIB 56th-meeting rate PDFs (not text-extractable) → no postage or GST rate stated. Karawang digital-invitation paper and Kakhkharov & Ahunov (Uzbekistan) rejected: already used by sister batches for the same point.
- Rejected: all vendor/printer ₹ figures (BRIEF lesson 16d).

## Notes
Worked example (Ambala, 620 names → 188 households → ~207 cards → 105 printed) is illustrative arithmetic, labelled. No price/"free" wording about SubhSandesh. Template facts from wedding-template-spec.md entries for /wedding-invitation, /wedding-invitation-premium, /royal-wedding-invitation, /reception, /shaadi-card.

## Phase 8 review (2 January 2027)
- Removed both Wikipedia links (Offset printing, Grammage) and the offset-setup section/FAQ: the per-piece sibling (row 10) owns the setup-cost point. Removed the "Print, link or both" table (same row design as wedding-card-price-india) and replaced it with a five-line quote worksheet.
- Added: Virudhunagar district official profile (virudhunagar.nic.in/about-district/, exact quote on Sivakasi printing) and Consumer Protection Act, 2019 s.2(47)(vii)/(viii) from India Code (handle 123456789/496115, text bitstream via DSpace API). ICTACT Sivakasi paper kept, abstract only (no full-text link reachable).
- Tried and failed: iso.org (403 to a plain script fetch, no UA set), CBIC GST rate page (JS-rendered, no rates in HTML) — no GST rate stated. Bangladeshi card paper PDF is in legacy Bengali font encoding (unreadable).
- Fixed false claim "PNG on just two templates" (palace-door, christian-wedding(-2), court-marriage also have PNG) → "of the five linked here".
