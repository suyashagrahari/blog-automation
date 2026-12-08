# Research brief — chocolate-day-quotes-tamil (PLAN row 116)

- Keyword / anchor: `chocolate day quotes in tamil` (language row `ta`)
- Phenomenon: Thirukkural's Kamattuppal (book of love), public-domain classical Tamil
- Written 9 Dec 2026. Searches used: 1 WebSearch (+1 DuckDuckGo kl=in-en fallback, bot-challenged).

## Phase 0 — first-party data
facts.md has no Chocolate Day, Tamil or per-language data. Used three platform-wide lines where they bear on the reader's question:
- 48.3% of shared pages opened on a phone (why each quote fits one screen; why to preview Tamil script) — first 150 words.
- Raksha Bandhan 2026 lead time, n = 89, 49.4% built on the day — first 150 words, disclosed in prose as a different festival and a small sample.
- 38.5% password-protect — templates section.
No table column can carry first-party data honestly (recorded as failed, structural).

## Phase 1 — SERP (WebSearch, US-indexed, 9 Dec 2026)
DuckDuckGo html kl=in-en returned a bot challenge, so the India SERP could not be measured.

| Rank | URL | Words | Format | Answer position | Why it ranks | Misses |
|---|---|---|---|---|---|---|
| 1 | newsable.asianetnews.com … chocolate-day-2023-history-significance-quotes… | ~900 | Gallery: history slides then English quotes | Buried after 4 history slides | Exact "quotes" match, authority | Stale 2023; zero Tamil; Cadbury 1861 heart-box claim; unsourced quotes |
| 2–3 | thequint.com … happy-chocolate-day-quotes-images-wishes (AMP + canonical) | ~250 | 4 English blockquote wishes | After 3 intro paras | Authority, exact title | 2021; 4 lines; zero Tamil; no sources |
| 4 | geeksforgeeks.org/?p=1123539 | — | Redirects to home page (per brief) | — | — | — |
| 5 | newsable.asianetnews.com/webstories … chocolate-day-2025-10-wishes… | ~250 | 10-card web story | Card 1 | Web-story format | 2025; English only; card titled "Quotes in Hindi" is in English |
| 6 | zee5.com … vennila-sathya-surya-which-character… | — | 403; snippet: Zee Tamil TV characters matched to chocolates | — | Tamil entity match | Not quotes |
| 7 | thequint.com/amp … happy-chocolate-day-wishes-images-quotes-greetings-status | ~350 | 6 English bullets + image cards | After 4 intro paras | Authority | 2022; zero Tamil; quotes credited to Linda Grayson / Michael Levine / Karl Petzke without sources |
| 8 | floweraura.com/blog … chocolate-day-date-history-quotes… | ~1,300 | Date, history, quotes (English + 4 Hindi), gifts | Date first; quotes far down | Long-form, Hindi block | Says 2025; zero Tamil; sales lead-in |
| 9–10 | Asianet 2025 gallery; Asianet "75 wishes" 2026 | — | English galleries | — | — | No Tamil (per sibling Malayalam brief, same URLs) |

Weak count: 10 of 10 — none prints a Tamil word.

## Phase 2 — gap analysis
- Table stakes: date of Chocolate Day, short copyable lines, recipient split (partner / friend / family).
- Gap: no page gives any Tamil; none quotes classical Tamil; none gives script + Roman + meaning; none says which line suits whom; none flags that classical love verses can be too intimate for friends/family; dates are stale.
- Fan-out → H2s: what Tamil word means "sweet" (இனிமை); is there a Thirukkural about sweetness; quotes by recipient; which kural for whom (table); sending on 9 Feb 2027 (script rendering, diaspora timing); page option; when to skip.
- Angle: only page in the checked top 10 with Tamil Chocolate Day quotes — five sweetness kurals no earlier SubhSandesh post quotes, with Parimelazhagar's speaker notes and Pope's English, plus 10 originals.

## Cross-batch check (task instruction)
`grep -li tamil content/batches/*/blogs/*.json` → Tamil posts with kurals: Valentine b1 valentines-day-quotes-for-husband-in-tamil (kurals 1126, 1127, 1128, 1130, 1191, 1204, 1330; Project Madurai; Pope scan tiruvalluvanayan00tiruuoft), Diwali b2 deepavali-wishes-in-tamil (299–300). Valentine b2 valentines-day-poem-in-tamil uses Kuruntokai, not kurals. Propose/love-letter Tamil posts quote no kurals. This post uses only 1101, 1103, 1107, 1121, 1202, a different Pope scan, and Tamil Wikisource's Parimelazhagar text. No original line reused (8-gram check against all 1,598 corpus posts + template-spec + facts.md, 9 Dec 2026).

## Phase 3 — sources (all fetched 9 Dec 2026)
Primary texts and dictionary (quote/language row, per BRIEF §A):
1. Tamil Lexicon, இனிமை, p. 371 (DSAL): "1. Sweetness; தித்திப்பு. 2. Pleasure, delight; இன்பம்." Also checked (not linked): இனிது p. 371, இன்பம் p. 368, தித்திப்பு p. 1875, எயிறு p. 529, பணிமொழி p. 2460 (cites Kural 1121), முயக்கு p. 3273, காமம் p. 872.
2. Tamil Wikisource, Parimelazhagar commentary, Kamattuppal index: களவியல் 7 chapters (109–115), கற்பியல் 18 chapters (116–133).
3. Ch. 111 புணர்ச்சி மகிழ்தல் — kurals 1101 (உண்டு = நாவால் உண்டும்), 1103 (தாமரைக்கண்ணான் = செங்கண்மால், rejects இந்திரன் உலகு), 1107 (shares to தென்புலத்தார், தெய்வம், விருந்து, ஒக்கல்; மா = மாமை).
4. Ch. 113 காதல் சிறப்பு உரைத்தல் — kural 1121; milk and honey mixed = a sweetness that cannot be named.
5. Ch. 121 நினைந்தவர் புலம்பல் — kural 1202; sweet in union and in separation alike.
6. G. U. Pope, The 'Sacred' Kurral (1886), DLI scan archive.org/details/in.ernet.dli.2015.43871 — English for 1101, 1103, 1107, 1121, 1202 (OCR; 1107/1121/1202 spot-checked against the Toronto scan). Pope d. 1908 → public domain.

Papers: findpapers.mjs for "Thirukkural Kamattuppal love", "Tirukkural love poetry", "Tirukkural translation Pope", "Tamil classical love poetry akam" → IRJT and Shanlax (legitimacy not confirmed — not cited, per task instruction), Brill/OUP chapters (not OA), Translation Today (already used by Valentine b1 for a Kural point). No peer-reviewed paper cited; recorded as a structural failure.

## Limitations
- No native Tamil speaker reviewed the 10 original lines.
- Kural text given in Wikisource's word-split reading; meanings are our own; Pope verbatim.
- Time zone: Singapore/Kuala Lumpur UTC+8 = IST + 2h30 (one line).
- No brief claim found false for this row; இனிமை confirmed in the Tamil Lexicon as the angle required.
