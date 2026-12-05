# Research brief: rose day images with name and photo

Row 98 · slug `rose-day-images-with-name-and-photo` · batch 2026-12-05-rose-b2 · written 2026-12-05

## Phase 0: first-party data
No Rose Day or image-export data exists in facts.md. Used platform-wide lines only, all byte-verbatim:
- 48.3% of shared pages are opened on a phone (27,725 of 57,456 views), measured 2026-09-24 (first 150 words)
- Median gap between first save and last edit: 2.5 hours, sampled on the apology dashboard, n=1,396 (first 150 words; disclosed as apology-dashboard sample)
- 48.4% of views on a touch device; 90.9% of started pages published; 38.5% password-protect (table and limits section)

## Phase 1: SERP (1 WebSearch, US, 5 Dec 2026, 20 results)

| Rank | URL | Read? | Main points | How written | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1,2,3,5,6,7,8 | canva.com/photos/s/rose/ (+ pagination) | 403, judged from URL/title | Stock rose photo search | Image grid | Domain authority, "rose" photos | No name/photo steps, competitor |
| 4 | capcut.com/explore/rose-day-photo-love | Full | ~150-word promo paragraph, template grid with use counts (1.5M, 1M) | Gallery, no steps, promises lighting tips but gives none | Authority, exact phrase, template intent | No sizes, file size, script help, date; competitor |
| 9 | unsplash.com/s/photos/one-rose | Full | ~5.5k rose photos, Unsplash+ paywalled items mixed in | Grid, no prose | "rose photo" authority | Nothing Rose Day or name-related |
| 10 | thequint.com happy-rose-day-wishes-quotes-images | Full | Intro (7 Feb, first day of Valentine week), 4 quoted wishes | ~300 words, answer buried, published 06 Feb 2021 | News authority, "images" in title | Stale 2021, no images with names, no steps |
| 11 | thequint.com rose-day-2023 shayari… | Full (5th readable) | Colour meanings, 10 quotes incl. celebrity attributions | List, 2023 | Authority, keyword-stuffed title | No how-to; yellow=friendship stated flatly |
| 12 | republicworld.com national-rose-day-images 2020 | Full | Instagram embeds for US National Rose Day, 13 June 2020 | Gallery | Phrase match | Wrong occasion |

Weak count in top 10: 10 of 10 for the make-it-yourself intent. No page gives steps, crop/export sizes, file size, or Indian-script font help.

## Phase 2: gap and angle
- Table stakes: Rose Day date (7 Feb), images to share, "customise with text".
- Gaps closed: step-by-step making with numbers; name band and minimum text size; why Devanagari/Tamil/Bengali names break (Unicode shaping, W3C syllable spacing, Tamil final virama); export format and file size; self-made value research; when a page beats an image; when neither fits.
- Fan-out → H2s: what is it; steps; why names break; export comparison; does self-made mean more; page vs image; wrong choice.
- Angle: wins by being the only post that walks through making the image yourself, with script-rendering guidance sourced from Unicode and W3C and a sized export, using SubhSandesh's 48.3% phone-open share and 2.5-hour edit gap.
- Distinct from row 78 (girlfriend images: platform size table, Noto/OFL, copyright) and row 87 (wishes with name and photo: light, consent, storage). No size-per-platform table, no consent section, no copyright section here.

## Phase 3: sources (all fetched)
1. Marsh, Gil & Kanngiesser 2022, Developmental Psychology 58(4):662-670, europepmc PMC8958763, full text read (APA Open Access). 128 children 5-6 (64 Bristol, 64 Pune), IKEA effect eta2p = .19, held for collaborative and individual builds. Journal at 0 posts before this one (jcheck).
2. Zhang & Epley 2012, J Exp Psychol Gen 141(4):667-681, europepmc MED/22774790, abstract only (paywalled). Thoughts raise appreciation only when receivers are triggered; givers mispredict; thoughts count for givers via connection. Journal now at 3/3, paper at 2/2 in this batch.
3. Unicode FAQ: Indic Scripts and Languages (unicode.org, exempt, undated): nine major scripts; patni cluster stored as C+virama+C, ligature or half-form; GSUB/GPOS needed; Noto and Nirmala UI.
4. W3C Indic Layout Requirements WD 29 May 2020 (w3.org, exempt): स्कूल = 2 syllables / 3 grapheme clusters; spacing between syllables; Tamil words ending consonant+virama.

Searches tried for the phenomenon (findpapers): "handmade gift perceived effort recipient appreciation", "effort heuristic perceived effort value judgment", "IKEA effect labor leads to love", "gift giving thoughtfulness recipient", "thought that counts gift exchanges", "homemade handmade gift recipient", "personalized gift customization giver recipient", "self-made products valuation IKEA effect children", "gift sentimental value relationship signal", "costly signaling gift romantic". Rejected: Norton et al. 2012 IKEA effect (Elsevier, banned), Frontiers/SAGE hits (banned), Kirchler & Palan 2018 Exp Econ (compliments vs tips; too far from self-made gifts).

Not cited: WhatsApp Help Center pages (JS-rendered, HTTP 400 on fetch), so no WhatsApp limit or compression claim is made.
