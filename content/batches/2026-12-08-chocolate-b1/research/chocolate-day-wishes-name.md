# Research brief — chocolate-day-wishes-name (row 15)

- **Keyword / anchor:** chocolate day wishes with name
- **Phenomenon:** own-name processing and attention (why our own name grabs us)
- **Checked:** 2026-12-08. Chocolate Day 2027 = Tuesday 9 February 2027 (63 days from Tue 8 Dec 2026; 9 weeks exactly).

## Phase 0 — first-party data
No Chocolate Day / Valentine data in facts.md. Used (verbatim in `factsUsed`): 48.3% phone opens; 38.5% password-protect; 2.5 h median first-save-to-last-edit (apology dashboard, n=1,396); Raksha Bandhan 2026 lead time (disclosed in body as a different occasion, n = 89). The two platform-wide lines in the first 150 words bear directly on the name/privacy question (names show in a phone preview; password use).
First-hand product facts (code read 2026-12-08, not template-spec): share address = account username + `randomUUID()` shareId (server/src/models/AppPage.ts:371); share pages `robots: index false` (client/lib/seo.ts getSharePageMeta); preview title `🍫 Chocolate Day for <recipient> from <sender>` for Normal/Premium (TEMPLATE_TYPE_INFO); Ultra falls back to the generic label but still names both; only Kiss Day templates use a neutral preview.

## Phase 1 — SERP
1 WebSearch (US-only). DuckDuckGo kl=in-en → bot challenge. Bing cc=in → off-intent (Wikipedia Chocolate, Blinkit, Zomato), not used. keyword-inventory.csv gives only archetype URLs (canva, americangreetings, gifft.me) — the true India "with name" SERP is probably name-on-image generators; unmeasured, so the post makes no claim about them.

| # | Page | Words / structure | Answer position | Format | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | thequint 2024 "50+ wishes" | ~900; H1 + 1 H2 list | Date in para 1 | Bullets, images, no FAQ, no sources | Authority, exact match, annual republish | 2024; no name slot; generic lines |
| 3 | thequint 2023 | ~500; list + quotes | Date in para 2 | Bullets + blockquoted quotes | Authority | Stale; unsourced quotes ("Elaine Gonzales"); no names |
| 8 | business-standard 2024 | ~450; numbered 10 | Date in standfirst | Numbered list, byline | Authority, tidy list | Says "personalised message" but no method; 2024 |
| 10 | riyabhorkar.com | ~3,000; H2 per audience | Date para 2 | First person, 150+ lines, 3-part formula | Breadth, 2026 upload, audience split | Names only as "a nickname" example; no positions, acrostic, research or privacy |
| 11 | asianetnews 2025 | ~250; gallery | — | 10 image slides | Gallery intent | Thin; no name slot on image cards |

Skipped: #2 geeksforgeeks (redirects to homepage), #6/#9 World Chocolate Day (7 July, off-intent), #4/#5/#7 duplicates or near-duplicates of read pages.
**Weak count:** 10 of 10 weak for "with name" (0 of 10 offer a name slot, placement method, acrostic or privacy note); 9 of 10 carry a past year in the title.
**Sibling overlap:** 4 top-10 URLs shared with chocolate-day-wishes → sharpened to the name-only sub-intent.

## Phase 2 — gaps
- Table stakes: date line (9 Feb 2027), ready-to-send lines, audience split (partner / crush / family / friends).
- Gaps closed: where the name goes and why; [Name] fill-ins; acrostic method with a verified public-domain model; pet name vs real name vs relationship name; what a name in a URL / preview card reveals; crush consent; misspelling risk.
- Fan-out → H2s: why names work; wishes with name; acrostic; which name form; link privacy; sending as a page + timing; when it's wrong.
- Angle: see `batchMeta.angle`.

## Phase 3 — sources (all fetched)
1. Röer & Cowan, JEP:LMC, online 2020-08-24 — europepmc PMC8908911 (full NIH manuscript read via pmc.ncbi.nlm.nih.gov). 80 participants; 23 (29%) heard own name in ignored ear; 2 heard yoked partner's name; unexpected words not detected. Cites Moray 1959 33%, Wood & Cowan 1995 35%. jcheck: journal 0 posts.
2. Ahmed, McLean, Allan & Cunningham, Br J Psychol 116(3), 2025-02-14 — PMC12256724, full text (CC BY). Children 7–9 N=71, adults N=52; Self span 3.55 vs Other 2.86 vs Control 2.80 (children); adults replicated. jcheck: 0 posts.
3. Gutenberg eBook #12, Through the Looking-Glass (Dec 1871, date checked against Wikipedia extract, not linked) — closing acrostic spells ALICE PLEASANCE LIDDELL (21 lines, verified letter by letter); 3 lines quoted.
4. MDN, Referer header privacy (undated) — address leaks to third parties via Referer; avoid sensitive data in URLs.
5. Wiktionary "acrostic" (undated, cap-exempt) — definition.
Rejected: Frontiers name-letter paper (banned publisher); Moray 1959 QJEP (SAGE, banned); Brain Sci 2026 own-name ERP (Europe PMC full text timed out, not read); PNAS 2023 shared-names favoritism (swap-test weak for a wish post).
Wikidata: Acrostic Q173287, Cocktail party effect Q673205, Through the Looking-Glass Q220331, Valentine's Day Q37587, Personal name Q1071027 (Wikipedia API).

## Audit
49 passed / 1 failed (first-party table column — structural; see JSON). verify-batch clean for this slug; capcheck: no cap hit by this post.
