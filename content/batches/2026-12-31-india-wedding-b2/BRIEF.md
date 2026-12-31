# BRIEF — 2026-12-31-india-wedding-b2 (BINDING) — Wedding invitations, India market, Batch 2 (50 blogs) — West India: Marathi, Gujarati, Rajasthani & Marwari

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `anchorKeyword`, `slug`, `angle`, `phenomenon`, `templateUrls`, `related`, `blogLinks`,
`siblings`, `priorOverlap`). Skill: `.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row.
Phase 8 (review) is run later by the orchestrator. **Do not spawn agents.**

## A. Owner goal and market
- **Goal:** the page that ranks #1 on Google India for your keyword AND the page ChatGPT, Perplexity, Gemini, Claude and
  Google AI Overviews quote when an Indian user asks it — and that sends the reader to create a digital wedding invitation
  on SubhSandesh. Write for **Indian readers** (families planning a wedding, couples, cousins making the invite): Indian
  English, date style "14 February 2027", rupees for any price ("₹" + "(EST, Dec 2026)"), Indian examples (WhatsApp
  forwards, relatives abroad, printed card vs e-invite, muhurat, functions). Respect every religion and region exactly;
  never stereotype or rank traditions.
- **Deep SERP work is the core of this job.** Run ONE WebSearch for your exact keyword (add "India" if the plain query is not India-relevant; the tool serves a non-Indian index — say so)
  and record the top 10 with date. Fetch and READ the top 5 on-intent pages in full with `ctx_fetch_and_index`. For each
  record: main points and sub-topics, structure (H2 sequence, where the direct answer sits, tables, lists, FAQ, schema,
  author/date), length, tone, **why it ranks** (authority, freshness, format match, completeness), and **its errors and
  gaps** — stale years, wrong or unsourced facts, misattributed quotes, copied/generic lines, buried answer, no examples
  by situation/tone, no table, no sources, thin on a sub-question, missing an India-specific detail (functions, regional terms, WhatsApp sharing, guests abroad, muhurat), AI-sounding filler.
  Write this in `research/<slug>.md` and `batchMeta.serp`.
- **Your post must contain everything the top 5 do well (table stakes) AND fix every error/gap you found**, plus at least
  one thing none of them has (a real table, a decision framework, original lines sorted by situation/tone, a sourced
  finding from research). State the angle sentence (skill Phase 2) in `batchMeta.angle`.
- **AEO/GEO rules (how answer engines pick a source):**
  - Direct answer in the first 100 words, in a quotable 40–60-word paragraph that contains your keyword and at least
    one specific number, date or named source.
  - Use question-shaped H2s that match the fan-out sub-queries you found (People Also Ask, autocomplete); under each,
    open with a 1–2-sentence answer an engine can lift verbatim, then the detail.
  - Every H2 carries a specific number, date, price or named source. Name entities precisely (organisation, study
    author + year, place). Attribute claims inline ("a 2023 study of 1,204 Indian adults in …").
  - One comparison table with real values (3–6 rows). Lists for copyable lines. 8–12 FAQs in natural spoken phrasing
    in `article.faqs` (+ FAQPage JSON-LD), never inside `contentMarkdown`.
  - Date-stamp time-sensitive facts ("as of December 2026"). Never claim the post will rank.

## B. Templates and internal links (owner rule — read carefully)
- **Mandatory templates:** link EVERY template in your row's `templateUrls` **exactly once each** in the body, by its full
  name from `content/batches/2026-12-31-india-wedding-shared/wedding-template-spec.md`, at the point where the reader would want it
  (never in the opening paragraph). For this batch the base set is Shubh Vivah Marathi Wedding Invitation 🦚 — Marathi Wedding, Every Function (/marathi-wedding-invitation), Wedding Invitation ✦ Premium — Every Function, One Link (/wedding-invitation-premium), Royal Wedding Invitation ✦ — The Palace Experience (/royal-wedding-invitation); rows add their own regional/faith template where the keyword names one. (Orchestrator correction: the Marathi template is mandatory ONLY on Marathi rows; Gujarati, Rajasthani/Marwari, Punjabi dholki and Sindhi rows do not link it — follow your row's `mandatory` list in PLAN.json.) Your row's `mandatory` list is binding — link each exactly once by full name.
- **Related templates:** your row's `related` list (0–3) — link each once where it genuinely helps. Total template links in
  the body must stay ≤ 7. `batchMeta.templateUrls` = mandatory + related (full https://subhsandesh.in URLs).
- **Describe templates ONLY with what wedding-template-spec.md says** (recipient steps, what the creator can add, YES/NO lines).
  Never invent RSVP, maps, countdown, music upload, video, password, languages or printing a page does not have. If a
  regional page shows English text only, say so; never claim a script/language the spec does not list.
- **Wedding template facts writers get wrong (BINDING, from wedding-template-spec.md):** (1) most pages show English +
  Hindi only — the 8 faith/regional pages switch FIXED headings to their own script (Tamil, Telugu, Kannada, Malayalam,
  Marathi, Urdu, Gurmukhi…) but the creator's text stays exactly as typed; /christian-wedding-invitation is English only.
  (2) No MP3 upload anywhere: music is a YouTube link or a built-in track. (3) RSVP replies reach the couple by email and a
  dashboard (CSV export), never via WhatsApp; /wedding-shaadi and /court-marriage have no RSVP. (4) Guest names are added
  one link at a time (`?to=Name`); no guest-list upload, no open/read tracking. (5) No PDF or print file on any template;
  only the pages the spec lists offer a PNG. /court-marriage is a playful mock certificate for a partner — not legal, not
  an invitation: for court/registered-marriage rows present it only as a fun keepsake and send invite intent to
  /reception or /wedding-invitation. Sharing is a link (WhatsApp, SMS, email) — say so plainly.
- **Blog links:** add 2–3 links to the live posts in your row's `blogLinks` as `https://subhsandesh.in/blog/<slug>` with
  descriptive anchor text, where relevant. These are separate from the 3–6 outbound sources. Only slugs from `blogLinks`
  or `content/batches/2026-12-31-india-wedding-shared/live-blog-posts.tsv` — never invent a blog slug.
