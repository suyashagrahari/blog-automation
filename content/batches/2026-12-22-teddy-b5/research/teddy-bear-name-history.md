# Research — teddy-bear-name-history ("how teddy bear got its name")

Writer A, 23 Dec 2026. Batch 2026-12-22-teddy-b5, PLAN row 1.

## Phase 0 — first-party data
facts.md (measured 2026-09-24) holds no teddy, Teddy Day or naming data. No platform line answers a history question, so factsUsed = [] (structural fail, per BRIEF lesson "never force").

## Phase 1 — SERP
serp-ddg.mjs skipped per BRIEF cap note. One WebSearch "how teddy bear got its name India" (US index), 23 Dec 2026.

| Rank | Page | Read | Length / structure | Answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | zeenews.india.com (stuffed toys) | 404 | — | — | Indian news domain | Page gone on fetch |
| 2 | tes.com magazine archive | not read (app wall) | — | — | domain | — |
| 3 | pbs.org Antiques Roadshow | yes | ~1,100 words, transcript + short history | 2nd half | video, domain | No sources, no dates beyond 1902–07 |
| 4 | howitworksdaily.com | yes | ~450 words, story + fun facts | para 1 | exact-match title | No cartoon date, no sources |
| 5 | mentalfloss.com | yes | ~1,600 words, H2 Hunt/Cartoons/Toy | para 2 | best narrative, Edmund Morris quotes, Billy Possum | Nothing on when the possessive became generic |
| 6–7 | wikipedia.org | not read (entity only) | — | — | — | — |
| 8 | sk.sagepub.com encyclopedia | paywalled | — | — | — | — |
| 10 | todayifoundout.com | yes | ~2,000 words narrative | late | long-form story | Cartoon dated 17 Nov (archives say 16); Ideal 1907; no sources |
| 11 | invaluable.com blog | yes (5th on-intent) | ~2,000 words, makers + values | mid | auction data | Permission letter asserted without source |

Weak count in top 10: 5 (404, paywall, no-source short pieces).

Table stakes: hunt, Berryman cartoon, Michtom, Steiff, Roosevelt's dislike of "Teddy".
Gaps: date of the "Teddy's bear" → "teddy bear" shift; evidence from printed text; conflicting dates; Roosevelt's own reaction to the cartoon bear; rival names.

## Phase 2 — angle
Wins by being the only page that dates the possessive-to-generic change with Google Books Ngram figures and Roosevelt's 29 Dec 1902 letter, and lists the dates popular accounts disagree on.

## Phase 3 — sources (all fetched 23 Dec 2026)
- NPS, Origin of the Teddy Bear (nps.gov/stories/teddybear.htm) — hunt near Onward, 14 Nov 1902, Holt Collier. Different URL from the thrb page used in 4 earlier posts.
- McLaughlin 2025, JGAPE 24:367–389, open access, full PDF read (doi.org/10.1017/S153778142510087X) — Roosevelt to Berryman 29 Dec 1902 ("delighted with the little bear cartoons", cartouche); cub through "Hard to Keep Out" 10 Oct 1906; Green cartoon 19 Nov 1902. teddy-day-meaning (b1) cited this paper's PDF for "Roosevelt bears / Eaton 1906"; this post uses it for a different point.
- Cornell University Library, Animal Legends exhibition — "Teddy's Bear" sign, 3,000 Steiff bears 1903, "outrageous impertinence", Eaton 1905–06, Billy Possum, Franz Steiff button 1904, young female bear.
- V&A, Ideal bear c.1910 (O1246101) — "By 1906, the term teddy bear had become widely accepted".
- Google Books Ngram (JSON endpoint, English, smoothing 0): "Teddy bear" 1903 0.3, 1906 10.4, 1907 117.0, 1910 29.6, 1915 25.2; "Roosevelt bear" max 3.2 (1907). Lower-case 1900–01 hits are misdated books.

Blocked: loc.gov / Chronicling America (Cloudflare 403), americanhistory.si.edu (403), Project MUSE (Abate 2017, "Mickey Mouse as Teddy's Bear", verification wall), Wiktionary (429). Steiff's own site not used (BRIEF §5 bars brand sites).

findpapers queries: "teddy bear history Roosevelt", "teddy bear toy name eponym", "eponyms generic words from proper names", "deonymization proper name to common noun", "Clifford Berryman cartoon".

## Overlap check
Read teddy-day-meaning (b1) and happy-teddy-day-hindi-meaning (b3) in full. No reuse of TRA, FWS, HAL or Wiktionary "Teddy"; hunt kept to one paragraph; colour meanings not covered. ngram.mjs: 0 shared 8-grams.
