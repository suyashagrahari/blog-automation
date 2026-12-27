# BRIEF — 2026-12-26-us-sorry-b3 (BINDING) — Sorry & apology, US market, Batch 3 (50 blogs) — Condolence and languages: sorry-for-your-loss wording by relationship and loss, replies, grammar; sorry in other languages, ASL and emoji

Read before Phase 1. Overrides the skill and your task prompt where they conflict. Your row is one entry of
`PLAN.json` (`keyword`, `anchorKeyword`, `slug`, `angle`, `phenomenon`, `templateUrls`, `related`, `blogLinks`,
`siblings`, `priorOverlap`). Skill: `.claude/skills/blog-optimisation/SKILL.md` — run Phases 0–7 for your one row.
Phase 8 (review) is run later by the orchestrator. **Do not spawn agents.**

## A. Owner goal and market
- **Goal:** the page that ranks #1 on US Google for your keyword AND the page ChatGPT, Perplexity, Gemini, Claude and
  Google AI Overviews quote when a US user asks it. Write for **US readers**: US spelling, US date style
  (December 26, 2026), US dollars for any price (labelled "(EST, Dec 2026)"), US holidays, US sources and examples.
- **Deep SERP work is the core of this job.** Run ONE WebSearch for your exact keyword (it serves a US index — say so)
  and record the top 10 with date. Fetch and READ the top 5 on-intent pages in full with `ctx_fetch_and_index`. For each
  record: main points and sub-topics, structure (H2 sequence, where the direct answer sits, tables, lists, FAQ, schema,
  author/date), length, tone, **why it ranks** (authority, freshness, format match, completeness), and **its errors and
  gaps** — stale years, wrong or unsourced facts, misattributed quotes, copied/generic lines, buried answer, no examples
  by situation/tone, no table, no sources, thin on a sub-question, missing a US-specific detail, AI-sounding filler.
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
    author + year, place). Attribute claims inline ("a 2023 study of 1,204 US adults in …").
  - One comparison table with real values (3–6 rows). Lists for copyable lines. 8–12 FAQs in natural spoken phrasing
    in `article.faqs` (+ FAQPage JSON-LD), never inside `contentMarkdown`.
  - Date-stamp time-sensitive facts ("as of December 2026"). Never claim the post will rank.

## B. Templates and internal links (owner rule — read carefully)
- **Mandatory templates:** link EVERY template in your row's `templateUrls` **exactly once each** in the body, by its full
  name from `content/batches/2026-12-26-us-shared/template-spec.md`, at the point where the reader would want it
  (never in the opening paragraph). For this batch that is all three apology pages (/sorry, /sorry-premium, /apology-dashboard) — EXCEPT rows whose PLAN `templateUrls` is shorter (condolence/sympathy rows carry no apology pages: linking playful apology pages beside grief would be tone-deaf). Workplace rows: present the pages as a personal-relationship option, never as a business tool.
