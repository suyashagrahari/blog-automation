# Research — happy-rose-day-emoji-text (row 33, writer G)

Keyword: happy rose day emoji text · Phenomenon: emoji use in romantic messages · Researched 23 Dec 2026.

## Phase 0
facts.md has no emoji or Rose Day data, so factsUsed is empty and the gate fails honestly.

## Phase 1 — SERP
serp-ddg.mjs was tried once and hit a connect timeout. One WebSearch, "happy rose day emoji text India", was run on 23 Dec 2026 (US index). A script fetched the top 5 and counted Extended_Pictographic characters, leaving out © and ®.

| # | URL | What it is | Why it ranks | Where it lags |
|---|---|---|---|---|
| 1 | indiacsr.in/happy-rose-day-messages… | 2025 wishes list, ~2,300 words | Length, keyword repetition | 0 emoji on an "emoji text" query |
| 2 | oneindia.com/quotes/rose-day-wishes-c77.html | 2025 wishes | Domain authority | HTTP 410 Gone on 23 Dec 2026 |
| 3 | indiacsr.in/?p=142127 | Duplicate of #1 | Same | Same |
| 4 | business-standard.com Rose Day 2024 wishes | ~970 words | News authority | 0 emoji; stale year |
| 5 | freepressjournal.in Rose Day 2023 | ~600 words | News authority | 0 emoji; stale |

The rest: indiatvnews 2026 colours and wishes, an Apple sticker app, an asianetnews web story, astroyogi and geeksforgeeks. vedantu.com/blog/rose-day ranked 12th; it uses 🌹×5, 💖×3 and ✨×4 but gives no guidance. Weak or off-intent: 10 of 10.

Table stakes: copy-paste lines with emoji, and rose emoji art.

Gaps closed:
- 8 original lines that end in the emoji and use 2 at most.
- 2 art pieces, each with an emoji count, plus a warning that they are read aloud.
- A 5-row table with code point, emoji version, and spoken names in English and Hindi from CLDR 49.
- The fact that Unicode has only one rose emoji, with coloured-heart workarounds and their versions.
- The U+FE0F black-heart fix, sourced to the Unicode files.
- RNIB's screen-reader limits.
- Evidence for emoji-as-punctuation (Ge & Herring 2018).
- When not to use emoji.

## Phase 3 — sources (fetched 23 Dec 2026)
- **Ge & Herring 2018**, "Communicative functions of emoji sequences on Sina Weibo", *First Monday* 23(11), DOI 10.5210/fm.v23i11.9413. Read in full from firstmonday.org/ojs/index.php/fm/article/download/9413/7610.
  - 269 posts with emoji sequences: 211 by celebrities and 58 user comments.
  - More than 90% of the sequences were analysable as speech acts or rhetorical relations.
  - Table 1: Claim 43.5%, Desire (hope, wishes, promises) 13.8%.
  - Discussion: "the use of hearts, roses, and smiling face emoji as utterance endings suggests a trend toward using emoji as punctuation".
  - Not romance-specific; applied only to placement.
- **RNIB**, guide-to-accessible-social-media, emoji section: users hear the full name of every emoji; one emoji per post, two at most; don't use emojis one after another or between every word. This is the second post to cite the URL (font-style used its fancy-font section), so the URL is now at cap 2.
- **Unicode 17.0.0 emoji-variation-sequences.txt**: "2764 FE0E ; text style; # (1.1) HEAVY BLACK HEART" and "2764 FE0F ; emoji style".
- **Unicode 17.0.0 emoji-data.txt** (2025-07-25):
  - 1F339 🌹, 1F490 💐 and 1F48C 💌 have Emoji_Presentation and are E0.6.
  - 2764 ❤ is E0.6 and has no Emoji_Presentation.
  - 1FAF6 🫶 is E14.0 and is also an Emoji_Modifier_Base.
- **Unicode 17.0.0 emoji-test.txt** (2025-08-04):
  - Flowers: only one rose, 🌹 E0.6, plus 🥀 E3.0 wilted flower.
  - Hearts: 💛 and 💜 E0.6, 🧡 E5.0, 🤍 E12.0, 🩷 E15.0.
- **CLDR annotations, cldr-json 49.0.0** (hi and en annotations.json), tts names:
  - 🌹 गुलाब / rose
  - ❤ लाल दिल / red heart
  - 💐 फूल, फूलगुच्छ / bouquet
  - 💌 प्रेमपत्र / love letter
  - 🫶 हाथों से बना दिल का चिह्न (6 words) / heart hands
  - Also 🌿 herb and 🎀 ribbon.

Rejected:
- Romantic-emoji papers on Europe PMC were all PLOS ONE (at batch cap) or Frontiers (banned).
- SAGE and Elsevier emoji papers are banned.
- The CLDR HTML chart was not used because it has no single-code-point rows for 🌹.

## Overlap
- chocolate-day-emoji (emoji-test.txt latest, UTS #51, a 2019 study) and teddy-bear-emoji-meaning (Emoji-SP, L2/17-273): emoji-test.txt is used here only for a different point, the single rose and the heart versions.
- flower-emoji-meaning-in-chat covers 🌹 meanings; this post covers spoken names and rendering instead.
- propose-day-wishes-with-emoji: lines are original; ngram check gives 0 shared 8-grams.
- No emoji-test.txt code-point or year table is repeated from siblings.
