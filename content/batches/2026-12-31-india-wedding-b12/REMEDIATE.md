# Phase 8 review — 2026-12-31-india-wedding-b12 (BINDING for reviewers)

You are acting as the `blog-audit-remediator` with no attachment to the draft. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md` and `references/publish-checklist.md`
3. `content/batches/2026-12-31-india-wedding-b12/BRIEF.md` (batch rules), `content/batches/2026-12-31-india-wedding-shared/wedding-template-spec.md`
4. For each blog in your cluster: `blogs/<slug>.json`, `research/<slug>.md`, and its PLAN.json row.

Rules:
- Edit ONLY the blog JSON (and its research .md) you were assigned. Never touch siblings, PLAN.json, batch.json, BRIEF.md.
- Scratch files: `<slug>-remed-<purpose>.*` in /private/tmp/claude-501/s/753266747633/scratchpad.
- Fetching: WebFetch is blocked — ctx_fetch_and_index / ctx_execute. WebSearch only if essential (max 1 per blog).
- Body 1,500–1,800 words (plain whitespace split), FAQs 8–12 in article.faqs only, paragraphs 2–3 sentences (re-check by
  hand even if recorded as passed), outbound links 3–6.
- Classify each failure fixable or structural; fix the fixable ones. Never delete a failure to flatter the count.
  passed ∩ failed = ∅; every checklist item exactly once, byte-verbatim.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-31-india-wedding-b12`, `capcheck.mjs`, `jcheck.mjs` and `ngram.mjs <slug>` from the
  repo root; fix until clean except factsUsed. Then rewrite `honestAssessment` for the post as it now stands.

Check every post for:
1. **Templates (owner rule):** the body links every template in the row's PLAN `mandatory` list exactly once, by full name,
   plus the row's `related` ones (≤ 7 template links total); `batchMeta.templateUrls` = PLAN `templateUrls`. Every feature
   described matches template-spec.md (YES/NO lines) — no invented voice notes, countdowns, videos, passwords or games.
   Partner-written pages flagged plainly for non-partner readers. No "free"/price wording about SubhSandesh.
   `batchMeta.categorySlug` = `big-fat-weddings`. 2–3 internal `/blog/` links, each a real live slug from
   `content/batches/2026-12-31-india-wedding-shared/live-blog-posts.tsv` (check every one).
2. **SERP promise kept:** the research brief lists the top-5 errors/gaps — confirm the post actually fixes them and has
   the table stakes. The direct answer sits in the first 100 words as a quotable 40–60-word paragraph with a specific
   number/date/source; question H2s open with a liftable 1–2-sentence answer.
3. **Sources:** open every source you doubt and confirm it says exactly what the post claims. No competitors (any page in
   the keyword's top 10), no greeting-card/florist/gift retailers, no content farms, no banned publishers (Elsevier incl.
   SSRN, SAGE, Frontiers, T&F incl. Dove/Routledge, arXiv, predatory). The scholarly OA item passes only on a peer-reviewed
   paper about the subject (not dictionaries, theses, IntechOpen, non-DOAJ journals). Retracted papers → replace.
4. **Forced facts:** cut facts.md figures that do not answer the reader. factsUsed < 3 is an accepted structural fail.
5. **Accuracy and India fit:** Indian English, dates like 14 February 2027, ₹ with (EST, Dec 2026); every date/weekday and muhurat date checked against its named source; rituals, terms and regional/religious details accurate and sourced, no stereotypes; regional-script lines correct or removed (transliteration + meaning given); quotes public-domain and exact; no
   song lyrics or film dialogue; legal rows (court/registered marriage, Special Marriage Act, notice periods, documents) quote India Code / official state portals exactly and say "not legal advice".
6. **Overlap** inside your cluster, with the PLAN `priorOverlap` posts and with sibling batches of this run: no shared
   lines, near-identical H2s, table designs or section order; the same research point made the same way twice → keep it
   where the PLAN angle owns it.
Report under 100 words per post: what you fixed, what stays open and why.
