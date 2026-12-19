# BRIEF — 2026-12-19-kiss-b1 (BINDING) — Kiss Day 2027, Batch 1 (50 blogs)

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `anchorKeyword`, `slug`, `angle`, `phenomenon`, `language`, `templateUrls`, `siblings`,
`priorOverlap`, `secondaries`). Skill: `.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row.
Phase 8 (remediation) is run later by the orchestrator. **Do not spawn agents.**

## A. Batch overrides (read first; they win over anything below)
- **Owner goal:** the best page on Google and in AI answers for your keyword. Do the deep SERP work: fetch and READ the
  top 5 ranking pages in full, record per page its main points, how it is written (structure, answer position, formats,
  tone, length), WHY it ranks, and WHAT IT MISSES. Your post must contain everything they do well (table stakes) AND
  close every gap you found, with at least one peer-reviewed / scholarly paper on your row's `phenomenon` that you read
  (or, for quote/poetry/language rows, a public-domain primary text or dictionary you fetched — say which). Cite what it says.
- **Owner requirement — Kiss Day templates:** every post names and links ALL THREE Kiss Day templates (§2) exactly once each. Checked by script.
- **This is the FIRST Kiss Day batch.** The live site has no Kiss Day posts. Hug Day batch 1
  (`content/batches/2026-12-11-hug-b1/`, 50 live posts) is the nearest structure reference: your row's `priorOverlap`
  names the Hug b1 twin(s). Read them for structure only — copy no line, table design, H2, FAQ or research point; the
  n-gram checker covers every Valentine-week batch (Rose, Propose, Chocolate, Teddy, Promise, Hug, Valentine). A Hug
  Day b2 batch is being written in parallel (`content/batches/2026-12-19-hug-b2/`): never copy a sibling's design either.
- **`secondaries`** are lower-volume keywords folded into your page (e.g. "kiss day wishes" lives on `kiss-day-quotes`).
  Answer each naturally (an H2, an FAQ or a labelled section) without stuffing; record which you covered in `research/<slug>.md`.
- **Within this batch:** `kiss-day-2027` and `when-is-kiss-day-2027` own the date and what the day is; `types-of-kisses-list`
  owns kiss types and greeting kisses. Every other row gives the date in one line and links nothing internal but the templates.
- **Rows were cut from the plan on purpose** (secondary keywords and near-duplicates). Stay on YOUR row's sub-intent.
- **Caps are per batch** (other batches' usage does not count toward caps) — but the cross-batch rule applies:
  a source used in a Promise b1/b2 / Teddy b1/b2 / Chocolate b1–b3 / Rose / Valentine post must not be used to make the SAME point again.
  Live cap notes (orchestrator appends as domains/journals fill): FULL (3) — nhs.uk. URL at cap 2 — the NHS cold-sores page, Wlodarski & Dunbar 2013, the Leigh Hunt "Jenny kiss.d me" page. FULL (3) — Archives of Sexual Behavior, Evolutionary Anthropology (Lameira 2024), ur.wikisource.org, metmuseum.org, doi.org (link papers via europepmc instead), Scientific Reports, Cyberpsychology (cyberpsychology.eu), PLOS ONE. Helplines (Tele-MANAS 14416 etc.) are safety info, EXEMPT from the same-point reuse rule. Touch papers Hug b1 leaned on (Packheiser 2024, Suvilehto
  2015/2019) are for hugs — Kiss rows should find kissing-specific research. Run `capcheck.mjs` and `jcheck.mjs`
  before finishing — siblings write in parallel.
  Journals the Valentine-week and Promise b1 batches leaned on hardest (prefer others): PLOS ONE, Scientific Reports,
  PNAS, Foods, Behavioral Sciences, BMC Psychology, IJERPH, BMC Public Health, J Exp Psychol Gen, JPSP. Wiley journals
  and cambridge.org filled fast in b1. Europe PMC search is flaky (503): retry.
- **Keyword fields:** `batchMeta.keyword` = your row's `keyword` (in the H1, metaTitle — starting within its first five
  words — and the first 100 words). `batchMeta.anchorKeyword` = your row's `anchorKeyword`.
- **Slug ruling:** PLAN slugs drop stop words ("for", "in", "with", "to", "your"). "Target keyword in slug" PASSES when
  every content word of the keyword appears in the slug in order; "no stop words" passes unless the slug itself has one
  (`when-is-kiss-day-2027`, `types-of-kisses-list` → structural, PLAN-mandated). `happy-kiss-day-images-name-edit` and
  `first-kiss-day-quotes` carry their keyword's words by design.
- **Paragraph rule is checked by hand:** every prose paragraph 2–3 sentences — no one-sentence lead-ins, no 4+
  sentence blocks. Copyable lines go in bullets or blockquotes.
- **Search (SERP):** try `node scripts/serp-ddg.mjs "<your keyword>" --region in-en --n 10` ONCE from the repo root (it
  timed out for every Promise b1 writer — don't retry it). Then use ONE WebSearch (add "India" to the query) and record
  the top 10 plus the date; it serves a US index, so say so. Do NOT use Firecrawl (it bills the owner's account). If both fail, inherit
  `ranking_urls` from `content/keywords/2026-10-21-valentine-week/keyword-inventory.csv` and say so.
  r.jina.ai is permission-denied; for pages that 403, read the next-ranked page. Skip off-intent results (retailer
  category / product-listing pages with no editorial text, unrelated "kiss" pages (KISS the band, Hershey's Kisses, kiss-cut stickers, lip-care products)) and read the next on-intent page;
  say so — but count listings in your "weak" tally. If your top 10 is mostly listings, read the best 3–5 editorial pages
  you can find in the top 20.
- **Lessons from Promise b1/b2 (binding, from their REPORTs):**
  - Rulings: "keyword in H1" ignores punctuation inside the keyword ("Promise Day: What to Promise" passes). "Best" in a
    metaTitle passes when it is part of the keyword.
  - Promise b1 remediators had to undo near-identical tables ("promise / skip / check-by" columns), "when not to"
    sections, template-tier wrap-up lines and "wrong move" H2s across sibling posts. Design your table and closing
    section around YOUR angle from the first draft; never title an H2 "the wrong move" / "when not to".
  - Spread facts.md lines: Promise b1 posts all reached for the same lines (38.5% password, 2.5-hour edit gap, 48.3%
    phones, Raksha Bandhan 49.4%/27.0%). Pick the line that genuinely fits your angle and paraphrase it.
  - Paraphrase facts.md figures exactly — b1 misstated "86.1% within 24 hours" once. Count your own lists (b1 titled
    "8 chores" over a 7-item list).
  - Verify every date / time-zone claim at a primary source (b1 printed a wrong Vancouver DST claim).
  - Pexels/Pixabay licence pages return 403 and WhatsApp help pages render by script — say "unverified" rather than
    printing a limit you could not read.
  - Promise b2 remediators found ~15 sources already used for the same point in earlier batches, plus tables copying
    Teddy/Rose/Chocolate designs and metaDescriptions over 160 chars recorded as passed. Check
    `content/batches/2026-12-1*-promise-b*/blogs/` and the Valentine-week batches before citing, and count characters.
  - Kiss-specific: many famous kissing studies sit in BANNED publishers (SAGE — incl. Evolutionary Psychology since
    2016, PSPB; Elsevier — incl. Physiology & Behavior, Evolution and Human Behavior; Taylor & Francis — incl. Western
    Journal of Communication). Check each publisher. Open-access candidates to CHECK yourself (unverified leads, not
    facts): kissing and the oral microbiome (Microbiome, BMC), the cross-cultural prevalence of romantic kissing (an
    anthropology survey of 168 cultures), kissing as mate assessment (Archives of Sexual Behavior, Springer).
  - Kissing myths circulate on ranking pages: "a kiss burns X calories", "men who kiss their wives live 5 years longer"
    (an unsourced 1980s "German study"), "a 10-second kiss passes 80 million bacteria" (check the actual paper's
    wording and sample), "the first written kiss is in Vedic texts". Print none unless you read the primary source;
    correcting a myth with a source is a strong gap to close.
- **Lessons from Teddy b1/b2 and Chocolate b1–b3 (binding):**
  - Write the three template descriptions, the facts.md lines and any disclosure line **in your own words** — never
    copy template-spec.md or facts.md sentences verbatim. No 8-word run shared with another Kiss, Hug, Promise, Teddy or Chocolate
    post. Before finishing run `node content/batches/2026-12-19-kiss-b1/ngram.mjs <your-slug>` and rewrite every
    listed run (target 0, except proper names or quoted public-domain lines).
  - Use only CURRENT facts.md lines, never the archived vintage below the manual marker.
  - Link templates by their FULL names from the first draft. Price figures = labelled estimates "(EST, Dec 2026)".
    Day counts must be date-anchored ("63 days from 11 December 2026") or cut.
  - A table column of platform-wide figures placed beside rows it does not measure does NOT pass the first-party
    table item — record it failed (structural) rather than forcing one. A table with any "Not measured"/"None" cell
    in the first-party column = failed.
  - End-of-post "Sources" lists must be plain text if those URLs are already linked in the body.
  - Instagram hashtags: Instagram Help Center and Meta's developer reference disagree (5 vs 30) — if you mention a
    limit, re-check, say both, link what you read.
  - Ramadan 2027 begins around 8–9 Feb 2027 (tentative) — at most one line, and only where the angle needs it.
  - The Premium and Ultra template copy reads as written for a partner; for friends / kids / family rows say plainly
    the pages are built for couples.
  - template-spec.md does not say whether the Kiss Day templates offer a password — word any password advice
    conditionally.
  - "Best" in a metaTitle passes the booster rule only when it is part of the keyword.
  - The swap test failed on 4 Teddy b2 gift posts because they used generic gift papers: for gift rows, search for a
    study on YOUR row's phenomenon (mental load, experiential gifts, commitment signalling…), not "gift-giving".
  - Language rows: before declaring "no peer-reviewed source" structural, run findpapers.mjs on the row's phenomenon and
    record the queries tried.
- **Quote/poem/shayari posts:** quote ONLY public-domain text you fetched (gutenberg.org, archive.org, wikisource),
  with author, work and year; a source link per quoted line may exceed the 3–6 band — record as structural. Original
  lines must be genuinely original. Never attribute a line you cannot source (no fake Rumi/Ghalib/Gulzar/Shakespeare,
  no "— Unknown"). Do NOT print copyrighted modern text (Gulzar, Javed Akhtar, film lyrics, brand slogans, modern poets).
  Many "kiss quotes" online are misattributed (Ingrid Bergman, Byron, Shakespeare, Rumi are common false credits) — check any famous line in the original work before quoting it.
  Each public-domain URL max 2 posts — check capcheck.

## 0. Treat framing claims as unverified
Everything below that is load-bearing in your post must be re-verified at a source you can cite. If the brief says X
and the source says Y, use Y and record "brief said X, source says Y" in `structuralLimitations` and in your report.

## 1. Calendar and audience (computed 2026-12-19 — re-verify anything you print)
- **Kiss Day 2027 = Saturday 13 February 2027** — a weekend day, the day before Valentine's Day. Today is Saturday 19
  December 2026 (56 days before).
- Valentine Week 2027: Rose Day Sun 7 Feb · Propose Day Mon 8 · Chocolate Day Tue 9 · Teddy Day Wed 10 ·
  Promise Day Thu 11 · Hug Day Fri 12 · Kiss Day Sat 13 · Valentine's Day Sun 14 Feb.
- Valentine Week / Kiss Day has **no documented origin** — a popular custom (strongest in India, also the Indian
  diaspora). Do not invent a founder, year or story. Not a public holiday anywhere.
- **International Kissing Day** (6 July, also "World Kiss Day") is a different day — disambiguate, don't conflate.
- **Lessons from the New Year batches (binding):** compute every weekday, count and time-zone figure by script with
  Python `zoneinfo` (Node's ICU tz data is outdated: under IANA tz 2026f British Columbia is UTC−7 and Alberta UTC−6
  all year). Count every list before printing its number. Describe each study's sample (n, country, who) and keep
  abstract-only claims inside the abstract. Never force `factsUsed`; under 3 is an honest structural fail. A
  government or official page that ranks in YOUR keyword's top 10 is still a competitor. Template descriptions:
  features only, no years, never "free" or a price.
- **Family-safe, always (owner requirement, and the templates are built that way):** no sexual content, no graphic
  description, no innuendo. Romantic kissing is between adults; kids/daughter rows are parent-to-child affection only
  (forehead, cheek, goodnight, flying kiss) with no romance wording. Types-of-kisses content stays descriptive and
  non-graphic.
- **Consent is part of every kiss post:** each post includes a short, natural consent / read-the-room line (ask, respect
  a no, no surprise kisses; children may refuse kisses, including from relatives). Never imply anyone owes a kiss.
- **Health and law:** cold sores (HSV-1) and other infections spread by kissing — any health line comes from WHO / NHS /
  CDC pages you read, never "kissing boosts immunity / burns calories" claims. Public affection norms differ by
  place: make no claim about Indian (or any) law unless you read the statute at indiacode.nic.in or an official
  source; otherwise say norms vary and suggest discretion.
- Ranking pages often print **2026** or wrong 2027 dates. Never copy a date from a ranking page.
- Market: **India primary, US/UK/Gulf diaspora secondary.** ₹ for Indian prices, $ for US; every price is a labelled,
  dated estimate. Title may carry "2027" only when the keyword does.

## 2. Links — SubhSandesh Kiss Day templates (owner requirement)
- SubhSandesh HAS Kiss Day templates in three styles. `template-spec.md` is the ONLY source for what each does;
  describe nothing else. Never state prices or say "free". Only `TEMPLATE_LINKS` URLs. No `/blog/` links.
  - **Kiss Day — Sealed With a Kiss** (Normal) — https://subhsandesh.in/happy-kiss-day — they fill a kiss jar until it
    overflows, open a lipstick-sealed letter and scratch kiss coupons; cute and family-safe.
  - **Kiss Day ✦ Premium — Mwah Booth** — https://subhsandesh.in/happy-kiss-day-premium — a cute kissing booth: they kiss
    your photo to fill a heart meter, flip a kiss menu (forehead, cheek, nose, hand), decorate a photo-booth strip of
    four of your photos, catch flying kisses in a short game, open a letter sealed with a kiss, hear your voice and
    answer "Kiss me?" — yes lands on your song's chorus as lipstick prints gather into a heart; the strip can be saved
    as a story-sized picture.
  - **Kiss Day ✦ Ultra — Where I'd Kiss You** — https://subhsandesh.in/happy-kiss-day-ultra — sweet and family-safe: they
    find where you'd kiss them on an illustrated portrait (cheek, nose, hand, then the forehead), read your field notes
    and keep the Kiss Map. Do NOT call it a long-distance template; describe only these features.
- **Your row's `templateUrls` are fixed** — copy them to `batchMeta.templateUrls` exactly (full URLs).
- **Body links:** every row links ALL THREE tiers in the body by full name with descriptive anchors, in a section
  AFTER the reader wants it (never the first paragraph), saying in a line or two how they differ (in your own words,
  inside template-spec features). Max 4 internal links. Friend / kids / family rows: say plainly the pages are built
  for couples.
- Mention **SubhSandesh by name** at least once. Be honest: a web page is not a kiss — for long-distance rows it is a
  stand-in until you meet; for quote/caption posts it is a side option, not the answer.
- `batchMeta.categorySlug` = `valentines-day` for every row.

## 3. Phase 0 — first-party data
- Read `content/facts.md` yourself. **Do NOT run `npm run facts`** (it breaks `factsUsed` on earlier posts;
  production DB reads are permission-blocked).
- **There is no Kiss Day / Valentine-specific usage data in facts.md.** Never state or imply how many Kiss Day
  pages were made, opened or sent. Cite platform-wide lines only where they genuinely bear on the reader's question
  (phone-open share, build-time / edit gap, password share, and the miss-you / long-distance lines for LDR rows), and the Raksha Bandhan
  lead-time lines **labelled as Raksha Bandhan 2026 data used as the nearest occasion analogue (n = 89)**. Obey the
  mandatory disclosures printed in facts.md. `factsUsed` strings are byte-verbatim copies of facts.md lines (the body
  paraphrases them).
- If you cannot reach 3 genuinely relevant facts (likely on quote / language rows), the gate fails honestly: record it
  in the audit and lean on documented first-hand product facts from `template-spec.md` and on primary research.

## 4. Phase 1 — SERP
- Fetch the top 5 with **`ctx_fetch_and_index`** (WebFetch is blocked). 403/429 → read the next-ranked page, or judge
  from the snippet and say so.
- Record, per page: main points, how it is written (structure, answer position, formats, tone, length), **why it
  ranks**, and **where it lags** (stale year, copied lists, no sources, buried answer, wrong dates, misattributed
  quotes, unsourced health claims about kissing, kissing myths (calories, "live 5 years longer"), graphic or unsafe content, no originals, no script/transliteration, no prices, no
  India/abroad split, no consent note). Your post must close those lags. This goes in
  `research/<slug>.md` and `batchMeta.serp`.
- Known incumbents: timesofindia, hindustantimes, ndtv, indiatoday, economictimes, indianexpress, news18, jagran,
  navbharattimes, abplive, zeenews, india.com, jansatta, lokmat, maharashtratimes, eenadu, sakshi, fnp, igp,
  floweraura, giftalove, myflowertree, oyegifts, archies, winni, bigsmall, ferns-n-petals, amazon, flipkart,
  pinterest, sharechat, quora, reddit, canva, adobe express, rekhta.
  **Any page in the top 10 for YOUR keyword is a competitor: never cite or link it.** Never name a gift retailer
  as a recommendation.
- **No browser tools** (PolterTab, Playwright, claude-in-chrome).
- Never claim what "most pages" / "no competitor" does unless you measured it — state it as a dated observation of
  the top 10 you saw ("of the top 10 we checked on 11 Dec 2026, 6 still say 2026").

## 5. Phase 3 — research
- `node content/batches/2026-12-19-kiss-b1/findpapers.mjs "<phenomenon query>"` (Crossref + Europe PMC, no search
  budget). Search YOUR row's `phenomenon`, not the keyword. Rich open-access areas for this day:
  romantic kissing across cultures and its evolution, kissing and pair-bond quality, kissing and mate assessment,
  the oral microbiome and kissing, parent-child affection and body autonomy, greeting kisses and cultural norms,
  mediated/remote affection technology, emoji meaning, LDR maintenance, relationship display on social media, consent.
  Search the phenomenon (e.g. "romantic kiss cross-cultural", "affectionate behaviour relationship satisfaction").
- Primary sources welcome: gutenberg.org / archive.org public-domain texts, Stanford Encyclopedia of Philosophy
  (on emotions / touch where relevant), dictionaries (dsal.uchicago.edu: Platts, Molesworth, Brown, Kittel, Biswas; wiktionary), platform help
  pages (WhatsApp, Instagram), creativecommons.org / unsplash / pexels licence pages, Unicode (💋 😘 😚 😙 — verify names and versions at unicode.org) for emoji lines.
- At least 2 sources genuinely about your subject; at least 1 peer-reviewed open access OR a public-domain primary
  text / dictionary for quote/language rows (say which). At most 1 generic statistic. Wikipedia 0–2, disambiguation only.
- Fetch every source and verify it says what you claim; abstract-only → say so.
- **Never cite:** predatory journals (IJSR, IJRASET, IJCRT, IRJMETS, IJFMR, IJNRD, JETIR, IJARIIE, IJRPR, CCSE/ccsenet),
  Frontiers, SAGE (incl. Psychological Science, Journal of Social and Personal Relationships, PSPB), Taylor & Francis
  (incl. Routledge, Dove Medical Press, F1000/Open Research Europe), Elsevier (incl. ScienceDirect, Cell Press, Journal
  of Experimental Social Psychology), arxiv.org, any competitor in §4, any gift brand's own site. Check every paper's
  publisher before adding it. Wiley journals (Personal Relationships, JCP via myscp) are allowed but disputed for JCP —
  prefer others.
- **Caps across this batch:** a URL (or the same paper by PMC id/DOI) in at most 2 posts; a domain or a journal in at
  most 3 (PLOS ONE, Scientific Reports, any MDPI title, BMC titles count as one each). Link papers via
  **europepmc.org** (cap-exempt), not doi.org. Cap-exempt reference domains are in `verify.config.json`.
  Language rows and quote rows share a source pool: stick to YOUR row's phenomenon so you don't collide.

## 6. Writing rules
- **Language:** match the language the top 3 results for your keyword use. `hi` rows: if the SERP is Hindi-script
  pages, write the body in Hindi (Devanagari); otherwise English body with lines in Devanagari + Roman transliteration
  + English gloss. `mr`/`bn`/`kn`/`ta` rows: English body with native-script lines + Roman + gloss unless the top 3 are
  native-script pages (then write the body in that language). Dictionaries: Marathi — Molesworth (b1 used it for
  वचन/भाक — use other entries) or Vaze; Bengali — Biswas / wiktionary (search dsal with precomposed ড়/য়); Kannada —
  Kittel; Tamil — the Madras Tamil Lexicon (all on dsal.uchicago.edu); wiktionary in each language. Tagore (d. 1941) is public
  domain in India — quote only text you fetched from bn.wikisource.org / archive.org with the work and year.
  Verify non-English words in a dictionary (wiktionary, dsal are cap-exempt). If you cannot verify a line, cut it
  rather than guess. No native speaker reviews lines — say so in `structuralLimitations`.
- **Every line you offer (quotes, wishes, shayari, captions, messages) is ORIGINAL** unless it is a sourced
  public-domain quotation. Never copy or lightly rework a competitor's list, or a line from a Teddy/Chocolate/Rose/
  Valentine post.
- Clean and family-safe (§1). First-kiss / partner rows: short consent / read-the-room note.
- Direct answer in the first 150 words (date rows: the date in sentence one). Every H2 has a specific number, date,
  price or named source. **One comparison table with real values, 3–5 rows.** 8–12 FAQs in `article.faqs` + FAQPage
  JSON-LD, **never inside contentMarkdown**. Body **1,500–1,800 words** (plain whitespace split), FAQs excluded.
  Outbound links 3–6.
- **No price wording about SubhSandesh** ("free", "costs nothing") — the verifier rejects it. 
- Time-sensitive facts date-stamped ("as of December 2026").

## 7. Hygiene
- **Scratch files: `<your-slug>-<purpose>.*` only**, in /private/tmp/claude-501/s/762065467229/scratchpad. Never
  generic names; never save downloads in the repo.
- Write `blogs/<slug>.json` as soon as you have a full draft and refine in place (an agent can be killed; work held
  only in memory is lost). If a partial file for your slug exists, build on it.
- Overlap: read the H2s + FAQs of every slug in your row's `siblings` already on disk, every post in `priorOverlap`
(the Hug b1 twins), and any Valentine-week post that mentions Kiss Day
  (`grep -li "kiss day" content/batches/2026-12-0*-valentine-b*/blogs/*.json`). The live site also has
  `personalized-virtual-kiss-link-tracking-download` — do not duplicate it. Reuse no line, list item, table design or source
  framing. If your SERP shares 4+ top-10 URLs with a sibling's `batchMeta.serp`, sharpen to your row's distinct
  sub-intent and record the overlap count in `structuralLimitations`.
- Before writing your JSON, confirm its H1, `article.slug` and `batchMeta.keyword` are your row's.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-19-kiss-b1` from the repo root and fix your own lines
  until clean. Ignore problems on sibling slugs ("blogs != files on disk" is expected mid-batch). Do not edit
  `batch.json`, `PLAN.json`, `BRIEF.md` or any sibling's files. No git commands.

## 8. Output and report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 150 words: slug, body words, FAQ count,
searches used, weak count in your top 10, sources (domains + journals), audit failures, one-line honest assessment,
and any brief claim you found false.
