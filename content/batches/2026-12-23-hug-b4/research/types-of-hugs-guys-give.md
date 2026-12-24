# Research — types-of-hugs-guys-give (keyword: "types of hugs guys give and what they mean")

Date: 24 Dec 2026. Writer A.

## Phase 0 — first-party data
facts.md (2026-09-24 block) has no Hug Day, hugging or gender data. No line answers what a man's hug means; factsUsed left empty (accepted structural fail per BRIEF §3).

## Phase 1 — SERP
- `scripts/serp-ddg.mjs` → "no results parsed" (not retried).
- One WebSearch: "types of hugs guys give and what they mean India" (US index, not an Indian SERP). Firecrawl not used. Pages fetched with a node script to scratch.

Top 10 (as returned): elle.in (hidden meaning behind every hug a man gives you), yourtango.com (4 types of hugs men give), theknot.com (types of hugs), thehansindia.com (Hug Day 2025 types of hugs), momjunction.com (29 types), marriage.com (15 types), india.entrepreneur.com (hugging in business — off-intent), lovepanky.com (34 types), bonobology.com (16 types), pinkvilla.com (15 types).

| Page | Words | Structure / answer position | Data cited | Why it ranks | What it misses |
|---|---|---|---|---|---|
| elle.in | ~840 | 5 H2 meanings, answer in H2s, celebrity Instagram photos, 3 FAQs | "oxytocin" with no source | exact-match title, ELLE authority | mind-reading tone ("arms never lie"); no consent; no research; no India norms |
| yourtango.com | ~990 | 4 H3 types, intro then list | "20 seconds → oxytocin", unsourced | exact-match "hugs men give" | says a back hug leaves "no doubt" he is interested; no ordinary explanations |
| theknot.com | ~1,770 | 7 H3 types + "how many hugs a day" | unsourced hug-count claim | domain authority, broad intent | not about men; US wedding framing |
| thehansindia.com | ~540 | short list under news chrome | none | Indian news domain, Hug Day term | stale 2025; thin |
| momjunction.com | ~4,690 | 29 illustrated H3s, benefits, "things to consider", FAQ | some references | depth + images | not men-specific; list overload; only page with a consent-style section |

Weak count: 8 of 10 (mind-reading claims, unsourced oxytocin/20-second lines, stale year, off-intent business piece, unsourced 34-item list).

## Phase 2 — gap analysis
- Table stakes: list of hug types with a meaning each (side, bear, long, from behind, friendly/pat), FAQ.
- Gaps: no ordinary explanation beside romantic readings; no gender research; no Indian norms (same-gender hugs, cross-gender touch, elders); consent missing; stale years.
- Fan-out → H2s: types of hugs men give; what each does/doesn't mean; do men and women experience hugs differently (research); Indian context; how to read without guessing (consent); sending a hug at a distance; limits.
- Angle: only post pairing each man's hug with an ordinary explanation, a measured gender difference (Berretz 2022) and a touch-allowance study (Fukuoka 2025), plus Indian norms and consent.

## Phase 3 — sources (all fetched)
1. Berretz et al. 2022, PLOS ONE (PMC9116618, CC BY) — full text read. n=76 heterosexual young adults (36 M / 40 F, mean age 22.3), Ruhr University Bochum; 20-s partner embrace before SECPT; reduced cortisol response in women, none in men; no BP/affect difference.
2. Fukuoka et al. 2025, Molecular Autism (BMC; PMC12107774, CC BY-NC-ND) — full text read. 70 autistic + 70 TD Japanese adults; autistic adults allowed less touch from all network members except children and female friends; bond strength correlated with touch area in both groups.
3. SBS Cultural Atlas, Indian culture: greetings — read. Hug kept for close family/friends of same age group and gender; some Muslim or Hindu men and women avoid touching opposite gender; wait for a woman to offer her hand.
- Considered and dropped: Packheiser et al. 2019 (Psychological Research, paywalled; 2,500+ adults rightward embrace bias) — already used for the same point in hug-b1/hug-day-quotes. Suvilehto 2015/2019 and Krahé 2024 — over-used in Hug Day posts. Dueren 2021 (Acta Psychologica, Elsevier) — banned publisher. Van Rossum 2026 (Am J Men's Health, SAGE) — banned publisher.
- Queries tried (Europe PMC/Crossref): "gender differences hugging behaviour"; TITLE hug/embrace AND men/gender; "inclusive masculinity" OR homohysteria; touch AND India AND gender.

## Checks
capcheck, jcheck, verify-batch run 24 Dec 2026: own slug clean except factsUsed 0 (structural). ngram: 0 shared 8-grams.


## Phase 8 remediation note
Phase 8 (24 Dec 2026): India section rebuilt as prose using only the Cultural Atlas cross-gender point (page now credited to Chara Scroope 2026 / Mosaica, not SBS); template lines reworded to template-spec features with full tier names; Berretz 2022 kept here only (cluster owner of the gender-difference finding); Fukuoka 2025 autistic-touch finding kept here only (between-friends keeps bond vs touch area). All author lists re-verified in Crossref/Europe PMC.
