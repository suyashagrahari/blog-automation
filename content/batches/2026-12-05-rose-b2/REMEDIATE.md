# Phase 8 remediation — 2026-12-05-rose-b2 (BINDING for remediators)

You are acting as the `blog-audit-remediator`. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role definition — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md`
3. `.claude/skills/blog-optimisation/references/publish-checklist.md`
4. `content/batches/2026-12-05-rose-b2/BRIEF.md` (batch rules; §A live cap notes)
5. For each blog you are given: `blogs/<slug>.json` and `research/<slug>.md`

Rules:
- Edit ONLY the blog JSON files you were assigned. Never touch siblings, PLAN.json, batch.json, BRIEF.md.
- **Scratch files must be named `<slug>-remed-<purpose>.*`** in the session scratchpad. Never generic names
  (two remediators once overwrote each other's `body.md`).
- Fetching: WebFetch is blocked. Use `ctx_fetch_and_index(url, source)` + `ctx_search`, or `ctx_execute` with fetch.
  WebSearch is nearly exhausted for this session — use it only if essential (max 1 per blog).
- Body must stay 1,500–1,800 words (plain whitespace split), FAQs excluded. Fixing one item often breaks
  word count — re-check.
- Classify each failure **fixable** or **structural**. Fix the fixable ones in the file. Typical fixable ones
  in this batch: exact keyword missing from H1 / metaTitle (add it where grammatical); paragraphs over 3
  sentences; a copyable metaTitle differentiator; an over-long outbound-link count; a swap-test source that can
  be replaced with a more specific one that has cap room (run `node content/batches/2026-12-05-rose-b2/capcheck.mjs`
  first — caps: URL ≤2 posts, domain/journal ≤3, link papers via europepmc.org not doi.org).
- Typical **structural** ones (leave in `failed`, with a `why` naming the blocker and the condition that would
  close it): facts.md has no Valentine's-specific data (re-query the prod DB for Feb 2026 Valentine pages);
  PLAN-mandated slug stop words (slug is locked once published; changing it needs an orchestrator decision);
  paywalled/403 full text; no native-speaker review of non-English lines.
- **Never delete a failure to flatter the count.** passed ∩ failed = ∅; every checklist item appears exactly once
  (copy item strings byte-verbatim — items wrap across lines in publish-checklist.md; use verify-batch's parser).
- Re-run the whole checklist and `node scripts/verify-batch.mjs content/batches/2026-12-05-rose-b2` from the
  repo root; fix your slugs' problems until clean (ignore other slugs). Then rewrite `honestAssessment` to
  describe the post as it now stands.
- Also run `node content/batches/2026-12-05-rose-b2/jcheck.mjs` (journal caps) if you add or swap a paper.
- Per-quote source links in quote/poem posts may exceed the 3–6 band (structural, orchestrator ruling).
- Keyword fields: `batchMeta.keyword` = the query the post truly targets (its H1/slug); the PLAN anchor goes in `batchMeta.anchorKeyword`. Do not change `article.slug`. The orchestrator syncs PLAN/batch.json afterwards.
- **Re-check the paragraph item even if it is in `passed`:** remediators found 4–7-sentence and 1-sentence paragraphs mis-recorded as passed in 3 of the first 4 posts.
- Overlap: never add content, lines or sources from Valentine batch 1–5 posts or the live rose posts (PLAN.json priorSlugs).
- Specific notes:
  - Templates (owner requirement): every post must link the Rose Day templates named in its row's PLAN.json templateUrls.
    Romantic rows link all three Rose Day tiers — Rose Day (/happy-rose-day), ✦ Premium The Rose Garden
    (/happy-rose-day-premium) and ✦ Ultra Seven Stems, Pressed for Keeps (/happy-rose-day-ultra) — by name in the body
    and `batchMeta.templateUrls` must equal the row's PLAN templateUrls (full https://subhsandesh.in URLs).
    Descriptions only from template-spec.md. No price wording ("free") about SubhSandesh.
  - `batchMeta.categorySlug` must be `valentines-day`.
  - Rose Day 2027 = Sunday 7 February 2027. Never print another date for it.
  - Quote/poem/shayari posts: every quoted public-domain line must be verifiable at its linked gutenberg/archive/wikisource
    source; remove any attribution you cannot verify (no fake Rumi/Ghalib, no "Unknown").
  - Ruling: "keyword inside the first five words" of the metaTitle passes if the keyword STARTS within the first five words.
  - Slug items (keyword words missing from slug, stop words in slug) are always structural (PLAN-mandated slug).
  - A table column only partly first-party = failed.
  - Devanagari/Bengali FAQ~heading verifier false-positives: record as a verifier limitation, never mangle headings.
  - Banned publishers (repeat this to yourself before swapping any paper): Elsevier, SAGE, Frontiers, Taylor & Francis
    (incl. Dove, F1000, Routledge journals), arXiv, predatory journals, competitors.

  - **Batch-specific fixes (orchestrator, from writer reports):**
    - FULL in this batch — do not add any of these when swapping sources: journals PLOS ONE, Scientific Reports, Behavioral Sciences, JPSP, Plants (Basel), PNAS, J Consumer Research, J Exp Psychol Gen; domains doi.org, en.wikipedia.org, osf.io, theconversation.com, onlinelibrary.wiley.com, journals.ashs.org (treat as full); URLs/papers Greenaway Gutenberg #31591, Shoberl 1836, Ingram 1869, Burke 1886 (archive.org), the DPDP Act PDF on meity.gov.in, Lee 2025 Plants PMC12567232, Kumar & Epley 2023, Lai & Huang 2013, Purcell (Br J Psychol). jcheck lookups are flaky ("lookup failed") — check journal names by hand.
    - `rose-day-wishes-for-girlfriend-in-bengali`: Uddin 2020 (ccsenet.org, CCSE) — CCSE is a questioned publisher; treat as predatory-risk and replace with a non-banned source on Bengali pronouns of address (or rest on the archive.org grammar already cited and state the gap). The en.wikipedia link must be entity-only (Wikipedia is now FULL — prefer removing it).
    - `rose-day-gift-for-him`: all three papers are abstract-only and two links 403. Re-check "peer-reviewed open-access source" honestly; add one OA Europe PMC paper on gift price/appreciation if one with cap room exists.
    - `rose-day-gifts-for-wife`: the timeanddate URL uses country=14 (Poland). Use India (country=35) or remove the link (date is arithmetic).
    - `rose-day-wishes-link`: only 3 sources; the WhatsApp Status / Instagram Story 24-hour claims need a cited help page (faq.whatsapp.com / about.instagram.com) or must be softened.
    - `rose-day-gifts-online`: the 2026 e-commerce amendment (G.S.R. 789(E)) commencement "1 Jan 2027" was read from a page image — re-verify at consumeraffairs.gov.in; if unverifiable, soften to "notified in 2026".
    - `rose-day-wishes-online`: WhatsApp broadcast figures come from a 12 Oct 2026 read (help pages are JS-rendered). Keep, mark "checked 12 Oct 2026" in the body if not already, and leave the fetch item failed with that why.
    - `rose-day-wishes-for-wife`, `rose-day-gifts-for-wife`, `rose-day-ideas-for-wife`: check the new-mother / new-parents sections don't duplicate each other's lines or advice; reword your own post only.
    - `rose-color-meaning-personality`: Jonauskaite 2021 linked via the Lausanne repository (originally PsychOpen OA; DOI now resolves to SAGE) — orchestrator ruling: allowed, keep the structuralLimitations note.
    - metaTitle "copyable differentiator" failures (wishes-for-wife, ideas-for-husband, wishes-link-free): fixable — rewrite around a first-party number or a specific sourced finding.
    - If the end "Sources" list re-links URLs already linked in the body, make the Sources entries plain text so the 3–6 outbound-link item counts each source once (found inflated 12→6 in one post). A table column with any "Not measured"/"None" row = failed (found mis-passed in several posts).
    - Ruling (5 Dec 2026): the first-party table item passes only if the column measures the rows themselves; platform-wide figures spread across unrelated rows = failed (structural).
    - Rulings carried from batch 1: metaTitle keyword passes if it STARTS within the first five words; slug items are always structural; a table column only partly first-party = failed; "best" in metaTitle passes when part of the keyword; day counts must be date-anchored ("N days from 5 December 2026").

Report back in under 120 words per blog: slug, fixed (list), left open (list + why), final words, verifier status.
