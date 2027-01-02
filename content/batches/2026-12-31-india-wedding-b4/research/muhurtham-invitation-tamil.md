# Research brief — muhurtham invitation in tamil (row 31, writer G)

## Phase 0 — first-party data
facts.md read (not regenerated). Relevant: 48.3% phone views (used in para 2), 38.5% password (used in template section). 90.9% publish rate and 11.1 average views do not answer anything about a muhurtham line, so not forced. No wedding-specific figure exists (BRIEF §C) → structural fail recorded.

## Phase 1 — SERP (WebSearch, US index served; India not selectable; 2026-12-31)
| # | URL | Type | Notes |
|---|---|---|---|
| 1 | party.alibaba.com/asset/tamil-wedding-invitation | marketplace | off-intent |
| 2 | weddingwire.in Tamil wedding dates 2026 | wedding portal (banned to cite) | read |
| 3–4 | thesouthfirst.com wedding cards evolved in a Tamil community | news | HTTP 403, not read |
| 5 | pikaaso.com video 265091 | invitation maker | read |
| 6 | desievite.com Tamil pre-wedding rituals | invitation maker blog | read |
| 7 | weddingwire.in calendar 2022 | portal | stale |
| 8 | pikaaso.com video 278086 | maker | skipped (duplicate format) |
| 9 | folklore.usc.edu Panda Kaal Muhurtham | student folklore archive | TLS failure, not read |
| 10 | weddingwire.in calendar 2023; bookeventz Panda Kaal + traditional rituals | portal / venue portal | bookeventz read |

### Top 5 read
| Page | Length / structure | Direct answer | Why it ranks | Errors / gaps |
|---|---|---|---|---|
| weddingwire 2026 dates | ~2,000 words, month H2s, bullet dates | none; intro filler | domain authority, freshness for 2026 | stale on 31 Dec 2026; "14 November, Monday" inside December list; no times; no caveat that priests and regions differ; no invitation guidance |
| desievite rituals | ~700 words, bold ritual glosses | none | old page, exact-ish terms | undated, typos, no card wording, no muhurtham line advice, no sources |
| bookeventz Panda Kaal | ~900 words, Q-shaped H2s | buried | format match for "panda kaal muhurtham" | contradicts itself on timing (three days / one day before); no invitation advice; venue upsell |
| pikaaso video page | auto-generated scene text | n/a | long-tail match | describes one template; 2026 dates; no guidance |
| bookeventz traditional rituals | ritual list | buried | breadth | generic, no muhurtham-line guidance |

Table stakes: explain muhurtham / Panda Kaal Muhurtham, give dates, mention Tamil card design. Gaps: what the line must contain; why windows differ; time-zone conversion for relatives abroad; sourced 2027 dates with caveats; ready lines by voice.

Fan-out sub-queries → H2s: what does muhurtham mean; what to write in the muhurtham line; how to write the time; panda kaal vs muhurtham; 2027 dates; ready lines; digital invitation; when digital is wrong.

Angle: see batchMeta.angle.

## Phase 3 — sources (all fetched)
1. Tamil Lexicon, முகூர்த்தம், p. 3232 (DSAL, cap-exempt) — five senses incl. 1½-hour division, auspicious time, marriage; mukūrttam-vai-ttal. Same URL used once before in this batch (tamil-brahmin-wedding-invitation-online) for a different point; now 2 posts (cap 2).
2. Monier-Williams p. 825 (sanskrit-lexicon.uni-koeln.de, exempt) — muhūrta = 30th part of a day, 48 minutes.
3. Sedlmeier, Rangaiah, Weber & Winkler 2020, Integr Psychol Behav Sci, PMC7260275 (open access, full text read) — 78 Indian vs 76 German students; only Indian time associations included worship and 'auspicious'. Sample is Karnataka/Puducherry, stated in the post. Peer-reviewed OA item.
4. Drik Panchang 2027 marriage dates, Chennai geoname 1264527 — 96 days; monthly counts; first dates with windows; weekdays verified by script (0 mismatches). Panchang domain: first use in this batch.
Searches tried for the phenomenon (findpapers + DOAJ + Europe PMC + Crossref): "Tamil wedding rituals kinship invitation customs", "auspicious wedding dates astrology marriage timing India", "muhurtham Tamil", "Hindu marriage muhurta auspicious time", "horoscope marriage India", "Hindu calendar auspicious". Rejected: JAAR 2021 "Bringing the Dead Home" (paywalled), JRAI 2021 tree-wedding paper (Wiley 403), Amulets and Cord Blood (Taylor & Francis, banned), Sangam marriage (IJOT 2023; Tamil text font-encoded, unverifiable for this point).

Time-zone table computed with Node Intl (IANA tz) for 2027-01-15 06:35–08:00 +05:30.

## Templates (wedding-template-spec.md)
Tamil Kalyanam: quick-add Muhurtham, Panda Kaal Muhurtham, Nalangu…; main function detected from Muhurtham/Thali/Kalyanam/Thirumanam, not Panda Kaal; livestream opens 30 min before main function until 2 h after; Tamil headings toggle; creator text as typed; Tamil box ≤700. Lotus: English + Hindi only, no Muhurtham preset, muhurat line 60. Premium: 5 functions, muhurat field. Reception: 4 events, PNG 1080×1350. No PDF anywhere; RSVP email + dashboard/CSV; ?to= links one at a time.

## Overlap
Sibling H2s/FAQs on disk checked (kalyana-pathirikai-eluthuvathu-eppadi has "How do you write the muhurtham date and time?" — this post adds time windows, seating line and a time-zone table it lacks). ngram.mjs: remaining 8-gram overlaps are template names only.

## Phase 8 review (2026-12-31, reviewer G)
Re-fetched Drik Chennai 2027 (96 days, monthly counts, first five dates/windows match; not in this keyword top 10), Sedlmeier PMC7260275 (78 Indian: 27 Karnatak + 51 Bangalore/Pondicherry; 76 German) and both dictionaries. Time-zone table re-computed: correct. Sedlmeier lead softened to a small-sample claim; livestream timing aligned to spec; PNG FAQ scoped; 5 H2/FAQ lines renamed (exact duplicate FAQ with muhurtham-invitation-wording).
