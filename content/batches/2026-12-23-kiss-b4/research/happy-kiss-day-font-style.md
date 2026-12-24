# Research brief: happy-kiss-day-font-style (row 9, writer B)

- Keyword: "happy kiss day font style"
- Phenomenon: Unicode styled text and accessibility
- Date: 24 Dec 2026
- Kiss Day 2027: Saturday 13 Feb (day 7 of 8)

## Phase 1: SERP
- `scripts/serp-ddg.mjs` ran once but parsed no results.
- One WebSearch, "happy kiss day font style" (US index). Top 10:
  - fontspace kissing category
  - fontspace kiss collection
  - 1001fonts Warm Kisses
  - befonts Warm Kisses
  - 1001fonts valentines category
  - myfonts Every Little Kiss
  - creativemarket Happy Valentines Day
  - justcreative best valentines fonts
  - kapwing best fonts for Valentine's Day
  - myfonts Happy Valentine
- Read in full: kapwing and justcreative.
- Not read: fontspace returned 403; the rest are font directories or marketplaces, judged from their snippets.
- Weak results: 8 of 10.
- Gap: no page explains copy-paste Unicode "fonts", what screen readers say, or Devanagari, and none mentions Kiss Day specifically.

## Phase 2: angle
- Two meanings of "font style".
- A timed listening test of 12 copy-paste styles in two macOS voices.
- Why fullwidth and small caps fail.
- Synthesiser dependence (Tradumàtica paper).
- No Devanagari mathematical letters.
- A 4-habit styling rule.
- The brief requires this to be distinct from the calligraphy row; it is a digital-text post with no hand lettering.

## Phase 3: sources (fetched 24 Dec 2026)
- **Tradumàtica 22 (2024): 426–449.** García-Garcinuño & Torres-del-Rey, UAB, peer-reviewed, CC BY. Full PDF read (24 pp).
  - The synthesiser, not the screen reader, generates the audio. Examples: Eloquence for JAWS, eSpeak for NVDA.
  - Combinations tested: JAWS, NVDA, VoiceOver (Mac and iOS), and TalkBack with Samsung TTS.
  - Language switching in speech was sometimes erratic (from García 2020 data).
  - Not cited anywhere else in the corpus.
- **unicode.org UFF00.pdf:** "Fullwidth ASCII variants", with a `<wide>` decomposition for each letter.
- **unicode.org U1D00.pdf:** "non-IPA phonetic extensions, mostly for the Uralic Phonetic Alphabet". The chart says: "For general text, use regular Latin, Greek or Cyrillic letters with markup instead."
- **Local check (Python unicodedata, Unicode 17.0):** 1,152 characters named "MATHEMATICAL". They cover Latin, Greek, Arabic and digits; none is Devanagari.
- **Rejected:**
  - RNIB, TR25 and OFL (rose already used them).
  - U1D400 chart and WCAG images-of-text (chocolate used them).
  - MDPI Electronics 2021 image accessibility review (off-angle).
  - The ACM SIGACCESS items (the DL blocks fetching).

## First-hand test (macOS 26.5.1 `say`, 24 Dec 2026)
Clip durations were measured with ffprobe.

| Style | Rishi (en-IN) | Samantha (en-US) |
|---|---|---|
| Plain | 0.90 s | 1.05 s |
| Bold script | 0.90 s | 1.05 s |
| Circled | 0.90 s | 1.05 s |
| Bold, fraktur bold, monospace, strikethrough | — | 1.05 s |
| Double-struck | — | 1.00 s |
| Small caps | 0.76 s | 0.84 s |
| Fullwidth | 0.01 s | 0.01 s |
| Spaced letters | 2.48 s | 2.46 s |

Single-word probes:
- "Happy Ｋｉｓｓ Day" timed the same as "Happy Day": 0.66 s (Rishi) and 0.76 s (Samantha).
- In Rishi's voice, "Kɪꜱꜱ" timed the same as "K" (0.26 s) and "Dᴀʏ" the same as "D" (0.35 s).
- "#𝓚𝓲𝓼𝓼𝓓𝓪𝔂" timed the same as "#KissDay" (0.47 s).
- 💋 timed the same as "kiss mark". This is not used in the post, because rose emoji-text already covers emoji names.

Limitations:
- This is the speech engine only, not VoiceOver or TalkBack themselves.
- Results are inferred from clip duration; nothing was transcribed.

## Overlap checks
- ngram: 0 shared 8-word runs. Rephrasing was needed in the template lines and the date lines.
- Twins avoided:
  - rose font-style: UTF-8 table, Letterlike holes
  - chocolate stylish-name: NFKC table
  - teddy font-styles: font list
  - teddy best-wishes: WhatsApp formatting
  - rose emoji-text: emoji names read aloud
- Sister batches (promise-b5, hug-b4/b5, kiss-b5) have no font, calligraphy or PNG post on disk yet.
- capcheck: none at cap. jcheck: no journal at 3+. verify-batch: 48/2, failing only on factsUsed (structural).
