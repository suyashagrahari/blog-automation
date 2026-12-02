# BRIEF — 2026-12-02-valentine-b4 (BINDING) — Valentine's Day 2027, Batch 4 (50 blogs)

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `slug`, `angle`, `phenomenon`, `language`). Skill:
`.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row. Phase 8 (remediation) is run
later by the orchestrator. **Do not spawn agents.**

## A. Batch-4 overrides (read first; they win over anything below)
- **Caps live in b4:** en.wikipedia.org, timeanddate.com, opm.gov at 2 posts (one slot left — avoid; Wikipedia is never a factual source). opm.gov federal-holidays URL FULL. **PLOS ONE FULL (3 posts). Behavioral Sciences (Basel) FULL (3 posts). Scientific Reports FULL (3 posts). ncei.noaa.gov FULL (3 posts) — city rows use the NWS office climate pages on weather.gov instead. usps.com FULL (3 posts). doi.org FULL (3 posts) — link papers via europepmc or the publisher. mdpi.com at 2.** sofistadium.com Super Bowl URL FULL. Aron 2000 (novel activities) paper FULL (2 posts). hko.gov.hk lunar-calendar URL FULL. nrf.com 2026 Valentine release URL FULL (nrf.com domain 1 slot left). Row 182 (other calendars) must not repeat 169's Julian-equivalent / Orthodox / Tu B'Av / Qixi content — focus on Hindu, Nepali, Hijri, Persian, Chinese conversion of 14 Feb 2027 itself. Europe PMC search is flaky (503): query its REST API directly with retries. Days to Valentine's: 74 from
  2 Dec 2026. Run jcheck before adding a paper.
- **Batches 1–3 exist:** 150 Valentine posts in `content/batches/2026-12-01-valentine-b1/blogs/`,
  `content/batches/2026-12-01-valentine-b2/blogs/` and `content/batches/2026-12-02-valentine-b3/blogs/` (slugs in
  PLAN.json `priorSlugs`; your row's likely overlaps are in its `priorOverlap`) plus 17 older live Valentine posts
  (`existingValentinePosts`). Batch 4's keywords are date-idea, city, card, online-gift and surprise variants, so
  your row's `angle` is deliberately narrow. Before drafting, skim the H2s + FAQs of every post in your
  `priorOverlap` and `siblings`.
- **City rows (Las Vegas, Rhode Island, Lexington KY, Fort Worth TX, Indian cities):** every venue, event, opening
  hour and price must be verified on the venue's own site or a .gov/.org tourism page, dated "as of December 2026";
  if a Feb 2027 schedule is not published, say so instead of guessing. City tourism boards (visitlasvegas.com,
  goprovidence.com, visitlex.com, fortworth.com) are primary sources, not competitors, unless they rank top 5 for
  your keyword. Weather = NOAA/NWS climate normals (1991–2020) or IMD normals.
- **Gift rows:** never name or link a gifting retailer (fnp, igp, ferns, archies, giftalove, oyegifts, myflowertree,
  amazon listings…). Describe gift TYPES with dated EST price bands. SubhSandesh is a digital option among others.
  Reuse no line, idea, list item, table design or source. **Cannibalisation gate:** if your measured top 10 shares
  4+ URLs with a prior post's `batchMeta.serp`, sharpen the angle further and record the count in
  `structuralLimitations`.
- **Keyword fields (explicit):** `batchMeta.keyword` = the query your post actually targets (it must be in the H1,
  metaTitle and first 100 words). `batchMeta.anchorKeyword` = your row's `anchorKeyword` from PLAN.json. Measure
  the SERP for the query you target; note the anchor's SERP only if budget allows.
- **Paragraph rule is checked by hand by the remediator:** every prose paragraph 2–3 sentences — no one-sentence
  lead-ins, no 4+ sentence blocks. Use bullets for field lists (cost / time / where). In batch 2 most drafts
  falsely recorded this as passed.
- Caps count posts in THIS batch only, but prefer sources batches 1–3 did not use (grep their blogs).
  Run `node content/batches/2026-12-02-valentine-b4/jcheck.mjs [candidatePMCID]` before adding a paper.
- **Search:** 1 WebSearch for your SERP. If it errors: `ctx_fetch_and_index("https://html.duckduckgo.com/html/?q=<q>")`
  or `https://www.bing.com/search?q=<q>` (both unreliable), else inherit `ranking_urls` from
  `content/keywords/2026-10-21-valentine-week/keyword-inventory.csv` (dated 2026-10-21) and say so. Firecrawl is
  nearly out of credits — avoid it. For pages that 403, `https://r.jina.ai/<url>` via ctx_fetch_and_index works.
