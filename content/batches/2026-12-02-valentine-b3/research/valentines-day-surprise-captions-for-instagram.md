# Research brief: valentines-day-surprise-captions-for-instagram (PLAN row 129)

- Keyword (targeted and anchor): `valentine's day surprise captions for instagram`
- Lane from PLAN.json: captions for posting a surprise you planned or received (reel/post/story), with character counts. b1 `valentines-day-quotes-in-english` owns general captions. Phenomenon: online relationship displays (relationship visibility).
- Measured 2026-12-02. 1 WebSearch (US). 0 Firecrawl calls. Pages read with r.jina.ai and a plain fetch inside ctx_execute.

## Phase 0: first-party facts (from content/facts.md, verbatim in batchMeta.factsUsed)
- 48.3% of shared pages opened on a phone (first 150 words, table)
- 38.5% of creators password-protect before sharing (first 150 words, table, closing section)
- Raksha Bandhan 2026 lead time, n = 89: 49.4% built on the day, 27.0% the day before. Labelled in the body as the nearest occasion analogue, not Valentine's data
- /love-gf is the #3 page type, 1,182 created
- Gate: passes on 4 lines, but none is Valentine's or Instagram data. Platform-wide only.

## Phase 1: SERP (top 10, in order)
1. aol.com 95 Valentine's Day Instagram captions (syndicated). datePublished 2020-01-10, ~1,660 words
2. adobe.com/express/discover/captions/valentines-day. HTTP 403, read from the snippet only
3. aol.com valentines-day-captions-help-instagrams. 404/403, snippet only
4. aol.com cute-clever-funny-valentine-day. 404/403, snippet only
5. theknot.com/content/valentines-captions. 2022-01-25, ~4,400 words, 145 captions
6. aol.com 101/112 captions for friends. 403
7. aol.com cute-without-being-cheesy. Not read
8. romper.com 91 captions. 2021-02-12, ~1,900 words, sorted by mood
9. aol.com almost-cute. Not read
10. elitedaily.com 30 gift-pic captions. 2019-01-07, 745 words

Also read: bustle presents captions (2019-02-13, 11 of 12 are attributed quotes) and bustle photo-dump captions (2022-01-28, 13 lines).

| # | Page | Words | Answer position | Surprise mentions | Char counts | Sources | Date | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AOL 95 | ~1,660 | List starts after a short intro | 0 | none | none | 2020-01-10 | AOL authority, exact title, volume | 6 years old, generic, no format or timing advice |
| 2 | Adobe Express | n/a (403) | n/a | Snippet says captions can "double as" surprise notes | none seen | none seen | n/a | Adobe authority, design-tool intent | Not a surprise set, and a competitor (design tool) |
| 3 | AOL (help Instagrams) | n/a | n/a | n/a | n/a | n/a | n/a | AOL authority | Unreadable syndication |
| 4 | AOL (cute/clever/funny) | n/a | n/a | n/a | n/a | n/a | n/a | Mood categories | Unreadable; sorted by mood, not by poster or format |
| 5 | The Knot | ~4,400 | After the intro, H2s by mood | 1 (a nav link) | none | none | 2022-01-25 | Brand authority, volume, pop-culture H2s | 0 reel, 0 research, 0 India, leans on lyric and movie quotes |

Format and tone: all are third-person listicles organised by mood (funny, cute, single, pets). None has a table, an FAQ on the topic, or any study.

## Phase 2: gap
- Table stakes: lots of copyable lines; romantic, funny and no-face or single options.
- Gap (in 10 of 10): no page sorts captions by who posts (the planner vs the person surprised) or by format (reel, feed, Story). None says when to post so the surprise is not spoiled. None counts characters or cites any research.
- Stale: the newest readable page is from January 2022. Several are 2019–2020 syndications.
- Fan-out queries became H2s/FAQs: what makes a surprise caption different; when to post; captions by role and format; Story vs feed; character counts and emoji; tagging and consent; when a caption is the wrong place.
- Angle: wins by being the only post that writes surprise-specific captions split by role and format, each counted, with a dated no-spoiler rule backed by two open-access relationship-visibility studies and the 48.3% / 38.5% first-party figures.
- Cannibalisation: shares 1 top-10 URL (Adobe) with valentine-day-captions-in-marathi, and 0 with any b1/b2 post's serp.

## Phase 3: sources (all fetched and read)
1. Lucchesi & Lobinger (2025), FQS 26(2), CC BY. https://www.qualitative-research.net/index.php/fqs/article/view/4377. Full-text PDF read. 63 interviews, 42 partners, 21 couples in Switzerland. Norms cover how much to show, timing, which space (Stories feel acceptable early on, the feed holds the most personal pictures), volume, and sensitive images. Earlier research cited there recommends consent. One participant likened an anniversary post to "celebrating together with friends".
2. Fejes-Vékássy, Ujhelyi & Faragó (2020), Current Psychology, CC BY. https://link.springer.com/article/10.1007/s12144-020-01187-0. Full text read. n = 238 (82.4% women). 47.1% show the relationship through couple pictures, 44.1% do not show it at all. Of the 129 whose behaviour changed after a break-up, 47% deleted couple pictures.
3. Unicode UTS #51 v18.0 (2026-08-28): the red heart is U+2764 + U+FE0F; ZWJ sequences; every emoji sequence is a single grapheme cluster. Our own count: the couple-with-heart emoji is 6 code points and 8 UTF-16 units.
4. W3C Character Model 1.0 (2005-02-15): grapheme clusters match what a user perceives as one character.

Rejected:
- SAGE, Elsevier and T&F relationship-visibility papers (Emery et al., Saslow et al., J Family Studies 2021): banned publishers.
- NTU thesis, CBS "paradox of surprise", Brunel surprise-gifting paper, Kansas State and Bucknell theses: CAPTCHA, 403 or unreachable.
- Behavioral Sciences surprise-gift paper (PMC13603195): journal is FULL.
- Instagram Help Center: page body did not render for our fetcher.
- pewresearch.org: FULL.
- timeanddate: one slot left. The date was computed instead (Sun 14 Feb 2027).

Search terms tried: "relationship visibility social media", "dyadic display Facebook relationship partner posts", "romantic relationship (instagram OR facebook) posting display", "couple photos dyadic photos", "public displays of affection social media", "self-presentation romantic instagram", "surprise gift recipient reaction emotion" (Europe PMC, OpenAlex, Crossref, Unpaywall).

## Character counts
Counts are grapheme clusters from Intl.Segmenter, worked out in the build script. All 24 lines are ASCII with no emoji, so the grapheme count equals the code-unit count. Range is 36–61.
