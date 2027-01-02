# Research brief — hindu-muslim-wedding-card (row 42, writer I)

Keyword: **hindu muslim wedding card** · intent: ideas · written 1 January 2027

## Phase 1 — SERP (WebSearch, US index served; "India" added; 2027-01-01)

| # | Result | Type |
|---|---|---|
| 1 | deccanherald.com — Muslim family prints special cards for Hindu invitees | PTI news, 5 May 2018 |
| 2 | tribuneindia.com — Muslim man gets pics of Hindu gods printed on wedding card | news, 28 Feb 2020 (Meerut) |
| 3 | business-standard.com — same PTI story | syndicated |
| 4 | nationalheraldindia.com (amp) — same PTI story | syndicated |
| 5 | zeenews.india.com — UP family prints card with Hindu deities | 404 on fetch |
| 6 | nationalheraldindia.com — same PTI story | syndicated |
| 7 | deccanherald.com amp duplicate | syndicated |
| 8 | nationalheraldindia.com — Meerut story | news |
| 9 | oneindia.com — same PTI story | syndicated |
| 10 | outlookindia.com — UP family prints cards with Ram, Sita | news |

### Top 5 read in full

| Page | Length / structure | Direct answer | Why it ranks | Errors and gaps |
|---|---|---|---|---|
| Deccan Herald (PTI, 2018) | ~400 words, news | n/a | exact phrase match, authority | news only; a Muslim family with Hindu guests, no guidance |
| Tribune (2020) | ~350 words | n/a | authority | news only |
| Business Standard (PTI) | ~400 words | n/a | authority | verbatim duplicate |
| National Herald (PTI) | ~400 words | n/a | authority | verbatim duplicate; syndicated versions and search summaries give different card counts |
| NewsBytes (13 Nov 2026; read in place of Zee's 404) | ~250 words | n/a | freshness | Saharanpur cards with Hindu names for Muslim grooms; news only |

**Table stakes:** two versions of a card for two faith audiences; Hindu and Islamic symbols.
**Gaps:** every result is news; none covers an interfaith couple, opening-line choices, the Special Marriage Act timeline, privacy, sharing, languages or format choice.
**Fan-out sub-queries (H2s):** what makes it different; which opening line; ideas by effort; Special Marriage Act timeline; two versions vs blended vs neutral; which template; privacy; limits.

## Phase 2 — Angle

Wins by being the only result that helps a family actually make a Hindu Muslim wedding card: three agreed opening options, 10 original ideas by effort, the Special Marriage Act's 30-day rule quoted from India Code as the thing that fixes the date, Pew's 99% same-religion figure as context, and a plain statement that no single SubhSandesh page shows Hindi and Urdu together.

## Phase 3 — Sources (all fetched; none in the top 10)

1. **Pew Research Center (2021), Religion in India, ch. 3 "Religious segregation"**: 29,999 adults, 17 Nov 2019–23 Mar 2020, 17 languages; 99% of married people say their spouse shares their religion (Hindus 99%, Muslims 98%); 67% say it is very important to stop women marrying into another religion, 65% men. (Pew's main report URL is used in b6 for prayer and scripture figures; this post links chapter 3 and makes a different point.)
2. **Special Marriage Act, 1954, s.5 and s.7**: India Code handles 524763 and 524765 (Legislative Department, central text), read through the India Code DSpace REST API because the HTML site is a JavaScript app; quoted verbatim. Date-stamped 1 January 2027, marked not legal advice.
3. **Zargar, N. A. (2026). Interfaith Marriages in India. *IJISH* 9(1): 45–56**: journal DOAJ-listed, single anonymous peer review (checked, lesson 16f); full PDF read. Points used: no reliable national database of interfaith marriages; some couples convert for family approval while others keep their identity.

Considered and not used: Frøystad (2021), *Religions* (MDPI) on "love jihad" discourse, read but judged off-tone for a card-design post; SAGE Open and T&F hits (banned).

## First-party facts (verbatim, above the marker)
48.3% phone views (all page types) · 11.1 average views (all-template average) · 38.5% password use.

## Template facts (wedding-template-spec.md)
Nikah: English + Urdu only, Bismillah switchable, presets Mangni → Walima, forwarded link drops ?to=. Mughal Garden: Hindu-style art, Hindi, Shri Ganesh switchable, presets Roka → Reception. Premium: ornament Ganesha/Lotus/Rings/None, neutral note without Ganesha, 5 functions, Nikah preset matches by name. Reception: no religious elements, 4 parts, PNG 1080×1350, keeps ?to= when forwarded. Floral: Shri Ganesh line. No template shows Hindi and Urdu together; no PDF on any.

## Checks
capcheck clean; jcheck no journal at 3+; verify-batch no problem for this slug; ngram: 1 run left (the Nikah template's full name, exempt). The one Hindustani line is original and has had no native-speaker review.

## Phase 8 review (2027-01-01)
- SMA s.5 and s.7(2) re-read via India Code API (server/api/pid/find) — quotes exact. Pew figures re-checked: 29,999 adults and 17 Nov 2019–23 Mar 2020 on the report overview page; 99%, 67%, 65% on the segregation chapter; survey now named in the opening ("spouse shares their religion", Pew's wording).
- Zargar 2026 full text re-read: database point is from the method section, conversion point from the literature review; post now says so.
- Three H2s and one FAQ renamed for cross-batch overlap; b6 hindu-christian-wedding-card H2s checked, different angle.
