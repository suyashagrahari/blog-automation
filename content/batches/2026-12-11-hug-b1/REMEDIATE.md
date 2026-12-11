# Phase 8 remediation — 2026-12-11-hug-b1 (BINDING for remediators)

You are acting as the `blog-audit-remediator`. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role definition — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md`
3. `.claude/skills/blog-optimisation/references/publish-checklist.md`
4. `content/batches/2026-12-11-hug-b1/BRIEF.md` (batch rules; §A live cap notes)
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
  be replaced with a more specific one that has cap room (run `node content/batches/2026-12-11-hug-b1/capcheck.mjs`
  first — caps: URL ≤2 posts, domain/journal ≤3, link papers via europepmc.org not doi.org).
- Typical **structural** ones (leave in `failed`, with a `why` naming the blocker and the condition that would
  close it): facts.md has no Valentine's-specific data (re-query the prod DB for Feb 2026 Valentine pages);
  PLAN-mandated slug stop words (slug is locked once published; changing it needs an orchestrator decision);
  paywalled/403 full text; no native-speaker review of non-English lines.
- **Never delete a failure to flatter the count.** passed ∩ failed = ∅; every checklist item appears exactly once
  (copy item strings byte-verbatim — items wrap across lines in publish-checklist.md; use verify-batch's parser).
- Re-run the whole checklist and `node scripts/verify-batch.mjs content/batches/2026-12-11-hug-b1` from the
  repo root; fix your slugs' problems until clean (ignore other slugs). Then rewrite `honestAssessment` to
  describe the post as it now stands.
- Also run `node content/batches/2026-12-11-hug-b1/jcheck.mjs` (journal caps) if you add or swap a paper.
- Per-quote source links in quote/poem posts may exceed the 3–6 band (structural, orchestrator ruling).
- Keyword fields: `batchMeta.keyword` = the query the post truly targets (its H1/slug); the PLAN anchor goes in `batchMeta.anchorKeyword`. Do not change `article.slug`. The orchestrator syncs PLAN/batch.json afterwards.
- **Re-check the paragraph item even if it is in `passed`:** remediators found 4–7-sentence and 1-sentence paragraphs mis-recorded as passed in 3 of the first 4 posts.
- Overlap: never add content, lines or sources from Promise b1/b2, Teddy b1/b2, Chocolate b1–b3, Valentine b1–5 or Rose b1/b2 posts and Promise b1 (PLAN row priorOverlap / promiseAnalog).
- Specific notes:
  - Templates (owner requirement): every post must link ALL THREE Hug Day tiers by full name in the body —
    Hug Day (/happy-hug-day), Hug Day ✦ Premium — The Hug Passport
    (/happy-hug-day-premium) and Hug Day ✦ Ultra — Fold the Map (/happy-hug-day-ultra) — and
    `batchMeta.templateUrls` must equal the row's PLAN templateUrls (full https://subhsandesh.in URLs). Descriptions only from template-spec.md. No price wording ("free") about SubhSandesh.
  - `batchMeta.categorySlug` must be `valentines-day`.
  - Hug Day 2027 = Friday 12 February 2027. Never print another date for it.
  - Slug ruling (this batch): PLAN slugs drop stop words (for/in/with/to/your); "keyword in slug" passes when every content word of the
    keyword appears in the slug in order. Only `when-is-hug-day-2027` keeps a stop word (structural, PLAN-mandated).
  - Quote/poem/shayari posts: every quoted public-domain line must be verifiable at its linked gutenberg/archive/wikisource
    source; remove any attribution you cannot verify (no fake Rumi/Ghalib/Shakespeare, no "Unknown").
  - Ruling: "keyword inside the first five words" of the metaTitle passes if the keyword STARTS within the first five words.
  - Ruling: the first-party table item passes only if the column measures the rows themselves; platform-wide figures
    spread across unrelated rows = failed (structural). Day counts must be date-anchored ("N days from 10 December 2026").
    Price figures labelled "(EST, Dec 2026)". "best" in metaTitle passes when part of the keyword.
  - Devanagari FAQ~heading verifier false-positives: record as a verifier limitation, never mangle headings.
  - Banned publishers (repeat this to yourself before swapping any paper): Elsevier, SAGE (incl. JSPR, PSPB), Frontiers, Taylor & Francis
    (incl. Dove, F1000, Routledge journals), arXiv, predatory journals, competitors.
  - **Batch-wide fixes:**
    - Group work: you are given a CLUSTER of similar posts. Besides each post's own failures, compare them with each
      other AND with their promiseAnalog / priorOverlap posts: no shared wish/quote/promise line, near-identical H2, repeated table design or
      same "when not to use" section; the same research point made the same way in two posts → keep it in the post
      whose PLAN angle owns it, cut or reframe it in the other.
    - Cross-batch reuse: a source used in a Teddy / Chocolate / Rose / Valentine post to make the SAME point → replace or
      reframe. If cutting it leaves fewer than 3 outbound links, add a cap-safe source of a different kind.
    - doi.org links hide the journal from jcheck — resolve them by hand when counting journal caps.
    - Non-romantic rows (friends, family, kids) must say plainly the templates are built for couples.
    - Template-spec tier descriptions, facts.md lines and the Raksha Bandhan disclosure must be paraphrased per post.
    - Hug Day meaning / hug science in depth belongs to hug-day-meaning; others ≤1–2 sentences, sourced, sourced or labelled popular belief.
    - Overlap tool: `node content/batches/2026-12-11-hug-b1/ngram.mjs <slug>` lists 8-word runs
      shared with any Hug, Promise, Teddy or Chocolate post (URLs and template names excluded). Target 0 per post; re-run at the end.
    - Live caps: see BRIEF §A. Run capcheck/jcheck before adding any source.
    - Language rows (hi/mr/bn/kn/ta): the "peer-reviewed or scholarly, open-access" item is structural ONLY if you searched
      (findpapers.mjs) for an open-access study on the row's phenomenon and found none allowed — record the queries tried.
    - Outbound links below 3: add a cap-safe, genuinely relevant source you fetched and verified.
    - Search: WebSearch only if essential (max 1 per blog). Prefer working from the research brief.

  - Ruling: punctuation inside the keyword is ignored for "keyword in H1" ("Promise Day: What to Promise" passes).
  - Search: Firecrawl is not connected; WebSearch only if essential (max 1 per blog).

  - Every post needs a short consent / read-the-room line about hugging; health claims only as the cited source states them.
  - "4 hugs a day for survival" must not be attributed to Virginia Satir unless found in her own work.
  - SAGE (Psychological Science) and Elsevier (Biological Psychology, Acta Psychologica) host many hug studies — banned.

## Batch-specific remediation items (orchestrator, after writers — 11 Dec)
- Caps after writers: FULL (3) journals — PNAS, eLife, SCAN, Appl Psychol Health Well Being, Eur J Investig Health Psychol Educ. URLs at cap 2: PMC10528245, PMC6845267, PMC10229112, IANA northamerica. Packheiser 2024 (Nature Human Behaviour touch meta-analysis) is cited in hug-day-quotes and hug-day-messages-best-friend (and possibly hug-day-quotes-kannada) — keep it in at most 2 posts, and only where it makes a different point.
- Research APIs: Europe PMC search often 503s, OpenAlex/Semantic Scholar 429. Use findpapers.mjs, Crossref, DOAJ, NCBI E-utilities.
- hug-day-captions-love: the Psychologia (pelnus.ac.id) soft-launch study reads like a plan (methods in future tense) — check journal quality; if it is not a credible peer-reviewed journal, replace it or cut the claim.
- hug-day-messages-best-friend: has a self-harm line — try to verify India's Tele-MANAS helpline (14416, telemanas.mohfw.gov.in) and add it if verified; otherwise keep the general wording and note why.
- happy-hug-day-reply: subject test fails — look once more for an allowed OA study on declining or negotiating touch / consent.
- hug-day-messages-love: cites Keats letters — promise-b1/promises-boyfriend-letters already cites a 1819 Keats letter; confirm a different letter AND point, else swap.
- Language rows (Marathi, Kannada, Tamil, Hindi, Bengali): retry for an allowed OA paper before calling the OA item structural; record queries. Native review stays owed.
- Every post: confirm the consent / read-the-room line is present; health claims as the cited source states them; "4 hugs a day" never attributed to Satir as fact.
- "first-party table column" is structural in nearly every post — leave it with a precise why.
