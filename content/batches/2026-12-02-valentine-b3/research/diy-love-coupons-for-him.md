# Research brief — diy-love-coupons-for-him (PLAN row n=123)

- **Target query (batchMeta.keyword):** diy love coupons for him
- **Anchor (batchMeta.anchorKeyword):** valentine's day ideas for him diy (not measured separately; search budget 1)
- **Lane:** DIY love coupon book: 30 ideas, how to make it, how to make sure they get redeemed. Phenomenon: promise-keeping and reciprocity.
- **Measured:** 2 December 2026, 1 WebSearch (US). Pages read with ctx_fetch_and_index plus one plain-fetch scan of 9 pages for word counts, dates and keyword hits. No Firecrawl, no browser tools.

## SERP — top 10 as returned (deduplicated)

1. dateyourspouse.com/diy-love-coupons/ (also returned twice more as comment-page-6 and ?p=64717 duplicates)
2. medium.com/the-diy-diaries/free-diy-love-coupons-7865987bad95 — HTTP 403, judged from snippet
3. sheknows.com/living/articles/1064861/free-valentines-day-gift-ideas-for-him/
4. thesavvysparrow.com/?p=16257 (printable love coupons template)
5. thekrazycouponlady.com/tips/diy/inexpensive-valentines-day-gifts — HTTP 404 on fetch
6. elitedaily.com/envision/diy-love-coupons/1383433
7. crayonsandcravings.com/love-coupons/
8. thekrazycouponlady.com/tips/diy/love-coupon-ideas
9. learn.corel.com/projects/diy-love-coupon-book/
10. allthingshair.pages.dev (scraped copy of the Date Your Spouse post)

Also returned: lovetoknow.com love-coupons-valentines-day, magicpin.in DIY gift ideas, ftd.com/blog/love-coupons.

## Top 5 analysed

| # | Page | Words (approx.) | Dates | Answer position | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|
| 1 | Date Your Spouse, "24 DIY Love Coupons for Him" | ~3,100 | pub 2019-12-26, mod 2023-08-07 | Intro, then download button at the bottom | Exact-match title, printable PDF, old domain, affiliate supply list | No coupon wording guidance, no redeem-by dates or rules, no cost or time, no research, no India |
| 2 | Medium, "Free DIY Love Coupons" | unknown (403) | unknown | snippet only | Exact-match title on a high-authority host | Could not be read; judged from snippet only |
| 3 | SheKnows, "No-cost Valentine's Day gift ideas for him" | ~1,460 | 2014-02-04 (mod 2018) | Coupons are one 60-word item in a list | Domain authority, "free/no cost" intent | 12 years old; coupon advice is "use your imagination"; no structure |
| 4 | The Savvy Sparrow, printable love coupons template | ~2,550 | pub 2022-01-12, mod 2025-04-30 | Supplies and steps up top; 50 ideas below | First-person experience, steps, many ideas, shop template | Sells the template; includes sexual coupons; "redeem" appears once; no expiry rules; no costs |
| 8* | Krazy Coupon Lady, "101 Free Love Coupon Ideas" | ~4,050 | pub 2018-01-14, mod 2025-02-14 | Definition in first paragraph | Volume (101), gender-neutral, printable PDF, brand | Lists, no rules beyond "be ready for it to be redeemed"; "you win the argument" style coupons; no research |

*Position 5 (Krazy Coupon Lady inexpensive gifts) returned 404, so the same site's coupon-ideas page (position 8) was read in its place. Elite Daily (#6, Feb 2016, ~650 words) is a gallery of sexual coupons.

## Measured observation (dated)

Of 9 ranking pages fetched on 2 December 2026 (positions 1, 3, 4, 6, 7, 8, 9 plus lovetoknow and ftd): 0 cite any research, 0 mention India or price in ₹, 1 mentions an expiry date at all, the word "redeem" appears on 2 pages at most twice, and none gives a materials cost or making time. Oldest publish dates: 2010 (lovetoknow), 2014 (SheKnows), 2016 (Elite Daily). Weak pages in the top 10 (stale, no sources, or unreadable/scraped): 8 of 10.

## Table stakes
A list of coupon ideas (24–101), how to make/bind a book, Valentine's/anniversary framing.

## Gap
Nobody addresses why coupon books go unredeemed or how to word coupons so they get used (act + limit + redeem-by date + notice), nobody prices the build, nobody questions whether "chore" coupons fit a man's actual week.

## Fan-out sub-queries
What is a love coupon / how is it different from a gift · coupon ideas for him · how to make a coupon book · how to get him to redeem · should coupons include chores · coupon formats compared · when to give for Valentine's 2027 · digital alternative · when it is the wrong gift.

## Angle
This post wins by being the only one in the measured top 10 that treats a love coupon as a promise to be kept: every one of the 30 ideas carries a limit and redeem-by date, the redemption rules rest on a 4,453-person promise-keeping study, and the short-book advice uses SubhSandesh's own 3.2-note "open when" average.

## Sources (Phase 3)
- Woike & Kanngiesser 2019, Open Mind (MIT Press), PMC8412196 — full text via Europe PMC; N = 4,453, 61–98% kept promises, others underestimated by up to 40%; stake study 98% (low stake, promise) vs 24% (control, low stake).
- Jiang, Chiu & Liu 2022, Journal of Happiness Studies (Springer), PMC8053415 — abstract read; 14-day diary, 54 married couples: daily perceived support → gratitude → lower stress, actor effect only. (Replaced Jin et al., Sci Rep, after Sci Rep hit 4 posts.)
- NRF press release, 27 January 2026 — record $199.78 average Valentine budget, 39% planning an evening out (the one generic context stat). (Replaced Pew 2023 after pewresearch.org hit 4 posts.)
- Search terms tried that produced nothing usable: Europe PMC "promise keeping trust relationship", "experiential gift" (only Frontiers, banned), "gift card redemption", "procrastination enjoyable deadline" (Shu & Gneezy 2010 is in JMR, SAGE — banned), "communal strength" (SAGE titles), "scorekeeping couples". Chan & Mogilner (JCR 2017) blocked by OUP captcha. Bankrate gift-card survey URL 404.

## Prior-batch overlap
No prior Valentine post (b1, b2, b3) has a coupon book; b1 valentines-day-messages mentions the word only. SERP overlap with any prior post's batchMeta.serp: 0 URLs. b2 handmade-valentines-gifts-for-husband: no idea, source or table design reused (no family dish, notebook, comic, linocut, spice blend; no Zhang & Epley, Oxfam, Garcia-Rada, Lyu).
