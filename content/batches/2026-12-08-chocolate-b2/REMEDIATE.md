# Phase 8 remediation — 2026-12-08-chocolate-b2 (BINDING for remediators)

You are acting as the `blog-audit-remediator`. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role definition — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md`
3. `.claude/skills/blog-optimisation/references/publish-checklist.md`
4. `content/batches/2026-12-08-chocolate-b2/BRIEF.md` (batch rules; §A live cap notes)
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
  be replaced with a more specific one that has cap room (run `node content/batches/2026-12-08-chocolate-b2/capcheck.mjs`
  first — caps: URL ≤2 posts, domain/journal ≤3, link papers via europepmc.org not doi.org).
- Typical **structural** ones (leave in `failed`, with a `why` naming the blocker and the condition that would
  close it): facts.md has no Valentine's-specific data (re-query the prod DB for Feb 2026 Valentine pages);
  PLAN-mandated slug stop words (slug is locked once published; changing it needs an orchestrator decision);
  paywalled/403 full text; no native-speaker review of non-English lines.
- **Never delete a failure to flatter the count.** passed ∩ failed = ∅; every checklist item appears exactly once
  (copy item strings byte-verbatim — items wrap across lines in publish-checklist.md; use verify-batch's parser).
- Re-run the whole checklist and `node scripts/verify-batch.mjs content/batches/2026-12-08-chocolate-b2` from the
  repo root; fix your slugs' problems until clean (ignore other slugs). Then rewrite `honestAssessment` to
  describe the post as it now stands.
- Also run `node content/batches/2026-12-08-chocolate-b2/jcheck.mjs` (journal caps) if you add or swap a paper.
- Per-quote source links in quote/poem posts may exceed the 3–6 band (structural, orchestrator ruling).
- Keyword fields: `batchMeta.keyword` = the query the post truly targets (its H1/slug); the PLAN anchor goes in `batchMeta.anchorKeyword`. Do not change `article.slug`. The orchestrator syncs PLAN/batch.json afterwards.
- **Re-check the paragraph item even if it is in `passed`:** remediators found 4–7-sentence and 1-sentence paragraphs mis-recorded as passed in 3 of the first 4 posts.
- Overlap: never add content, lines or sources from Chocolate b1, Valentine b1–5 or Rose b1/b2 posts (PLAN.json priorSlugs).
- Specific notes:
  - Templates (owner requirement): every post must link ALL THREE Chocolate Day tiers by full name in the body —
    Chocolate Day (/happy-chocolate-day), Chocolate Day ✦ Premium — The Sweetheart Chocolate Factory
    (/happy-chocolate-day-premium) and Chocolate Day ✦ Ultra — The Box of Us (/happy-chocolate-day-ultra) — and
    `batchMeta.templateUrls` must equal the row's PLAN templateUrls (full https://subhsandesh.in URLs; the
    long-distance row adds /missyou-gf). Descriptions only from template-spec.md. No price wording ("free") about SubhSandesh.
  - `batchMeta.categorySlug` must be `valentines-day`.
  - Chocolate Day 2027 = Tuesday 9 February 2027. Never print another date for it.
  - Slug ruling (this batch): PLAN slugs drop stop words; "keyword in slug" passes when every content word of the
    keyword appears in the slug in order. Only `is-today-happy-chocolate-day` keeps a stop word (structural, PLAN-mandated).
  - Quote/poem/shayari posts: every quoted public-domain line must be verifiable at its linked gutenberg/archive/wikisource
    source; remove any attribution you cannot verify (no fake Rumi/Ghalib, no "Unknown").
  - Ruling: "keyword inside the first five words" of the metaTitle passes if the keyword STARTS within the first five words.
  - Slug items that genuinely fail are structural (PLAN-mandated slug).
  - Ruling: the first-party table item passes only if the column measures the rows themselves; platform-wide figures
    spread across unrelated rows = failed (structural). Day counts must be date-anchored ("N days from 8 December 2026").
    Price figures labelled "(EST, Dec 2026)". "best" in metaTitle passes when part of the keyword.
  - A table column only partly first-party = failed.
  - Devanagari/Bengali FAQ~heading verifier false-positives: record as a verifier limitation, never mangle headings.
  - Banned publishers (repeat this to yourself before swapping any paper): Elsevier, SAGE, Frontiers, Taylor & Francis
    (incl. Dove, F1000, Routledge journals), arXiv, predatory journals, competitors.

  - **Batch-wide fixes (orchestrator, from Chocolate b1 experience):**
    - Group work: you are given a CLUSTER of similar posts. Besides each post's own failures, compare them with each
      other AND with the nearest Chocolate b1 posts (PLAN row priorOverlap): no shared wish/quote line, near-identical
      H2, repeated table design or same "downside/when not to use" section; the same research point made the same way
      in two posts → keep it in the post whose PLAN angle owns it, cut or reframe it in the other.
    - Cross-batch reuse: a source used in a Chocolate b1 / Rose / Valentine post to make the SAME point → replace or
      reframe (BRIEF §A cross-batch rule). If cutting it leaves fewer than 3 outbound links, add a cap-safe source of a
      different kind (regulation, dictionary, primary text, official statistic) rather than leaving the post at 2.
    - doi.org links hide the journal from jcheck — resolve them by hand when counting journal caps.
    - Price-adjacent ₹ flags are fine when they are chocolate estimates labelled "(EST, Dec 2026)".
    - Non-romantic rows (work, school, kids, friends, family) must say plainly the templates are built for couples.
    - Ruling: the first-party table item passes only if the column measures the rows themselves (see above).
    - Slugs renamed by the orchestrator (8 Dec, before publish): rows 60/61 now end `-long-distance-relationship`, row 68 is `chocolate-day-wishes-hindi-english`. Their "keyword in slug" items now PASS — move them to passed.
    - `chocolate-day-shayari-rekhta` quotes Ghalib (franpritchett.com); b1 `chocolate-day-shayari` also uses Ghalib — check they do not quote the same sher or make the same point; if they do, swap to another PD poet (Mir, Sauda, Dard).
    - `chocolate-day-captions-boyfriend`: the "Acta Psychologia" soft-launch paper hosted on pelnus.ac.id (methods in future tense) is likely a predatory/low-quality venue — banned class. Remove it unless you can confirm real peer review; replace with a cap-safe source or reframe.
    - Journal caps (jcheck, 9 Dec): PLOS ONE is OVER (4 posts) — `chocolate-day-ideas` must replace its PLOS ONE paper (Aknin 2012) with a cap-safe source. FULL (3): PNAS, BMC Psychol, Sci Rep, Nutrients. fssai.gov.in FULL; one slot left: consumeraffairs.nic.in, nhs.uk, fdc.nal.usda.gov, timeanddate.com, en.wikipedia.org.
    - Ramadan 2027 start: rows 55 and 57 must both say "around 8–9 February 2027 (tentative, moon-dependent)".
    - Lesson (b2 G2): many posts copied template-spec tier descriptions, facts.md fact lines and the Raksha Bandhan disclosure word for word. Paraphrase them per post (stay inside template-spec features) so no two posts in Chocolate b1–b3 share an 8-word run.
    - Journal caps update (G1): J Pers Soc Psychol is now FULL (3 posts). PLOS ONE back to 3 (FULL).
