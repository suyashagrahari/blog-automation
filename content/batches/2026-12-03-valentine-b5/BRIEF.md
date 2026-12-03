# BRIEF — 2026-12-03-valentine-b5 (BINDING) — Valentine's Day 2027, Batch 5 (50 blogs)

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `slug`, `angle`, `phenomenon`, `language`). Skill:
`.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row. Phase 8 (remediation) is run
later by the orchestrator. **Do not spawn agents.**

## A. Batch-5 overrides (read first; they win over anything below)
- **Owner goal:** the best page on Google and in AI answers for your keyword. Do the deep SERP work: fetch and READ the
  top 5 ranking pages in full, record per page its main points, how it is written (structure, answer position, formats,
  tone), WHY it ranks, and WHAT IT MISSES. Your post must contain everything they do well AND close every gap you found,
  with at least one peer-reviewed / scholarly paper on your row's `phenomenon` (read it; cite what it says).
- **Caps live in b5:** **support.apple.com, support.google.com, en.wikipedia.org, faq.whatsapp.com FULL (3 posts). Journals FULL: PLOS ONE, Behavioral Sciences (Basel), Scientific Reports, BMC Psychology.** timeanddate.com FULL. nrf.com, doi.org, ecfr.gov, pe.usps.com at 2 (one slot left each). Prefer sources batches 1–4 did not use.
  Europe PMC search is flaky (503): query its REST API directly with retries. Days to Valentine's: 73 from 3 Dec 2026.
- **Batches 1–4 exist:** 200 Valentine posts in `content/batches/2026-12-0*-valentine-b{1,2,3,4}/blogs/` (slugs in
  PLAN.json `priorSlugs`; your row's likely overlaps are in its `priorOverlap`) plus 17 older live Valentine posts.
  Batch 5 is cards / messages / quotes / poems / captions — the most saturated cluster — so your row's `angle` is
  deliberately narrow. Before drafting, skim the H2s + FAQs of every post in your `priorOverlap` and `siblings`.
  Reuse no line, idea, list item, table design or source. **Cannibalisation gate:** if your measured top 10 shares
  4+ URLs with a prior post's `batchMeta.serp`, sharpen the angle further and record the count in
  `structuralLimitations`.
- **Keyword fields (explicit):** `batchMeta.keyword` = your row's `keyword` (in the H1, metaTitle and first 100 words).
  `batchMeta.anchorKeyword` = your row's `anchorKeyword`.
- **Paragraph rule is checked by hand by the remediator:** every prose paragraph 2–3 sentences — no one-sentence
  lead-ins, no 4+ sentence blocks. Copyable lines go in bullets or blockquotes.
- Run `node content/batches/2026-12-03-valentine-b5/jcheck.mjs [candidatePMCID]` before adding a paper, and
  `capcheck.mjs` before finishing.
- **Search:** 1 WebSearch for your SERP. If it errors: `ctx_fetch_and_index("https://html.duckduckgo.com/html/?q=<q>")`
  or Bing (unreliable), else inherit `ranking_urls` from `content/keywords/2026-10-21-valentine-week/keyword-inventory.csv`
  and say so. Firecrawl is nearly out of credits — avoid it. For pages that 403, try `https://r.jina.ai/<url>`.
- **Quote/poem/letter posts:** quote ONLY public-domain text you fetched (gutenberg.org, archive.org, wikisource —
  cap-exempt), with author, work and year; a source link per quoted line may exceed the 3–6 band — record as structural.
  Original poems/messages/captions must be genuinely original.
- Verified facts (re-verify anything load-bearing): Valentine's Day 2027 = Sun 14 Feb; Valentine Week 7–14 Feb
  (Rose Sun 7 … Kiss Sat 13); Galentine's Sat 13 Feb; Super Bowl LXI Sun 14 Feb 2027; Valentine Week has NO documented
  origin; anti-Valentine week is internet folklore; Valentine's is not a public holiday in the US, UK, India; Mexico's
  14 Feb is "Día del Amor y la Amistad".
- Language rows (es): verify every phrase in RAE / Wiktionary (cap-exempt); no native speaker reviews lines — say so.

## 0. Treat framing claims as unverified
Everything below that is load-bearing in your post must be re-verified at a source you can cite. If the brief
says X and the source says Y, use Y and record "brief said X, source says Y" in `structuralLimitations` and in
your report.

## 1. Calendar and audience (computed 2026-12-01 — re-verify anything you print)
- **Valentine's Day 2027 = Sunday 14 February 2027.** Today is Thursday 3 December 2026 → 73 days to go.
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

## 2. Links — SubhSandesh Valentine templates (owner requirement)
- SubhSandesh HAS Valentine templates: each Valentine Week day comes in **Normal**, **✦ Premium** and **✦ Ultra**.
  `template-spec.md` is the ONLY source for what each does; describe nothing else. Never state prices or say "free".
  Never link `/valentine-gf` or `/valentine-bestfriend` (they 307 to /love-gf). Only `TEMPLATE_LINKS` URLs. No `/blog/` links.
- **Your row's `templateUrls` in PLAN.json are fixed** — copy them to `batchMeta.templateUrls` exactly.
- **Body links:** for rows whose templateUrls are the three Valentine's Day tiers, link ALL THREE in the body —
  Valentine's Day — Our Valentine Night (/happy-valentines-day), ✦ Premium Be My Valentine Carnival
  (/happy-valentines-day-premium) and ✦ Ultra The Book of Us (/happy-valentines-day-ultra) — with descriptive anchors,
  in a section AFTER the reader wants it (never the first paragraph), saying in one line how the three styles differ
  using template-spec text. If your row also lists /fireflies-ultra, you may link it as a 4th. For the Valentine Week
  row (all 8 day templates), link all eight days by name plus one sentence naming the ✦ Premium and ✦ Ultra styles
  (link /happy-valentines-day-premium and /happy-valentines-day-ultra) — up to 10 links is allowed for that row.
  Friends/kids/self/group rows: link the 2 templates given and say plainly the Valentine pages are built for couples.
- Mention **SubhSandesh by name** at least once. Be honest: for quote/poem/caption posts a web page is a side option.
- `batchMeta.categorySlug` = `valentines-day` for every row.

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
- `node content/batches/2026-12-03-valentine-b5/findpapers.mjs "<phenomenon query>"` (Crossref + Europe PMC,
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
  **europepmc.org** (cap-exempt), not doi.org. Run `node content/batches/2026-12-03-valentine-b5/capcheck.mjs`
  before you finish — siblings write in parallel. The 7 date-idea rows, 4 city rows and 9 gift rows share a
  research pool: stick to YOUR row's phenomenon so you don't collide.

## 6. Writing rules
- **Language:** match the language the top 3 results for your keyword use. `language` hi rows: if the SERP is
  Hindi-script pages, write the body in Hindi (Devanagari) — in b5 `valentines-cards-in-spanish` (es) is an English body with Spanish lines + English gloss.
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
- Run `node scripts/verify-batch.mjs content/batches/2026-12-03-valentine-b5` from the repo root and fix your
  own lines until clean. Ignore problems on sibling slugs (missing files are expected mid-batch). Do not edit
  `batch.json`, `PLAN.json`, `BRIEF.md` or any sibling's files.

## 8. Output and report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 150 words: slug, body words, FAQ
count, searches used, weak count in your top 10, sources (domains), audit failures, one-line honest
assessment, and any brief claim you found false.
