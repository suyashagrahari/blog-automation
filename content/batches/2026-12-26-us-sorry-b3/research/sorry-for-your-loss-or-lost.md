# Research — is it sorry for your loss or lost (row 6, writer B)

## Phase 0 — first-party data
No facts.md line measures condolence wording. Apology-page figures would not answer a loss/lost grammar question (BRIEF §C), so factsUsed is empty — honest structural fail.

## Phase 1 — SERP (WebSearch, US index, 2026-12-26)
| # | URL | Status | Notes |
|---|---|---|---|
| 1 | face.meei.harvard.edu/im-sorry-for-your-loss | spam | hijacked subdomain |
| 2 | languagetool.org/insights/post/texts-expressing-condolences | read | Jun 2025, rev. Mar 2026, Gina Rancaño; H2s: meaning of condolences, other ways to say, keep in mind, tips. Answer up top is a list of alternatives; no grammar of loss/lost; no table, no sources. Ranks on domain authority and freshness. |
| 3 | thesaurus.com/e/?p=14670 | HTTP 403 | unreadable to default fetcher (not retried with another UA) |
| 4–5 | myshare-cms.siemens.com, sdp.otoy.com | spam | |
| 6 | thesaurus.com/articles/loss-vs-lost | HTTP 403 | snippet: loss = noun in sense of death; lost = past tense of lose |
| 7 | languagetool ?p=99025 | duplicate of #2 | |
| 8 | empathy.com should-you-say-im-sorry-for-your-loss | read | "Dr Becky", 5-min; argues the phrase is distancing; alternatives; no grammar |
| 9 | lovetoknow.com 30 phrases | read | URL now serves a birthday-wishes-for-grieving page (redirect) |
| 10 | betterplaceforests.com/?p=6031 | HTTP 403 | |
| — | mindbodygreen.com things to say instead | read | Jun 2020, Weena Wise LCMFT; 10 alternatives; no grammar |

Why they rank: brand authority (Thesaurus.com, LanguageTool), format match for the "alternatives" sub-intent. Errors/gaps: grammar answered in one line or not at all; no case where "lost" is correct; no data on how common the error is; no explanation of why spell check misses it; no advice on what to do after sending it; stock lines, not sorted by situation; mindbodygreen is 2020.

## Phase 2 — gap and angle
Table stakes: the one-line answer (loss = noun, lost = verb). Gap: possessive-slot grammar, lost-as-verb/adjective frames, usage data, real-word errors, other card real-word errors, after-the-fact advice. Fan-out: "sorry you lost", "loss vs lost", "is sorry for your lost correct", "does spell check catch", "lose vs loose".
Angle: see batchMeta.angle.

## Phase 3 — sources
- Google Books Ngram (en-US, 1980–2022, pulled 2026-12-26): ratio of sums ~165:1; misspelling first registers 1992 in window; 19.3x growth 2000→2022; "sorry you lost" ~1/12.
- Wiktionary loss / lost (API read).
- Bravo-Candel et al. 2021, Sensors (MDPI, DOAJ), PMC8122440 — full text read; definitional point only.
findpapers queries tried: "noun verb confusion common usage errors", "homophone spelling errors skilled writers", t/d deletion (Frontiers-only results, banned), "real-word spelling errors confusable words".
Merriam-Webster and Cambridge returned 403; not used.

## Phase 8 review (2026-12-27)
- Ngram JSON re-pulled (en-US, 1980–2022, smoothing 0, case-insensitive): sums 4.316e-6 vs 2.622e-8 (164.6:1); "sorry for your lost" first non-zero 1992; "sorry you lost" 2022 3.656e-8 (~1/12). All reproduce.
- Fixed false claim that all four sentence parts are required; cut the 19-fold growth line (row 7 owns frequency); rewrote one-sentence paragraph and closing so it no longer mirrors row 7.
