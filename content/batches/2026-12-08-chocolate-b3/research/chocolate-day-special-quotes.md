# Research brief: chocolate-day-special-quotes (PLAN row 140)

- Keyword / anchor: `chocolate day special quotes`
- Angle (PLAN): quotes for special circumstances: first Chocolate Day married, pregnant partner (one sourced line on caffeine limits), new baby, partner in hospital, partner on duty.
- Phenomenon: caffeine and theobromine limits in pregnancy and special situations.
- Written 9 December 2026. Chocolate Day 2027 = Tuesday 9 February 2027 (checked: 1 Feb 2027 is a Monday).

## Phase 0: first-party data
No Chocolate Day, pregnancy, hospital or shift data in facts.md. Used three platform-wide lines (current vintage, 2026-09-24), labelled platform-wide in the body:
- 48.3% phone views (27,725 of 57,456), in the first 150 words (word ~99)
- 38.5% password-protect (2,000 of 5,199), in the first 150 words (word ~110), and again in the privacy section
- Median first-save-to-last-edit gap 2.5 h (apology dashboard, n=1,396), in the templates section

## Phase 1: SERP (1 WebSearch, 9 Dec 2026)
WebSearch (US-only) returned 19 results; 9 are about US National Chocolate Day (28 Oct) or World Chocolate Day (7 Jul). DuckDuckGo html `kl=in-en` returned a bot challenge, so the India SERP was not measured. fnp.com/quotes/chocolate-day was added from `content/keywords/2026-10-21-valentine-week/keyword-inventory.csv` (ranking_urls for "chocolate day quotes").

| # | Page | Words | Structure / answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | bustle.com 46270 (National Chocolate Day) | ~686 | 11 numbered H2 quotes, no intro answer | authority, old URL, exact "quotes" intent | wrong day (28 Oct); no sources for attributions; no situations; no originals |
| 2 | ibtimes.com 2021 National Chocolate Day | ~913 | short intro, 10 quotes | news authority | stale 2021; wrong day; no sources |
| 5 | bustle.com valentines-day-quotes-about-chocolate | ~735 | 16 numbered H2 quotes | Valentine intent, authority | celebrity lines without book/date; nothing for pregnancy, babies, hospital, duty |
| 8 | thequint.com Chocolate Day 2024, 50+ wishes | ~1,381 | bullets of generic partner wishes and quotes | Indian authority, 9 Feb intent | stale 2024; lines credited to Coco Chanel / Julia Child with no book or date; one generic audience |
| 10 | thequint.com Chocolate Day 2021 | ~465 | 4 wishes | authority | stale; thin |
| inv. | fnp.com/quotes/chocolate-day | ~1,584 | retailer quote hub with copy buttons | brand authority, UX | competitor retailer; no situations; no sources |

Keyword counts on the six pages read: "pregnan" 0, "hospital" 0, "duty" 0, "married" 0, "caffeine" 0 on every page ("baby" once on thequint 2024, as an endearment; "doctor" once, in a Julia Child-credited line). Weak count: 6 of 6 read.

## Phase 2: gaps
- Table stakes: a quick list of copyable lines; 9 Feb date; some partner framing.
- Gap: no page addresses any life situation (pregnancy, new baby, hospital, shift work, first married year); none gives send timing for a weekday Chocolate Day; none sources its quotes; none warns about privacy (pregnancy announcements) or after a loss.
- Fan-out: quotes for pregnant wife; quotes for new parents; what to send a partner in hospital; night-shift partner timing; first Chocolate Day after marriage; is chocolate OK in pregnancy (caffeine); posting pregnancy quotes publicly.
- Angle: wins by being the only post that writes for five specific life situations, with two verified public-domain lines chosen for the hardest two and one sourced caffeine line each for pregnancy and night shifts.

## Phase 3: sources (all fetched)
1. Struniewicz et al., "Pregnancy and Caffeine Metabolism: Updated Insights and Implications for Maternal–Fetal Health", *Nutrients* (MDPI) 17(19):3173, 8 Oct 2025, PMC12526311 (full text via Europe PMC REST). WHO <300 mg/day vs ACOG ≤200 mg/day; adult half-life ~4–5 h; up to ~15 h late pregnancy (CYP1A2 falls); ~11% metabolised to theobromine; no personalised advice. jcheck: Nutrients 0 posts in b3. Not used anywhere in the corpus.
2. WHO eLENA, "Restricting caffeine intake during pregnancy", updated 9 Aug 2023: chocolate listed as a caffeine source; >300 mg/day → lower intake recommended. who.int is in 1 other b3 post (gift-ideas-husband, different page).
3. Tagore, *The Crescent Moon* (Macmillan 1913), Gutenberg #6520: "When and Why" line on "sweet things to your greedy hands". Not used in corpus (Tagore's Stray Birds and The Gardener are).
4. Nightingale, *Notes on Nursing*, Gutenberg #12439 (1898 Appleton edition): "Apprehension, uncertainty, waiting, expectation, fear of surprise, do a patient more harm than any exertion"; tell a patient beforehand when you will be back. Not used in chocolate/rose/valentine corpus.

Not used: nhs.uk (owned by b2 chocolate-day-messages-wife for the pregnancy table, per task); ACOG pages (fetched, ACOG FAQ says <200 mg ≈ one 12-oz coffee; kept out to hold pregnancy to one line); USDA FoodData (used by b1/b2 for caffeine content); FSSAI, Wikipedia, Foods, Behavioral Sciences, PLOS ONE (FULL).

## Overlap handling
- b2 chocolate-day-messages-wife: pregnant/new-baby thank-you messages and NHS caffeine table. This post writes different lines, has no table on caffeine, and gives pregnancy one sentence with WHO + Nutrients review.
- b2 chocolate-day-emotional-quotes: friend-in-hospital lines and "ask what they can eat". This post's hospital point is Nightingale's (name the visit time; no surprises).
- n-gram check (choc-ngram.mjs): 0 shared 8-grams after rewrite.