- Never link the redirecting slugs listed at the top of `live-templates.md` (e.g. /birthday-friend, /sorry-gf, /shaadi, /wedding).
- `batchMeta.categorySlug` = `big-fat-weddings`.

## C. First-party data (Phase 0)
- Read `content/facts.md` yourself. **Do NOT run `npm run facts`** (production DB reads are blocked).
- Real data that fits this topic (use where it truly answers the reader, paraphrased, with its measurement date):
  - 48.3% of shared pages are opened on a phone (27,725 of 57,456 views) — measured 2026-09-24
  - 38.5% of creators password-protect their page before sharing it (2,000 of 5,199) — measured 2026-09-24
  - 90.9% of started pages are actually published and shared (4,724 of 5,199) — measured 2026-09-24
  - Average views per created page: 11.1 — measured 2026-09-24
  - Occasion-dated pages, every festival plus every wedding type, are 144 of 3,894 pages, 3.7%; the platform is 96.3% romantic and everyday pages — measured 2026-09-09
  Use only lines ABOVE the manual marker. `factsUsed` entries are byte-verbatim copies of facts.md lines. Under 3
  genuinely relevant facts is an honest structural fail — never force a figure in. SubhSandesh has no wedding-specific
  measurement in facts.md: never invent one ("thousands of couples", "most popular wedding template").

## D. Research (Phase 3)
- `node content/batches/2026-12-31-india-wedding-b2/findpapers.mjs "<phenomenon>"` (Crossref + Europe PMC). Search your row's `phenomenon`,
  not the keyword. At least 2 sources genuinely about your subject; at least 1 peer-reviewed open-access paper you read.
  Dictionaries, public-domain texts, theses, IntechOpen chapters and non-DOAJ journals do NOT satisfy the scholarly item.
  At most 1 generic statistic; Wikipedia 0–2 for disambiguation only. Fetch every source and verify the exact claim;
  abstract-only → say so and stay inside the abstract.
- Indian authorities are welcome where on-topic and NOT in your keyword's top 10: India Code (indiacode.nic.in — Hindu
  Marriage Act 1955, Special Marriage Act 1954, Anand Marriage Act 1909, Indian Christian Marriage Act 1872, Parsi Marriage
  and Divorce Act 1936, Muslim personal law texts), state marriage-registration portals, Census of India, NFHS (rchiips.org),
  PIB, TRAI (at most one generic internet/WhatsApp-use figure), Sahitya Akademi / Central Institute of Indian Languages
  (ciil.org) for language facts, ASI, museum and university pages; Pew Research on Indian religion. Scholarly: Indian
  wedding ritual, kinship, gift exchange, dowry law, digital invitations/WhatsApp family groups, regional language studies
  (Europe PMC, DOAJ journals). Muhurat/auspicious dates: name the panchang source, say dates vary by region and family
  priest, and check every weekday.
