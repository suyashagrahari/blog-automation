# Research brief — valentine-week-gift-for-each-day (PLAN row n=141)

- Target query (batchMeta.keyword): **valentine week gift for each day**
- anchorKeyword (PLAN.json): valentine week list of days — not measured separately (1-search budget spent on the target query).
- Lane: one gift per day of Valentine Week 2027 (Sun 7 – Sun 14 Feb) under one ₹/$ total; phenomenon = gift budgeting / mental accounting.
- Measured: 2026-12-02, 1 WebSearch (US results). Top 10 fetched by script inside ctx_execute (status, word count, headings, year mentions, ₹/$ mentions, "budget" mentions, "study/research" mentions). findingdulcinea.com returned 403 / a security-verification page (also via r.jina.ai) — judged from title and SERP snippet. thehansindia.com fetched directly (200), but r.jina.ai was rate-limited.

## Phase 1 — SERP, top 10 (2026-12-02)

| # | URL | Words (raw page) | Year printed | Direct answer position | Prices / budget | Sources | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|---|---|
| 1 | findingdulcinea.com/valentine-week-gift/ | not readable (403) | unknown | unknown | unknown | unknown | exact-match slug; site has 5 near-duplicate URLs in this top 18 | could not be read; 4 near-identical URLs from one small site suggests thin, templated pages |
| 2 | thehansindia.com — "Valentine's Week Gift Guide: 7 Days, 7 Ways" | ~1,380 | 2026 x12, 2027 x0 | after intro | 0 ₹, 0 $, 0 "budget" | none | news-domain authority, exact intent title | prints 2026, says "7 days" while listing 8, no costs, no total |
| 3 | findingdulcinea.com/unique-gifts-for-each-day-of-the-valentines-week/ | not readable (403) | unknown | unknown | unknown | unknown | exact-match title | as #1 |
| 4 | boldsky.com — "Valentine's Day Week List 2023: Gifts For Every Day" | ~1,930 | 2023 in title | H2 per day after intro | 0 ₹, 0 $ | none | exact intent, H2 per day | stale 2023 title; **Kiss Day placed on 12 Feb and Hug Day on 13 Feb (swapped)**; no costs |
| 5 | marriage.com — "The Seven Days of Valentine Week" | ~3,560 | none in title | list after 2 H2s | 0 ₹, 0 $, 0 "budget" | 3 refs (generic) | relationship-advice authority, list + "ideas for each day" H2 | ideas generic, no prices, no total, "seven days" title over an 8-item list |
| 6 | 1800flowers.com — "14 Days of Valentine's Gifts" | ~2,380 | — | — | 0 $ | none | retailer authority, US | US 14-day product catalogue, not the 7–14 Feb week; competitor |
| 7 | khaleejtimes.com kt-engage | ~1,310 | 2023/2026 | — | 0 | none | sponsored content on news domain | advertorial; no costs |
| 8 | findingdulcinea.com/celebrate-valentines-week-with-these-offbeat-gifts/ | not readable | — | — | — | — | — | as #1 |
| 9 | artpix3d.com — "Gifts for Your Friends on Each Day of Valentine Week 2020" | ~1,720 | 2020 | H2 per day | 1 $ mention | none | per-day H2 structure | 2020; friends not partners; product plugs |
| 10 | bombaysweetshop.com — "7 Days of Valentine Week Gifting Ideas" | ~1,650 | 2026 x5 | H2 per day | 2 ₹ mentions (own products) | none | brand blog, per-day H2 + FAQ | every day is the shop's own sweets; competitor (gift retailer) |

Others in the 18 links: interflora.in (flower per day; competitor), inkl (2023), myhubble.money, igp.com (competitor), marriage.com duplicate.

**Dated observation (2 Dec 2026):** of the 7 pages we could read, 0 print a total budget for the week, 0 use the word "budget", 0 cite a study, 0 print "2027"; 1 (boldsky) swaps Kiss and Hug Day. The SERP's AI summary mentioned "$170–340 for all seven gifts" from one guide; we could not find which page and did not use it.

**Weak in top 10:** 9 of 10 (4 unreadable near-duplicate findingdulcinea URLs, 3 printing a past year — boldsky 2023, artpix3d 2020, khaleejtimes 2023 — and 2 retailer catalogues). marriage.com is the only page of substance.

**Cannibalisation gate:** compared the 10 URLs with `batchMeta.serp` of every b1/b2/b3 blog on disk — no prior post shares more than 1 URL (gate threshold 4). Prior Valentine Week posts (b1 `valentine-week-list-2027`, `valentine-week`, `how-many-days-is-valentine-week`; b2 `valentine-week-for-married-couples`, `valentine-week-for-long-distance-couples`) were measured on date/meaning queries and returned calendar pages.

