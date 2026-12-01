# BRIEF — 2026-12-01-valentine-b1 (BINDING) — Valentine's Day 2027, Batch 1 (50 blogs)

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `slug`, `angle`, `phenomenon`, `language`, `siblings`). Skill:
`.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row. Phase 8 (remediation) is run
later by the orchestrator. **Do not spawn agents.**

## A. Live notes from finished writers (read first)
- **FULL — do not cite:** `nrf.com`, `opm.gov`, `en.wikipedia.org`, `pewresearch.org`, `onlinelibrary.wiley.com`, `aclanthology.org`, `cambridge.org` (3 posts each); DoPT PDF on utilities.cept.gov.in at its 2-post cap; gottman.com bids article at its 2-post cap; paper Holt-Lunstad 2010 (PMC2910600) at its 2-post cap. Always run capcheck BEFORE choosing sources; it is the live truth.
- Verified by sibling writers: Galentine's episode aired 11 Feb 2010 (Parks and Recreation). US Presidents' Day is
  Mon 15 Feb 2027, so 13–15 Feb is a long weekend in the US. Super Bowl LXI is Sun 14 Feb 2027 at SoFi Stadium
  (verified by a sibling; sofistadium.com). Vasant Panchami falls on Promise Day 2027 per one sibling — verify. The "145M Valentine cards" stat has no public source — do not use it.
- capcheck counts a paper's Europe PMC "PMC" and "MED" URLs as two papers — check by title/DOI too. Papers at 2 posts already: DiDonato & Jakubiak 2016, Nakamine 2017, Holt-Lunstad 2010.
- Valentine Week origin: NO documented inventor or date. PLAN's "gift/card retail 1990s" is unsourced — say only "post-1990s, shaped by retail and media" unless you find a source.
- India holiday status: a sibling found India's 2027 central-government holiday list (DoPT order) at utilities.cept.gov.in; US federal holidays are in 5 U.S.C. § 6103 (law.cornell.edu). Each URL is capped at 2 posts, so check capcheck first.
- The `/love-gf` 29.7%-of-views line is already used by several siblings; prefer a different facts.md line if one fits.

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
- `batchMeta.categorySlug`: gift and card rows (`cluster` gift or cards) → `digital-gifts-romance`;
  Galentine/friends rows → `modern-romance`; everything else → `modern-romance`. Not `indian-festivals`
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

## 4. Phase 1 — SERP. Budget: at most 3 searches for your row
- **WebSearch** first (session cap 200, shared by every writer). If it errors on budget:
  `ctx_fetch_and_index("https://html.duckduckgo.com/html/?q=<keyword>", "<slug>-serp")` labelled
  "DuckDuckGo, lower confidence", recorded in `structuralLimitations`. Firecrawl: do not use (credits exhausted).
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
- `node content/batches/2026-12-01-valentine-b1/findpapers.mjs "<phenomenon query>"` (Crossref + Europe PMC,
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
  **europepmc.org** (cap-exempt), not doi.org. Run `node content/batches/2026-12-01-valentine-b1/capcheck.mjs`
  before you finish — siblings write in parallel. The 11 pick-up-line rows and the 10 language rows share a
  research pool: stick to YOUR row's phenomenon so you don't collide.

## 6. Writing rules
- **Language:** match the language the top 3 results for your keyword use. `language` hi rows: if the SERP is
  Hindi-script pages, write the body in Hindi (Devanagari) — `valentine-week-in-hindi` is Hindi body regardless.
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
- Run `node scripts/verify-batch.mjs content/batches/2026-12-01-valentine-b1` from the repo root and fix your
  own lines until clean. Ignore problems on sibling slugs (missing files are expected mid-batch). Do not edit
  `batch.json`, `PLAN.json`, `BRIEF.md` or any sibling's files.

## 8. Output and report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 150 words: slug, body words, FAQ
count, searches used, weak count in your top 10, sources (domains), audit failures, one-line honest
assessment, and any brief claim you found false.