- **Related templates:** your row's `related` list (0–3) — link each once where it genuinely helps. Total template links in
  the body must stay ≤ 7. `batchMeta.templateUrls` = mandatory + related (full https://subhsandesh.in URLs).
- **Describe templates ONLY with what template-spec.md says** (recipient steps, what the creator can add, YES/NO lines).
  Never invent a voice note, countdown, video, password or game. Where template-spec says a page's copy is written for a
  partner, and your reader is buying for a parent, friend, coworker or child, say so plainly in one clause.
- **Blog links:** add 2–3 links to the live posts in your row's `blogLinks` as `https://subhsandesh.in/blog/<slug>` with
  descriptive anchor text, where relevant. These are separate from the 3–6 outbound sources. Only slugs from `blogLinks`
  or `content/batches/2026-12-26-us-shared/live-blog-posts.tsv` — never invent a blog slug.
- Never link the redirecting slugs listed at the top of `live-templates.md` (e.g. /birthday-friend, /sorry-gf).
- `batchMeta.categorySlug` = `say-sorry-beautifully`.

## C. First-party data (Phase 0)
- Read `content/facts.md` yourself. **Do NOT run `npm run facts`** (production DB reads are blocked).
- Real data that fits this topic (use where it truly answers the reader, paraphrased, with its measurement date):
  - #1 page type: apology dashboard (/apology-dashboard) — 1,396 created, 26.9% of all pages — measured 2026-09-24
  - Median gap between a page's first save and its last edit: 2.5 hours — sampled on apology dashboard (/apology-dashboard), n=1,396 — measured 2026-09-24
  - 90.9% of started pages are actually published and shared (4,724 of 5,199) — measured 2026-09-24
  - Average views per created page: 11.1 — measured 2026-09-24
  Use only lines ABOVE the manual marker. `factsUsed` entries are byte-verbatim copies of facts.md lines. Under 3
  genuinely relevant facts is an honest structural fail — never force a figure in (the 48.3% phone and 38.5% password
  lines only if the reader's question is about sharing on phones / privacy).

## D. Research (Phase 3)
- `node content/batches/2026-12-26-us-sorry-b3/findpapers.mjs "<phenomenon>"` (Crossref + Europe PMC). Search your row's `phenomenon`,
  not the keyword. At least 2 sources genuinely about your subject; at least 1 peer-reviewed open-access paper you read.
  Dictionaries, public-domain texts, theses, IntechOpen chapters and non-DOAJ journals do NOT satisfy the scholarly item.
  At most 1 generic statistic; Wikipedia 0–2 for disambiguation only. Fetch every source and verify the exact claim;
  abstract-only → say so and stay inside the abstract.
- US authorities are welcome where on-topic and NOT in your keyword's top 10: CDC, NIH/NIMH, APA (apa.org), ASPCA (pet
  toxicity), USDA/extension services (.edu) for plants, Census, Pew Research, BLS, US Postal Service, FTC.
- **Never cite:** any page in your keyword's top 10 (it is a competitor), greeting-card / florist / gift retailers
  (Hallmark, American Greetings, Jacquie Lawson, Punchbowl, Paperless Post, Canva, Adobe Express, Kudoboard, VidDay,
  1-800-Flowers, FTD, ProFlowers, Teleflora, Bouqs, UrbanStems, Edible Arrangements, Etsy, Amazon), content farms
  (AOL/Yahoo listicles, Pinkvilla, MomJunction, wishesmsg, CapCut resources, Wondershare), predatory journals, Frontiers,
  SAGE, Taylor & Francis (incl. Routledge, Dove), Elsevier (incl. ScienceDirect, SSRN, Cell), arXiv.
- **Caps across this batch:** a URL (or the same paper by PMC id/DOI) in at most 2 posts; a domain or journal in at most 3.
  Link papers via **europepmc.org** (cap-exempt). Run `capcheck.mjs` and `jcheck.mjs` before finishing — siblings write in
  parallel. The sister batches (2026-12-26-us-sorry-b1, 2026-12-26-us-sorry-b2, 2026-12-26-us-sorry-b4) also write in parallel: a source already used there must not make the SAME point.

## E. Writing rules
- Body **1,500–1,800 words** (plain whitespace split), FAQs excluded. Paragraphs 2–3 sentences (checked by hand);
  copyable lines in bullets or blockquotes. Outbound links 3–6.
- **Every line you offer (messages, wishes, captions, quotes, card wording) is ORIGINAL** unless it is a sourced
  public-domain quotation fetched and quoted exactly (author, work, year). No song lyrics, film dialogue, modern poems or
  brand slogans. Never attribute an unsourced line ("— Unknown", fake Rumi/Shakespeare/Maya Angelou).
- Clean, warm, specific, human. State opinions and tradeoffs; admit where a SubhSandesh page is the wrong choice.
- **No price wording about SubhSandesh** ("free", "costs nothing") — the verifier rejects it. Never print a search volume.
- Sensitive rows (grief, loss, miscarriage, sickness, deployment, apology after cheating, narcissism): calm and
  non-clinical; a verified helpline/resource line where safety is involved (988 Suicide & Crisis Lifeline, etc. — read the
  official page). Not medical, legal or HR advice — say so where relevant.
- Keyword: `batchMeta.keyword` = your row's `keyword`, in the H1, in the metaTitle (starting within its first five words)
  and in the first 100 words. Slug = PLAN slug (stop words dropped; "keyword in slug" passes when every content word
  appears in order).

## F. Hygiene
- Scratch files: `<your-slug>-<purpose>.*` only, in /private/tmp/claude-501/s/753266747633/scratchpad.
- Write `blogs/<slug>.json` as soon as you have a full draft and refine in place; if a partial file for your slug exists,
  build on it (agents can be stopped by limits).
- Overlap: read the H2s and FAQs of every `siblings` post already on disk and every `priorOverlap` post. Reuse no line,
  list item, table design, section order or source framing. Run `node content/batches/2026-12-26-us-sorry-b3/ngram.mjs <slug>` and rewrite
  every listed 8-word run (target 0, except names, template names and quoted public-domain lines).
- Before writing your JSON, confirm its H1, `article.slug` and `batchMeta.keyword` are your row's.
- Run `node scripts/verify-batch.mjs content/batches/2026-12-26-us-sorry-b3` from the repo root and fix your own slug until clean except
  `factsUsed` (ignore siblings / "blogs != files on disk"). Do not edit batch.json, PLAN.json, BRIEF.md or other slugs'
  files. No git. No browser tools. No Firecrawl. No `npm run facts`.

## G. Report
Write only `blogs/<slug>.json` and `research/<slug>.md`. Report back in under 120 words per row: slug, body words, FAQ
count, weak results in your top 10, top-5 errors you fixed, sources (domains + journals), audit failures, one-line
honest assessment.
