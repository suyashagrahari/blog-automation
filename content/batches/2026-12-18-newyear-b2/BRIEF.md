# BRIEF — 2026-12-18-newyear-b2 (BINDING) — New Year 2028, batch 2 (50 posts)

Overrides the skill and your prompt where they conflict. Your rows are in `PLAN.json` (`keyword`, `secondaries`, `slug`, `angle`, `phenomenon`, `templateUrls`, `analogs`, `siblings`, `ownUrl`). Run Phases 0–7 of `.claude/skills/blog-optimisation/SKILL.md` per row. Phase 8 runs later. Do not spawn agents.

## A. Owner goal (most important)
The best page for the keyword on Google and in AI answers. For every row: find the pages that rank, READ the top 5 in full, record for each its main points, structure, answer position, formats, length, **why it ranks** and **what it misses**. Your post must hold everything they do well AND close every gap. Put a page-by-page comparison table plus a "what we add" list in `research/<slug>.md` and the summary in `batchMeta.serp`.
- The PLAN angle is a hypothesis written before reading the SERP. If the top pages show a different intent, follow the intent, keep the row distinct from siblings, and say what you changed.
- On list keywords (wishes, quotes, captions, ideas) the reader came for usable lines or ideas: give a generous, well-sorted set first, method and research second. Research supports the post; it never crowds out what the searcher wants.
- Several rows sit close together (letters vs paragraphs for a boyfriend/girlfriend; six "2028" rows; four country-tradition rows; two party-games rows). Read your siblings' PLAN angles and keep to yours: the H1, the table and the main list must be clearly different from each sibling's.
- **New Year batch 1 is LIVE** (`content/batches/2026-12-18-newyear-b1/blogs`, 50 posts). Many of your rows sit next to a batch 1 post (your `analogs`): read it before drafting, reuse no line, table design, H2 or research point, and make your page clearly a different answer. If the overlap is unavoidable, say so in the research file.
- `ownUrl` rows: an older live post targets the same keyword. Read it at its URL, make yours clearly different and better, and write in the research file whether the owner should merge or redirect.
- Treat this brief's factual claims as unverified. Verify what you print; report anything false.

## 1. Facts and audience
- **New Year's Eve 2027 = Friday 31 December 2027; New Year's Day 2028 = Saturday 1 January 2028.** Today is 18 December 2026. Nothing published now ranks this season: write for NYE 2027 / 2028 and evergreen. Put a year in the title only if the keyword has it. The six "2028" rows must earn the year: use facts that belong to 2028 (it starts on a Saturday, it is a leap year with 29 February, and any dated 2028 event you verify at an official source), not a generic list with a year pasted on. Never write "this year" in a way that dates the post to 2026.
- Audience: **US first, UK second**, then CA/AU/IE. $ first; £ where useful. Any price is a labelled estimate "(EST, Dec 2026)". Use plain spelling that reads naturally in the US.
- Be inclusive of readers who are alone, do not drink, are grieving, or celebrate a different new year, without lecturing. Family-safe throughout; children's and teen rows stay school-safe.
- Children's rows: safety claims (fireworks, poppers, balloons, noise, sleep) need an official source (CPSC, AAP/HealthyChildren, NHS, gov.uk) opened by you. Legal limits (fireworks, alcohol, curfew) vary by state/country: say so and cite.

## 2. SubhSandesh links
- `template-spec.md` is the only source for what templates do. Paraphrase it. Never state a price or say "free"/"costs nothing" about SubhSandesh. Never put "2026" or "2027" into a description of template content (see the spec).
- **OWNER RULE: every post links ALL THREE New Year templates in the body** (the verifier fails a post without them), so these pages gain ranking strength: https://subhsandesh.in/happy-new-year, https://subhsandesh.in/happy-new-year-premium, https://subhsandesh.in/happy-new-year-ultra. Exactly one link each, exact URLs, copied to `batchMeta.templateUrls` in that order. One further `TEMPLATE_LINKS` page is allowed only if it truly helps (2–4 internal links in total). No `/blog/` links.
- Anchor text is descriptive, describes THAT page, and varies between your posts: build it around what someone would search, e.g. for /happy-new-year "interactive New Year card with a midnight countdown", "New Year card that opens at their midnight"; for /happy-new-year-premium "New Year page with your year in photos and a voice note", "midnight invitation with lanterns for next year's plans"; for /happy-new-year-ultra "long-distance New Year page with two countdowns", "New Year surprise for someone in another time zone". Never "click here" or the bare name. Print each full template name once near its link.
- Make each link earn its place: tie it to something this post is about (the message, the photos, the countdown, the resolutions as lanterns or bingo, the letters that open later, the distance) and say one concrete thing the page does. Put them after the reader has had value, never in the first paragraph; spread them over at least two places when it reads naturally, not a three-item ad block.
- All three tiers have a "Who's it for?" choice (partner, someone special, best friend, family, anyone). **Ultra is built for someone far away** (two clocks across time zones): present it honestly as that, for a partner, friend or family member in another city or country, and say it adds nothing for someone in the same room. Business/customer and work rows: these are one-person pages: suggest them only for a personal note to one colleague or client, never a mass mailing.
- Mention SubhSandesh by name at least once and name one case where it is the wrong choice. `categorySlug` = `festive-beats`.

