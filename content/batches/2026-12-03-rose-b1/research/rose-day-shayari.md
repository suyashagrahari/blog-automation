# rose-day-shayari — research brief (Phases 0–3)

- Keyword / anchor: "rose day shayari" (language row: hi)
- Measured: 3 Dec 2026. Rose Day 2027 = Sunday 7 Feb 2027 (checked with JS Date; 66 days out).

## Phase 0 — first-party data
facts.md has no Rose Day data. Used (byte-verbatim in factsUsed):
1. 48.3% of shared pages opened on a phone — bears on couplet length (two lines fit one screen).
2. Raksha Bandhan 2026 lead time, n = 89 — labelled as nearest occasion analogue (49.4% built on the day).
3. 38.5% of creators password-protect — bears on keeping a romantic/dard couplet private.
Gate passes on count; relevance is moderate (none is about shayari itself).

## Phase 1 — SERP
- WebSearch (US) x1. India SERP: DuckDuckGo html served a bot challenge; Bing (cc=in) returned only YouTube/Spotify song playlists, unusable. Top 5 therefore taken from the US results, which are India-language pages anyway.
- Top 10 (US WebSearch, 3 Dec 2026): thequint.com (2023), helloswanky.com (x2, same page with ?page=1), prabhatkhabar.com (2025), aajtak.in (Feb 2026), poetistic.com, amarujala.com (2019 gallery), vedantu.com (x2, ftp mirror; general Rose Day blog), medium.com (Rose Day activities post).
- Weak in top 10: 7 (quint 2023 English quotes not shayari; helloswanky x2 English one-liners; amarujala 2019; vedantu x2 not shayari; medium not shayari).

| # | Page | Length / structure | Answer position | What it does well | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | thequint.com 2023 (Saima Andrabi) | ~400 words article; H2 images + one H2 list of 10 lines | Date + colour meaning in para 1 | Short, scannable; some attributed quotes (Buscaglia, Bryant) | News-domain authority, exact "shayari" title | Stale 2023; no actual shayari (English quotes), no Hindi, no form, no sources |
| 2 | helloswanky.com (Shopify store blog) | ~2,000 words; ~10 H2 mood sections x 25 numbered lines (romantic, funny & cute, sad & emotional, friendship ...) | 4-line intro, list immediately | Mood segmentation, volume | Volume + mood H2s match long-tail ("funny/sad rose day shayari") | Lines are English one-liners with no rhyme, so not shayari; no Devanagari; no form; no sources; store upsell |
| 3 | prabhatkhabar.com, updated 6 Feb 2025 (Shinki Singh) | ~600 words; Devanagari 4-line verses each ending "हैप्पी रोज डे" | Intro para then verses | Real Hindi rhymed verses, Hindi-script intent match | Hindi news authority, Devanagari match | 2025; no Roman transliteration or English gloss; unsigned lines; no explanation of form; ads |
| 4 | aajtak.in, 7 Feb 2026 (Lifestyle Desk) | ~700 words; H3 per poet name, couplets by modern Urdu poets (e.g. Afzal Allahabadi) | Intro says Valentine Week starts 7 Feb | Real attributed shers | Freshest (Feb 2026), Hindi news authority | Quotes copyrighted modern poets; no gloss/transliteration; no form; says 7 Feb without 2027 day |
| 5 | poetistic.com/moods/rose-shayari (Apr 2026) | ~3,500 words; TOC, 8 H2s (in Hindi, love, with meaning, 2-line, status, captions, girlfriend), FAQ | "What is Rose Shayari" H2 near top: rose (gulaab) as metaphor of beauty and love, thorns = pain | Real attributed shers (Ahmad Faraz, Bashir Badr, Ada Jafarey), FAQ, definition | Topical depth, FAQ, freshness | Not Rose Day–specific; modern copyrighted poets; no radif/qafiya/matla; no bulbul; no source |

Measured across the 5 read (text grep of each fetched page): 0 mention radif, qafiya or matla; 0 mention bulbul or nightingale; 0 cite a dictionary, text or paper; 0 mention 2027; 0 give Devanagari + Roman + English gloss together.

## Phase 2 — gap
- Table stakes: mood buckets (romantic, funny, sad), copyable lines, Hindi script.
- Gaps closed: explain how a sher works (radif/qafiya/matla/maqta) with dictionary definitions; every line in Devanagari + Roman + English gloss; original lines only; gul-o-bulbul explained from a public-domain primary text; 2027 date and time-zone send times; consent/"don't send dard to an ex" note; line-length table.
- Fan-out sub-queries -> H2s: how does a sher work; romantic / playful / missing-you / dard shayari; why rose + bulbul; how to write your own; which for which moment; when/how to send 2027; when not to.
- Angle: wins by being the only post in the top 5 that teaches radif, qafiya and matla on its own original couplets, with gloss and transliteration, grounded in Platts and a peer-reviewed ghazal chapter.

## Phase 3 — sources (all fetched)
1. Shulman (translator's note), Kinra (commentary), "A Persian Ghazal by Hafez and an Urdu Ghazal by Ghalib", ch. 15 in Bronner & Hallisey (eds), *Sensitive Reading*, University of California Press / Luminos, 2022-01-11, pp. 234–247, CC BY-NC-ND 4.0, publisher page states "This work has been peer reviewed". Read in full from the open-access book PDF on luminosoa.org (chapter HTML page 403s to the fetcher). Used: ghazal = "integrated series of rhyming couplets ... frustrated desire"; final couplet apostrophe; Ghalib's refrain mere āge across 14 couplets of ghazal 208; Ghalib extends Indo-Persian tradition; Hafez ghazal 1 has 7 couplets; love "always a double entendre" (Kinra).
2. Hafez, *Poems from the Divan of Hafiz*, tr. Gertrude Lowthian Bell, Heinemann 1897 — Project Gutenberg #74883 (public-domain primary text; read via gutenberg.pglaf.org mirror while www.gutenberg.org was in maintenance). Poems XIV and XXXII quoted.
3. Platts, *A Dictionary of Urdu, Classical Hindi, and English* (1884), DSAL: qāfiya, radīf, maqt̤aʻ, bulbul (also checked: shěʻr, gul, mat̤laʻ, waṣīyat, malāl, nigāh, inām, mahfil, shikāyat, qīmat).
- findpapers.mjs queries tried: "Urdu ghazal rose nightingale gul bulbul", "ghazal form radif qafiya Persian Urdu poetry". Europe PMC direct queries ("ghazal", "urdu AND poetry", "nightingale AND poetry AND (persian OR urdu)") found nothing on topic except a SAGE-published Ghalib paper (Indian J Psychol Med, banned publisher) — rejected.
- Rejected: Columbia/Pritchett pages (403; also franpritchett.com already used by valentine-b1 wife post), Bazyaft 2021 (page broke the fetcher, unread).

## Overlap
Read H2s + FAQs of rose-day-gift-for-girlfriend, virtual-rose-day-gift-for-girlfriend, valentine-day-shayari-for-wife, -for-husband, -for-wife-long-distance, wife-ke-liye-valentine-shayari. None explains radif/qafiya/matla or gul-o-bulbul; no line, table design or source reused (wife post used franpritchett.com Ghalib pages; this post uses the Luminos chapter and Bell's Hafez). No siblings on disk share this SERP.
