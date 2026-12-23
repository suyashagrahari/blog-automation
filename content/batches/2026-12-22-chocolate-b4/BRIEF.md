# BRIEF — 2026-12-22-chocolate-b4 (BINDING) — Chocolate Day 2027, Batch 4 (50 blogs) — Kids, school and hands-on creative: classroom decoration and activities, dress-up, school writing, drawing and craft, DIY gifts, recipes, photo/design assets and written love notes

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `anchorKeyword`, `slug`, `angle`, `phenomenon`, `language`, `templateUrls`, `siblings`,
`priorOverlap`). Skill: `.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row.
Phase 8 (remediation) is run later by the orchestrator. **Do not spawn agents.**

## A. Batch overrides (read first; they win over anything below)
- **Owner goal:** the best page on Google and in AI answers for your keyword. Do the deep SERP work: fetch and READ the
  top 5 ranking pages in full, record per page its main points, how it is written (structure, answer position, formats,
  tone, length), WHY it ranks, and WHAT IT MISSES. Your post must contain everything they do well (table stakes) AND
  close every gap you found, with at least one peer-reviewed / scholarly paper on your row's `phenomenon` that you read
  (or, for quote/poetry/language rows, a public-domain primary text or dictionary you fetched — say which). Cite what it says.
- **Owner requirement — Chocolate Day templates:** every post names and links ALL THREE Chocolate Day templates (§2). Checked by hand.
- **Many Chocolate Day posts already exist** — the full list is `content/batches/2026-12-22-chocolate-b4/existing-chocolate-slugs.txt` (slug + batch dir;
  "LIVE" = read it at https://subhsandesh.in/blog/<slug>). Your row's `priorOverlap` names the nearest ones: read each in full.
  Copy no line, table design, H2, FAQ or research point from them; `ngram.mjs` checks every Valentine-week batch. Earlier posts
  OWN these intents — do not compete: the date (chocolate-day-2027 and date pages), general chocolate day quotes / wishes /
  messages / shayari / captions / images by recipient and language already covered, gift and hamper pages, and every slug in
  the existing list. Give the date in one line; never re-explain what an earlier post already explains — stay on YOUR row's sub-intent.
- **Caps are per batch** (other batches' usage does not count toward caps) — but the cross-batch rule applies:
  a source used in an earlier Propose / Hug / Kiss / Promise / Teddy / Chocolate / Rose / Valentine post must not be used
  to make the SAME point again. The sister batch (2026-12-22-rose-b4, 2026-12-22-rose-b5, 2026-12-22-chocolate-b5, 2026-12-22-teddy-b4, 2026-12-22-teddy-b5) is written in parallel — check its `blogs/` too.
  Live cap notes (orchestrator appends as domains/journals fill): [chocolate-b4 FULL: support.apple.com 3.] [chocolate-b4 FULL: support.google.com 3. help.instagram.com at 2; ojs.aaai.org at 2.] [chocolate-b4 FULL: fsis.usda.gov 3. URLs at 2: tempering review PMC12063059, Chocolate Curriculum paper, both FSIS pages, PIB plastic release. IKEA-effect paper in 22+ posts — do not cite.] [chocolate-b4 FULL: Scientific Reports 3, en.wikipedia 3.] [chocolate-b4 FULL: npj Sci Learn 3. URLs at 2: Nat Commun cocoa-butter paper, OWID cocoa page.] [chocolate-b4 FULL: nhs.uk 3. FDA allergen list + CPSC small-parts already used for the same points elsewhere.] [chocolate-b4: URL cdc.gov choking-hazards page at 2.] [ALL: PMC13203665 (self-expansion) is in ~30 posts — do not cite it.] [chocolate-b4 FULL: PLOS ONE 3; URL icco.org/growing-cocoa 2. WCAG 4.5:1 and WHO sugars guideline over-used across Valentine-week — do not cite for the same point.] Over-used across Valentine-week posts (do not cite for
  gratitude/affection points): Pala & Güler 2026 BMC Psychology PMC13072604; Bengaluru singlehood paper PMC12183412.
  Also read same-language posts from OTHER Valentine days (rose, kiss, teddy, hug, promise, chocolate, valentine) —
  existing-chocolate-slugs.txt lists only Chocolate Day posts. Run `capcheck.mjs` and `jcheck.mjs`
  before finishing — siblings write in parallel.
  Journals the Valentine-week batches leaned on hardest (prefer others): PLOS ONE, Scientific Reports, PNAS, Foods,
  Behavioral Sciences, BMC Psychology, IJERPH, BMC Public Health, J Exp Psychol Gen, JPSP. Wiley journals and
  cambridge.org fill fast. Europe PMC search is flaky (503): retry.
- **Rows come from live Google autocomplete harvests** (content/keywords/2026-10-21-valentine-week/ac-chocolate-*) and the
  valentine-week PLAN ranks, curated 2026-12-22 to sub-intents no existing Chocolate Day post serves. There is no search-volume
  figure for any row — never print one.
- **Lessons from the Propose b3–b5 run (22 Dec 2026) — reviewers had to fix these in many posts:**
  - Do NOT force facts.md figures (phone share, password rates, edit gaps, view counts) into a post they do not fit. factsUsed
    under 3 is an accepted structural fail; an irrelevant SubhSandesh number is a defect.
  - Describe templates ONLY with template-spec words. Normal tiers have no voice; Premium 'hear your voice' / 'your voice'
    only where template-spec says it. Never invent a countdown, a recording feature, or anything else.
  - At least 3 outbound sources in the body (target 4–6). A note that a source is 'already used' means 'not for the same
    point', never 'cite nothing'.
  - Quote public-domain lines exactly from the fetched text, with date/edition; never from memory.
- **Keyword fields:** `batchMeta.keyword` = your row's `keyword` (in the H1, metaTitle — starting within its first five
  words — and the first 100 words). `batchMeta.anchorKeyword` = your row's `anchorKeyword`.
- **Slug ruling:** PLAN slugs drop stop words ("for", "in", "with", "to", "your", "my", "par", "de", "ka", "the"). "Target
  keyword in slug" PASSES when every content word of the keyword appears in the slug in order (dropped stop words aside);
  "no stop words" passes unless the slug itself has one; slugs that keep one because the query is a phrase
  (e.g. "ka-reply-kya-de", "wish-kaise-kare", "how-to-do-them", "all-of-you") are a structural fail, recorded as such.
- **Paragraph rule is checked by hand:** every prose paragraph 2–3 sentences — no one-sentence lead-ins, no 4+
  sentence blocks. Copyable lines go in bullets or blockquotes.
- **Search (SERP):** try `node scripts/serp-ddg.mjs "<your keyword>" --region in-en --n 10` ONCE from the repo root (it
  usually times out — don't retry it). Then use ONE WebSearch (add "India" to the query) and record the top 10 plus the
  date; it serves a US index, so say so. Do NOT use Firecrawl (it bills the owner's account). If both fail, inherit
  `ranking_urls` from `content/keywords/2026-10-21-valentine-week/keyword-inventory.csv` and say so.
  r.jina.ai is permission-denied; for pages that 403, read the next-ranked page. Skip off-intent results (product-listing
  pages with no editorial text) and read the next on-intent page; say so — but count listings in your "weak" tally.
- **Binding lessons from earlier Valentine-week batches (from their REPORTs):**
  - Rulings: "keyword in H1" ignores punctuation inside the keyword. "Best" in a metaTitle passes only when it is part of
    the keyword. "Keyword inside the first five words" of the metaTitle passes if the keyword STARTS there.
  - Remediators repeatedly had to undo near-identical tables, "when not to" sections, template-tier wrap-up lines and
    "wrong move" H2s across sibling posts. Design your table and closing section around YOUR angle from the first draft.
  - Spread facts.md lines — earlier posts all reached for the same ones (38.5% password, 2.5-hour edit gap, 48.3% phones,
    Raksha Bandhan 49.4%/27.0%). Use a line only where it genuinely answers the reader's question; paraphrase exactly;
    count your own lists.
  - Write the three template descriptions, facts.md lines and any disclosure **in your own words** — never copy
    template-spec.md or facts.md sentences verbatim. No 8-word run shared with another Valentine-week post:
    run `node content/batches/2026-12-22-chocolate-b4/ngram.mjs <your-slug>` and rewrite every listed run (target 0, except proper names
    or quoted public-domain lines).
  - Use only CURRENT facts.md lines, never the archived vintage below the manual marker. Never force `factsUsed`:
    there is no Chocolate Day usage data, so under 3 is the expected, honest structural fail for most rows.
  - Link templates by their FULL names from the first draft. Price figures = labelled estimates "(EST, Dec 2026)".
    Day counts must be date-anchored ("54 days from 21 December 2026") or cut.
  - A table column of platform-wide figures placed beside rows it does not measure does NOT pass the first-party table
    item — record it failed (structural). Any "Not measured"/"None" cell in the first-party column = failed.
  - End-of-post "Sources" lists must be plain text if those URLs are already linked in the body.
  - Instagram caption/hashtag limits: Instagram Help Center and Meta's developer reference disagree — if you mention a
    limit, re-check, say both, link what you read. WhatsApp help pages render by script and Pexels/Pixabay licence pages
    403 — say "unverified" rather than print a limit you could not read.
  - Gift rows: the swap test failed on generic gift papers before — search for a study on YOUR row's phenomenon
    (commitment signalling, handmade-gift effort, experiential vs material, gift anxiety…), not "gift-giving".
  - Reviewers caught writers copying the LAYOUT of a live analog (same table columns, same section sequence, same games)
    even after rewording — diff your structure against each priorOverlap post, not just your lines.
  - Language rows: before declaring "no peer-reviewed source" structural, run findpapers.mjs on the row's phenomenon and
    record the queries tried.
  - The Premium and Ultra template copy reads as written for a partner; for friend / family / kids rows say plainly the
    pages are built for couples.
  - template-spec.md does not say whether the Chocolate Day templates offer a password — word any password advice conditionally.
- **Quote/poem/shayari/lines posts:** quote ONLY public-domain text you fetched (gutenberg.org, archive.org, wikisource),
  with author, work and year; a source link per quoted line may exceed the 3–6 band — record as structural. Original
  lines must be genuinely original. Never attribute a line you cannot source (no fake Rumi/Ghalib/Shakespeare/Austen,
  no "— Unknown"). Do NOT print copyrighted modern text (film dialogue, song lyrics, Gulzar, Javed Akhtar, modern poets,
  brand slogans). "Famous" lines online are mostly film quotes (copyrighted) or misattributed — use public-domain literature (fetched and checked word for word) and describe film moments without quoting their dialogue. Each public-domain URL max 2 posts — check capcheck.

## 0. Treat framing claims as unverified
Everything below that is load-bearing in your post must be re-verified at a source you can cite. If the brief says X
and the source says Y, use Y and record "brief said X, source says Y" in `structuralLimitations` and in your report.

## 1. Calendar and audience (computed 2026-12-22 — re-verify anything you print)
- **Chocolate Day 2027 = Tuesday 9 February 2027** — a working weekday. Today is Tuesday 22 December 2026 (49 days before). **Never print a bare day count**: anchor it or cut it.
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
- Read `content/facts.md` yourself. **Do NOT run `npm run facts`** (it breaks `factsUsed` on earlier posts;
  production DB reads are permission-blocked).
- **There is no Chocolate Day / Valentine-specific usage data in facts.md.** Never state or imply how many Chocolate Day
  pages were made, opened or sent. Cite platform-wide lines only where they genuinely bear on the reader's question
  (phone-open share, build-time / edit gap, password share, the miss-you / long-distance lines for LDR rows), and the
  Raksha Bandhan lead-time lines **labelled as Raksha Bandhan 2026 data used as the nearest occasion analogue (n = 89)**.
  Obey the mandatory disclosures printed in facts.md. `factsUsed` strings are byte-verbatim copies of facts.md lines
  (the body paraphrases them).
- If you cannot reach 3 genuinely relevant facts (likely on quote / language rows), the gate fails honestly: record it
  in the audit and lean on documented first-hand product facts from `template-spec.md` and on primary research.

## 4. Phase 1 — SERP
- Fetch the top 5 with **`ctx_fetch_and_index`** (WebFetch is blocked). 403/429 → read the next-ranked page, or judge
  from the snippet and say so.
- Record, per page: main points, how it is written, **why it ranks**, and **where it lags** (stale year, copied lists,
  no sources, buried answer, wrong dates, misattributed quotes, film dialogue passed off as "lines", no originals, no
  script/transliteration, no prices, no India/abroad split, no consent note). Your post must close those lags. This goes
  in `research/<slug>.md` and `batchMeta.serp`.
- Known incumbents: timesofindia, hindustantimes, ndtv, indiatoday, economictimes, indianexpress, news18, jagran,
  navbharattimes, abplive, zeenews, india.com, jansatta, lokmat, maharashtratimes, eenadu, sakshi, fnp, igp,
  floweraura, giftalove, myflowertree, oyegifts, archies, winni, bigsmall, ferns-n-petals, amazon, flipkart,
  pinterest, sharechat, quora, reddit, canva, adobe express, rekhta, theknot, brides, weddingwire, zola, shaadisaga,
  wedmegood, weddingbazaar. **Any page in the top 10 for YOUR keyword is a competitor: never cite or link it.** Never
  name a gift retailer or jeweller as a recommendation.
- **No browser tools** (PolterTab, Playwright, claude-in-chrome).
- Never claim what "most pages" / "no competitor" does unless you measured it — state it as a dated observation of
  the top 10 you saw ("of the top 10 we checked on 21 Dec 2026, 6 still say 2026").

## 5. Phase 3 — research
- `node content/batches/2026-12-22-chocolate-b4/findpapers.mjs "<phenomenon query>"` (Crossref + Europe PMC, no search budget). Search
  YOUR row's `phenomenon`, not the keyword. Rich open-access areas: romantic rejection and rejection sensitivity,
  relationship initiation, commitment signalling and costly signals, marriage timing and engagement, self-disclosure,
  affection and touch, gift-giving motives, handmade/effort effects, photo sharing and couple display on social
  media, LDR maintenance, friendship-to-romance transitions, humour in courtship, India marriage-choice research
  (arranged vs love/self-arranged, NFHS/IHDS-based papers).
- Primary sources welcome: gutenberg.org / archive.org public-domain texts, dictionaries (dsal.uchicago.edu: Platts,
  Molesworth, Vaze, Biswas, Kittel; wiktionary), platform help pages (WhatsApp, Instagram), Unicode (💋 🌹 🧸 emoji —
  verify version/year at unicode.org), creativecommons.org licence pages.
- At least 2 sources genuinely about your subject; at least 1 peer-reviewed open access OR a public-domain primary
  text / dictionary for quote/language rows (say which). At most 1 generic statistic. Wikipedia 0–2, disambiguation only.
- Fetch every source and verify it says what you claim; abstract-only → say so.
- **Never cite:** predatory journals (IJSR, IJRASET, IJCRT, IRJMETS, IJFMR, IJNRD, JETIR, IJARIIE, IJRPR, CCSE/ccsenet),
  Frontiers, SAGE (incl. Psychological Science, Journal of Social and Personal Relationships, PSPB), Taylor & Francis
  (incl. Routledge, Dove Medical Press, F1000/Open Research Europe), Elsevier (incl. ScienceDirect, Cell Press, Journal
  of Experimental Social Psychology, Evolution and Human Behavior), arxiv.org, any competitor in §4, any gift brand's or
  jeweller's own site. Check every paper's publisher before adding it. Wiley journals (Personal Relationships, JCP via
  myscp) are allowed but disputed for JCP — prefer others.
- **Caps across this batch:** a URL (or the same paper by PMC id/DOI) in at most 2 posts; a domain or a journal in at
  most 3 (PLOS ONE, Scientific Reports, any MDPI title, BMC titles count as one each). Link papers via
  **europepmc.org** (cap-exempt), not doi.org. Cap-exempt reference domains are in `verify.config.json`.

## 6. Writing rules
- **Language:** match the language the top 3 results for your keyword use. `hi` rows: if the SERP is Hindi-script
  pages, write the body in Hindi (Devanagari); otherwise English body with lines in Devanagari + Roman transliteration
  + English gloss. `mr`/`bn`/`kn`/`pa`/`ne`/`as`/`ur` rows: English body with native-script lines + Roman + gloss unless
  the top 3 are native-script pages (then write the body in that language). Verify non-English words in a dictionary
  (wiktionary, dsal are cap-exempt). If you cannot verify a line, cut it rather than guess. No native speaker reviews
  lines — say so in `structuralLimitations`. Tagore (d. 1941), Ghalib, Mir, Iqbal (d. 1938) are public domain in India —
  quote only text you fetched (wikisource / archive.org / rekhta is a competitor — do not cite it) with work and year.
- **Every line you offer (quotes, wishes, shayari, captions, messages, proposal lines) is ORIGINAL** unless it is a
  sourced public-domain quotation. Never copy or lightly rework a competitor's list or a line from any earlier post.
- Clean and family-safe.
- Direct answer in the first 150 words (date rows: the date in sentence one). Every H2 has a specific number, date,
  price or named source. **One comparison table with real values, 3–5 rows.** 8–12 FAQs in `article.faqs` + FAQPage
  JSON-LD, **never inside contentMarkdown**. Body **1,500–1,800 words** (plain whitespace split), FAQs excluded.
  Outbound links 3–6.
- **No price wording about SubhSandesh** ("free", "costs nothing") — the verifier rejects it.
- Time-sensitive facts date-stamped ("as of December 2026").

## 7. Hygiene
- **Scratch files: `<your-slug>-<purpose>.*` only**, in /private/tmp/claude-501/s/122292859171/scratchpad. Never
  generic names; never save downloads in the repo.
- Write `blogs/<slug>.json` as soon as you have a full draft and refine in place (an agent can be killed; work held
  only in memory is lost). If a partial file for your slug exists, build on it.
- Overlap: read the H2s + FAQs of every slug in your row's `siblings` already on disk (both 2026-12-22-chocolate-b4 and 2026-12-22-rose-b4, 2026-12-22-rose-b5, 2026-12-22-chocolate-b5, 2026-12-22-teddy-b4, 2026-12-22-teddy-b5) and every
  post in `priorOverlap`. Reuse no line, list item, table design or source framing. If your SERP shares 4+ top-10 URLs
  with a sibling's `batchMeta.serp`, sharpen to your row's distinct sub-intent and record the overlap count in
  `structuralLimitations`.
- Before writing your JSON, confirm its H1, `article.slug` and `batchMeta.keyword` are your row's.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-22-chocolate-b4` from the repo root and fix your own lines until clean.
  Ignore problems on sibling slugs ("blogs != files on disk" is expected mid-batch). Do not edit `batch.json`,
  `PLAN.json`, `BRIEF.md` or any sibling's files. No git commands.

## 8. Output and report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 150 words: slug, body words, FAQ count,
searches used, weak count in your top 10, sources (domains + journals), audit failures, one-line honest assessment,
and any brief claim you found false.
