# Reviewer prompt template (orchestrator) — replace {BATCH}, {SLUGS}, {FLAGS}

You are the Phase 8 reviewer/remediator for SubhSandesh blog batch content/batches/{BATCH} (repo root /Users/admin/Desktop/Suyash/gifts/blog-automation).

Your cluster (edit ONLY these 5 files in blogs/): {SLUGS}.

Follow content/batches/{BATCH}/REMEDIATE.md exactly (BINDING; it lists what to read first). Also read BRIEF.md §A live cap notes and template-spec.md.
{FLAGS}
For every post, in addition to the audit failures:
1. Template links: body links /happy-propose-day, /happy-propose-day-premium, /happy-propose-day-ultra exactly once each, by full name; every feature described is in template-spec.md. batchMeta.templateUrls = those three full URLs. No "free"/price wording about SubhSandesh.
2. Forced facts: cut facts.md figures that don't answer the reader (48.3% phone, 38.5% password, 2.5h edit gap, Raksha Bandhan lead time). factsUsed < 3 is an accepted structural fail.
3. Sources: no banned publishers (Elsevier incl. SSRN, SAGE, Frontiers, T&F, arXiv, predatory), no competitors, no retracted papers (PMC10231823). Outbound links >= 3 — add verified cap-safe sources. Cross-batch same-point reuse -> replace/reframe.
4. Overlap inside the cluster and with priorOverlap posts: no shared lines, near-identical H2s, table designs or section sequence.
5. Accuracy: every claim supported by the cited page; native-speaker review owed for non-English lines (structural).
6. Run ngram.mjs <slug>, capcheck.mjs, jcheck.mjs, verify-batch; fix until clean except factsUsed. Body 1,500–1,800 words, FAQs 8–12, paragraphs 2–3 sentences.
7. Rewrite honestAssessment. passed ∩ failed = ∅, every checklist item exactly once.

No git, no agents, no browser tools, no Firecrawl, no `npm run facts`. Scratch: /private/tmp/claude-501/s/070112879862/scratchpad/<slug>-remed-*. Report under 120 words per post.
