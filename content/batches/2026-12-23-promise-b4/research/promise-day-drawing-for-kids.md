# Research — promise-day-drawing-for-kids (row 26, writer F)

Keyword: promise day drawing for kids · Phenomenon: children's art and fine motor skills · Written 2026-12-23.

## Phase 0 — first-party data
facts.md (2026-09-24 vintage) has no Promise Day, Valentine-week, school or child-audience line. No platform-wide line answers "what should my child draw". factsUsed = [] (structural fail, per brief: never force).

## Phase 1 — SERP (23 Dec 2026)
- `scripts/serp-ddg.mjs` run once: "no results parsed".
- One WebSearch "promise day drawing for kids India" — US index. No result was about Promise Day.

| # | Page | On-intent? | Read | Main points / format | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|
| 1 | twinkl.com Children's Day drawing prompt | other occasion | empty on fetch | resource listing | education brand | not Promise Day; resource gate |
| 2 | skillmatics.in 8 Republic Day drawing activities | other occasion | yes | 8 numbered ideas, Pinterest images, product cards (₹295 game), key takeaways | brand domain, list format | product plugs inside list; "2026" stamp; no ages; no sources |
| 3 | talentgum.com Republic Day drawings | other occasion | yes | step-by-step flag/mandala drawing, ~8-min read, 2022 | step text, examples | stale (2022); no ages; no safety |
| 4 | complan.in Children's Day drawing ideas | other occasion | fetch failed (HTTP parser error) | — | brand domain | — |
| 5 | template.net Republic Day drawings | listing | no editorial text | templates | — | weak |
| 6 | adobe.com/in Independence Day drawing | other occasion (competitor) | — | — | domain | — |
| 7 | complan.in Independence Day drawings | other occasion | — | — | — | — |
| 8 | twinkl.com Children's Day activities | other occasion | — | — | — | — |
| 9 | eurokidsindia.com Easy drawing ideas for kids (Mar 2026) | general | yes | benefits list (creativity, hand–eye coordination), materials, 20+ ideas with YouTube links | preschool brand, broad coverage | no ages beyond "nursery", no sources for benefit claims, nothing on Promise Day |
| 10 | infinitylearn.com Republic Day drawing | other occasion | yes | 10 ideas, lead form, links to slogans/poems | education domain | lead-gen clutter; no steps by age |
| + | orchidsinternationalschool.com Diwali drawing (next on-format) | other occasion | yes | 10 ideas with pictures | school domain | no ages, no sources |

Weak count: 10 of 10 off-intent for Promise Day.

**Table stakes:** numbered drawing ideas with step text; materials list; benefits line; quick start.
**Gaps closed:** Promise Day-specific drawings (pinky hands, promise jar, rainbow, tree, comic); age bands 4–10; trace-then-copy order from a study; CDC milestone anchors (grip, figure drawing, attention span); material-safety seal; friendship (non-romantic) framing; short promises to write; date-anchored school-day note.
**Fan-out sub-queries → H2s:** which drawing for which age; why trace first; step-by-step drawings; what to write; materials/safety/cost; how to give it; web page vs paper.

Angle: wins by being the only page for this keyword that matches each Promise Day drawing to an age band using CDC milestones and a 2026 trace-then-copy study, with friendship framing and art-material safety.

## Phase 3 — sources (all fetched 23 Dec 2026)
1. Lersilp et al. 2026, Occupational Therapy International (Wiley/Hindawi, CC BY) — europepmc PMC12932967, full text read. n = 30 preschoolers aged 2–6, Chiang Mai; 20 sessions/10 h; tracing lines → copying lines → tracing shapes → copying shapes → drawing figures; 22/30 improved (73.33%); best gains 4.0–4.11 y; no control group. **Peer-reviewed, about the phenomenon.**
2. CDC Milestones by 4 Years (dated 15 Dec 2026): 75%+ rule; draws person with 3+ body parts; holds crayon between fingers and thumb.
3. CDC Milestones by 5 Years: attention 5–10 min in arts and crafts; writes some letters of name.
4. ACMI Materials Safety: AP seal for kids in sixth grade or younger; toxicologist-assessed. US industry body.

findpapers queries tried: "children drawing fine motor skills development"; "children copying geometric shapes age visual-motor integration drawing"; "children's drawing development human figure age"; "pencil grasp development preschool children age"; "drawing intervention fine motor skills kindergarten"; "shape copying circle square triangle children age norms". Rejected: Frontiers titles (banned), Annals of Medicine (Taylor & Francis, banned), PLOS ONE (over-used), PMC6767704 (already used in rose-day-drawing-ideas).

## Overlap check
Format twins read (outline, sources, FAQs): chocolate-day-drawing-easy, propose-day-drawing-easy, rose-day-drawing-ideas, teddy-day-easy-drawing. They organise by drawing/time/pencil grade; this post organises by age band, with a different table design and different sources. ngram.mjs: 0 runs after rewrite.
