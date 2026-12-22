# BRIEF — 2026-12-22-propose-b4 (BINDING) — Propose Day 2027, Batch 4 (50 blogs) — images, formats and creative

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
- **Owner requirement — Propose Day templates:** every post names and links ALL THREE Propose Day templates (§2). Checked by hand.
- **234 Propose / proposal posts already exist** — the full list is `content/batches/2026-12-22-propose-b4/existing-propose-slugs.txt` (slug + batch dir;
  "LIVE only" = read it at https://subhsandesh.in/blog/<slug>). Your row's `priorOverlap` names the nearest ones: read each in full.
  Copy no line, table design, H2, FAQ or research point from them; `ngram.mjs` checks every Valentine-week batch. Earlier posts
  OWN these intents — do not compete: the date (propose-day-2027, propose-day-kab-hai, is-it-propose-day-today,
  which-day-comes-after-propose-day), propose-day-meaning-in-hindi, general quotes/wishes/messages/shayari/captions/images
  by recipient and the languages already covered (hindi, marathi, bengali, gujarati, kannada, tamil, telugu, malayalam,
  punjabi, urdu, assamese, odia, nepali wishes), gift pages, proposal-lines-* (english, hindi, marathi, bengali, urdu,
  assamese, kannada, girl, girlfriend, boyfriend, crush, him, wife), how-to-propose-* (girlfriend, crush, shy girl, online,
  chat, first time, marriage, unique way, which knee, without saying I love you, without knowing her), proposal ideas
  (best, surprise, at home, at home with family, room decoration, beach, girlfriend, him, her, kids, halloween, virtual,
  online) and the proposal-website / maker pages. This batch's rows are each ONE narrower sub-intent (a language, a city,
  a format, a situation): stay on it. Give the date in one line; never re-explain what an earlier post already explains.
- **City / place proposal rows:** name only real places you verified at an official or first-party page (opening hours,
  entry rules, permits, photography rules, fees as labelled estimates). Never invent a venue, package or price; never
  name or link a proposal-planning company or a venue's booking page that ranks for your keyword (competitor rule).
  Public-place rules (drones, fire, decorations) only from an official source you read; otherwise say "check locally".
