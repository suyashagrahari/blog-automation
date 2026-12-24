# Research brief — hug-day-images-telugu (row 11, writer C)

Keyword: hug day images telugu · Phenomenon: Indic-script typography in social images · Date: 23 Dec 2026

## Phase 0 — first-party data
facts.md (2026-09-24 vintage) has no Hug Day, Valentine-week or per-language data. No line answers "how do I make a Telugu Hug Day image", so none was used (factsUsed = []). Substituted first-hand measurement: five OFL Telugu fonts shaped with HarfBuzz 15.2 (hb-shape, 1,000 units/em) on 23 Dec 2026.

| Font | "Hug Day" | "హ్యాపీ హగ్ డే" | "స్నేహితుడా, ఈ సెల్ఫీయే సాక్షి" | lowest point below baseline | line 1 width (em) |
|---|---|---|---|---|---|
| Noto Sans Telugu | 0.954 | 1.255 | 1.260 | −0.407 | 16.98 |
| Mandali | 0.903 | 1.204 | 1.221 | −0.351 | 15.61 |
| Hind Guntur | 0.866 | 1.483 | 1.455 | −0.553 | 16.03 |
| Baloo Tammudu 2 | 0.821 | 1.493 | 1.568 | −0.542 | 18.28 |
| Gidugu | 0.547 | 0.918 | 0.983 | −0.363 | 14.77 |

Scripts: scratchpad hug-day-images-telugu-measure.py, hug-day-images-telugu-dl.mjs.

## Phase 1 — SERP (scripts/serp-ddg.mjs, in-en, 23 Dec 2026 — worked first try)
1. telugu.samayam.com 2019 gallery · 2. sharechat tag (listing) · 3. pinterest (listing) · 4. telugu.timesnownews.com 2024 HD images · 5. pinterest (listing) · 6. instagram reels (listing) · 7. telugu.samayam.com 2020 · 8. telugu.boldsky.com 2025 · 9. telugu.webdunia.com 2020 · 10. telugu.news18.com 2023 gallery

| Page | Length / format | Answer position | Why it ranks | Where it lags |
|---|---|---|---|---|
| Samayam 2019 | ~1,100 words incl. chrome, 15 img tags, Telugu quotes on images | images from the top | exact-match title, Telugu news domain | 2019 date; no fonts, licence, consent, Roman |
| Times Now Telugu 2024 | ~500 words, 28 img tags, English H2s repeated | gallery | "HD Images … Free Download" title | no licence stated for download; year stamp |
| Samayam 2020 | ~680 words, 11 img tags | intro on why Hug Day is special | domain + title | oxytocin claim, no study; 2020 |
| Boldsky 2025 | ~990 words, 41 img tags | wishes list | status/stories in title | no make-your-own; 2025 |
| Webdunia 2020 | ~940 words, 27 img tags | essay then images | domain | oxytocin, no sources; 2020 |
| (also) News18 Telugu 2023 | 30 img tags | gallery | domain | oxytocin, 2023 |

Table stakes: Telugu-script lines, the 12 Feb date, partner focus, image-ready lines. Gaps: make-your-own steps; font and line spacing for stacked letters; licence; consent for posting hug photos; Roman + gloss for non-readers; family/friend lines; stale years.
Weak count: 10/10. Language: top 3 are Telugu-script pages — body kept English with Telugu lines in three forms (deviation recorded).

## Phase 2 — angle
Wins by being the only post that measures how tall Telugu text stands on an image in 5 OFL fonts and pairs that with 8 original photo-specific lines and a peer-reviewed legibility finding.
Fan-out: which font; why letters get cut; how big; can I download gallery images; lines for spouse/family/friend; Happy Hug Day in Telugu; consent for posting.

## Phase 3 — sources (all fetched 23 Dec 2026)
- Negiloni et al. 2018, Indian J Ophthalmol (PMC5939153, Medknow, OA) — full text read: 7-language logMAR charts; Telugu/Kannada/Bengali median 0.14 logMAR vs English (P<0.001); font = most common newspaper/textbook font; sample size 32. Scholarly item. (Also planned for hug-day-images-bengali, different point: stroke width — URL cap 2.)
- Brown 1903 via DSAL: నీడ p.668 (నాతోడునీడ idiom), హత్తు p.1389, వెచ్చ p.1213; also checked సాక్షి p.1326, ఒడి p.208, గట్టి p.351 (not linked). Dictionary = verification only.
- github.com/google/fonts ofl/ — METADATA: all five OFL; designers recorded.
findpapers queries tried: "Telugu script font legibility reading", "Indic script text in images social media", "Telugu akshara reading"; Europe PMC query Telugu AND (font OR typography OR glyph OR script). The Akshara handbook chapters (Springer 2019) are not OA. PMC9025185 (Telugu fonts) avoided — already used in 2 posts for the font-count point.
Avoided from priorOverlap/siblings: hug-day-quotes-telugu lines (home, office, years-married, message-as-hug, may-I-hug), promise-day-images-telugu design (conjunct tests, Microsoft shaping, 5-font metadata table), hug-day-wishes-telugu lines.
