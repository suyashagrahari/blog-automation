# Research brief — kiss-day-2027 (writer A, 2026-12-19)

Keyword: `kiss day 2027` (anchor = same). Secondaries: happy kiss day 2027, happy kiss day, kiss day.
Phenomenon: romantic kissing across cultures.

## Phase 0 — first-party data
No Kiss Day / Valentine data in facts.md. Used (paraphrased in body):
- Raksha Bandhan 2026 lead time (n = 89) — disclosed in the intro as a different occasion and a small sample: 49.4% built on the day, 27.0% the day before.
- 48.4% of views on a touch device (platform-wide).
- 90.9% of started pages published and shared (platform-wide), in the templates section.

## Phase 1 — SERP
`node scripts/serp-ddg.mjs "kiss day 2027" --region in-en --n 10` worked on 19 Dec 2026 (DuckDuckGo India-English, not Google).

| # | URL | Structure / answer position | Why it ranks | What it misses |
|---|---|---|---|---|
| 1 | mymuse.in/blogs/guides/kiss-day | Date in an H2 + 8-row week table; ideas by relationship stage; priced product picks (₹325–₹699) | Fresh 2027 table, India-specific | Intimate-products retailer: picks are not family-safe; no research; consent only for "newly dating" |
| 2 | lovlio.in/blog/valentine-week-2027-days-dates | Week-wide page, 8-row table, H2 per day | Correct 2027 weekdays | Kiss Day is a short sub-section; pushes own template; no origin honesty, no consent, no 6 July split |
| 3 | blog.bluestone.com/when-is-kiss-day-… | Answer in line 1 (+ Hindi line), meaning/importance bullets, 5 FAQs, ~4 min | Direct answer, brand authority | No sources, no consent, unsupported "strengthens trust" claims, gift = jewellery |
| 4 | daysofobservance.com/kiss-day/ | Date up top; "no named founder"; hedged Vedic 1500 BC timeline, Bryant/Mahabharata, "650 million don't kiss" | Structured observance data | Repeats unsourced claims (hedged), no research read, no India/abroad, no consent |
| 5 | nationaltoday.com/kiss-day/ | US-framed listing, history/timeline/FAQ/how-to blocks | Domain authority | "Where: United States"; consent only for photos; no 6 July distinction; no sources |

Other top 10: daysoftheyear, cutiepage (wishes), nationaldates, holidaycalendar.io, awarenessdays (International Kissing Day — off-intent). Weak: 7 of 10.
Dated observation (19 Dec 2026, 5 pages read): none cites a peer-reviewed study, none has a cold-sore line, one (mymuse) tells new couples to ask first.

## Phase 2 — gap analysis
- Table stakes: date + weekday, week list, meaning, ideas, FAQs.
- Gaps closed: honest "no documented origin"; Kiss Day vs International Kissing Day (6 July 2027 = Tuesday) vs Valentine's Day table; cross-cultural research (46% of 168 cultures); NHS cold-sore rule; consent incl. children; family-safe plan for a Saturday; original lines; limits of a digital page.
- Angle: wins by being the only post that pairs the computed Saturday date with what the day is not and a 168-culture study, plus SubhSandesh lead-time and touch-device figures.

## Phase 3 — sources (all fetched)
1. Jankowiak, Volsche & Garcia 2015, American Anthropologist (Wiley), doi 10.1111/aman.12286 — Crossref abstract only (Wiley page 403/paywalled): n = 168 cultures (eHRAF, SCCS, ethnographer survey), romantic–sexual kiss present in 46%, correlates with social complexity.
2. Lameira 2024, Evolutionary Anthropology (Wiley OA, CC BY), PMC11624293 — full text via Europe PMC REST: cultural conventions on kissing for at least 4,500 years; "groomer's final kiss" hypothesis (a review/hypothesis, labelled as such).
3. NHS "Cold sores" (last reviewed 19 Feb 2024) — contagious from tingling to healed; don't kiss while you have one; neonatal herpes warning.
4. Wikipedia "International Kissing Day" (Q1189170) — 6 July, originated in UK; disambiguation only.
Searches: findpapers "romantic kiss cross-cultural", "romantic sexual kiss near human universal", "kissing evolution primates". Rejected: "A comparative approach to the evolution of kissing" (Evolution and Human Behavior = Elsevier, banned).

## Dates (Python datetime/zoneinfo, system tzdata)
Week 2027: Sun 7 Rose … Sat 13 Kiss, Sun 14 Valentine's. 19 Dec 2026 → 13 Feb 2027 = 56 days; → 14 Feb = 57; → 6 Jul 2027 = 199. Kiss Day 2026 Friday, 2029 Tuesday.

## Secondaries covered
- happy kiss day 2027 / happy kiss day: H2 "Happy Kiss Day lines you can send on 13 February" (5 original lines) + FAQ on wishing someone far away.
- kiss day: H2 "What Kiss Day is, and three things it is not".

## Overlap
Hug b1 twin `hug-day-2027` read for structure only (year-comparison table, hour-by-hour H3s); this post uses a three-observance table and a four-step Saturday plan. ngram.mjs: 0 shared 8-grams after two rewrite passes.


## Remediation (Phase 8, 2026-12-19)

Removed NHS cold-sore line/link (swap-test fail; nhs.uk at cap) and Lameira 2024 (PMC11624293 was in 3 posts; types-of-kisses-list owns the Roman-kiss point). Added USNO day-of-week check (2027-02-13 = Saturday, re-fetched). Jankowiak abstract re-read via Crossref; not in Europe PMC, Wiley 403, so doi.org link kept (domain at 3, not over). All dates recomputed in Python zoneinfo (tz 2026f). Cold-sore FAQ replaced with 'Why is Kiss Day on 13 February?'. Flag for kiss-day-images reviewer: same Jankowiak point; this post owns it. Secondaries: happy kiss day 2027 / happy kiss day (lines H2 + FAQ), kiss day (H1, 'What Kiss Day is' H2).