## 3. First-party data
- Read `content/facts.md`. **Do NOT run `npm run facts`** (it reads the live production database and breaks older posts).
- There is NO New Year usage data. Never state or imply how many New Year pages were made or opened. Use current (2026-09-24) platform-wide lines only where they truly bear on the question. Never use the archived vintage.
- `batchMeta.factsUsed` = byte-verbatim facts.md lines; the body paraphrases them accurately. If fewer than 3 facts genuinely fit, record the gate as failed (structural: no New Year usage data exists yet; closes after a database query in January 2027, once New Year 2027 pages exist). Do not force platform figures into a table beside rows they do not measure: that table item is then failed (structural).

## 4. SERP method
- Use one WebSearch (mode "standard", US index) per row, **max 2**; 200 is the cap for the whole session, shared by all writers. Record the tool you actually used, the date and the top 10. Result order is not a Google position. AOL/Yahoo pages often 403/404: read the next editorial page.
- `content/keywords/2026-12-15-new-year-2028/serps.md` has 12 SERPs measured 15 Dec 2026: reuse one if it matches your keyword and say so. Scraped-spam mirrors (calpoly, medicloud, zabbix …) are not pages to read: skip to the next real one.
- Fetch pages with `ctx_fetch_and_index` + `ctx_search`. On 403/429 read the next editorial page and say so. No browser tools.
- Any page in the top 10 is a competitor: never cite or link it. Nor any greeting-card brand, gift retailer or listicle publisher.
- Never claim what "most pages" do unless you counted: "of the five pages we read on 18 Dec 2026, …".

## 5. Sources
- `node content/batches/2026-12-18-newyear-b2/findpapers.mjs "<query>"` (Crossref + Europe PMC). Search your row's `phenomenon`, not the keyword.
- At least 2 sources truly about the subject, at least 1 peer-reviewed open access (or, for quote/language/history/calendar rows, a primary text, dictionary or official reference; say which). Fetch every source; abstract-only is stated. Max 1 generic statistic; Wikipedia 0–2 for entities.
- **Never cite:** Frontiers, SAGE, Taylor & Francis (incl. Routledge, Dove, F1000), Elsevier (incl. ScienceDirect, Cell Press), arXiv, predatory journals (IJSR, IJRASET, IJCRT, IJFMR, IJNRD, JETIR, CCSE…), competitors. Check each paper's publisher.
- **Caps in this batch:** a URL/paper in ≤2 posts; a domain or a journal in ≤3 (PLOS ONE, Scientific Reports, each MDPI and BMC title count separately). Link papers via europepmc.org, not doi.org. Exempt hosts are in `verify.config.json`. **jcheck only sees PMC/MED ids**: count journals linked via OUP, Wiley, APA, RePEc or doi by hand across siblings on disk.
- The resolution rows (writers I and J, 10 posts) will all want the same few studies (Norcross; Oscarsson et al. 2020 PLOS ONE; Strava). These caps apply: each paper ≤2 posts. Check siblings on disk before using one and spread the evidence.
- Check `content/batches/*/blogs` (Christmas and Halloween) for the paper: do not reuse a source to make the same point.
- **Every non-exempt source used in Christmas batches 1 and 2 and New Year batch 1 is banned here** (`capcheck.mjs --list` prints them). Run capcheck and jcheck before choosing sources; other writers are adding at the same time. gov.uk, usps.com, cpsc.gov, consumer.ftc.gov fill fast: use them only where the row needs an official rule.
- If a site refuses a request (400/403/429), use another source. Never pose as a search or social crawler to get in.
- Outside requests carry a generic client name only: never the project name, an email or any personal detail in a User-Agent, URL or payload.

