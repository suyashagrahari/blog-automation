# Research brief — hug-day-images-bengali (row 14, writer C)

Keyword: hug day images bengali · Phenomenon: Bengali visual greeting culture · Date: 23 Dec 2026

## Phase 0 — first-party data
No Hug Day / Bengali / Valentine data in facts.md — factsUsed = []. First-hand substitute: stroke thickness. hb-view (HarfBuzz 15.2) PNG at 400 px; pure-Python PNG decode (scratch hug-day-images-bengali-stroke.py); per ink pixel min(horizontal run, vertical run); percentiles. Text: আলিঙ্গন দিবসের শুভেচ্ছা (bn) vs "Happy Hug Day" (en), same font.

| Font | Bn median px (wght 400) | En median px | Bn/En | Bn p10 400 → 600 |
|---|---|---|---|---|
| Noto Sans Bengali (Google, 2020-11-19) | 31 | 36 | 0.86 | 28 → 38 |
| Anek Bangla (Ek Type, 2022-02-09) | 31 | 33 | 0.94 | 25 → 38 |
| Baloo Da 2 (Ek Type, 2016-01-20) | 28 | 33 | 0.85 | 24 → 34 |
| Mina (Suman Bhandary, Natanael Gama, Mooniak; Regular) | 29 | 30 | 0.97 | 25 |
| Atma (Black Foundry; Regular) | 26 | 31 | 0.84 | 22 |
At 100 px the same pattern held (integers 5–8 px). /400 → % of font size in post. 600 vs 400 p10 gain: 36%, 52%, 42%.

## Phase 1 — SERP
serp-ddg.mjs (in-en) parsed nothing. One WebSearch "hug day images bengali India" (US index, 9 links): 4 Pinterest pins · craftyartapp 99+ images · bengalimasti 2026 Bangla SMS/pic · wishutsav wish maker · Wikipedia National Hugging Day · instantcopypaste AI prompts (page now home decor).

| Page | Format | Why it ranks | Lags |
|---|---|---|---|
| bengalimasti | ~1,340 w, 14 img; Bengali SMS/status/quotes | Bangla long-tail | title 2026, body 2021/2024; no image advice |
| craftyartapp | ~4,890 w, 38 img; English designs | image volume | no Bengali typography, "free" claims |
| wishutsav | ~620 w; generator | 2027 date | no Bengali lines visible |
| instantcopypaste | ~435 w | stale ranking | content gone |
| Pinterest pin | ~120 w | image authority | no text |
Weak 9/9. Gaps: Bengali weight/size advice, original lines with Roman + gloss, consent.

## Phase 2 — angle
Only post that measures Bengali vs English stroke thickness in 5 OFL fonts and turns it into a weight setting; 6 original lines; peer-reviewed stroke-width statement.

## Phase 3 — sources
- Negiloni et al. 2018, Indian J Ophthalmol 66(5):641–646, PMC5939153 (OA, full text read via Europe PMC XML). Discussion sentence on minimal stroke width in Urdu, Bengali, Assamese — quoted exactly. Linked as pmc.ncbi.nlm.nih.gov (Telugu sibling links europepmc for the Telugu 0.14 logMAR point; different point here). Journal count in batch: 2.
- fonts.google.com/specimen/Noto+Sans+Bengali (github.com at domain cap 3 in hug-b3 after my Telugu/Tamil/Marathi posts).
- DSAL Biswas: চাদর p.355, আঁচল p.97, আড্ডা p.107 (linked); উষ্ণ p.173 (~তা warmth), ভরসা p.807, দূর p.511 (checked, not linked). ওম dropped (not in Biswas; en.wiktionary: modern = alt. of ওঁ).
- Overlap avoided: হাগ warning (caption-bengali), Biswas hug verbs (quotes-bengali, wishes-girlfriend-bengali), juktakkhor/khanda ta/W3C beng-gap (promise/propose images), Bijoy vs Unicode + METADATA (teddy images), Tagore বাহু (shayari-bengali sibling), kin words (wishes-bangla sibling). "Head on your chest" line dropped after collision with hug-day-quotes-bengali.

## Searches used
WebSearch 1 (SERP). serp-ddg 1 (empty). Europe PMC full-text fetch 1. DSAL lookups 10. Firecrawl not used.
