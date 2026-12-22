# Research brief — propose-day-wishes-punjabi (row 6)

Keyword: propose day wishes in punjabi · anchor: same · language: pa · written 2026-12-22

## Phase 0 — first-party data
facts.md has no Propose Day, language or Gurmukhi-rendering data. One line genuinely applies (48.3% of shared-page views on a phone → keep each wish to two lines, preview Gurmukhi on a phone). Gate fails honestly (1 of 3).

## Phase 1 — SERP (22 Dec 2026)
- serp-ddg.mjs "propose day wishes in punjabi" --region in-en: no results parsed.
- ONE WebSearch "propose day wishes in punjabi India" (US index): no dedicated Punjabi Propose Day page; top 10 = ling-app (6 URLs), lingopie, eduyush, indiacsr (Hindi). loyalshayar.com/propose-day-wishes-in-punjabi surfaced in a same-day DDG run for a sibling Punjabi query and was read as the on-intent incumbent.

| Page | Main points | Form | Why it ranks | Lags |
|---|---|---|---|---|
| ling-app.com/pa/valentines-day-in-punjabi | Valentine phrase table, ਮਾਹੀ/ਜਾਨ/ਸੋਹਣੀ | Learner blog, Feb 2024, tables, app CTA | Authority on "X in Punjabi" | Not Propose Day; "I love you so much" = ਕਰਦਾ ਸੀ (past tense); ਤੇਨੁ misspelt; no sources; no consent |
| ling-app.com/blog/holiday-greetings-in-punjabi | 16 Christmas greetings incl. ਲੱਖ ਲੱਖ ਵਧਾਈਆਂ | Table, Dec 2023 | Greeting intent | Off-occasion; no ਵਧਾਈ/ਮੁਬਾਰਕ explanation |
| ling-app.com/blog/congratulations-in-punjabi | mubaarakaan / vadhaai'aan, casual vs formal | Long list, upd. Nov 2025 | Defines both wish words | No etymology, no ਦੀਆਂ agreement, no romance |
| indiacsr.in/propose-day-wishes-in-hindi | Hindi couplets, 8 Feb | News list, "2024" title | Exact "propose day wishes" match | Wrong language, stale year, unsourced |
| loyalshayar.com/propose-day-wishes-in-punjabi | 50+ four-line Gurmukhi verses + download images | "(2023)" title | Exact keyword in URL/title | No Roman/gloss; verses are proposals not wishes; a pressure line ("I love you, you don't"); stale; no female-sender grammar; no consent |

Weak: 10/10 (off-language, off-occasion or stale).
Table stakes: a direct "Happy Propose Day in Punjabi" phrase; Gurmukhi lines; the date.
Gaps closed: wish vs proposal (consent); ਵਧਾਈਆਂ vs ਮੁਬਾਰਕਾਂ with the ਦੀਆਂ agreement; Roman + gloss; gender swaps for female senders; dictionary-checked words for beloved; the ਕਰਦਾ ਸੀ tense error; Canada time conversion (Python zoneinfo).

## Phase 2 — overlap
priorOverlap read: propose-day-quotes-in-punjabi (ਤੂੰ/ਤੁਸੀਂ, Gurmukhi/Shahmukhi, tonal, 24 drafted) and propose-day-shayari-punjabi (Shah Hussain, ਨਿਬਾਹੁਣਾ, gender-swap table). Also read H2/FAQ/sources of chocolate/teddy/hug/kiss Punjabi posts (endearments ਚੰਨ/ਜਾਨ/ਯਾਰ/ਮਾਹੀ/ਸੱਜਣ/ਜਿੰਦ/ਦਿਲਬਰ used there — avoided). This post uses ਢੋਲ, ਜਾਨੀ, ਹਾਣੀ, ਪਿਆਰਾ, ਵਧਾਈ, ਮੁਬਾਰਕ, ਮਿੱਤਰ, none cited in earlier Valentine-week posts (ਵਧਾਈ dsal entry used once in a Diwali post for a different point). ngram.mjs: 0 shared 8-grams.

Angle: the only Punjabi Propose Day wishes page that separates a wish from a proposal, explains ਵਧਾਈਆਂ vs ਮੁਬਾਰਕਾਂ from an 1895 dictionary, and fixes the ਕਰਦਾ ਸੀ slip.

## Phase 3 — sources (all fetched 22 Dec 2026)
- Maya Singh, The Panjabi Dictionary (1895), DSAL: ਵਧਾਈ p.1182 (blessing; pl. congratulation "all hail, I congratulate you!"; Pothohari hiccough); ਢੋਲ p.311 (drum; Persian-well cogwheel; beloved in poetry); ਜਾਨੀ p.479 (beloved, dear, darling; lover; plus an unrelated Persian-derived sense); ਹਾਣੀ p.428 (of the same age); ਪਿਆਰਾ p.919 (dear in affection and "priced too high"). Public-domain dictionary = the scholarly primary source for a language row.
- Wiktionary: ਮੁਬਾਰਕ (Persian loan; f. noun congratulation; pl. ਮੁਬਾਰਕਾਂ); ਮਿੱਤਰ (friend, companion; from Sanskrit); ਸੀ (past of ਹੋਣਾ; dialect alternatives ਸਨ/ਸਾਂ).
- findpapers.mjs: "terms of endearment romantic couples" (only film-studies book chapters; off-topic PMC hits); "Punjabi terms of address kinship" (one Punjabi kinship paper in Kurdish Studies — hijacked/unsafe venue, not used). No allowed OA peer-reviewed paper.
- Dates: Python zoneinfo — 8 Feb 2027 Monday; 48 days from 22 Dec 2026; 09:00 IST = Sun 22:30 Toronto (EST), Sun 20:30 Vancouver (MST, UTC−7 under tz 2026f).