## 6. Writing rules
- Direct answer in the first 150 words; exact keyword in H1, metaTitle (starting within the first five words) and first 100 words. Where the exact keyword is ungrammatical ("new years eve", "new year for girlfriend quotes"), small joining words, apostrophes or punctuation in the H1 are fine.
- Body **1,500–1,800 words** (whitespace split) without FAQs; 8–12 FAQs only in `article.faqs` + FAQPage, never in the markdown. One comparison table, 3–5 rows, real values. 3–6 outbound links; end-of-post Sources list is plain text.
- Every prose paragraph 2–3 sentences: no one-sentence lead-ins, no 4+ blocks. Copyable lines go in bullets/blockquotes.
- Every H2 has a specific number, date, price or named source. metaDescription 150–160 characters: count it. Count your own lists before stating a number. No "Best/Top/Ultimate" in metaTitle unless in the keyword.
- **All offered lines are original**, unless a sourced public-domain quotation (author, work, year, link to gutenberg/archive/wikisource/loc.gov that you opened). Many famous "New Year quotes" are under copyright (e.g. 20th-century authors) or misattributed: do not print them as offered lines; you may name a misattribution with its source check. Extra per-quote links beyond 6 are structural. No song lyrics under copyright, no film quotes, no "— Unknown", no unverified attribution. "Auld Lang Syne" (Burns, 1788) and Tennyson's "Ring Out, Wild Bells" (1850) are public domain: check the text at a primary edition, and do not let every quote row lean on them (max 2 rows each: check siblings).
- Language rows: English body, native lines plus pronunciation and gloss, every word checked in a dictionary; native review is owed and recorded.
- Design your table, H2s and closing section around YOUR angle. No shared "when not to" or template section wording between siblings. H2s name the topic, not a teaser.
- Write plainly: no stock phrases, no filler openings, few em dashes.

## 7. Hygiene
- Scratch files only in /private/tmp/claude-501/s/566814725640/scratchpad, named `<slug>-<purpose>.*`.
- Write `blogs/<slug>.json` as soon as a full draft exists, then refine. Build on a partial file if one exists.
- Read siblings on disk and your row's `analogs` (paths in PLAN.json; these are live Christmas posts on near topics): reuse no line, table design, H2 or research point.
- Audit honestly: checklist strings byte-verbatim (items wrap across lines), `passed`/`failed` disjoint and complete. Check the paragraph, character-count and first-100-words items by script. Do not let an emit script mark unlisted items as passed: test each one.
- Write only your `blogs/<slug>.json` and `research/<slug>.md`. No git, no edits to shared files.
- Finish with, from the repo root: `node scripts/verify-batch.mjs content/batches/2026-12-18-newyear-b2` (ignore sibling problems and missing files), and in this folder `capcheck.mjs`, `jcheck.mjs`, `ngram.mjs <slug>` (target 0 shared 8-word runs except names and quoted PD lines).

## 8. Report (under 120 words per row)
slug, words, FAQ count, SERP tool, pages read in full: N, weak pages in top 10, main gap closed, sources (domain/journal), audit failures, one-line honest assessment, any brief claim found false.

## 9. Lessons from the Christmas and New Year batches (reviewers had to fix these: get them right first time)
- **Do not force platform figures.** In New Year batch 1 most writers put facts.md lines (share of views on phones, views per page, password rate) into openings and misread them, e.g. a phone-views share used as if it measured Instagram, "reopened 11.1 times". Reviewers removed nearly all of them. For this batch the EXPECTED outcome is factsUsed under 3 and the facts gate failed (structural). Use a fact only if it measures exactly what the sentence says.
- Batch 1 reviewers found misread studies (a percentage reversed, a survey ranking read backwards, a source credited with a rule it does not state). Quote numbers exactly as the source gives them, with the base.
- Helpline and official links: open the final URL (redirects can land on a banned page) and check the number appears on it.
- Read all five competitor pages in full; report "pages read in full: N" honestly, and make every "none of the pages we read" claim match the research file.
- `factsUsed` under 3 is acceptable and recorded as failed; never pad with platform figures.
- Count every list by script before printing a number. Compute every weekday and date (e.g. "second Friday of January 2028"). Editorial estimates of time, cost or age are labelled as ours; suggestions are labelled as our suggestions, not research.
- Abstract-only papers: claim only what the abstract says; state sample size and who was studied (country, students, etc.). Do not turn "a review reports" into a direct finding.
- Describe templates only from template-spec.md (Christmas posts got the Ultra photo count wrong twice).
- Check the author of a paper for retractions or data-integrity findings before citing.
- Platform limits (Instagram caption length, hashtags, WhatsApp broadcast size), postal dates and legal rules: verify at the operator's or regulator's page, date-stamp the check, and list it for an autumn 2027 recheck.