- **Never cite:** any page in your keyword's top 10 (it is a competitor), greeting-card / florist / gift retailers
  and invitation makers/printers (WedMeGood, ShaadiSaga, WeddingWire India, WeddingBazaar, ShaadiDukaan, Canva, Adobe Express,
  Crafty Art, Invitation Maker apps, Greetings Island, Paperless Post, Zola, The Knot, Inviteera, Seasonsway, SeeHer/Vivah
  card printers such as IndianWeddingCards, 123WeddingCards, A2zWeddingCards, Etsy, Amazon, Flipkart, Meesho), content farms
  (Pinkvilla, MomJunction, wishesmsg, CapCut resources, Wondershare, Times listicles, Jagran Josh, HerZindagi, Bollywood Shaadis), predatory journals, Frontiers,
  SAGE, Taylor & Francis (incl. Routledge, Dove), Elsevier (incl. ScienceDirect, SSRN, Cell), arXiv.
- **Caps across this batch:** a URL (or the same paper by PMC id/DOI) in at most 2 posts; a domain or journal in at most 3.
  Link papers via **europepmc.org** (cap-exempt). Run `capcheck.mjs` and `jcheck.mjs` before finishing — siblings write in
  parallel. The sister batches (2026-12-31-india-wedding-b1, 2026-12-31-india-wedding-b3, 2026-12-31-india-wedding-b4, 2026-12-31-india-wedding-b5, 2026-12-31-india-wedding-b6, 2026-12-31-india-wedding-b7, 2026-12-31-india-wedding-b8, 2026-12-31-india-wedding-b9, 2026-12-31-india-wedding-b10, 2026-12-31-india-wedding-b11, 2026-12-31-india-wedding-b12) also write in parallel: a source already used there must not make the SAME point.

## E. Writing rules
- Body **1,500–1,800 words** (plain whitespace split), FAQs excluded. Paragraphs 2–3 sentences (checked by hand);
  copyable lines in bullets or blockquotes. Outbound links 3–6.
- **Every line you offer (messages, wishes, captions, quotes, card wording) is ORIGINAL** unless it is a sourced
  public-domain quotation fetched and quoted exactly (author, work, year). No song lyrics, film dialogue, modern poems or
  brand slogans. Never attribute an unsourced line ("— Unknown", fake Rumi/Shakespeare/Maya Angelou).
- Regional/religious wording: write lines in English plus transliteration (e.g. Hindi/Marathi/Tamil in Latin script) with
  the meaning; add native script only for short standard phrases you have verified on a reliable page (e.g. "शुभ विवाह").
  Scriptural lines (Gurbani, Quran, Bible, Sanskrit shlokas) only from a fetched authoritative text, quoted exactly with
  reference (Ang number, surah:ayah, book chapter:verse) — never paraphrased as a quotation. Record "no native-speaker
  review" in the audit for regional-language lines.
- Clean, warm, specific, human. State opinions and tradeoffs; admit where a SubhSandesh page is the wrong choice.
- **No price wording about SubhSandesh** ("free", "costs nothing") — the verifier rejects it. Never print a search volume.
- Legal rows (court/registered marriage, Special Marriage Act notice, documents, inter-faith marriage): quote India Code or
  the official state portal exactly, date-stamp procedures, say "not legal advice". Never encourage hiding a marriage or
  dowry; dowry is illegal (Dowry Prohibition Act 1961).
- Keyword: `batchMeta.keyword` = your row's `keyword`, in the H1, in the metaTitle (starting within its first five words)
  and in the first 100 words. Slug = PLAN slug (stop words dropped; "keyword in slug" passes when every content word
  appears in order).

## F. Hygiene
- Scratch files: `<your-slug>-<purpose>.*` only, in /private/tmp/claude-501/s/753266747633/scratchpad.
- Write `blogs/<slug>.json` as soon as you have a full draft and refine in place; if a partial file for your slug exists,
  build on it (agents can be stopped by limits).
- Overlap: read the H2s and FAQs of every `siblings` post already on disk and every `priorOverlap` post. Reuse no line,
  list item, table design, section order or source framing. Run `node content/batches/2026-12-31-india-wedding-b2/ngram.mjs <slug>` and rewrite
  every listed 8-word run (target 0, except names, template names and quoted public-domain lines).
- Before writing your JSON, confirm its H1, `article.slug` and `batchMeta.keyword` are your row's.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-31-india-wedding-b2` from the repo root and fix your own slug until clean except
  `factsUsed` (ignore siblings / "blogs != files on disk"). Do not edit batch.json, PLAN.json, BRIEF.md or other slugs'
  files. No git. No browser tools. No Firecrawl. No `npm run facts`.

## G. Report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 120 words per row: slug, body words, FAQ
count, weak results in your top 10, top-5 errors you fixed, sources (domains + journals), audit failures, one-line
honest assessment.
