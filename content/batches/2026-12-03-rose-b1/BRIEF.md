# BRIEF — 2026-12-03-rose-b1 (BINDING) — Rose Day 2027, Batch 1 (50 blogs)

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `anchorKeyword`, `slug`, `angle`, `phenomenon`, `language`, `templateUrls`). Skill:
`.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row. Phase 8 (remediation) is run
later by the orchestrator. **Do not spawn agents.**

## A. Batch overrides (read first; they win over anything below)
- **Owner goal:** the best page on Google and in AI answers for your keyword. Do the deep SERP work: fetch and READ the
  top 5 ranking pages in full, record per page its main points, how it is written (structure, answer position, formats,
  tone, length), WHY it ranks, and WHAT IT MISSES. Your post must contain everything they do well AND close every gap
  you found, with at least one peer-reviewed / scholarly paper on your row's `phenomenon` that you read (or, for
  quote/poetry/language rows, a public-domain primary text or dictionary you fetched — say which). Cite what it says.
- **Owner requirement — Rose Day templates:** every post names and links the Rose Day templates in its row's
  `templateUrls` (see §2). This is checked by hand.
- **Caps live in this batch (updated as posts land):** the nist.gov time URL is FULL (2 posts); timeanddate.com is FULL (3 posts) — do not cite it. Time-zone / clock-change tables are ALREADY in 3 posts (rose-day-2027-date, rose-day-ideas-for-long-distance-relationship, happy-rose-day-2027-plan): do not add another one. The Greenaway 1884 colour list is in 2 posts. Paper PMC12842814 (Agustín Llach 2025, L1 vs L2 love words) is FULL. Paper PMC13708193 (rose vase life) is FULL. Journals PLOS ONE and Scientific Reports are FULL (3 posts each) — do not cite any paper from either. aclanthology.org is FULL (3 posts). Journal Social Cognitive and Affective Neuroscience (SCAN) is OVER cap — do not cite it. rose-day-quotes-in-hindi already has the ishq/mohabbat/pyaar/sneh word guide — Hindi rows must not repeat it. Run `capcheck.mjs` before finishing; the orchestrator broadcasts
  domains/journals that fill up. Prefer sources Valentine batches 1–5 did not lean on (PLOS ONE, Sci Rep, Behav Sci,
  BMC Psychol, support.apple/google, faq.whatsapp, en.wikipedia were heavily used there).
  Europe PMC search is flaky (503): query its REST API directly with retries.
- **Keyword fields (explicit):** `batchMeta.keyword` = your row's `keyword` (in the H1, metaTitle — starting within
  its first five words — and the first 100 words). `batchMeta.anchorKeyword` = your row's `anchorKeyword`; work the
  anchor phrase in naturally once (an H2 or the body) where it reads well.
- **Paragraph rule is checked by hand by the remediator:** every prose paragraph 2–3 sentences — no one-sentence
  lead-ins, no 4+ sentence blocks. Copyable lines go in bullets or blockquotes.
- Run `node content/batches/2026-12-03-rose-b1/jcheck.mjs [candidatePMCID]` before adding a paper, and
  `node content/batches/2026-12-03-rose-b1/capcheck.mjs` before finishing.
- **Search:** 1 WebSearch for your SERP. If it errors: `ctx_fetch_and_index("https://html.duckduckgo.com/html/?q=<q>")`
  or Bing (unreliable), else inherit `ranking_urls` from `content/keywords/2026-10-21-valentine-week/keyword-inventory.csv`
  and say so. Avoid Firecrawl (credits low). r.jina.ai is permission-denied; for pages that 403, read the next-ranked page instead.
- **Quote/poem/shayari posts:** quote ONLY public-domain text you fetched (gutenberg.org, archive.org, wikisource,
  rekhta only for verifying Ghalib/Mir text — not as a link target if it 403s), with author, work and year; a source link
  per quoted line may exceed the 3–6 band — record as structural. Original lines must be genuinely original.
  Never attribute a line you cannot source (no fake Rumi/Ghalib/Gulzar, no "— Unknown"). Do NOT quote copyrighted
  modern poets or film songs (Gulzar, Javed Akhtar, Bollywood lyrics, Amrita Pritam, Harivansh Rai Bachchan are in copyright).

## 0. Treat framing claims as unverified
Everything below that is load-bearing in your post must be re-verified at a source you can cite. If the brief
says X and the source says Y, use Y and record "brief said X, source says Y" in `structuralLimitations` and in
your report.

## 1. Calendar and audience (computed 2026-12-03 — re-verify anything you print)
- **Rose Day 2027 = Sunday 7 February 2027.** Today is Thursday 3 December 2026 → 66 days to go.
- Valentine Week 2027: Rose Day Sun 7 Feb · Propose Day Mon 8 · Chocolate Day Tue 9 · Teddy Day Wed 10 ·
  Promise Day Thu 11 · Hug Day Fri 12 · Kiss Day Sat 13 · Valentine's Day Sun 14 Feb.
- Valentine Week / Rose Day has **no documented origin** — it is a popular custom (strongest in India, also Nepal,
  Pakistan, Bangladesh, Indian diaspora). Do not invent a founder, year or story. Anti-Valentine week is internet folklore.
- Rose Day is **not a public holiday** anywhere you name; 7 Feb 2027 is a Sunday, so most offices/schools are shut anyway.
- Ranking pages often print **2026** or wrong 2027 dates. Never copy a date from a ranking page; verify at
  timeanddate (date reference) or a calendar source.
- Market: **India primary, US/UK/Gulf diaspora secondary.** ₹ for Indian prices, $ for US; every price is a labelled,
  dated estimate ("about ₹30–80 a stem in Dec 2026, EST"). Rose prices spike in the week before 14 Feb — if you state
  how much, source it or label it an estimate.
- Title may carry "2027" only when the keyword does.

## 2. Links — SubhSandesh Rose Day templates (owner requirement)
- SubhSandesh HAS Rose Day templates in three styles. `template-spec.md` is the ONLY source for what each does;
  describe nothing else. Never state prices or say "free". Only `TEMPLATE_LINKS` URLs. No `/blog/` links.
  - **Rose Day** (Normal) — https://subhsandesh.in/happy-rose-day — press and hold to grow a rose in your colour,
    pluck loves-me-not, open a wax-sealed letter.
  - **Rose Day ✦ Premium — The Rose Garden** — https://subhsandesh.in/happy-rose-day-premium
  - **Rose Day ✦ Ultra — Seven Stems, Pressed for Keeps** — https://subhsandesh.in/happy-rose-day-ultra
- **Your row's `templateUrls` in PLAN.json are fixed** — copy them to `batchMeta.templateUrls` exactly (full URLs).
- **Body links:** romantic rows link ALL THREE Rose Day tiers in the body by name with descriptive anchors, in a section
  AFTER the reader wants it (never the first paragraph), saying in a line or two how the three styles differ using
  template-spec text (e.g. Normal = grow one rose + loves-me-not + letter; Premium = seed packet with their name,
  photos arranged into a bouquet, your voice and song; Ultra = seven stems with your line on each tag, pressed into a
  journal). Rows that also list /bouquet-gf may link Build-a-Bouquet as a 4th (max 4 internal links).
  Best-friend rows (templateUrls = /happy-rose-day + /photo-puzzle + /capsule): link all three, and say plainly the
  Rose Day page is built for couples (loves-me-not) so for a friend the photo puzzle or time capsule fits better.
- Mention **SubhSandesh by name** at least once. Be honest: for quote/shayari/caption posts a web page is a side option,
  not the answer.
- `batchMeta.categorySlug` = `valentines-day` for every row.

## 3. Phase 0 — first-party data
- Read `content/facts.md` yourself. **Do NOT run `npm run facts`** (it breaks `factsUsed` on 600+ earlier posts;
  production DB reads are permission-blocked).
- **There is no Rose Day / Valentine-specific usage data in facts.md.** Never state or imply how many Rose Day pages
  were made, opened or sent. Cite platform-wide lines only where they genuinely bear on the reader's question
  (e.g. phone-open share, build-time / first-save-to-last-edit gap, /bouquet-gf lines if present), and the Raksha
  Bandhan lead-time lines **labelled as Raksha Bandhan 2026 data used as the nearest occasion analogue (n = 89)**.
  `factsUsed` strings are byte-verbatim copies of facts.md lines.
- If you cannot reach 3 genuinely relevant facts (likely on history / language / quote rows), the gate fails
  honestly: record it in the audit and lean on documented first-hand product facts from `template-spec.md`
  and on primary research. Do not force irrelevant facts into the first 150 words.

## 4. Phase 1 — SERP (budget in §A: 1 WebSearch)
- Fetch the top 5 with **`ctx_fetch_and_index`** (WebFetch is blocked). 403/429 → read the next-ranked page, or judge from the
  snippet and say so.
- Record, per page: main points, how it is written (structure, answer position, formats, tone, length), **why it
  ranks** (format, freshness, authority, intent match, answer position), and **where it lags** (stale year, copied
  lists, no sources, buried answer, wrong dates, no originals, no script/transliteration, no India/abroad split).
  Your post must close those specific lags. This analysis goes in `research/<slug>.md` and `batchMeta.serp`.
- Known incumbents for Rose Day: timesofindia, hindustantimes, ndtv, indiatoday, economictimes, indianexpress,
  news18, jagran, navbharattimes, abplive, zeenews, india.com, fnp, igp, ferns n petals, floweraura, giftalove,
  myflowertree, oyegifts, archies, winni, bloomsvilla, pinterest, sharechat, quora, reddit, canva, adobe express.
  **Any page in the top 5 for YOUR keyword is a competitor: never cite or link it.**
- **No browser tools** (PolterTab, Playwright, claude-in-chrome).
- Never claim what "most pages" / "no competitor" does unless you measured it — state it as a dated observation of
  the top 10 you saw ("of the top 10 we checked on 3 Dec 2026, 6 still say 2026").

## 5. Phase 3 — research
- `node content/batches/2026-12-03-rose-b1/findpapers.mjs "<phenomenon query>"` (Crossref + Europe PMC, no search
  budget). Search YOUR row's `phenomenon`, not the keyword. Rose-specific science exists: postharvest vase life
  (horticulture journals — check publisher), flower-receiving and emotion, colour–emotion.
- Primary sources welcome: gutenberg.org / archive.org public-domain texts (Shakespeare, Burns, Herrick, Moore,
  Rossetti, Kate Greenaway's *Language of Flowers* 1884, Henrietta Dumont's *The Floral Offering*, Tagore, Sarojini
  Naidu, Ghalib translations), wiktionary / dsal.uchicago.edu (Platts, Molesworth, McGregor) for word checks,
  faq.whatsapp.com / help.instagram.com for platform limits, creativecommons.org for licences, w3.org for WCAG.
- At least 2 sources genuinely about your subject; at least 1 peer-reviewed open access OR a public-domain primary
  text / dictionary for quote/language rows (say which). At most 1 generic statistic. Wikipedia 0–2, disambiguation only.
- Fetch every source and verify it says what you claim; abstract-only → say so.
- **Never cite:** predatory journals (IJSR, IJRASET, IJCRT, IRJMETS, IJFMR, IJNRD, JETIR, IJARIIE, IJRPR),
  Frontiers, SAGE, Taylor & Francis (incl. Routledge, Dove Medical Press, F1000/Open Research Europe), Elsevier
  (incl. ScienceDirect, Cell Press, Postharvest Biology and Technology, Scientia Horticulturae), arxiv.org, any
  competitor in §4. Before adding ANY paper, check its publisher.
- **Caps across this batch:** a URL (or the same paper by PMC id/DOI) in at most 2 posts; a domain or a journal in at
  most 3 (PLOS ONE, Scientific Reports, any MDPI title, BMC titles count as one each). Link papers via
  **europepmc.org** (cap-exempt), not doi.org. Cap-exempt reference domains are listed in `verify.config.json`
  (gutenberg, archive.org, wikisource, wiktionary, dsal, europepmc …). Run capcheck before you finish — siblings write
  in parallel. The 9 Hindi rows, 3 Marathi rows and the quote/poetry rows share a source pool: stick to YOUR row's
  phenomenon so you don't collide.

## 6. Writing rules
- **Language:** match the language the top 3 results for your keyword use. `hi` rows: if the SERP is Hindi-script
  pages, write the body in Hindi (Devanagari); otherwise English body with lines in Devanagari + Roman transliteration +
  English gloss. `mr`/`ne` rows: English body with Devanagari lines + Roman + gloss unless the SERP is native-script.
  `bn` row: Bengali script + transliteration + gloss. Verify non-English words in a dictionary (wiktionary, dsal are
  cap-exempt). If you cannot verify a line in a language, cut it rather than guess. No native speaker reviews lines —
  say so in `structuralLimitations`.
- **Every line you offer (quotes, wishes, shayari, captions, messages, status) is ORIGINAL** unless it is a sourced
  public-domain quotation. Never copy or lightly rework a competitor's list.
- Keep it clean and family-safe. Confession rows: include a short consent / read-the-room note.
- Paragraphs: prose 2–3 sentences. **Copyable lines go in bulleted or blockquote lists.**
- Direct answer in the first 150 words (date rows: the date in sentence one). Every H2 has a specific number, date,
  price or named source. **One comparison table with real values, 3–5 rows.** 8–12 FAQs in `article.faqs` + FAQPage
  JSON-LD, **never inside contentMarkdown**. Body **1,500–1,800 words** (plain whitespace split), FAQs excluded.
  Outbound links 3–6.
- **No price wording about SubhSandesh** ("free", "costs nothing") — the verifier rejects it.
- Time-sensitive facts date-stamped ("as of December 2026").

## 7. Hygiene
- **Scratch files: `<your-slug>-<purpose>.*` only**, in the session scratchpad. Never generic names; never save
  downloads in the repo.
- Write `blogs/<slug>.json` as soon as you have a full draft and refine in place (the machine can sleep and kill an
  agent; work held only in memory is lost).
- Overlap: read the H2s + FAQs of every slug in your row's `siblings` already on disk and of every slug in your row's
  `priorOverlap` (Valentine b1–b5 drafts in `content/batches/2026-12-0*-valentine-b*/blogs/`; live posts listed in
  `PLAN.json` `liveRosePosts` — read via the Strapi API
  `https://strapi.subhsandesh.in/api/articles?filters[slug][$eq]=<slug>`). Reuse no line, list item, table design or
  source. If your SERP shares 4+ top-10 URLs with a sibling's `batchMeta.serp`, sharpen to a clearly different
  sub-intent and record the overlap count in `structuralLimitations`.
- Before writing your JSON, confirm its H1, `article.slug` and `batchMeta.keyword` are your row's.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-03-rose-b1` from the repo root and fix your own lines
  until clean. Ignore problems on sibling slugs (batch.json lists all 50 slugs, so "blogs != files on disk" is expected
  mid-batch). Do not edit `batch.json`, `PLAN.json`, `BRIEF.md` or any sibling's files.

## 8. Output and report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 150 words: slug, body words, FAQ count,
searches used, weak count in your top 10, sources (domains), audit failures, one-line honest assessment, and any brief
claim you found false.
