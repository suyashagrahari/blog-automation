# Research — teddy-day-shayari-marathi (row 111, writer I)

Keyword: teddy day shayari in marathi text · checked 21 Dec 2026

## Phase 1 — SERP
- serp-ddg.mjs (in-en): connect timeout to html.duckduckgo.com (one try).
- ONE WebSearch "teddy day shayari in marathi text India" (US index). Top 10: amarujala (2019 gallery), punjabkesari web story (2025), aajtak (2025), prabhatkhabar AMP + non-AMP (2023), tring (2025), helloswanky (teacher shayari, off-intent), prabhatkhabar Saharsa news (off-intent), indiehackers spam (off-intent), thequint (2023).
- Top 5 on-intent read in full (ctx_fetch_and_index):

| Page | Format / answer position | Why it ranks | What it misses |
|---|---|---|---|
| amarujala 2019 | 6-slide Hindi gallery, verses on each slide | news-domain authority, age | no Marathi, stale 2019, no gloss; one verse reused by Aaj Tak 2025 |
| punjabkesari 2025 | 9 English "poems" (web story) | authority, "poems" match | garbled literal translations ("Break the string of my love"), no Marathi |
| aajtak 2025 | Hindi intro then ~10 verses | authority | recycled verse (same as Amar Ujala 2019), no Marathi |
| prabhatkhabar 2023 | Hindi wishes/status list | authority, exact "shayari" | stale year, no Marathi |
| tring 2025 | Hinglish couplets with ToC by recipient | exact-match H2s | non-rhyming pairs ("loft"/"saath"), upsell, no Marathi |

Weak: 10/10 lack Marathi text; 3/10 off-intent.

## Phase 2 — Gap
Table stakes: copyable verses, by recipient/mood, Teddy Day date. Gap: any Marathi text at all; script + Roman + gloss; original lines; form explained. Angle in batchMeta.angle.

## Phase 3 — Research
- findpapers.mjs queries: "Marathi poetry metre" (no OA hits), "Marathi poetry" (Crossref: Translation Today 2005 Chatterjee & Malshe — chosen).
- Chatterjee & Malshe (2005), Translation Today 2(2), CIIL — full text read (PDF via ntm.org.in). Points used: Keshavsut's "chaturdashak" (first 1892); Ravikiran Mandal (founded 1923) — S.B. Ranade and Madhav Julian chose "suneet"; Keshavkumar/Atre parodied as "sutaka" in Zenduchi Phule (1925); Vinda Karandikar's 1960s "mukta suneete" of 13–15 lines; sonnet "a passing phase" in Marathi. (valentine-b2 used this paper for Keshavsut's "Priti ani Tu" — different point.)
- Wiktionary Marathi entries read (raw wikitext): अस्वल (n., bear; Maharashtri Prakrit acchabhalla, cf. Skt अच्छभल्ल), कापूस (m., cotton; < Skt कर्पास), सुई (f., needle; < Skt सूची), शिवणे (to sew; < Skt सीव्यति). Line vocabulary also checked: ओवणे, धीर, फाटणे, ऐवजी, नियम, कायम, शिंपडणे, हसू, उशी, हळू, क्षण, जोडणे, अक्षर, बोट, दुखणे, पत्र, आसू, पुसणे, एकटा, नाते, विना, रडणे, राग, जागा, भीती, जंगल, मन, मिठी, सोबत, काळजी, मऊ, भांडण, पांढरा.
- Not verifiable (cut): नेम, रुसवा, टोचणे, दोरा, टाका, गोधडी, हलका, रडू, शिवण, कूस.
- dsal.uchicago.edu timed out; archive.org Molesworth djvu text has no Devanagari OCR.

## Overlap check
Read H2s/tables of teddy-b1 quotes-marathi, teddy-b2 wishes-marathi/wife-marathi, hug-b2 shayari-marathi, kiss-b2 shayari/wishes-gf/quotes-wife/captions-marathi, rose-b3 boyfriend/colour-marathi, propose-b2 shayari-marathi, valentine-b3 poem-in-marathi. Word points chosen (अस्वल, कापूस, सुई, शिवणे) appear in none of the Marathi posts. ngram.mjs: 0 shared 8-grams.
