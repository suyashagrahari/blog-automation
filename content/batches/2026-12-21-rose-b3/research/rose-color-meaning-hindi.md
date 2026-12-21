# Research brief — rose-color-meaning-hindi (row 111, writer F)

Keyword / anchor: rose color meaning in hindi · language hi · phenomenon: floriography (language of flowers)

## Phase 0 — first-party data
facts.md (current block, 2026-09-24) has no Rose Day, colour or language data. Two lines genuinely bear on sending a rose colour:
- #2 page type: digital bouquet (/bouquet-gf), 1,190 pages, 22.9% (in first 150 words)
- 48.3% of shared pages opened on a phone (template section)
Gate fails honestly at 2 (BRIEF §3 expects this on language rows).

## Phase 1 — SERP (21 Dec 2026)
`node scripts/serp-ddg.mjs "rose color meaning in hindi" --region in-en --n 10` returned 10 results (DuckDuckGo HTML, not Google). No WebSearch used.

| # | URL (domain) | Type | Answer position | Sources | Date shown | Why it ranks | What it misses |
|---|---|---|---|---|---|---|---|
| 1 | navbharattimes.indiatimes.com | Hindi news, one H2 per colour | colour list starts after 1 para | none | URL 2020, byline 7 Feb 2023 | domain authority, exact Hindi phrasing | no source, no history, no word origins; white = new romance |
| 2 | uptoword.com | machine dictionary | "rose color" = गुलाबी रंग at top | none | n/a | exact-match URL | flower meanings entirely |
| 3 | shabdkosh.com | dictionary | — | — | — | fetch failed (redirect loop); read #6 instead | — |
| 4 | bharatexpress.com | Hindi news, bold sub-heads | near top | none | 7 Feb 2026 | fresh-ish, clear list | no source; white = truth/purity/apology; yellow = friendship + new start |
| 5 | timesnowhindi.com | Hindi news | after long intro | none | 7 Feb 2025 | domain authority | red and white paragraphs word-for-word same as #1 (copied) |
| 6 | livehindustan.com | Hindi news, short | immediate | none | 6 Feb 2022 | domain authority | white = peace/apology, pink = liking/friendship, black = enmity, no source |
| 7 | dict.hinkhoj.com | dictionary | — | — | — | not read | off-intent |
| 8 | amarujala.com | photo gallery | — | — | 2025 | not read | — |
| 9 | shabdkosh.com (en) | dictionary | — | — | — | not read | off-intent |
| 10 | bhaskarhindi.com | Hindi news | — | — | 2026 | not read | — |

Weak tally: 10/10 (4 dictionary pages off-intent for flower meanings; 6 news pages dated 2020–2026, no source for any meaning). Contradictions measured among the 4 news pages read: white = new romance (#1, #5) vs truth/peace/apology (#4, #6); pink = thanks (#1) vs friendship (#6) vs tenderness (#4).

Body language: top results are Hindi-script news pages, so the body is Hindi (BRIEF §6), with Roman + English gloss for every colour word and copyable line.

## Phase 2 — gap analysis
- Table stakes: colour-by-colour list (red, yellow, pink, white, orange, purple), answer near top.
- Gaps: any source; history (French → British floriography) and that old books disagree; Hindi word origins; dictionary sense of "rose colour" = गुलाबी joined to the flower sense; Hindi-only idioms; honest "not Indian tradition"; 2027 date.
- Fan-out: what is rose colour in Hindi; meaning of red/yellow/white/pink/purple/black rose in Hindi; where meanings come from; which to give whom; Rose Day 2027 date.
- Angle: wins by being the only Hindi page that checks every colour word in Platts 1884 + Wiktionary, adds Hindi-only material (गुलाबी जाड़ा, two-root लाल) and sets two 1832/1840 floriography books against today's contradictory Hindi pages.

## Phase 3 — sources (all fetched 21 Dec 2026)
1. Platts 1884, archive.org OCR text (DSAL timed out twice: UND_ERR_CONNECT_TIMEOUT). गुलाब "Rose-water; (in India also) a (red) rose"; गुलाबी "of roses; rose-coloured, rosy, roseate; rose-scented", s.m. "Rose-colour"; गुलाबी जाड़ा "the spring season; a mild winter"; गुलाब की पत्ती "(in poetry) thin lips"; लाल "Red (syn. surkh) … s.m. A ruby"; पीला "Yellow; pale"; सफ़ेद Persian, "White; clean, blank", ख़ून सफ़ेद होना "to grow cold or indifferent"; बैंगनी "of the colour of baingan, purple".
2. Wiktionary लाल — two etymologies (Persian red; Sanskrit lālya "to be caressed" → "dear, beloved", McGregor p. 893). Same session: पीला < पीत, बैंगनी < बैंगन, नारंगी < नारङ्ग, काला < काल ("terrible, fearful").
3. Wiktionary pink — "A color reminiscent of pinks, the flowers", from 17th c.
4. Stewart 2026, Victorian Popular Fictions 8.2 (double-blind peer reviewed, CC BY; PDF read in full): language of flowers imported to Britain from France with the 1834 translation (likely Shoberl) of de Latour's 1819 book; craze to early 20th c.; British male editors censored and rewrote French codes.
5. Wirt, Flora's Dictionary (Baltimore 1832): red full-blown "Beauty"; red bud "You are young and beautiful"; deep red "Bashful shame"; white "I am worthy of you"; white bud "A heart ignorant of love"; yellow "The decrease of love, on better acquaintance".
6. Waterman, Flora's Lexicon (Philadelphia 1840): rose "Beauty" (p. 181); white "Silence" (p. 180); yellow "Infidelity" ("yellow is the colour of infidelity"); white bud "The heart that knows not love".

findpapers.mjs queries tried: "floriography language of flowers" (found Stewart 2026), "flower symbolism meaning cultural", "basic color terms Hindi" (no OA Hindi colour-term paper).

Cross-batch checks: rose-b1 rose-day-quotes-in-hindi already used the gul + āb "rosewater" etymology from Wiktionary → not repeated. Floriography books used by earlier colour posts (Greenaway, Tyas, Dumont, Burke, Hale, Ingram, Shoberl, de la Tour) avoided.
