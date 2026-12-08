# Research brief: happy-chocolate-day-2027

Row 7 · keyword / anchor: `happy chocolate day 2027` · language: en · phenomenon: small everyday positive gestures and relationship satisfaction · written 2026-12-08

## Phase 0: first-party data

facts.md has no Chocolate Day or Valentine data. Four platform-wide facts bear on a working-day plan:

| Fact (verbatim in factsUsed) | Use in post |
|---|---|
| 48.3% of shared pages opened on a phone (27,725 of 57,456), 2026-09-24 | First 150 words, templates section: whatever you send is read between tasks on a phone |
| Median first-save to last-edit gap 2.5 h (apology dashboard, n=1,396), 2026-09-24 | First 150 words: why the plan starts Monday night |
| Raksha Bandhan 2026 lead time (n = 89): 49.4% built on the day, median 0 days, 2026-09-09 | H3 1, labelled as the nearest occasion analogue, with a small-sample warning |
| 38.5% of creators password-protect (2,000 of 5,199), 2026-09-24 | Templates section: the link may be opened on an office monitor |

Gate: 4 facts, 2 in the first 150 words. Passed. There is no first-party column in the table (see audit).

## Phase 1: SERP

**What we searched:** 1 WebSearch, `happy chocolate day 2027`, on 8 Dec 2026. The tool is US-only, and its top 10 were all off-intent:

- awarenessdays ×5 (World Chocolate Day 2018–2024 and International Chocolate Day)
- twinkl ×3 (World Chocolate Day USA and South Africa)
- whitakerschocolates ×2

The India-intent pages sat lower in the list: nationaltoday #12/#14 and calendarr India #15.

**Fallbacks that failed:**

- `scripts/serp-ddg.mjs --region in-en` parsed no results.
- `ctx_fetch_and_index` on html.duckduckgo.com (kl=in-en) returned a bot challenge.
- Bing cc=IN returned unrelated spam.

**What we analysed:** the 2 India-intent pages from the WebSearch list, plus ranking_urls inherited from `content/keywords/2026-10-21-valentine-week/keyword-inventory.csv` for "happy chocolate day" (gl=in) and "happy chocolate day wishes". This is not a measured gl=in top 5. All five pages were fetched and read in full in the sandbox.

| # | Page | Words | Structure | Answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | nationaltoday.com/chocolate-day | ~1,870 | Date H1; deals placeholder; social tips; brand list; "hero" Milton Hershey; history; timeline; FAQ; 5 facts | Date in H1 and first line | Exact date, calendar-site authority, "updated Jun 2026" freshness | No working-day plan, no melting or delivery advice, no sources, US-centred brand story, generic history |
| 2 | calendarr.com/india/chocolate-day | ~670 | Date box, 3 generic paragraphs, list of other chocolate days, countdown | First line | India URL, date up top | Thin; no plan, no sources |
| 3 | lovlio.in/blog/valentine-week-2027-days-dates | ~2,550 page | One H2 per Valentine Week day, a "When is X 2027?" H3 each, FAQ; Chocolate Day ≈150 words | First sentence of section | 2027 dates for all 8 days, clean structure | One sentence on an office surprise; no hours, no melt, no weekend fallback, no sources. Also a digital-page competitor |
| 4 | thursd.com Valentine Week 2027 | ~5,600 page | Florist trade feature with weekday H3s and India interviews | Weekdays in H3s | Depth, correct weekdays, original interviews | Written for florists (brown roses next to chocolate); nothing for couples |
| 5 | fnp.com/quotes/chocolate-day | ~1,430 | Quote list with copy buttons, gift upsell | No date | Retailer authority, exact phrase | No date, copyrighted modern quotes (John Green, Cassandra Clare, Dave Barry), no plan |

Tone across the five: third person, upbeat, generic. None has a byline-led point of view except thursd.

## Phase 2: gaps

**Table stakes**, all included in the post:

- The 2027 date and weekday stated up front
- The Valentine Week sequence
- That the day has no fixed origin
- Gift ideas
- A FAQ

**Gaps among the five pages read on 8 Dec 2026:**

