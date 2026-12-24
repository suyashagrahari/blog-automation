# BRIEF — 2026-12-23-promise-b5 (BINDING) — Promise Day 2027, Batch 5 (50 blogs) — Formats and creative: video, AI and links, text styles, art and craft, cards and notes, photos, wallpapers, social platforms, humour

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `anchorKeyword`, `slug`, `angle`, `phenomenon`, `language`, `templateUrls`, `siblings`,
`priorOverlap`). Skill: `.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row.
Phase 8 (remediation) is run later by the orchestrator. **Do not spawn agents.**

## A. Batch overrides (read first; they win over anything below)
- **Owner goal:** the best page on Google and in AI answers for your keyword. Do the deep SERP work: fetch and READ the
  top 5 ranking pages in full, record per page its main points, how it is written (structure, answer position, formats,
  tone, length), WHY it ranks, and WHAT IT MISSES. Your post must contain everything they do well (table stakes) AND
  close every gap you found, with at least one peer-reviewed / scholarly paper on your row's `phenomenon` that you read
  (for quote/poetry/language rows ALSO fetch the public-domain primary text or dictionary you quote — but those do NOT
  satisfy the scholarly item; only scholarship ABOUT the subject does, e.g. a paper or scholarly book). Cite what it says.
- **Owner requirement — Promise Day templates:** every post names and links ALL THREE Promise Day templates (§2). Checked by hand.
- **Many Promise Day posts already exist** (102) — the full list is `content/batches/2026-12-23-promise-b5/existing-promise-slugs.txt` (slug +
  batch dir; "LIVE only" = read it at https://subhsandesh.in/blog/<slug>). Your row's `priorOverlap` names the nearest ones
  (and the same-format twin from another Valentine-week day): read each in full. Copy no line, table design, H2, FAQ or
  research point from them; `ngram.mjs` checks every Valentine-week batch. Earlier posts OWN these intents — do not compete:
  the date and week (promise-day-2027, -2027-date, when-is-promise-day-2027, happy-promise-day-2027); what the day means
  (promise-day-meaning) and what to promise (promise-day-what-promise); replying (happy-promise-day-reply); promise lists
  (promises-make-girlfriend / -boyfriend / -partner, cute-promises-make-boyfriend, 7-promises-girlfriend-hindi) and promise
  letters to a boyfriend (promises-boyfriend-letters); quotes by recipient (girlfriend, boyfriend, husband, wife, love,
  best friend, bestie, yourself/myself), quotes-copy-paste, best-quotes (verified famous lines), romantic-quotes,
  quotes-shayari; quotes/wishes/messages/captions/images in Hindi, Hinglish, Marathi, Bengali, Bangla, Telugu, Kannada
  (quotes-kannada and quotes-telugu are already split by recipient; wishes-kannada-text owns typing Kannada); shayari
  (sher form, sorted by mood), shayari-hindi (doha/muktak), shayari-english (love); wishes by moment, by audience, with
  name, for love when NEW or UNSPOKEN (crush, first Promise Day), girlfriend, boyfriend (new relationship), husband, wife,
  best friend, best-friend-girl; messages long-form, for love when APART (long distance), girlfriend (day-long thread),
  boyfriend, husband (works away), wife (hard year), fiancé(e), friends, best friend (after a falling-out); captions for
  love, husband, instagram (length limits), friends, best friend; images (licence, pinky photo), images-whatsapp (limits,
  sticker packs), images-friends, images-2027, images-hindi, images-marathi, photo-editing-online-free,
  greeting-card-online (digital card formats); gifts and gift ideas by recipient, budget for boys (₹100–1,000), time left,
  online ordering; ideas for boyfriend / girlfriend / husband / best friend (promise jar, contract dinner);
  how-to-propose-with-promise-ring (propose-b5); sorry-message-with-promise (LIVE).
  Give the date in one line; never re-explain what an earlier post already explains — stay on YOUR row's sub-intent.
- **Caps are per batch** (other batches' usage does not count toward caps) — but the cross-batch rule applies:
  a source used in an earlier Propose / Hug / Kiss / Promise / Teddy / Chocolate / Rose / Valentine post must not be used
  to make the SAME point again. The sister batch (2026-12-23-promise-b3, 2026-12-23-promise-b4, 2026-12-23-hug-b3, 2026-12-23-hug-b4, 2026-12-23-hug-b5, 2026-12-23-kiss-b3, 2026-12-23-kiss-b4, 2026-12-23-kiss-b5) is written in parallel — check its `blogs/` too.
  Live cap notes (orchestrator appends as domains/journals fill): Over-used across Valentine-week posts (do not cite for
  gratitude/affection points): Pala & Güler 2026 BMC Psychology PMC13072604; Bengaluru singlehood paper PMC12183412.
  Also read same-language posts from OTHER Valentine days (rose, kiss, teddy, hug, promise, chocolate, valentine) —
  existing-promise-slugs.txt lists only Promise Day posts. Run `capcheck.mjs` and `jcheck.mjs`
  before finishing — siblings write in parallel.
  Journals the Valentine-week batches leaned on hardest (prefer others): PLOS ONE, Scientific Reports, PNAS, Foods,
  Behavioral Sciences, BMC Psychology, IJERPH, BMC Public Health, J Exp Psychol Gen, JPSP. Wiley journals and
  cambridge.org fill fast. Europe PMC search is flaky (503): retry.
- **Rows come from live Google autocomplete harvests** (content/keywords/2026-10-21-valentine-week/ac-promise-*) and the
  valentine-week PLAN ranks, curated 2026-12-23 to sub-intents no existing Promise Day post serves. There is no search-volume
  figure for any row — never print one.
- **Lessons from the Propose b3–b5 run (22 Dec 2026) — reviewers had to fix these in many posts:**
  - Do NOT force facts.md figures (phone share, password rates, edit gaps, view counts) into a post they do not fit. factsUsed
    under 3 is an accepted structural fail; an irrelevant SubhSandesh number is a defect.
  - Describe templates ONLY with template-spec words. Normal tiers have no voice; Premium 'hear your voice' / 'your voice'
    only where template-spec says it. Never invent a countdown, a recording feature, or anything else.
  - At least 3 outbound sources in the body (target 4–6). A note that a source is 'already used' means 'not for the same
    point', never 'cite nothing'.
  - Quote public-domain lines exactly from the fetched text, with date/edition; never from memory.
- **Lessons from the Rose/Chocolate/Teddy b4–b5 run (23 Dec 2026, 300 posts) — fixed in dozens of posts, do it right first:**
  - Every tier claim must match template-spec.md exactly. Do not say "all three pages carry a letter / your voice / a song"
    unless template-spec says so for EACH tier; check Normal, Premium and Ultra one by one.
  - "Peer-reviewed or scholarly, and open-access" passes ONLY on scholarship about the subject (a paper, or a scholarly
    book/thesis). A dictionary (DSAL, Platts, McGregor, Kittel, Wiktionary), a grammar, or a public-domain poem/letter
    does NOT count — if none exists, record the item failed (structural) with the queries you tried.
  - Language rows: never translate another post's wish/caption idea into your language. Check same-format posts in
    OTHER languages and other Valentine days; every line idea must be new.
  - Do not copy a sibling's or another day's section ORDER, table columns or closing-section design ("3 limits",
    "when it's the wrong…", "SubhSandesh's 3 … designs"). ngram cannot catch this; reviewers will.
  - Valentine Week 7–14 Feb is EIGHT days. Count before you write "seven".
  - Outbound links 3–6: re-count after every source change (several posts drifted to 7).
  - Crush / confession / ex rows need a consent line. Kiss Day stays sweet and family-safe.
  - Do not reuse Puente-Díaz 2026 (PMC13603195), Minich 2025 emoji (PMC12052294), Hansom & Guerrero 2025
    (PMC12294133), Floyd 2018, Forster (PMC8222305), the PNAS speed-dating paper, Sonnet 43, Emily Post 1922,
    Wiktionary "Theobroma", the Tele MANAS helpline point (unless a genuine safety line), or emoji-test.txt for the
    same points — they are in 5–30 posts already.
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
    run `node content/batches/2026-12-23-promise-b5/ngram.mjs <your-slug>` and rewrite every listed run (target 0, except proper names
    or quoted public-domain lines).
  - Use only CURRENT facts.md lines, never the archived vintage below the manual marker. Never force `factsUsed`:
    there is no Promise Day usage data, so under 3 is the expected, honest structural fail for most rows.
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
  - template-spec.md does not say whether the Promise Day templates offer a password — word any password advice conditionally.
- **Quote/poem/shayari/lines posts:** quote ONLY public-domain text you fetched (gutenberg.org, archive.org, wikisource),
  with author, work and year; a source link per quoted line may exceed the 3–6 band — record as structural. Original
  lines must be genuinely original. Never attribute a line you cannot source (no fake Rumi/Ghalib/Shakespeare/Austen,
  no "— Unknown"). Do NOT print copyrighted modern text (film dialogue, song lyrics, Gulzar, Javed Akhtar, modern poets,
  brand slogans). "Famous" lines online are mostly film quotes (copyrighted) or misattributed — use public-domain literature (fetched and checked word for word) and describe film moments without quoting their dialogue. Each public-domain URL max 2 posts — check capcheck.

### Lessons from the Promise/Hug/Kiss b3–b4 run (reviewers caught these in 200 posts — do them up front)
The b3/b4 batches (2026-12-23-promise-b3, -promise-b4, -hug-b3, -kiss-b3) are now MERGED and LIVE. Treat their `blogs/` as earlier Valentine-week posts for the same-point rule, the ngram check and line ideas. (Batches promise-b3/b4, hug-b3, kiss-b3 are complete; your sister batches being written in parallel are only promise-b5, hug-b4, hug-b5, kiss-b4, kiss-b5.)
1. **Translated-duplicate wishes.** The #1 reviewer fix: the same wish idea translated into several languages, or reused across sibling posts (forehead kiss after years of marriage, tea after the kids sleep, "hug/kiss owed / on credit / pending", arrivals-gate hug, kiss sent to a video-call screen, the moon is jealous, "say 'later' instead of going silent", Sunday call, phone-free dinner, charger/hoodie). Before finalising, list your post's line ideas and grep the sibling and earlier posts for each idea; every idea must belong to one post only.
2. **Mirrored structure.** Clusters kept sharing section order, table design and H2 patterns ("SubhSandesh's 3 X Day pages", "Sending on <date>", "what the top pages miss", a two-case "when not to send" closing, a time-zone H2). Give each post its own section order, its own table columns and its own closing situation. Don't add a time-zone section unless the row is about distance.
3. **Template-spec only.** Invented features removed again and again: "recorded voice" / "voice note" as a template feature, "hand-drawn", "glass jar", "tap by tap", "a note at each spot", "beaded bracelet", "private link", "two-person club", "of seasons", "padlock", "no photos", writable coupon text, "keeps no record of who pages are sent to". Copy feature words from template-spec.md tier by tier. (A WhatsApp voice note as a way to send a message is fine.)
4. **Family/friend/kids rows:** one sentence saying plainly the pages are built for couples.
5. **Forced facts.** Cut the 48.3% phone, 38.5% password, 13.6% voice-note, 43.5%, apology-page 1,396 / 26.9% and 2.5 h edit-gap lines unless they directly answer the reader. factsUsed < 3 is an accepted structural fail.
6. **Source legitimacy.** Check every small journal in DOAJ (and publisher, editorial board, APC). Removed: Joseph 2026 IJLLL (predatory signs); not counted: IRJT (IOR Press), Creative Saplings (not in DOAJ/Scopus). A preprint (PsyArXiv/arXiv) never satisfies the peer-reviewed item. Verify every author name in Crossref/Europe PMC — writers invented a co-author and a first name.
7. **Subject test is strict.** A paper on Punjabi spouses does not satisfy a Marathi post; a family-planning paper does not satisfy a wishes post; injury case reports do not satisfy "what a ring means". If nothing on-subject is readable, fail the OA item honestly with your queries listed.
8. **Over-used sources** (already used for several points — avoid or use only for a genuinely new finding): Meier 2024 Affective Science, PMC11782369 (Bhotiya), PMC9494906, Hill 2019 Innov Aging, Bruno 2023, Eisenberger 2011, Siddiqui 2016 nepjol, Garcia-Rada 2019, Verhallen 2022, PMC8895702, Chapelain 2015, Twamley 2013, Sahoo 2013, Rash 2004, Saini 2020, Smirnitskaya 2018/2022, NHS cold-sores page, CDC milestone pages, plato.stanford.edu/entries/promises, Gutenberg #1041 Sonnets, CCPA dark-patterns drip pricing, Hindu Marriage Act s.7(2).
9. **Abstract-only:** claim nothing beyond the abstract and say so in the body. Never use preprint-only details.
10. **Rule 4b (Hug):** never a bare हग / হাগ / ہگ / હગ as the word for a hug in a wish line (it reads as "defecate"); use झप्पी, جپھی, native verbs. "हग डे" only as the day's name.
11. **Legal and safety claims:** cite the enacted Act (Gazette / India Code), not a Bill; verify helplines on the official site (NCW 14490, Women Helpline 181/112, Tele-MANAS 14416 / 1-800 891 4416); Supriyo (2023) summary must be dated and say whether the judgment itself was read.
12. **Copyright:** archive.org community uploads only for public-domain books (check the author's death year and the edition); in-copyright modern authors (e.g. Archer, Randhawa) — short phrases only, link the museum or publisher page.
13. **Exact keyword** must appear in the H1, metaTitle and first 100 words; PLAN-locked slugs are never renamed (record the slug item as a structural fail).
14. **Tables 3–5 rows**; body 1,500–1,800 words; paragraphs 2–3 sentences; passed ∩ failed = ∅ with every checklist item once.

## 0. Treat framing claims as unverified
Everything below that is load-bearing in your post must be re-verified at a source you can cite. If the brief says X
and the source says Y, use Y and record "brief said X, source says Y" in `structuralLimitations` and in your report.

## 1. Calendar and audience (computed 2026-12-23 — re-verify anything you print)
- **Promise Day 2027 = Thursday 11 February 2027** — a working weekday (offices, schools and colleges open). Today is Wednesday 23 December 2026 (50 days before). **Never print a bare day count**: anchor it ("50 days from 23 December 2026") or cut it — posts are published later.
- Valentine Week 2027: Rose Day Sun 7 Feb · Propose Day Mon 8 · Chocolate Day Tue 9 · Teddy Day Wed 10 ·
  Promise Day Thu 11 · Hug Day Fri 12 · Kiss Day Sat 13 · Valentine's Day Sun 14 Feb. 7–14 Feb is EIGHT days — never write "seven days of Valentine Week".
- Valentine Week / Promise Day has **no documented origin** — a popular custom (strongest in India, also Nepal,
  Pakistan, Bangladesh and the South Asian diaspora). Do not invent a founder, year or story. Not a public holiday anywhere.
  Anti-Valentine week is internet folklore.
- Other similarly named days: none verified at a primary source for this block, so name none. If you want to mention
  one, verify it at a primary source first; otherwise leave it out. Harvest noise to IGNORE, not write about: "promised day
  arc" (an anime story arc), "promise gf …" (a gluten-free bakery brand), "promise daycare" (childcare businesses),
  "earth day promise" (a different observance).
- Pinky-swear, love-lock and knot "histories" circulate on ranking pages with no source — print a history claim only
  from a source you read (museum, scholarly book, city authority). Never encourage hanging love locks on bridges or
  heritage structures; if you mention removals by a city, source them.
- Compute every weekday, count and time-zone figure by script with Python `zoneinfo` (Node's ICU tz data is outdated:
  under IANA tz 2026f British Columbia is UTC−7 and Alberta UTC−6 all year; Manitoba UTC−5 from 31 Oct 2026). Count
  every list before printing its number. Describe each study's sample (n, country, who) and keep abstract-only claims
  inside the abstract. Only scholarship ABOUT the subject counts as research — a dictionary, a grammar or a public-domain
  poem is not a study. A government or official page that ranks in YOUR keyword's top 10 is still a competitor.
  Template descriptions: features only, no years, never "free" or a price.
- Ranking pages often print **2026** or wrong 2027 dates. Never copy a date from a ranking page; verify at timeanddate
  or a calendar source.
- Market: **India primary, US/UK/Gulf diaspora secondary.** ₹ for Indian prices, $ for US; every price is a labelled,
  dated estimate ("about ₹150, Dec 2026, EST"). Title may carry "2027" only when the keyword does.
- Promise honesty: never promise outcomes for the reader ("this line will make her stay"). Prefer keepable, specific
  promises over "forever / never leave" absolutes, and say why where relevant. Language posts: verify every non-English
  word at a dictionary or a native-speaker source you read; never translate one wish idea across languages — each
  language post needs its own ideas, section order and tables.
- Safety: rows about a partner who keeps breaking promises or controls the other — add one line pointing to a helpline
  named on an official page you read (e.g. India's 181 women helpline or the US National DV Hotline — verify number and
  scope before printing). Link/AI rows: scam and consent lines only from official sources (cybercrime.gov.in / CERT-In /
  FTC). Kids/school rows: friendship framing, no romance. Nail-art/craft rows: product or tool safety only from an
  official source. Crush / pick-up / special-person rows need a consent / read-the-room line.

## 2. Links — SubhSandesh Promise Day templates (owner requirement)
- SubhSandesh HAS Promise Day templates in three styles. `template-spec.md` is the ONLY source for what each does;
  describe nothing else. Never state prices or say "free". Only `TEMPLATE_LINKS` URLs. No `/blog/` links.
  - **Promise Day** (Normal) — https://subhsandesh.in/happy-promise-day — pinky swear, a jar of promises, and a love
    letter they sign as a stamp-paper contract.
  - **Promise Day ✦ Premium — The Pinky Promise Club** — https://subhsandesh.in/happy-promise-day-premium — they hook
    your pinky, pull promises from a jar of paper stars, sign the club rules, string a bracelet and open your diary; on
    your song's chorus a love lock clicks shut and every promise floats up as a lantern.
  - **Promise Day ✦ Ultra — The Promise Garden** — https://subhsandesh.in/happy-promise-day-ultra — every promise is a
    seed packet: they plant and water them in a window box, weed out the worries, pull the sun through a year and watch
    your last bud open with your voice.
- **Your row's `templateUrls` in PLAN.json are fixed** — copy them to `batchMeta.templateUrls` exactly (full URLs).
- **Body links:** every row links ALL THREE Promise Day tiers in the body by full name with descriptive anchors, in a
  section AFTER the reader wants it (never the first paragraph), saying in a line or two how they differ (in your own
  words, inside template-spec features — no recorded-voice, page-count or running-time claims beyond the spec). No 4th
  template (max 4 internal links). Friend / kids / school / family / in-law / devotional / self rows: say plainly the
  pages are built for couples and link the tiers only in a short "for Promise Day itself" section.
- Mention **SubhSandesh by name** at least once. Be honest: for quote/shayari/caption posts a web page is a side option,
  not the answer.
- `batchMeta.categorySlug` = `valentines-day` for every row.


## 3. Phase 0 — first-party data
- Read `content/facts.md` yourself. **Do NOT run `npm run facts`** (it breaks `factsUsed` on earlier posts;
  production DB reads are permission-blocked).
- **There is no Promise Day / Valentine-specific usage data in facts.md.** Never state or imply how many Promise Day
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
- `node content/batches/2026-12-23-promise-b5/findpapers.mjs "<phenomenon query>"` (Crossref + Europe PMC, no search budget). Search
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
- Overlap: read the H2s + FAQs of every slug in your row's `siblings` already on disk (both 2026-12-23-promise-b5 and 2026-12-23-promise-b3, 2026-12-23-promise-b4, 2026-12-23-hug-b3, 2026-12-23-hug-b4, 2026-12-23-hug-b5, 2026-12-23-kiss-b3, 2026-12-23-kiss-b4, 2026-12-23-kiss-b5) and every
  post in `priorOverlap`. Reuse no line, list item, table design or source framing. If your SERP shares 4+ top-10 URLs
  with a sibling's `batchMeta.serp`, sharpen to your row's distinct sub-intent and record the overlap count in
  `structuralLimitations`.
- Before writing your JSON, confirm its H1, `article.slug` and `batchMeta.keyword` are your row's.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-23-promise-b5` from the repo root and fix your own lines until clean.
  Ignore problems on sibling slugs ("blogs != files on disk" is expected mid-batch). Do not edit `batch.json`,
  `PLAN.json`, `BRIEF.md` or any sibling's files. No git commands.

## 8. Output and report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 150 words: slug, body words, FAQ count,
searches used, weak count in your top 10, sources (domains + journals), audit failures, one-line honest assessment,
and any brief claim you found false.
