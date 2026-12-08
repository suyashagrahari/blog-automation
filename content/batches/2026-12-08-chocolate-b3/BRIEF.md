# BRIEF — 2026-12-08-chocolate-b3 (BINDING) — Chocolate Day 2027, Batch 3 (50 blogs, keywords 101–150)

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `anchorKeyword`, `slug`, `angle`, `phenomenon`, `language`, `templateUrls`, `siblings`,
`priorOverlap`). Skill: `.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row. Phase 8
(remediation) is run later by the orchestrator. **Do not spawn agents.**

## A. Batch overrides (read first; they win over anything below)
- **Owner goal:** the best page on Google and in AI answers for your keyword. Do the deep SERP work: fetch and READ the
  top 5 ranking pages in full, record per page its main points, how it is written (structure, answer position, formats,
  tone, length), WHY it ranks, and WHAT IT MISSES. Your post must contain everything they do well (table stakes) AND
  close every gap you found, with at least one peer-reviewed / scholarly paper on your row's `phenomenon` that you read
  (or, for quote/poetry/language rows, a public-domain primary text or dictionary you fetched — say which). Cite what it says.
- **Owner requirement — Chocolate Day templates:** every post names and links ALL THREE Chocolate Day templates (§2).
  Checked by hand.
- **Caps live in this batch (caps are per batch — b1/Rose/Valentine usage does not count toward the cap; the orchestrator
  appends FULL entries here as posts land):** FULL: journal Foods (MDPI) 3 posts — do not cite Foods. FULL: en.wikipedia.org (3 posts) — no more Wikipedia links. FULL: fssai.gov.in and journal Behavioral Sciences (MDPI) (3 posts each). FULL: PLOS ONE, BMC Public Health, Sci Rep (3 posts each). FULL also: aclanthology.org (3 posts). Run `capcheck.mjs` and `jcheck.mjs` before finishing.
- **Cross-batch reuse rule (binding — remediators WILL cut violations):** a source that a Chocolate b1, Rose or
  Valentine post already uses to make the SAME point may not be used again for that point. Before citing, grep
  `content/batches/*/blogs/` for its PMCID/DOI/URL; if a prior post uses it, either make a genuinely different point
  from it or pick another. Heavily used already: Chan & Mogilner 2017, Zhang & Epley, Kumar & Epley, Dunbar 2017,
  Schaefer 2023 (PMC9894851), PNAS Davydova 2026, PMC12106001 (thank-you gift), PMC13779735 (love languages), Jiang &
  Hancock, the chocolate melting/bloom papers (PMC12063059, PMC8441319, PMC13173523, PMC12221085), Brillat-Savarin #5434.
  Prefer sources nobody in the corpus has used. Gift-psychology papers are mostly Elsevier/SAGE/Frontiers (banned) or
  already used — if you cannot find an allowed one in 6+ queries, build the post on a different kind of source
  (regulation, dictionary, primary text, official statistic) rather than leaving fewer than 3 outbound links.
  Europe PMC search is flaky (503): query its REST API directly with retries.
- **Keyword fields (explicit):** `batchMeta.keyword` = your row's `keyword` (in the H1, metaTitle — starting within
  its first five words — and the first 100 words). `batchMeta.anchorKeyword` = your row's `anchorKeyword`.
- **Slug ruling:** PLAN slugs drop stop words ("for", "in", "with"). "Target keyword in slug" PASSES when every content
  word of the keyword appears in the slug in order; "no stop words" passes unless the slug itself has one
  (`is-today-happy-chocolate-day` → structural, PLAN-mandated).
- **Paragraph rule is checked by hand:** every prose paragraph 2–3 sentences — no one-sentence lead-ins, no 4+
  sentence blocks. Copyable lines go in bullets or blockquotes.
- Run `node content/batches/2026-12-08-chocolate-b3/jcheck.mjs [candidatePMCID]` before adding a paper, and
  `node content/batches/2026-12-08-chocolate-b3/capcheck.mjs` before finishing.
- **Search:** 1 WebSearch for your SERP (gl India intent; add "2027" only if your keyword has it). If it errors:
  `ctx_fetch_and_index("https://html.duckduckgo.com/html/?q=<q>&kl=in-en")`, else inherit `ranking_urls` from
  `content/keywords/2026-10-21-valentine-week/keyword-inventory.csv` and say so. Avoid Firecrawl (credits low).
  r.jina.ai is permission-denied; for pages that 403, read the next-ranked page instead.
  **WebSearch returns US results** (row 2 found 5 of its top 10 were about US National Chocolate Day, 28 Oct). If your
  result set is off-intent, also run the DuckDuckGo fallback with `kl=in-en` and analyse the India SERP; say which.
- **Chocolate b1 is live in the plan (50 posts, `content/batches/2026-12-08-chocolate-b1/blogs/`).** Your
  `priorOverlap` lists the b1/Rose/Valentine slugs nearest your row: READ them before drafting. No wish/quote line,
  H2 wording, "downside" section or research point may repeat from them or from a sibling in this batch. Where your
  keyword is a near-duplicate of a b1 post, your row's `angle` is the distinct sub-intent — stick to it.
- **Facts verified in b1 (reuse the fact, cite your own source):** Jefferson's 1785 letter says "the superiority of the
  article", not "of chocolate". Cocoa butter melts over a RANGE (~30–34.5 °C by crystal form), not a flat 34 °C. The US
  has National Chocolate Day on 28 October and a second one on 28 December; World Chocolate Day is 7 July. The Richard
  Cadbury heart-shaped box year could not be traced — give no year. The "1550 origin" of Chocolate Day is unsourced
  folklore. "All you need is love…" credited to Charles Schulz is unsourced — do not attribute it. Marathi तिळगूळ saying
  is used in b1 quotes-marathi; the 1857 Molesworth form in b1 wishes-marathi. Instagram: Help Center says 5 hashtags,
  Meta's developer reference 30 — say both if you mention it. Amazon gift-message 255-character figure is only an EU
  seller-forum post — hedge it. The Premium template's copy is written for a girlfriend ("her photo") — for boyfriend,
  husband, friend, family rows tell readers to preview it.
- **Time zones (row 53 found):** British Columbia moved to permanent UTC−7 in 2026 (BC government release 2 Mar 2026), so Vancouver is 12h30 behind IST in Feb 2027, not 13h30 — this machine's Node tz data is stale (says UTC−8). Use IANA tzdata 2026f. Only is-today-happy-chocolate-day carries a time-zone table; other rows give one line at most.
- **Ramadan 2027 (row 55 found):** timeanddate lists Ramadan starting in India around 8–9 February 2027 (tentative, moon-dependent) — rows about offices, friends or families may note that some recipients are fasting; say "tentative" and cite. Row 55 owns the office-fasting section.
- **Ruling (row 54 conflict):** where a PLAN angle says "link sibling posts" or asks for one big table, BRIEF wins — no /blog/ links (name the topic instead) and tables stay within the BRIEF row limit; do not record it as a limitation.
- **From b2 (read before drafting):** b2 chocolate-day-messages-wife has the NHS caffeine-in-pregnancy table — row 140 gives one line on pregnancy and cites a different source. b2 chocolate-day-ideas-work owns office fasting/Ramadan; b2 chocolate-gift-ideas-coworkers owns the CCS Conduct Rule 13 gift limits (₹5,000/₹2,000 since DoPT OM 6 Aug 2019). Read b2 siblings in content/batches/2026-12-08-chocolate-b2/blogs/ too.
- **More from b2:** b2 chocolate-day-gift-real-pic owns Legal Metrology rules 6(1)/6(10) photo-vs-product and the CCPA Dark Patterns "bait and switch" point; b2 chocolate-day-gifts-online owns E-Commerce Rules 6(3)/6(5)(c) and FSSAI online-listing reg 4(2). Row 103 may cite Legal Metrology only for net-quantity/unit-price declarations (a different rule), not photos.
- **Dates (b3 row 102 verified at Drik Panchang):** Vasant Panchami 11 Feb 2027; Maha Shivratri is Saturday 6 March 2027 (NOT February — 2026 had an extra Jyeshtha month).
- **CBSE 2027 (b2 row 97 found, cbse.gov.in):** practicals 1 Jan–13 Feb 2027, board exams from 16 Feb 2027; "pre-boards" are school-run and on no CBSE calendar — never state a pre-board date.
- **Search notes:** WebSearch returns US results; DuckDuckGo html/lite and Bing en-IN usually bot-challenge or return
  junk — if your WebSearch set is off-intent (US National Chocolate Day pages), skip those and read the next on-intent
  page, and say so. geeksforgeeks Chocolate Day URLs redirect to its home page.
- **Non-romantic rows (work, school, kids, friends, family):** still link all three Chocolate Day templates by full name
  (owner requirement) but say plainly they are built for couples; never imply a romantic page suits a colleague or child.
- **Lessons from Rose b1/b2 (binding):** link templates by their FULL names from the first draft. Instagram hashtags:
  the Instagram Help Center and Meta's developer reference disagree (5 vs 30) — if you mention a limit, re-check, say
  both, link what you read. Price figures = labelled estimates "(EST, Dec 2026)". Day counts must be date-anchored
  ("63 days from 8 December 2026") or cut. Check journal caps with jcheck.mjs BEFORE citing. A table column of
  platform-wide figures placed beside rows it does not measure does NOT pass the first-party table item — record it
  failed (structural) rather than forcing one. End-of-post "Sources" lists must be plain text if those URLs are
  already linked in the body (outbound count = each source once). A table with any "Not measured"/"None" cell in the
  first-party column = failed.
- **Quote/poem/shayari posts:** quote ONLY public-domain text you fetched (gutenberg.org, archive.org, wikisource;
  rekhta only to verify Ghalib/Mir text), with author, work and year; a source link per quoted line may exceed the 3–6
  band — record as structural. Original lines must be genuinely original. Never attribute a line you cannot source
  (no fake Rumi/Ghalib/Gulzar, no "— Unknown"). Do NOT quote copyrighted modern writers, film songs or brand ad
  slogans (Gulzar, Javed Akhtar, Bollywood lyrics, Cadbury/Nestlé/Amul taglines, Charles M. Schulz, Forrest Gump
  script are in copyright — you may NAME and summarise, never print in full).

## 0. Treat framing claims as unverified
Everything below that is load-bearing in your post must be re-verified at a source you can cite. If the brief
says X and the source says Y, use Y and record "brief said X, source says Y" in `structuralLimitations` and in
your report. (This includes the World/National/International Chocolate Day dates and every cacao-history date.)

## 1. Calendar and audience (computed 2026-12-08 — re-verify anything you print)
- **Chocolate Day 2027 = Tuesday 9 February 2027** — a working weekday. Today is Tuesday 8 December 2026.
- Valentine Week 2027: Rose Day Sun 7 Feb · Propose Day Mon 8 · Chocolate Day Tue 9 · Teddy Day Wed 10 ·
  Promise Day Thu 11 · Hug Day Fri 12 · Kiss Day Sat 13 · Valentine's Day Sun 14 Feb.
- Valentine Week / Chocolate Day has **no documented origin** — a popular custom (strongest in India, also the Indian
  diaspora). Do not invent a founder, year or story. Not a public holiday anywhere.
- Other "chocolate days" (verify before printing): World Chocolate Day (7 July), US National Chocolate Day (28 Oct),
  International Chocolate Day (13 Sept). These are different days — disambiguate, don't conflate.
- Ranking pages often print **2026** or wrong 2027 dates. Never copy a date from a ranking page.
- Market: **India primary, US/UK/Gulf diaspora secondary.** ₹ for Indian prices, $ for US; every price is a labelled,
  dated estimate. Title may carry "2027" only when the keyword does.
- Food-safety honesty: chocolate melts (cocoa butter ~34 °C — source it); nut allergies; free-sugar guidance for kids;
  sugar-free = polyols with laxative effect in quantity; dark-chocolate "health" claims must match what trials found.
  No medical advice beyond what a cited source says.

## 2. Links — SubhSandesh Chocolate Day templates (owner requirement)
- SubhSandesh HAS Chocolate Day templates in three styles. `template-spec.md` is the ONLY source for what each does;
  describe nothing else. Never state prices or say "free". Only `TEMPLATE_LINKS` URLs. No `/blog/` links.
  - **Chocolate Day** (Normal) — https://subhsandesh.in/happy-chocolate-day — unwrap a box of chocolates; every piece
    hides a sweet reason, and the last one melts into your letter.
  - **Chocolate Day ✦ Premium — The Sweetheart Chocolate Factory** — https://subhsandesh.in/happy-chocolate-day-premium
    — a golden ticket to scratch, a box she fills with six reasons, her photo inside a giant chocolate bar, your photos
    dipped like strawberries, a catch game, a heart that melts into your letter, your voice, and a chocolate fountain
    on your song's chorus.
  - **Chocolate Day ✦ Ultra — The Box of Us** — https://subhsandesh.in/happy-chocolate-day-ultra — a ribboned box under
    a glass cloche; they bite each piece to find a memory or a photo, dust cocoa over your names and hold the gold
    heart until it melts into your line.
- **Your row's `templateUrls` are fixed** — copy them to `batchMeta.templateUrls` exactly (full URLs).
- **Body links:** every row links ALL THREE tiers in the body by full name with descriptive anchors, in a section AFTER
  the reader wants it (never the first paragraph), saying in a line or two how they differ using template-spec text
  (Normal = unwrap a box, a reason per piece, letter; Premium = golden ticket, six reasons, photos, voice and song;
  Ultra = memories/photos in each piece, cocoa over your names, gold heart melting into your line). The long-distance
  row adds the Miss You page (/missyou-gf) as a 4th (max 4 internal links).
  Friend / kids / family / colleague rows: link all three, and say plainly the pages are built for couples (Premium's
  "her photo", "say yes" feel) — the Normal box of reasons reads fine for a friend or a child; be honest.
- Mention **SubhSandesh by name** at least once. Be honest: for quote/shayari/caption posts a web page is a side
  option, not the answer.
- `batchMeta.categorySlug` = `valentines-day` for every row.

## 3. Phase 0 — first-party data
- Read `content/facts.md` yourself. **Do NOT run `npm run facts`** (it breaks `factsUsed` on 600+ earlier posts;
  production DB reads are permission-blocked).
- **There is no Chocolate Day / Valentine-specific usage data in facts.md.** Never state or imply how many Chocolate
  Day pages were made, opened or sent. Cite platform-wide lines only where they genuinely bear on the reader's question
  (phone-open share, build-time / edit gap, password share, miss-you lines for the LDR row), and the Raksha Bandhan
  lead-time lines **labelled as Raksha Bandhan 2026 data used as the nearest occasion analogue (n = 89)**. Obey the
  mandatory disclosures printed in facts.md. `factsUsed` strings are byte-verbatim copies of facts.md lines.
- If you cannot reach 3 genuinely relevant facts (likely on quote / language rows), the gate fails honestly: record it
  in the audit and lean on documented first-hand product facts from `template-spec.md` and on primary research.

## 4. Phase 1 — SERP (budget in §A: 1 WebSearch)
- Fetch the top 5 with **`ctx_fetch_and_index`** (WebFetch is blocked). 403/429 → read the next-ranked page, or judge
  from the snippet and say so.
- Record, per page: main points, how it is written (structure, answer position, formats, tone, length), **why it
  ranks** (format, freshness, authority, intent match, answer position), and **where it lags** (stale year, copied
  lists, no sources, buried answer, wrong dates, misattributed quotes, no originals, no script/transliteration, no
  prices, no storage/melting advice, no India/abroad split). Your post must close those lags. This goes in
  `research/<slug>.md` and `batchMeta.serp`.
- Known incumbents for Chocolate Day: timesofindia, hindustantimes, ndtv, indiatoday, economictimes, indianexpress,
  news18, jagran, navbharattimes, abplive, zeenews, india.com, jansatta, lokmat, maharashtratimes, eenadu, sakshi,
  fnp, igp, floweraura, giftalove, myflowertree, oyegifts, archies, winni, bigsmall, wineandchampagnegifts, bloomsvilla,
  cadbury/mondelez, nestle, amul, pinterest, sharechat, quora, reddit, canva, adobe express.
  **Any page in the top 10 for YOUR keyword is a competitor: never cite or link it.**
- **No browser tools** (PolterTab, Playwright, claude-in-chrome).
- Never claim what "most pages" / "no competitor" does unless you measured it — state it as a dated observation of
  the top 10 you saw ("of the top 10 we checked on 8 Dec 2026, 6 still say 2026").

## 5. Phase 3 — research
- `node content/batches/2026-12-08-chocolate-b3/findpapers.mjs "<phenomenon query>"` (Crossref + Europe PMC, no
  search budget). Search YOUR row's `phenomenon`, not the keyword. Chocolate-specific science is rich and open-access:
  cocoa flavanols (COSMOS trial), chocolate and mood/craving, sweet taste and romance ("love is sweet" embodiment
  studies), cocoa-butter polymorphism/fat bloom, food labelling — check publisher first.
- Primary sources welcome: gutenberg.org / archive.org public-domain texts (Brillat-Savarin 1825, Sévigné letters,
  Linnaeus Species Plantarum 1753, Dumas 1873, Shakespeare, KJV, Tagore, Sarojini Naidu, Ghalib/Mir translations,
  Vemana, Gurajada), dictionaries (dsal.uchicago.edu: Platts, Molesworth, Brown; wiktionary), regulators for rules
  (fssai.gov.in, rbi.org.in, who.int, cbic.gov.in), platform help pages for limits, creativecommons.org / unsplash /
  pexels licence pages, w3.org for WCAG.
- At least 2 sources genuinely about your subject; at least 1 peer-reviewed open access OR a public-domain primary
  text / dictionary for quote/language rows (say which). At most 1 generic statistic. Wikipedia 0–2, disambiguation only.
- Fetch every source and verify it says what you claim; abstract-only → say so.
- **Never cite:** predatory journals (IJSR, IJRASET, IJCRT, IRJMETS, IJFMR, IJNRD, JETIR, IJARIIE, IJRPR, CCSE/ccsenet),
  Frontiers, SAGE, Taylor & Francis (incl. Routledge, Dove Medical Press, F1000/Open Research Europe), Elsevier (incl.
  ScienceDirect, Cell Press, Appetite, Food Quality and Preference, Food Research International, Physiology & Behavior,
  Food Chemistry), arxiv.org, any competitor in §4, any chocolate brand's own site. Before adding ANY paper, check its
  publisher (many chocolate/taste papers are Elsevier — Appetite, FQAP — skip those).
- **Caps across this batch:** a URL (or the same paper by PMC id/DOI) in at most 2 posts; a domain or a journal in at
  most 3 (PLOS ONE, Scientific Reports, any MDPI title such as Nutrients/Foods, BMC titles count as one each). Link
  papers via **europepmc.org** (cap-exempt), not doi.org. Cap-exempt reference domains are in `verify.config.json`.
  Run capcheck before you finish — siblings write in parallel. Hindi/Marathi/Telugu rows and the quote rows share a
  source pool: stick to YOUR row's phenomenon so you don't collide. Many rows will reach for the same cocoa-flavanol
  and "love is sweet" papers — check capcheck first; if a paper is in 2 posts, pick another.

## 6. Writing rules
- **Language:** match the language the top 3 results for your keyword use. `hi` rows: if the SERP is Hindi-script
  pages, write the body in Hindi (Devanagari); otherwise English body with lines in Devanagari + Roman transliteration +
  English gloss. `mr` rows: English body with Devanagari lines + Roman + gloss unless the SERP is native-script. `te`
  row: Telugu script + transliteration + gloss. Verify non-English words in a dictionary (wiktionary, dsal are
  cap-exempt). If you cannot verify a line, cut it rather than guess. No native speaker reviews lines — say so in
  `structuralLimitations`.
- **Every line you offer (quotes, wishes, shayari, captions, messages) is ORIGINAL** unless it is a sourced
  public-domain quotation. Never copy or lightly rework a competitor's list.
- Clean and family-safe. Crush / first-Chocolate-Day rows: short consent / read-the-room note.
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
  `priorOverlap` (Chocolate b1, Rose b1/b2 and Valentine b1–b5 drafts in `content/batches/2026-12-0*-{chocolate,rose,valentine}-b*/blogs/`).
  Reuse no line, list item, table design or source framing. If your SERP shares 4+ top-10 URLs with a sibling's
  `batchMeta.serp`, sharpen to your row's distinct sub-intent and record the overlap count in `structuralLimitations`.
- Before writing your JSON, confirm its H1, `article.slug` and `batchMeta.keyword` are your row's.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-08-chocolate-b3` from the repo root and fix your own
  lines until clean. Ignore problems on sibling slugs (batch.json lists all 50 slugs, so "blogs != files on disk" is
  expected mid-batch). Do not edit `batch.json`, `PLAN.json`, `BRIEF.md` or any sibling's files.

## 8. Output and report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 150 words: slug, body words, FAQ count,
searches used, weak count in your top 10, sources (domains + journals), audit failures, one-line honest assessment,
and any brief claim you found false.
