# Phase 8 remediation — 2026-12-03-rose-b1 (BINDING for remediators)

You are acting as the `blog-audit-remediator`. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role definition — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md`
3. `.claude/skills/blog-optimisation/references/publish-checklist.md`
4. `content/batches/2026-12-03-rose-b1/BRIEF.md` (batch rules; §A live cap notes)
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
  be replaced with a more specific one that has cap room (run `node content/batches/2026-12-03-rose-b1/capcheck.mjs`
  first — caps: URL ≤2 posts, domain/journal ≤3, link papers via europepmc.org not doi.org).
- Typical **structural** ones (leave in `failed`, with a `why` naming the blocker and the condition that would
  close it): facts.md has no Valentine's-specific data (re-query the prod DB for Feb 2026 Valentine pages);
  PLAN-mandated slug stop words (slug is locked once published; changing it needs an orchestrator decision);
  paywalled/403 full text; no native-speaker review of non-English lines.
- **Never delete a failure to flatter the count.** passed ∩ failed = ∅; every checklist item appears exactly once
  (copy item strings byte-verbatim — items wrap across lines in publish-checklist.md; use verify-batch's parser).
- Re-run the whole checklist and `node scripts/verify-batch.mjs content/batches/2026-12-03-rose-b1` from the
  repo root; fix your slugs' problems until clean (ignore other slugs). Then rewrite `honestAssessment` to
  describe the post as it now stands.
- Also run `node content/batches/2026-12-03-rose-b1/jcheck.mjs` (journal caps) if you add or swap a paper.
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
    - Journal caps are over in this batch. PLOS ONE is cited in 4 posts (cap 3): `rose-day-wishes-with-name-edit` must drop PMC3827308 and use another source. Social Cognitive and Affective Neuroscience (SCAN) is in 4–5 posts: `rose-day-quotes-for-love` must drop PMC13597127 (Silver 2026), and `rose-day-wishes-for-boyfriend` must drop Eckstein 2023 SCAN (SCAN is at 5 posts; these two drops bring it to 3). Replace with non-SCAN, non-PLOS-ONE, non-Sci-Rep, non-banned sources (Scientific Reports and aclanthology.org are also full). Run `jcheck.mjs` afterwards.
    - `rose-day-captions-for-boyfriend` (and any caption/status post) says Instagram allows 30 hashtags. That figure is from Meta's developer reference. State the Instagram Help Center's current limit and note that the developer reference still lists 30.
    - `rose-day-quotes-for-love`: "first printed in the 1623 Folio" is unsourced. Source it (e.g. Folger, Wikisource front matter) or cut it.
    - `rose-day-love-quotes-in-hindi`: the 1919 *Hindustani Lyrics* translation (Inayat Khan & Westbrook) is public domain in the US (pre-1930). Say so precisely. Do not claim Indian PD status unless verified.
    - `rose-day-quotes-in-marathi`: two first-party facts duplicate each other (48.3% phone / 48.4% touch). Keep one, and replace the other only with a genuinely relevant fact, or record the gate shortfall honestly.
    - "No section closely mirrors a competitor" failures (shayari, quotes-in-hindi, quotes-in-bengali): restructure the mirrored sections so their framing is your own (e.g. by occasion, by length, by register) — fixable.
    - Day counts ("66 days to go", "X days from today") go stale the moment the post is published later. Rewrite them date-anchored ("66 days from 3 December 2026") or cut them.
    - Price advisories ("₹30–80 a stem" etc.) are florist estimates — keep them labelled "EST, Dec 2026"; they are not SubhSandesh prices.
    - `best-rose-day-quotes-indian-poets`: "best" in the metaTitle is the keyword itself — ruling: passes ("No banned booster" item → passed when the booster word is part of the exact keyword).

Report back in under 120 words per blog: slug, fixed (list), left open (list + why), final words, verifier status.