- 0 give an hour-by-hour plan for a weekday.
- 0 mention melting or office-delivery rules.
- 0 give a fallback for 13–14 February.
- 0 cite research.
- 1 (lovlio) mentions an office surprise, in one sentence.
- 2 (nationaltoday, calendarr) spend most of their words on generic cocoa and brand history.

**Fan-out sub-queries, and where each is answered:**

| Sub-query | Answered in |
|---|---|
| When is it / is it a holiday | H2 1 and FAQ |
| What time to send a message | H3 2 |
| Can I send chocolate to the office / will it melt | H3 3, table, FAQ |
| What if we can't meet | Weekend H2 |
| How much to spend | Prices in H3s and FAQ |
| Same as World Chocolate Day? | H2 1 and FAQ |
| What comes next | FAQ |

**Angle:** this post wins by being the only analysed page that treats 9 February 2027 as a working Tuesday. It gives an hourly plan with a melt limit for office delivery, a weekend fallback, two couple studies and SubhSandesh's phone-open and edit-gap numbers.

## Phase 3: sources (all fetched; europepmc links are cap-exempt)

| Source | What it says (verified) | Read | Publisher check |
|---|---|---|---|
| Ryjova et al., J Fam Psychol, epub 2024-01-22, PMC10963157 | 106 dating couples, about 50% of one typical day audio-recorded. Warmth and playfulness → lower odds of dissolution; withdrawal → higher. 22 couples (21.8%) broke up by T2 (~1 year). Own playfulness unexpectedly → lower T2 satisfaction. About 195 recorded minutes of interaction per couple. | Full text (PMC author manuscript) | APA; not banned |
| Jiang, Chiu, Liu, J Happiness Stud, epub 2021-04-18, PMC8053415 | 14-day diary, 54 married couples in Hong Kong during COVID-19. More perceived daily positive support → more gratitude → less stress. Actor effect only. | Abstract and discussion | Springer; not banned |
| Huh, PLOS One 2025, PMC12221085 | N = 260, 15 imagined text conversations with friends. Emoji replies were perceived as more responsive, and responsiveness predicted closeness and satisfaction. | Abstract, introduction, limitations | PLOS; jcheck: PLoS One in 1 sibling post |
| Nunes et al., J Chem Educ, 2026-04-15, PMC13173523 | Tempered chocolate showed a melting plateau near 34 °C, matching cocoa butter Form V; untempered chocolate had no clear melting point. | Full text | ACS; jcheck ok (0 posts) |

**Dates and disambiguation:**

- Weekdays were computed in JS: 9 Feb 2027 is a Tuesday, 13 Feb a Saturday, 14 Feb a Sunday, and 9 Feb 2027 is 63 days after 8 Dec 2026.
- World Chocolate Day (7 July) was checked with the Wikipedia REST summary (Q4127399). It is not linked: the URL hit its 2-post cap in this batch.

**Search terms tried:**

- findpapers: "small everyday positive behaviors relationship satisfaction daily diary couples", "everyday kindness gestures romantic partners well-being", "gratitude expression romantic relationship daily", "unexpected gift partner thoughtfulness appreciation"
- Europe PMC REST: gratitude/affection/kindness × daily × romantic; "bids for connection"; "affectionate touch" couples daily; capitalization; TITLE:everyday couples

**Rejected:**

- Algoe-lab SPPS/PSPB papers and J Soc Pers Relat (SAGE, banned)
- Implementation-intention gratitude paper (Sci Rep, full in this batch)
- Older-couples physical intimacy (J Gerontol B; off-audience)
- Hugs and cortisol (IJERPH; students, not couples)
- Food Sci Nutr cocoa butter paper (less direct than J Chem Educ)

## Overlap

- **when-is-chocolate-day-2027** shares 10/10 of the WebSearch top-10 URLs: same off-intent US set.
- **chocolate-day-2027** (hub) and **when-is-chocolate-day-2027** each carry a short working-Tuesday section. No shared lines.
- **Prior Valentine posts:** none read as a weekday Chocolate Day plan. Their H2s were checked: valentines-day-2027-day-of-the-week is about a Sunday Valentine's Day.