## Phase 2 — Gap

- Table stakes: all 8 days with dates; one gift idea per day; Valentine's Day as the finale.
- Gap: **no page sets a total or splits it across the days**; no ₹/$ split; no rule for which day gets the most; no plan for a missed day; no 2027 weekdays.
- Stale/wrong: 2023/2020 titles; "7 days" over 8-item lists; boldsky's swapped Kiss/Hug order.
- Fan-out: how much to spend in total; which day gets the biggest gift; one big vs many small gifts; what if I miss a day; how to avoid repetitive gifts; lean version; when to buy; dollars vs rupees.
- Angle: *Wins by being the only post that splits one dated ₹4,000 / $160 (and ₹1,500 / $60) budget across all 8 days of Valentine Week 2027 using replicated mental-accounting research, with SubhSandesh's 2.5-hour build median pricing the two no-spend days in time.*

### Prior-post reuse check
Gift ideas used by the five overlap posts and avoided here: single stem / dozen roses, florist delivery, build-a-bouquet for Rose Day, dinner out, their childhood chocolate bar, same bar on video, borrowed teddy / hoodie, dated promise on the fridge, voice-note promises, Capsule page for Promise Day, doorway hug, leaving kiss, kiss-mark note, Sunday breakfast, film sync. b2 married has a "what the week costs, four ways" table (plan × cost × time × evidence); this post's table compares **split rules** (share on 14 Feb, per-day amount, making time) instead. No shared sources with b1/b2 Valentine posts except Offenberg (JEP 2007), used once in b2 `last-minute-valentines-gifts-for-him` (cap 2 per URL in this batch; 0 in b3).

## Phase 3 — Sources (all fetched 2026-12-02)

| Source | What we use | Read |
|---|---|---|
| Li & Feldman, Royal Society Open Science, 17 Sep 2025, PMC12445221 (europepmc) | Problem 4A: two wins ($50 + $25) vs one $75 win, n=505: 35% two wins happier, 12% one win, 52% no difference (original 64/18/17). Problem 5A: same-day vs two-weeks-apart gains: 40% vs 35% (did not replicate; original 25/63). Problem 11 (Heath & Soll mental budgeting): mixed support — less willing to buy a theatre ticket after a related sports ticket than an unrelated dinner (d≈0.26–0.28). ~500 per problem, N=1,007 overall. | full text (Europe PMC XML) |
| Gladstone, Ruberton, Margolis & Lyubomirsky, BMC Psychology, 26 Feb 2024, PMC10897990 | 4 studies, N=2,920, incl. UK bank data: hedonic spending variety uniquely associated with well-being controlling for total hedonic spending; semipartial r=.12 for positive affect vs .13 for marriage; causal direction mixed; experiments: varied spending judged to contribute more to happiness. | full text |
| Haltman, Herziger, Donnelly & Reczek, Journal of Consumer Psychology, 5 Dec 2024, doi 10.1002/jcpy.1446 (CC BY) | Givers overestimate relationship harm of a late occasion gift; attenuated when care is signalled another way (e.g., effort). | **abstract only** (Wiley PDF 403) |
| Offenberg, Journal of Economic Perspectives 21(2), Spring 2007 | Resale data: gap between gift-card cost and recipient value is substantial, though perhaps smaller than for physical gifts. | **abstract only** (PDF 403) |

Searched and rejected: Frontiers (banned) papers on mental accounting, house-money meta-analysis and gift pricing; PLOS ONE / Behav Sci / Sci Rep peak-end papers (journals FULL); Psychology & Marketing 2024 "suspicion of large gift expenditures" (mar.21983 — already at cap 2 in prior batches); Kemp et al. 2008 peak-end (Springer challenge page, unreadable); UF EDIS spending plan (403). Search terms: "mental accounting", "gift giving", "peak-end", "gift recipients givers", "hedonic spending variety", "gift card mental accounting", "many small gifts versus one large gift".

Dates: computed 7 Feb 2027 = Sunday … 14 Feb 2027 = Sunday (calendar arithmetic, matches BRIEF and b1's timeanddate check); timeanddate.com is at its 3-post domain cap, so not cited.

## First-party facts (content/facts.md, verbatim in factsUsed)
- Median first-save-to-last-edit 2.5 h (apology dashboard, n=1,396) → time cost of the two page days.
- 48.3% of shared pages opened on a phone.
- Raksha Bandhan 2026 lead time (n=89, labelled analogue): 49.4% on the day, 27.0% day before.
No Valentine-specific usage data exists; none is implied.
