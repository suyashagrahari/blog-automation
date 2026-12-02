# Research brief — valentines-day-dinner-at-home (PLAN row 118)

- **Targeted query:** valentine's day dinner at home (SERP measured as "valentines day dinner at home", 1 WebSearch, US, 2 Dec 2026)
- **Anchor (PLAN):** valentine's day ideas for her at home — not measured (1-search budget). PLAN lists the anchor as the row keyword; the slug and task target dinner, so `batchMeta.keyword` is the dinner query.
- **Lane:** cooking a Valentine's dinner at home — menus by skill, prep timeline, ₹/$ cost, allergy swaps, government food-safety figures. Row 119 owns breakfast in bed; b1 `valentines-day-ideas-at-home` (idea 2 "cook the first meal you ever shared") and b3 `valentines-day-surprise-at-home` overlap — no idea, source or table design reused.

## Phase 0 — first-party facts
No food or Valentine's data in facts.md. Used, labelled: Raksha Bandhan 2026 lead time (n = 89, nearest occasion analogue: 49.4% built on the day, 27.0% day before) to argue for a Thursday start; 48.3% phone opens (keep invitation pages short); love-gf 29.7% of views. Gate passes on count, but relevance is analogue — recorded in structuralLimitations.

## Phase 1 — SERP (top 10)
| # | URL | Read? | Words / date | Covers | Why it ranks | Lags |
|---|---|---|---|---|---|---|
| 1 | aol.com 20-valentines-day-dinner-ideas | no (404/403) | — | 20 dishes | syndication authority, exact title | unreadable |
| 2 | foodnetwork.com valentines-day-dinner-recipes | jina | 39 slides; pub 2023-01-30, upd 2026-01-14 | lasagna, lobster, steak frites, mussels | brand, exact phrase in H2, refreshed | no cost/allergy/temps/timeline; US only |
| 3 | cbsnews.com miami valentines-day-dinner-recipes | yes | ~1,100; 2018-01-19 | recipe list | domain authority | stale; nothing practical |
| 4 | yahoo.com 50 dinner ideas | yes | ~2,900; 2025-01-30 | 50 dishes | authority, long list | no cost/allergy/timeline |
| 5 | aol.com 19-recipes-perfect-valentines-day | no (404) | — | menu roundup | syndication | unreadable |
| 6 | aol.com dinner-ideas-most-romantic | no (404) | — | roundup | syndication | unreadable |
| 7 | loveandlemons.com | yes | ~1,400; 2026-02-11 | 20 veg-leaning dinners | brand, fresh | no cost/allergy/timeline |
| 8 | romper.com at-home dinner recipes | yes | ~1,300; 2024-02-02 | 17 mains, meat-heavy | exact slug, numbered H2s | no temps for meat, no cost |
| 9 | mic.com dinner-at-home menu | yes | ~800; 2017-02-08 | 4-course menu | title match | stale |
| 10 | wholefoodsmarket.com dinner spread | yes | ~700; undated | retailer menu | retailer authority | shop-led |

Observation (7 readable): 0 mention allergies, 0 give costs, 0 give safe temperatures, 0 address India/₹, 0 give a dated timeline; 2 date from 2017–18. Prior-post overlap: 0 URLs.

## Phase 2 — gap and angle
- Table stakes: menu ideas for two, mains + dessert, make-ahead tip.
- Gap: cost, timing, allergens (incl. US-vs-India list differences and kiss transfer), cooking temperatures, Indian/vegetarian menus.
- Fan-out: easy menu for beginners; cost in India; how far ahead to prep; allergy and kissing; vegetarian; sesame labelling in India; meat temperatures; make-ahead dessert; is home cooking healthier.
- Angle: see `batchMeta.angle`.

## Phase 3 — sources (all fetched)
1. Bahna 2023, J Food Allergy — europepmc PMC11250454 (full text read; CC BY-NC-ND, cited only): saliva transfers allergens via kissing; peanut case 2 h after eating despite brushing/gum.
2. Trubek et al. 2026, Curr Environ Health Rep — europepmc PMC13179914 (abstract only): cooking skill/frequency/confidence associated with diet quality.
3. FDA "Food Allergies: What You Need to Know" — 9 major allergens, sesame effective 1 Jan 2023.
4. USDA FSIS Safe Minimum Internal Temperature Chart (via r.jina.ai) — 145/160/165°F lines.
5. FSSAI Labelling & Display Regulations 2020 compendium (23 Sep 2021) — reg. 5(14) eight allergen groups, oil exemption, no sesame.

No open-access study on couples cooking together and wellbeing found; queries listed in structuralLimitations. jcheck: J Food Allergy 0, Curr Environ Health Rep 0. capcheck clean.
