# Research brief: happy-rose-day-wishes-by-colour

- **Keyword:** happy rose day wishes by rose colour (anchor: happy rose day wishes)
- **Measured:** 3 December 2026. 1 WebSearch (US). I also tried the India SERP after the orchestrator's note: DuckDuckGo (kl=in-en) showed a bot challenge, and Bing (cc=IN) returned unrelated "happy" results, so the US list stands. Its top 5 are mostly Indian publishers anyway.
- **Rose Day 2027:** Sunday 7 February 2027, 66 days after 3 Dec 2026 (checked by calendar computation; the timeanddate weekday page did not render without a browser).

## Phase 0: first-party facts (facts.md; npm run facts NOT run)
1. 48.3% of shared pages are opened on a phone (27,725 of 57,456 views), measured 2026-09-24. Sits in the first 150 words.
2. Median miss-you letter length: 88 words, n=214, measured 2026-09-25. Sits in the first 150 words and is disclosed as coming from a different page type.
3. #2 page type: digital bouquet (/bouquet-gf), 1,190 created, 22.9%, measured 2026-09-24. Used in the template section.

facts.md has no Rose Day or per-colour data, so the post's table has no first-party column. That item is recorded as failed.

## Phase 1: SERP top 10 (US WebSearch)
| # | URL | Read? | Main points | How written | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | indiatvnews.com …rose-day-2026…50-best-romantic-wishes | 403 (jina fallback denied); snippet only | Colour meanings + 50 wishes | News listicle | Exact intent match, authority, Feb 2026 freshness | Says 2026; wishes not paired to colours; no source |
| 2 | floward.com/en-ae/blog/romantic-occasions/rose-day | 403; snippet | Florist Rose Day explainer | Retail blog | Commercial authority, Gulf | Competitor; unsourced |
| 3 | thequint.com rose-day-2020-wishes… | Full (~300 words) | Red love, yellow friendship, white new start/marriage; 4 generic wishes | Short; answer in paragraph 2; quotes in blockquotes | Old authoritative URL | 2020; wrong "celebrated all around the world"; no per-colour wishes; no source |
| 4 | oneindia.com/quotes/rose-day-wishes-c77.html | HTTP 410 Gone | (snippet) 50+ wishes, 2025 | Quote list | Legacy ranking | Page removed |
| 5 | fnp.com/blog/how-to-express-your-feelings-with-roses-on-rose-day | Full (~1,300 words) | Importance of roses; red/yellow/pink/white/orange/lavender meanings; tips (note, surprise) | H3 per colour, retail CTAs; answer buried after intro | Brand authority, per-colour structure | Competitor; NO wishes per colour; no sources; no Victorian contradictions |
| 6 | thepaintedhinge.com/?p=47828 | not read | Off-topic | | | |
| 7 | latestly.com rose-colours…2025 | 502 | Colour meanings 2025 | | | Stale year |
| 8 | gulfnews.com ampstory 2025 | not read | Web story | | | Stale year |
| 9 | proflowers.com/blog/rose-color-meanings | not read | US florist chart | | | Competitor |
| 10 | freepressjournal.in …rose-day-2022… | not read | "Don't give red to friend-zoned" | | | 2022 |
| 11 (replacement read) | thehansindia.com rose-day-2026-the-meaning-behind-every-rose-colour | Full (~700 words) | Red, pink (dark/light), yellow "once misunderstood", white | Bold subhead per colour, warm third person | Authority, freshness | 2026; hints at yellow's history without saying what it was; no wishes |
| 16 (replacement read) | republicworld.com valentines-week-2026-red-for-love… | Full | Red, pink, yellow, white, orange (desire), lavender (love at first sight) | H2 per colour, stock images | Authority, freshness | 2026; no sources; no wishes; contradicts itself on pink |

**Weak in top 10: 8** (stale year in title/URL, gone, unreadable, off-topic, or retailer with no sources).

## Phase 2: gap analysis
- **Table stakes:** meanings for red, pink, yellow, white, orange and lavender; 7 Feb date; some wishes.
- **Gaps (all closed in the post):** none of the pages pairs original wishes with each colour. None names a source for any meaning. None says the Victorian books gave yellow as jealousy or infidelity. None notes that orange, lavender and peach roses have no Victorian entry, or that Greenaway's lavender (the herb) means "Distrust". None brings in colour–emotion research. None gives the 2027 date (a Sunday). None advises on wish length, and none covers two-colour combinations.
- **Fan-out H2s:** what each colour says → wishes per colour (7 H3s) → comparison table → wish length → mixed colours → sending as a page → when it's wrong.
- **Angle:** the only post that pairs original wishes with seven colours while quoting what two public-domain dictionaries (1884, 1869) actually print, with wish length set by SubhSandesh's 48.3% phone-open share and 88-word median letter.

## Phase 3: sources (all fetched and read)
1. **Kate Greenaway, *Language of Flowers*, Routledge 1884.** Public-domain primary text, Project Gutenberg #31591 via the archive.org mirror (https://archive.org/details/languageofflower31591gut); gutenberg.org was down for maintenance. Entries: Rose "Love"; White "I am worthy of you"; Yellow "Decrease of love. Jealously." (sic in the e-text, i.e. Jealousy); Maiden Blush "If you love me, you will find it out."; Red rosebud "Pure and lovely"; Thornless "Early attachment"; White and Red together "Unity"; Full-blown over two buds "Secrecy"; withered white "Transient impressions"; Lavender (herb) "Distrust"; Peach "Your qualities, like your charms, are unequalled." There is no orange, lavender or peach rose entry.
2. **Robert Tyas, *The Sentiment of Flowers*, London, January 1869.** Public-domain primary text (https://archive.org/details/sentimentofflowe00tyas, OCR). Rose "Beauty"; White Rose "Silence"; Yellow Rose "Infidelity" ("It is well known that yellow is the colour of infidelity"); Moss Rose "Pleasure without alloy". Rose headings are only these four, plus acacia rose and primrose.
3. **Jonauskaite & Mohr (2025), "Do we feel colours?", *Psychonomic Bulletin & Review*, Springer, CC BY 4.0.** Full text read via the Europe PMC REST API (https://europepmc.org/article/PMC/PMC12325498). It covers 132 articles from 1895–2022, with 42,266 participants in 64 countries. Yellow–joy appears in 90% of studies, orange–joy 76%, pink–love 69% and pink–joy 63%, red–anger 73%. Red is linked to empowering, high-arousal emotions, white to positive, low-arousal ones. jcheck: Psychon Bull Rev 0 posts.

Searches tried with findpapers.mjs: "colour emotion associations cross-cultural", "red colour love romance association". Rejected: Frontiers and SAGE (banned); Elsevier (J Environ Psychol, banned).

## Overlap check
- I checked the live posts rose-color-meanings, what-do-roses-mean, what-do-yellow-roses-mean, rose-day-gift-for-girlfriend and virtual-rose-day-gift-for-girlfriend (H2s and FAQs). None of them cites Greenaway, Tyas or the review. Their structure is meaning-first, while this post is wish-first.
- Sibling rose-day-2027 cites Greenaway 1884 (a different scan of the same text). Colour facts are consistent with it, and this post uses its own table design (1884 vs 1869 vs 2025 review) and its own lines.
- capcheck run on 3 Dec 2026: no domains at cap.