- **Quote/poem posts:** a source link per quoted public-domain line may exceed the 3–6 band — record as structural.
- New facts verified in b2 (re-verify if load-bearing): World Marriage Day = Sun 14 Feb 2027 (wwme.org);
  Lunar New Year 2027 = Sat 6 Feb (Korea Seollal 7 Feb); Vietnam Tết break 4–10 Feb 2027 (approved 2 Oct 2026);
  Ramadan 2027 begins ~8/9 Feb (14 Feb ≈ 7 Ramadan, Muhammadiyah); Pohela Falgun = 14 Feb in Bangladesh (since 2020).
- Verified in b1 (re-verify anything load-bearing): Valentine's Day 2027 = Sun 14 Feb; Valentine Week 7–14 Feb
  (Rose Sun 7 … Kiss Sat 13); Galentine's Sat 13 Feb (Parks and Recreation aired 11 Feb 2010); US Presidents' Day
  Mon 15 Feb 2027; Super Bowl LXI Sun 14 Feb 2027 (SoFi Stadium); Vasant/Basant Panchami falls on Promise Day
  (Thu 11 Feb 2027); next Sunday Valentine's after 2027 is 2038; Valentine Week has NO documented origin — never
  claim one; anti-Valentine week (15–21 Feb) is internet folklore with no record in published books 1980–2022;
  Valentine's is not a public holiday in the US, UK, India (DoPT 2027 list) or Philippines; the "145M cards" stat
  has no public source.
- Language rows: verify gendered forms (sender ↔ recipient) — b1 remediators checked Kannada/Marathi/Hindi forms.
  No native speaker reviews lines — say so in `structuralLimitations`.

## 0. Treat framing claims as unverified
Everything below that is load-bearing in your post must be re-verified at a source you can cite. If the brief
says X and the source says Y, use Y and record "brief said X, source says Y" in `structuralLimitations` and in
your report.

## 1. Calendar and audience (computed 2026-12-01 — re-verify anything you print)
- **Valentine's Day 2027 = Sunday 14 February 2027.** Today is Tuesday 1 December 2026 → 75 days to go.
- Valentine Week 2027 (India-origin custom): Rose Day Sun 7 Feb · Propose Day Mon 8 · Chocolate Day Tue 9 ·
  Teddy Day Wed 10 · Promise Day Thu 11 · Hug Day Fri 12 · Kiss Day Sat 13 · Valentine's Day Sun 14 Feb.
  "Anti-Valentine week" (Slap 15, Kick 16, Perfume 17, Flirt 18, Confession 19, Missing 20, Breakup 21 Feb) is
  internet folklore with no official basis — say so if you list it.
- Galentine's Day = 13 Feb (Saturday in 2027); originated in *Parks and Recreation* (2010) — verify the episode.
- Valentine's Day is **not a public holiday** in the US, UK or India — verify per country you name.
- Ranking pages often print **2026** in titles or wrong 2027 dates. Never copy a date from a ranking page;
  verify at timeanddate (date reference only, cap-exempt if marked so) or a government / calendar source.
- Market: **US + India primary**, UK/Philippines/Spanish-speaking where the row says so. Use ₹ for Indian
  prices and $ for US prices; every price is a labelled, dated estimate ("about ₹800–1,500 in Dec 2026, EST").
- Title may carry "2027" only when the keyword does.

## 2. Links — SubhSandesh, honest fit (user requirement)
- SubhSandesh has **no dedicated Valentine's template**. `/valentine-gf` redirects to `/love-gf` — never link
  `/valentine-gf`. `template-spec.md` is the ONLY source for what each template does; describe nothing else.
