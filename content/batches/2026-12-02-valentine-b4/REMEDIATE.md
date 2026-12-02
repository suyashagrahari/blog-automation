# Phase 8 remediation — 2026-12-02-valentine-b4 (BINDING for remediators)

You are acting as the `blog-audit-remediator`. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role definition — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md`
3. `.claude/skills/blog-optimisation/references/publish-checklist.md`
4. `content/batches/2026-12-02-valentine-b4/BRIEF.md` (batch rules; §A live cap notes)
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
  be replaced with a more specific one that has cap room (run `node content/batches/2026-12-02-valentine-b4/capcheck.mjs`
  first — caps: URL ≤2 posts, domain/journal ≤3, link papers via europepmc.org not doi.org).
- Typical **structural** ones (leave in `failed`, with a `why` naming the blocker and the condition that would
  close it): facts.md has no Valentine's-specific data (re-query the prod DB for Feb 2026 Valentine pages);
  PLAN-mandated slug stop words (slug is locked once published; changing it needs an orchestrator decision);
  paywalled/403 full text; no native-speaker review of non-English lines.
- **Never delete a failure to flatter the count.** passed ∩ failed = ∅; every checklist item appears exactly once
  (copy item strings byte-verbatim — items wrap across lines in publish-checklist.md; use verify-batch's parser).
- Re-run the whole checklist and `node scripts/verify-batch.mjs content/batches/2026-12-02-valentine-b4` from the
  repo root; fix your slugs' problems until clean (ignore other slugs). Then rewrite `honestAssessment` to
  describe the post as it now stands.
- Also run `node content/batches/2026-12-02-valentine-b4/jcheck.mjs` (journal caps) if you add or swap a paper.
- Per-quote source links in quote/poem posts may exceed the 3–6 band (structural, orchestrator ruling).
- Keyword fields: `batchMeta.keyword` = the query the post truly targets (its H1/slug); the PLAN anchor goes in `batchMeta.anchorKeyword`. Do not change `article.slug`. The orchestrator syncs PLAN/batch.json afterwards.
- **Re-check the paragraph item even if it is in `passed`:** remediators found 4–7-sentence and 1-sentence paragraphs mis-recorded as passed in 3 of the first 4 posts.
- Overlap: never add content, lines or sources from batch 1–3 posts (PLAN.json priorSlugs; files under content/batches/2026-12-0*-valentine-b{1,2,3}/blogs/).
- Specific notes:
  - Language rows (ne, hi, fr): check every non-English word against a dictionary; check sender/recipient gendered forms.
  - City rows: every venue/event/price must link to or be verifiable on its own site or a .gov/tourism page; unverifiable venue claims are removed, not softened.
  - Gift rows: no retailer names or links.
  - `galentines-day-origin`, `what-comes-after-valentines-day`: Wikipedia is cited for facts — replace with primary sources (episode credits: the network/press or the Library of Congress/copyright record; Singles Awareness Day: a dated news source) or keep Wikipedia only as disambiguation.
  - `order-valentine-gift-online-safely`: re-verify the "G.S.R. 789(E), 9 Sep 2026, in force 1 Jan 2027" E-Commerce Rules amendment on consumeraffairs.gov.in / egazette.gov.in; if it cannot be re-fetched, soften to what the fetched page says.
  - metaTitle differentiators flagged weak (`valentines-date-ideas-for-parents` ": 7 Slots", `valentines-day-date-ideas-for-wife` "5 Nostalgia Dates", `valentines-date-ideas-girlfriend-india` ": 7 Cities"): replace with a copy-proof specific (a first-party number, a dated 2027 fact, a method name).
  - Caps FULL in b4 (do not add): PLOS ONE, Behavioral Sciences, Scientific Reports, ncei.noaa.gov, usps.com, doi.org. If you swap a doi.org link for europepmc/publisher, that is welcome.
  - `valentines-date-night-top`: the SERP reads the query as "top date night ideas" — record as structural intent mismatch; do not rewrite the post's angle.
  - **Ruling (orchestrator):** "keyword inside the first five words" of the metaTitle PASSES when the keyword STARTS within the first five words, even if it is longer than five words. Apply this consistently.
  - Domains at cap 3 now (add none): rbi.org.in, doi.org, ncei.noaa.gov, nrf.com, docs.iza.org, weather.gov, law.cornell.edu, hko.gov.hk, usps.com, mdpi.com, bls.gov, timeanddate.com, hamropatro.com, sofistadium.com, opm.gov, city.imd.gov.in.
  - Devanagari FAQ~heading verifier false-positives (Hindi rows): record as a verifier limitation, never mangle
    headings.

Report back in under 120 words per blog: slug, fixed (list), left open (list + why), final words, verifier status.
