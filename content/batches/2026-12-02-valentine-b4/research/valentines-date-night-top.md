# Research brief — valentines-date-night-top (PLAN row 173)

- Keyword (targeted and anchor): `valentines day date night top`
- Measured: 2026-12-02, WebSearch (US) x1. Top 5 read with ctx_fetch_and_index. theknot returned 403, and the r.jina.ai retry was denied by the permission classifier, so it was judged from its title only. Firecrawl not used.
- Language: English (all top 10 results are English).

## Phase 0: first-party data

facts.md (vintage 2026-09-24) holds no clothing, colour or Valentine's data. Three lines are used where they bear on the reader's question, none of them in the first 150 words (the gate fails honestly):
- 48.3% phone opens, used in the dress-code invitation section
- love-gf 17,093 views, 29.7% of page views, used in the "wrong call" section
- Raksha Bandhan 2026 lead time (79 finished pages; 55.7% built on the day, 86.1% within 24 h), labelled in the body as a different occasion with n = 89

## Phase 1: SERP

| Pos | URL | Covers | Why it ranks | Where it lags |
|---|---|---|---|---|
| 1 | aol.com (Good Housekeeping, 13 Feb 2026) | 55 activities | Hearst authority, freshest date, broad intent | Treats the query as date ideas. Only clothing advice is "dress up". No prices, weather or sources. Copy says "Valentine's Day 2026" |
| 2 | news.yahoo.com (Country Living) | 53 things to do | Hearst + Yahoo syndication | Only clothing advice is "be sure to dress up". No numbers or sources |
| 3 | aol.com/lifestyle (duplicate of #1) | n/a | Syndication duplicate | n/a |
| 4 | suitshop.com (7 Feb 2023) | Night-in/night-out ideas, delivery boxes | "Top 5 Date Night…" heading matches the words | Stale (2023). Affiliate links. A clothing retailer that gives no outfit advice |
| 5 | abc7.com (10 Feb 2022) | 30 venues across US cities | Local-news authority, syndicated three times in the top 10 | Stale "pandemic-safe" copy. No clothing or weather |
| 7 | theknot.com | Valentine's ideas (403) | Wedding-brand authority | Not read in full |

The rest of the top 10: an aol.com Country Living syndication, the abc7ny and abc7chicago copies of the ABC7 list, and theeverygirl date ideas.

**Weak in top 10:** 4 are stale (the 2023 SuitShop page, plus the 2022 ABC7 list three times). **0 of 10 discuss what to wear.** The engine reads the query as "top date night ideas".

**Cannibalisation:** the top 10 shares 5 URLs with b4 grown-up-valentines-date-ideas, 4 with b2 valentines-day-couple-activities, 4 with b2 valentines-day-date-ideas-usa, and 3 with b1 valentines-day-date-ideas-2027. The PLAN angle (clothing) is already a separate sub-intent. Recorded in structuralLimitations.

## Phase 2: gap and angle

- Table stakes (for the SERP's reading): venue types such as dinner, bar, cinema and outdoors. These are used only as the frame for clothing choices, not as date ideas.
- Gap: nobody answers the clothing reading. Nobody ties layers to climate. Nobody separates US cold cities from Indian cities. Nobody checks the "wear red" claim.
- Fan-out sub-queries, which became the H2s and FAQs: what colour top, is red a good idea, what to wear to dinner/bar/cinema/outdoors, a cold-city layer, a jacket in Delhi, a kurti for an Indian dinner, shirt or sweater for men, whether to buy new, how to send the dress code.
- Angle: wins by being the only post for this query that answers the clothing reading, with layers sized to dated NOAA/IMD February normals and the red-attraction replication record in numbers.

## Phase 3: sources (all fetched 2026-12-02)

| Source | What it says (used) | Read |
|---|---|---|
| Rowland & Burriss 2017, Phil Trans R Soc B (europepmc PMC5444069) | Review summarises the red clothing effect as established, "though see [64]". Also covers hitchhiker and dating-profile findings | Full text (PMC) |
| Hesslinger, Goldbach & Carbon 2015, Psychon Bull Rev (europepmc MED/26082281) | Exp 1: N = 89 (72 women). Exp 2: N = 32. No red effect in either. Formal apparel rated more attractive than casual | Abstract (E-utilities); paywalled |
| Francis 2013, JEP: General (europepmc MED/23398185) | P(all 12 findings significant at the reported power) = .005. Concludes publication bias | Abstract; paywalled |
| Elliot & Niesta 2008, JPSP (PMID 18954199) | 5 experiments. Red raised men's ratings of women's attractiveness. No change in kindness or intelligence ratings | Abstract. Named in prose, not linked |
| NOAA NCEI normals-monthly-1991-2020 API | Feb max/min °F: O'Hare 35.7/21.8, Central Park 42.2/29.5, LAX 65.6/50.1 | Data |
| IMD city table 42182 (Delhi Safdarjung) | Feb min 10.6 °C, max 24.2 °C, 10.9 fog days | Data |
| IMD city table 43003 (Mumbai Santacruz) | Feb min 18.1 °C, max 31.7 °C | Data. Page shows no station name; 43003 is the WMO index for Santacruz |

**Excluded:**
- Lehmann et al. 2018 meta-analysis and Peperkoorn et al. 2016: Evolutionary Psychology is a SAGE journal, which is banned.
- PLOS ONE red papers: PLOS ONE is FULL in b4.
- Acta Psychologica 2019, 2024 and 2026 papers: Elsevier, banned.
- Guéguen 2012 (J Soc Psychol): retracted in 2023, and published by T&F, which is banned.
- Hogrefe Lehmann & Calin-Jageman 2017: returned 403, and was already used by the Halloween outfit post.

**Search terms tried:**
- findpapers: "red colour attraction replication" and "red clothing attractiveness women men"
- Europe PMC REST: title red + attractiveness/romantic, "red effect" attractiveness, "red-attractiveness", "red dress" attractiveness
- Europe PMC full text returned 500 errors, so PubMed E-utilities efetch was used for abstracts.

## Siblings and priors checked

- H2s read: valentines-day-date-ideas-2027, -usa, double-date, date-night-in-themes, first-date, teens, b4 for-her, new-couples, for-him, and girlfriend-india.
- None of these covers tops or outfits.
- Two partial overlaps:
  - valentines-day-date-ideas-usa covers US weather by region. It uses NCEI daily 14 Feb normals and gives no clothing advice.
  - halloween-date-night-outfit (Oct 2026) covers a similar outfit topic. Its structure is different, and it shares only the Hesslinger paper with this post.
