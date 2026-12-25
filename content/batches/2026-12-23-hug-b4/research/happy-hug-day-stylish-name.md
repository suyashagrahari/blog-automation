# Research brief — happy-hug-day-stylish-name (row 38, writer H)

Keyword: happy hug day stylish name · Phenomenon: Unicode stylised text and accessibility · Date: 25 Dec 2026

## Phase 1 — SERP
serp-ddg.mjs parsed no results; one WebSearch ("happy hug day stylish name India", US index). The whole top 10 is off-intent (Hug Day galleries, a brand roundup, a gift listing). Four fetched.

| # | Page | Words | Answer position | Format | Dates | Why it ranks | What it misses |
|---|---|---|---|---|---|---|---|
| 1 | asianetnews 2025 7 ways | ~1,250 | n/a | Gallery of ideas | 2025 | Domain authority, "Hug Day" match | No names, fonts or Unicode |
| 2 | asianetnews 2026 why celebrate | ~1,200 | n/a | Explainer gallery | 2026 | Freshness | Same |
| 3 | socialsamosa 2024 | ~420 | n/a | Brand roundup | 2024 | Industry site | Same |
| 4 | thehansindia 2025 types of hugs | ~750 | n/a | List | 2025 | News authority | Same |
| 5 | asianetnews 2022 quotes | ~1,350 | n/a | Gallery | 2022 | Old authority | Same |

Weak count: 10 of 10 (off-intent).

## Phase 2 — Gaps
Nothing on the intent ranks. Gaps closed: what generator letters are; dated test of search and sorting (Node 22.20 / ICU 77.1); emoji-first sorting trap; readability of decorative letterforms; screen-reader/emoji note; 12 name-first frames; Devanagari note; consent for couple names; timing.
Avoided (owned by earlier stylish-name/font posts): UTF-8 bytes, NFKC, macOS voice timing, Letterlike Symbols, Tigwell CHI 2020, Unicode ch. 22 maths rule, RNIB, TR39, TR25.

## Phase 3 — Sources (all fetched)
- UTS #10 v18.0.0 (2026-08-31), Table 17 tertiary weights for <font> variants.
- Argilés et al. 2026, Ophthalmic & Physiological Optics (Springer, CC BY), PMC13368950 — full text read; n=46 children, six fonts.
- NSW Government accessibility toolkit (social media) — fonts and emoji guidance (same URL used in happy-hug-day-hashtags for a different point: camel case).
- Own test scripts: Node 22.20.0, ICU 77.1, 25 Dec 2026.
findpapers queries: "good fonts for dyslexia italic sans serif reading", "Unicode mathematical alphanumeric symbols social media", "screen reader social media accessibility blind users study", "decorative text styling readability cursive script font legibility", "italic font reading speed", "font legibility low vision reading typeface study", "dyslexia font reading performance". Rello & Baeza-Yates 2013 (ACM) and Richardson 2022 (Springer book) could not be fetched (Cloudflare 403 / 503).


## Phase 8 (25 Dec 2026) — reproducible string test

Run with Node v22.20.0 (ICU 77.1); output reproduced every table cell.

```js
console.log(process.version, process.versions.icu);
const st=["Riya 🫂 Happy Hug Day","🫂 Riya 🫂","𝐑𝐢𝐲𝐚 · 𝐇𝐚𝐩𝐩𝐲 𝐇𝐮𝐠 𝐃𝐚𝐲","𝓡𝓲𝔂𝓪 · 𝓗𝓪𝓹𝓹𝔂 𝓗𝓾𝓰 𝓓𝓪𝔂","𝗥𝗶𝘆𝗮 · 𝗛𝗮𝗽𝗽𝘆 𝗛𝘂𝗴 𝗗𝗮𝘆","𝚁𝚒𝚢𝚊"];
const base=["Aman","Kabir","Meera","Riya","Zara"];
const c=new Intl.Collator("en");
for(const s of st){const l=[...base,s];const raw=[...l].sort();const icu=[...l].sort(c.compare);console.log(JSON.stringify(s),"hug:",s.includes("Hug"),"| raw:",raw.indexOf(s),"| icu:",icu.join(","));}
```
