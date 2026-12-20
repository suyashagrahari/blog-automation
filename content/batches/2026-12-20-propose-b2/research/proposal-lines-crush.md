# Research brief — proposal lines for crush (proposal-lines-crush)

Batch 2026-12-20-propose-b2 · writer A · 20 Dec 2026 · keyword = anchor = "proposal lines for crush" · phenomenon: romantic initiation and rejection sensitivity

## Phase 0 — first-party data
facts.md has no Propose Day, crush or message data. Used (paraphrased in the first 150 words):
- 48.3% of shared pages are opened on a phone (27,725 of 57,456 views) — measured 2026-09-24
- 38.5% of creators password-protect their page before sharing it (2,000 of 5,199) — measured 2026-09-24
factsUsed = 2 (honest structural fail). No Propose Day usage implied anywhere.

## Phase 1 — SERP
- `serp-ddg.mjs` once: "no results parsed".
- One WebSearch "proposal lines for crush India" (US index, 20 Dec 2026): every result off-intent (Adaptation Fund project proposals, rail maps, government tenders). Adding "India" pulled the query to government documents.
- DuckDuckGo HTML via ctx_fetch: bot challenge. Bing: generic business-proposal pages. Mojeek: captcha. Brave: 429.
- Fallback per BRIEF §A: ranking_urls inherited from `keyword-inventory.csv` (weddingwire.in, caratlane, fnp) plus the three pages logged for the same SERP archetype (#14, "pickup") in `serps.md` (rd.com, cosmopolitan, goodhousekeeping). All six fetched and read on 20 Dec 2026.

| # | Page | Main points | How written | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | weddingwire.in/wedding-tips/proposal-lines--c2419 | 150+ lines, 14 audience/language H2s incl. "Best Proposal Lines for Crush" | ~7,400 words with chrome; numbered quotes, image carousel, TOC, FAQ; answer buried | Exact-match title, breadth, Indian wedding-site authority | Crush section is novel/film quotes (Hemingway, Atonement, modern romance novels — some copyrighted); no originals by risk; no settings; no consent; no teen safety |
| 2 | caratlane.com/blog/heart-touching-love-proposal-quotes | Quotes grouped by love story; "match line to spoken/card/caption/engraving" | ~2,200 words; bold pseudo-headings; ring product links | Jeweller authority; useful "how to choose" intro | Marriage/ring framing, nothing for a crush; no counts; no consent |
| 3 | fnp.com/quotes/propose-day | Propose Day wishes, images, SMS | Image gallery + short lines, coupon banner, "2026" file names | Retailer domain strength | For existing partners; stale 2026; no advice |
| 4 | rd.com/list/valentines-day-pickup-lines | 85 pickup lines, 7 tone groups incl. "for your crush" | ~2,100 words, bullets | Brand, "updated Jan 2026" | Jokes not asks; appearance-based lines; nothing on a no |
| 5 | cosmopolitan.com …/valentines-day-pickup-lines | 80 sweet/flirty lines | ~1,600 words, two lists | Brand; low-pressure framing | Puns; no progression; no consent; US-only |
| (6) | goodhousekeeping.com …/valentines-day-pickup-lines | 45 pickup lines | ~1,150 words | Brand | Same as 4–5 |

Measured on the six pages read: 0 of 6 mention consent, rejection or what to say after a no (regex for consent/rejection/"says no"); 3 of 6 carry 2026 stamps.

## Phase 2 — gap analysis
- Table stakes: a large set of copyable lines; tone/length variety; Propose Day tie-in.
- Gap: no page orders crush lines by how much they reveal; none says where to say each (text, in person, campus); none scripts the reply to a no or silence; none has a teen safety note; none uses original lines rather than borrowed quotes.
- Fan-out sub-queries → H2s: what to say first (rungs); how risky is each (table); text vs in person vs college (settings); I'm shy and keep waiting (Barzeva); why does a no hurt so much / should I mention looks (Shulman); what if they say no / leave me on read (replies); I'm under 18 (safety); should I make a proposal page (templates).
- Angle: wins by being the only page that orders 15 original crush lines by risk, with counted word ranges, settings, scripted replies to a no, teen safety and a longitudinal shyness study and a rejection-sensitivity follow-up (abstract only).

## Phase 3 — sources (all fetched 20 Dec 2026)
1. Barzeva, Meeus & Oldehinkel (2021), *Journal of Youth and Adolescence* (Springer, OA) — europepmc.org/article/PMC/PMC8352801. Full text read via NCBI efetch. TRAILS cohort, Netherlands, n = 1,710 (55–61% female), waves at ~19/22/26/29: higher withdrawal predicted being single ~3 years later, staying single, first relationship at an older age; withdrawal fell moderately (beta = -0.33) on entering a first relationship. Longitudinal, not causal.
2. Shulman & Yonatan-Leus (2023), *Journal of Adolescence* (Wiley) — doi.org/10.1002/jad.12266. ABSTRACT ONLY (Wiley PDF 403). n = 101 Israeli young adults, 23→28, extending a 16→23 study: rejection sensitivity falls from adolescence into adulthood, stabilises in the late twenties; RS at 23 linked to distance, self-concealment, tension later.
3. Wiktionary "crush" — informal sense "An infatuation with somebody one is not dating" (paraphrased). Reference instrument, cap-exempt.
Dropped after the cross-batch check: Toledano et al. 2025 (J Adolesc, PMC12128907 — already used by Chocolate b3, Promise b1 and a Christmas post for the "asking out is a skill that grows" point) and Swami et al. 2022 (Arch Sex Behav, PMC9332097 — Valentine b3 and Rose b1 used it for appearance-based rejection sensitivity and dating anxiety). Silver et al. 2026 (PMC13597127) skipped (Halloween and Teddy research). 
Rejected: JESR 2015 (MCSER/Richtmann, questionable venue); Biological Psychology 2019 (Elsevier, banned); SAGE/JSPR classics (banned).
Queries: findpapers "rejection sensitivity romantic initiation asking someone out", "fear of rejection romantic interest disclosure"; Europe PMC OA: "romantic rejection", "rejection sensitivity"+"initiation", "unrequited love", "asking someone out", "romantic interest"+"rejection", "relationship initiation"; OpenAlex OA: "rejection sensitivity romantic relationship initiation", "fear of rejection asking for a date", "romantic rejection coping young adults".

## Overlap control
Read priorOverlap: propose-message-for-crush (six messages by familiarity; table by length/what it asks; BNS s.78), proposal-website-for-crush (signal-matched routes; build effort table), love-proposal-short-lines (12 lines by job; table by job/must-name). This post uses a risk ladder, a rung table (counted word ranges, reveal, cost of a no, setting), different sources, no legal section. ngram.mjs = 0 after rewrites (three lines, the template descriptions and several stat sentences rewritten; parallel sibling writers created new overlaps that were rewritten twice).
