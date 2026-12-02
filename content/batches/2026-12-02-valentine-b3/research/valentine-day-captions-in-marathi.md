# Research brief: valentine-day-captions-in-marathi (PLAN row n=101)

- Keyword (targeted) = anchorKeyword: `valentine day captions in marathi`
- Angle (row): Marathi Instagram/WhatsApp captions in Devanagari + transliteration + gloss with character counts.
- Phenomenon: Marathi social media language use
- SERP measured: 1 Dec 2026, 1 WebSearch (US-localised). Pages fetched with a sandbox fetch; adobe.com 403 read via r.jina.ai.

## Phase 1: SERP (top 5 of 10)

| # | URL | Type / size | Why it ranks | Where it lags |
|---|---|---|---|---|
| 1 | tring.co.in/quotes/valentine-day-quotes-in-marathi | Marathi quote list, ~1,510 words, 123 Devanagari lines, median 47 code points | Devanagari body, exact-match headings, long list | Quotes, not captions; lines too long for a caption; translated Western quotes, 2 "— अज्ञात" attributions; no transliteration/gloss; no counts; no sources |
| 2 | republicworld.com/…/happy-propose-day-quotes-in-marathi… | English news page, ~600 words, 5 verses + Roman | News authority, Devanagari + Roman | Propose Day, not Valentine's; dated 8 Feb 2021; 4–6-line verses; no gloss or counts |
| 3 | astrosage.com/2022/valentine-day-date-tips-marathi.asp | Marathi zodiac page, ~2,820 words, 12 rashi H2s | Marathi script, brand authority | No captions at all; intent mismatch |
| 4 | adobe.com/express/discover/captions/valentines-day | English caption list (120) | Domain authority, "captions" intent | Zero Devanagari; competitor design tool |
| 5 | astrosage.com/2022/valentine-day-marathi.asp | Marathi zodiac page, ~3,590 words | Same as #3 | No captions |

Ranks 6–10: patrika (Hindi, 2025), adobe.com/in + /uk messages (English), katadata.co.id (Indonesian, 2025), weddingwire.in (Propose Day, 2025). Of the top 10 checked on 1 Dec 2026: 0 offer Marathi Valentine captions with transliteration and gloss, 0 give character counts.

**Cannibalisation gate:** top 10 shares 5 URLs with `valentine-day-wishes-for-husband-in-marathi` (b1) and `valentines-day-messages-in-marathi` (b2), 4 with `valentine-day-quotes-in-marathi` and `valentine-day-wishes-in-marathi-for-friends-and-family` (b2). Sharpened to public captions by photo type, measured counts, no gendered verbs. Also distinct from `valentines-day-captions-in-bengali` (b2): different table (placement, not script), different sources, grapheme-cluster framing.

## Phase 2: Gap

- Table stakes: Devanagari lines, Valentine framing, copyable list.
- Gap: caption-length lines (top-ranked list median 47 code points), transliteration + gloss, measured counts, photo-type grouping, gender-neutral grammar, hashtag pairing.
- Fan-out → H2s: what is a caption; why counts differ; captions by photo; hashtags; where it goes (table); when it is wrong; how checked.
- Angle: wins by being the only top-10 page with original Marathi captions + transliteration + gloss and measured code-point vs visible-letter counts, using the 48.3% phone-open share to set the length target.

## Phase 3: Sources (all fetched)

1. Unicode UAX #29 rev. 49 (Unicode 18.0.0, 1 Sep 2026): grapheme clusters; Devanagari क्षि example; grapheme limit ≠ data-size limit. Full text read.
2. L3CubeMahaSent, WASSA 2021 (ACL Anthology): ~16,000 Marathi tweets; hashtags, mentions, occasional English words kept. Full PDF read (abstract + §3).
3. Koo study, PLOS ONE 21 Aug 2025 (PMC12370020, CC BY): 71M+ posts; Gujarati, Bengali, Hindi, Marathi hashtag similarity higher. Full text read (journal site). jcheck: PLoS One 0 posts.
4. Wiktionary गुपित (cap-exempt word check). Also checked: नाते, हसू, सोबत, भांडण, कायम, चेहरा, भेट, शहर, फक्त, पूर्ण, तारीख, चहा, भरपूर, सोडणे, ओळखणे, व्यक्ती, अंतर.
5. Molesworth 1857 गोष्ट via DSAL (cap-exempt).

Cut: गप्पा (no exact entry), अनंत (no Marathi entry). Not used: Meta Instagram doc, X docs, W3C (all used by the b2 Bengali post). WhatsApp FAQ returned HTTP 400.

## First-party measurement

20 captions measured 1 Dec 2026 in Node.js 22.20 (ICU 77.1, Unicode 16) with Intl.Segmenter: 449 code points, 299 visible letters; ratio 1.29–1.81 (median 1.47). व्हॅलेंटाईन = 11 code points / 5 letters.