- **Caps are per batch** (other batches' usage does not count toward caps) — but the cross-batch rule applies:
  a source used in an earlier Propose / Hug / Kiss / Promise / Teddy / Chocolate / Rose / Valentine post must not be used
  to make the SAME point again. The sister batch (2026-12-22-propose-b3, 2026-12-22-propose-b5) is written in parallel — check its `blogs/` too.
  Live cap notes (orchestrator appends as domains/journals fill): Over-used across Valentine-week posts (do not cite for
  gratitude/affection points): Pala & Güler 2026 BMC Psychology PMC13072604; Bengaluru singlehood paper PMC12183412.
  Also read same-language posts from OTHER Valentine days (rose, kiss, teddy, hug, promise, chocolate, valentine) —
  existing-propose-slugs.txt lists only Propose/proposal posts.
  b4 FULL: en.wikipedia.org (3), doi.org (3) — link papers via europepmc.org or the publisher page. support.google.com at 2. Also FULL: PLOS ONE (3 posts), about.fb.com (3), whatsapp.com/status URL (2), Meta 2022 Reels/Remix post (2). PMC10231823 is RETRACTED — never cite. Hoelscher et al. 2022 (women proposing, double bind) already used by live can-a-girl-propose-to-her-boyfriend. Run `capcheck.mjs` and `jcheck.mjs`
  before finishing — siblings write in parallel.
  Journals the Valentine-week batches leaned on hardest (prefer others): PLOS ONE, Scientific Reports, PNAS, Foods,
  Behavioral Sciences, BMC Psychology, IJERPH, BMC Public Health, J Exp Psychol Gen, JPSP. Wiley journals and
  cambridge.org fill fast. Europe PMC search is flaky (503): retry.
- **Rows come from live Google autocomplete harvests** (content/keywords/2026-10-21-valentine-week/ac-propose-*,
  content/keywords/2026-09-16-propose-100/autocomplete-merged.csv), not the PLAN ranks — `planBand` is the number of
  harvest prefixes that surfaced the query (ordinal demand, not volume). Never print it as search volume.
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
    run `node content/batches/2026-12-22-propose-b4/ngram.mjs <your-slug>` and rewrite every listed run (target 0, except proper names
    or quoted public-domain lines).
  - Use only CURRENT facts.md lines, never the archived vintage below the manual marker. Never force `factsUsed`:
    there is no Propose Day usage data, so under 3 is the expected, honest structural fail for most rows.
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
  - template-spec.md does not say whether the Propose Day templates offer a password — word any password advice conditionally.
- **Quote/poem/shayari/lines posts:** quote ONLY public-domain text you fetched (gutenberg.org, archive.org, wikisource),
  with author, work and year; a source link per quoted line may exceed the 3–6 band — record as structural. Original
  lines must be genuinely original. Never attribute a line you cannot source (no fake Rumi/Ghalib/Shakespeare/Austen,
  no "— Unknown"). Do NOT print copyrighted modern text (film dialogue, song lyrics, Gulzar, Javed Akhtar, modern poets,
  brand slogans). "Famous" lines online are mostly film quotes (copyrighted) or misattributed — use public-domain literature (fetched and checked word for word) and describe film moments without quoting their dialogue. Each public-domain URL max 2 posts — check capcheck.

## 0. Treat framing claims as unverified
Everything below that is load-bearing in your post must be re-verified at a source you can cite. If the brief says X
and the source says Y, use Y and record "brief said X, source says Y" in `structuralLimitations` and in your report.

## 1. Calendar and audience (computed 2026-12-22 — re-verify anything you print)
- **Propose Day 2027 = Monday 8 February 2027** — a working weekday (start of the work week). Today is Tuesday
  22 December 2026 (48 days before). Never print a bare day count — anchor it to 22 December 2026 or cut it.
- Valentine Week 2027: Rose Day Sun 7 Feb · Propose Day Mon 8 · Chocolate Day Tue 9 · Teddy Day Wed 10 ·
  Promise Day Thu 11 · Hug Day Fri 12 · Kiss Day Sat 13 · Valentine's Day Sun 14 Feb.
- Valentine Week / Propose Day has **no documented origin** — a popular custom (strongest in India, also the Indian
  diaspora). Do not invent a founder, year or story. Not a public holiday anywhere.
- Rows starting "proposal …" (proposal lines, proposal ideas, proposal gift, proposal 2027) are about the act of
  proposing (asking someone out, or a marriage proposal) any time of year; tie them to Propose Day in one or two lines,
  not more. Rows starting "propose day …" are about the day itself.
- Compute every weekday, count and time-zone figure by script with Python `zoneinfo` (Node's ICU tz data is outdated:
  under IANA tz 2026f British Columbia is UTC−7 and Alberta UTC−6 all year; Manitoba UTC−5 from 31 Oct 2026). Count
  every list before printing its number. Describe each study's sample (n, country, who) and keep abstract-only claims
  inside the abstract. A government or official page that ranks in YOUR keyword's top 10 is still a competitor.
  Template descriptions: features only, no years, never "free" or a price.
- **Consent is part of every proposal post:** a proposal is a question, and "no" or "not yet" is a full answer. Each post
  includes a short, natural consent line (ask privately first if a public setting could pressure them; respect a no;
  never keep asking after one; workplace caution). No advice that corners someone (crowd/flash-mob/in-front-of-family
  surprise) without a private check that the answer is already known. Crush / teen / school rows: safety note, no
  pressure, never share someone's photo or reply publicly. Never imply anyone owes a yes.
- The basic **Propose Day** template has a playful "No button that runs away" — describe it as a joke between people who
  already know the answer; never as a way to get a yes. Say so in one line where you describe it.
- **Marriage-proposal statistics** (ring spend, engagement months, knee customs, "% of proposals on Valentine's") come from
  commercial wedding surveys (The Knot, WeddingWire, jewellers): label surveyor, year and sample; never cite one that
  ranks for YOUR keyword; never present a custom's origin (e.g. which knee) as fact without a source you read.
- Ranking pages often print **2026** or wrong 2027 dates. Never copy a date from a ranking page.
- Market: **India primary, US/UK/Gulf diaspora secondary.** ₹ for Indian prices, $ for US; every price is a labelled,
  dated estimate. Title may carry "2027" only when the keyword does.

## 2. Links — SubhSandesh Propose Day templates (owner requirement)
- SubhSandesh HAS Propose Day templates in three styles. `template-spec.md` is the ONLY source for what each does;
  describe nothing else. Never state prices or say "free". Only `TEMPLATE_LINKS` URLs. No `/blog/` links.
  - **Propose Day** (Normal) — https://subhsandesh.in/happy-propose-day — a velvet ring box, your speech, a
    scratch-to-reveal question and a No button that runs away; you hear the YES.
  - **Propose Day ✦ Premium — The Little Proposal** — https://subhsandesh.in/happy-propose-day-premium — they knock on a
    little door, swipe your story cards, laugh at your rehearsal comic, find the ring in a gift box, hear your voice and
    say yes as your song's chorus lands, then sign an "Officially Taken" certificate.
  - **Propose Day ✦ Ultra — The Question I've Been Carrying** — https://subhsandesh.in/happy-propose-day-ultra — a coat
    pocket spills your photos and crossed-out rehearsal cards; they steady your hands, the box opens and your question
    writes itself in your own handwriting; they answer and sign. (Strongest fit for serious / marriage / long-distance rows.)
- **Your row's `templateUrls` are fixed** — copy them to `batchMeta.templateUrls` exactly (full URLs).
- **Body links:** every row links ALL THREE tiers in the body by full name with descriptive anchors, in a section
  AFTER the reader wants it (never the first paragraph), saying in a line or two how they differ (in your own words,
  inside template-spec features). Max 4 internal links. City / place proposal-idea rows: the pages are an at-home or remote option beside the real plan, not a
  substitute for it. Friend / family / kids rows: say plainly the pages are built
  for couples.
- Mention **SubhSandesh by name** at least once. Be honest: a web page is not a proposal in person — for long-distance
  rows it is a stand-in or a lead-in to a call; for quote/caption/gift posts it is a side option, not the answer.
- `batchMeta.categorySlug` = `valentines-day` for every row.



## 3. Phase 0 — first-party data
- Read `content/facts.md` yourself. **Do NOT run `npm run facts`** (it breaks `factsUsed` on earlier posts;
  production DB reads are permission-blocked).
- **There is no Propose Day / Valentine-specific usage data in facts.md.** Never state or imply how many Propose Day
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
- `node content/batches/2026-12-22-propose-b4/findpapers.mjs "<phenomenon query>"` (Crossref + Europe PMC, no search budget). Search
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
- **Scratch files: `<your-slug>-<purpose>.*` only**, in /private/tmp/claude-501/s/070112879862/scratchpad. Never
  generic names; never save downloads in the repo.
- Write `blogs/<slug>.json` as soon as you have a full draft and refine in place (an agent can be killed; work held
  only in memory is lost). If a partial file for your slug exists, build on it.
- Overlap: read the H2s + FAQs of every slug in your row's `siblings` already on disk (both 2026-12-22-propose-b4 and 2026-12-22-propose-b3, 2026-12-22-propose-b5) and every
  post in `priorOverlap`. Reuse no line, list item, table design or source framing. If your SERP shares 4+ top-10 URLs
  with a sibling's `batchMeta.serp`, sharpen to your row's distinct sub-intent and record the overlap count in
  `structuralLimitations`.
- Before writing your JSON, confirm its H1, `article.slug` and `batchMeta.keyword` are your row's.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-22-propose-b4` from the repo root and fix your own lines until clean.
  Ignore problems on sibling slugs ("blogs != files on disk" is expected mid-batch). Do not edit `batch.json`,
  `PLAN.json`, `BRIEF.md` or any sibling's files. No git commands.

## 8. Output and report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 150 words: slug, body words, FAQ count,
searches used, weak count in your top 10, sources (domains + journals), audit failures, one-line honest assessment,
and any brief claim you found false.