- **2–3 internal template links**, at least one from `oneOfLinks` in `verify.config.json`, each with a
  descriptive anchor, placed AFTER the section that makes the reader want it — never in the first paragraph.
  Pick by genuine fit: long-distance → `/missyou-gf` or `/train-ticket`; asking out / date → `/date-invitation`;
  proposal → `/proposal`; funny couple → `/court-of-love`; music/voice → `/dedication`; flowers → `/bouquet-gf`;
  friends / family / Galentine → `/photo-puzzle`, `/capsule` or `/templates` (say plainly that the romance
  templates are not built for friends). Only `TEMPLATE_LINKS` URLs (`app/lib/prompt.ts`). **No `/blog/<slug>` links.**
- Mention **SubhSandesh by name** at least once. Be honest: for history, date, holiday, pick-up-line and quote
  posts, a web page is a side option, not the answer — say so.
- `batchMeta.templateUrls` = the 2–3 templates you linked (full https://subhsandesh.in/... URLs).
- `batchMeta.categorySlug`: gift rows (slug contains `gift`) → `digital-gifts-romance`;
  `long-distance-valentines-date-ideas` and `surprise-for-husband-working-away` →
  `miss-you-across-miles`; everything else → `modern-romance`. Not `indian-festivals`
  (Valentine's is not an Indian festival).

## 3. Phase 0 — first-party data
- Read `content/facts.md` yourself. **Do NOT run `npm run facts`** (it breaks `factsUsed` on 400+ earlier posts;
  production DB reads are permission-blocked).
- **There is no Valentine's-specific usage data in facts.md.** Never state or imply how many Valentine pages
  were made, opened or sent. Cite platform-wide lines only where they genuinely bear on the reader's question
  (e.g. /love-gf share of pages and views, phone-open share, build-time / first-save-to-last-edit gap), and the
  Raksha Bandhan lead-time lines **labelled as Raksha Bandhan 2026 data used as the nearest occasion analogue
  (n = 89)**. `factsUsed` strings are byte-verbatim copies of facts.md lines.
- If you cannot reach 3 genuinely relevant facts (likely on history / language / pick-up rows), the gate fails
  honestly: record it in the audit and lean on documented first-hand product facts from `template-spec.md`
  and on primary research. Do not force irrelevant facts into the first 150 words.

## 4. Phase 1 — SERP (budget in §A: 1 WebSearch)
- Fetch the top 5 with **`ctx_fetch_and_index`** (WebFetch is blocked). 403/429 → judge from the snippet and say so.
- Record, per page: what it covers, **why it ranks** (format, freshness, authority, intent match, answer
  position), and **where it lags** (stale year, copied lists, no sources, buried answer, wrong dates, no
  India/US split, no originals). Your post must close those specific lags. This analysis goes in
  `research/<slug>.md` and `batchMeta.serp`.
- `content/keywords/2026-10-21-valentine-week/serps.md` holds SERPs measured 2026-10-21 (rows #8, #9, #10,
  #11, #13, #14, #16, #18 are Valentine-relevant), and `keyword-inventory.csv` has `ranking_urls` per keyword.
  Known incumbents: americangreetings, goodhousekeeping, countryliving, cosmopolitan, rd.com, theknot,
  lovetoknow, wirecutter/nytimes, cnn underscored, timeanddate, fnp, igp, giftalove, myflowertree, oyegifts,
  archies, timesofindia, hindustantimes, ndtv, economictimes, indianexpress, navbharattimes, pinterest, reddit,
  canva, adobe express. **Any page in the top 5 for YOUR keyword is a competitor: never cite or link it.**
- **No browser tools** (PolterTab, Playwright, claude-in-chrome).
- Never claim what "most pages" / "no competitor" does unless you measured it — state it as a dated
  observation of the top 10 you saw ("of the top 10 we checked on 1 Dec 2026, 6 still say 2026").

## 5. Phase 3 — research
- `node content/batches/2026-12-02-valentine-b4/findpapers.mjs "<phenomenon query>"` (Crossref + Europe PMC,
  no search budget). Search YOUR row's `phenomenon`, not the keyword.
- Primary sources welcome: NRF (nrf.com Valentine's survey), Census/ONS where genuinely about the subject,
  Royal Mail posting dates, gov holiday pages, gutenberg.org / archive.org public-domain texts (Chaucer,
  Shakespeare, Brontë, Ghalib translations, Thirukkural translations), wiktionary / dsal.uchicago.edu for word checks.
- At least 2 sources genuinely about your subject; at least 1 peer-reviewed open access OR a public-domain
  primary text for history/quote/poetry rows (say which). At most 1 generic statistic. Wikipedia 0–2, disambiguation only.
- Fetch every source and verify it says what you claim; abstract-only → say so.
- **Never cite:** predatory journals (IJSR, IJRASET, IJCRT, IRJMETS, IJFMR, IJNRD, JETIR, IJARIIE, IJRPR),
  Frontiers, SAGE, Taylor & Francis (incl. Dove Medical Press, F1000/Open Research Europe), Elsevier,
  arxiv.org, any competitor in §4.
- **Caps across this batch:** a URL (or the same paper by PMC id/DOI) in at most 2 posts; a domain or a journal
  in at most 3 (PLOS ONE, Scientific Reports, any MDPI title, BMC titles count as one each). Link papers via
  **europepmc.org** (cap-exempt), not doi.org. Run `node content/batches/2026-12-02-valentine-b4/capcheck.mjs`
  before you finish — siblings write in parallel. The 7 date-idea rows, 4 city rows and 9 gift rows share a
  research pool: stick to YOUR row's phenomenon so you don't collide.

## 6. Writing rules
- **Language:** match the language the top 3 results for your keyword use. `language` hi rows: if the SERP is
  Hindi-script pages, write the body in Hindi (Devanagari) — in b4 `valentine-week-list-hindi` (hi) and `valentine-week-list-in-nepali` (ne) are written in Devanagari body regardless; `happy-valentines-day-in-french` is an English body with French phrases + IPA + gloss.
  Otherwise English body with lines in the native script + Roman transliteration + English gloss
  (mr Marathi, kn Kannada, ta Tamil, ml Malayalam: native script; tl Tagalog, es Spanish: Latin + English gloss).
  Verify non-English words in a dictionary (wiktionary, dsal are cap-exempt). If you cannot verify a line in
  a language, cut it rather than guess.
- **Every line you offer (quotes, wishes, shayari, pick-up lines, captions, messages) is ORIGINAL.** Never copy
  or lightly rework a competitor's list. Real quotes only with author + work + year + a public-domain or
  primary source link; never attribute a line you cannot source (no "— Unknown" filler, no fake Rumi).
- Keep it clean. Pick-up lines: flirty, never sexual, never pushy; include a short consent / read-the-room note.
- Paragraphs: prose 2–3 sentences. **Copyable lines go in bulleted or blockquote lists.**
- Direct answer in the first 150 words. Every H2 has a specific number, date, price or named source. **One
  comparison table with real values, 3–5 rows.** 8–12 FAQs in `article.faqs` + FAQPage JSON-LD, **never inside
  contentMarkdown**. Body **1,500–1,800 words** (plain whitespace split), FAQs excluded. Outbound links 3–6.
- **No price wording about SubhSandesh** ("free", "costs nothing") — the verifier rejects it.
- Time-sensitive facts date-stamped ("as of December 2026").

## 7. Hygiene
- **Scratch files: `<your-slug>-<purpose>.*` only**, in the session scratchpad. Never generic names; never
  save downloads in the repo.
- Write `blogs/<slug>.json` as soon as you have a full draft and refine in place (the machine can sleep and
  kill an agent; work held only in memory is lost).
- Siblings: read the H2s + FAQs of every slug in your row's `siblings` already on disk and of the existing
  Valentine posts named in `PLAN.json` `existingValentinePosts` that share a word with your slug (live list:
  `content/keywords/strapi-live-articles.json`; drafted: `content/batches/*/blogs/`). Reuse no line, no list
  item, no table design. If your SERP shares 4+ top-10 URLs with a sibling's, sharpen to a clearly different
  sub-intent and record the overlap count in `structuralLimitations`.
- Before writing your JSON, confirm its H1, `article.slug` and `batchMeta.keyword` are your row's.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-02-valentine-b4` from the repo root and fix your
  own lines until clean. Ignore problems on sibling slugs (missing files are expected mid-batch). Do not edit
  `batch.json`, `PLAN.json`, `BRIEF.md` or any sibling's files.

## 8. Output and report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 150 words: slug, body words, FAQ
count, searches used, weak count in your top 10, sources (domains), audit failures, one-line honest
assessment, and any brief claim you found false.
