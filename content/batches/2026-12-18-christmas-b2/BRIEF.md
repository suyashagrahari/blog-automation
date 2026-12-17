# BRIEF — 2026-12-18-christmas-b2 (BINDING) — Christmas 2027, batch 2 (50 posts)

Overrides the skill and your prompt where they conflict. Your rows are in `PLAN.json` (`keyword`, `secondaries`, `slug`, `angle`, `phenomenon`, `templateUrls`, `analogs`, `siblings`, `ownUrl`). Run Phases 0–7 of `.claude/skills/blog-optimisation/SKILL.md` per row. Phase 8 runs later. Do not spawn agents.

## A. Owner goal (most important)
The best page for the keyword on Google and in AI answers. For every row: find the pages that rank, READ the top 5 in full, record for each its main points, structure, answer position, formats, length, **why it ranks** and **what it misses**. Your post must hold everything they do well AND close every gap. Put a page-by-page comparison table plus a "what we add" list in `research/<slug>.md` and the summary in `batchMeta.serp`.
- The PLAN angle is a hypothesis written before reading the SERP. If the top pages show a different intent, follow the intent, keep the row distinct from siblings, and say what you changed.
- On list keywords the reader came for usable lines: give a generous, well-sorted set of original lines first, method and research second. Research supports the post; it never crowds out what the searcher wants.
- Treat this brief's factual claims as unverified. Verify what you print; report anything false.

## 1. Facts and audience
- Christmas Day 2027 = **Saturday 25 December 2027**; today is 18 December 2026. Nothing published now ranks this season: write for 2027 and evergreen. Year in the title only if the keyword has it.
- Audience: **US first, UK second**, then CA/AU/IE. $ first; £ where useful. Any price is a labelled estimate "(EST, Dec 2026)". Use plain spelling that reads naturally in the US.
- `christmas-2027-day-week` (batch 1) owns the date and `christmas-2027-federal-holiday` the days off. Other rows give it in one line at most.
- Be inclusive of readers who do not celebrate, are alone or grieving, without lecturing. Family-safe throughout.
- Grief row: cite helplines only after verifying them at the operator's page. Children's rows: safety and privacy claims need an official source.

## 2. SubhSandesh links
- `template-spec.md` is the only source for what templates do. Paraphrase it. Never state a price or say "free"/"costs nothing" about SubhSandesh.
- **OWNER RULE: every post links ALL THREE templates in the body** (the verifier fails a post without them), so these pages gain ranking strength: https://subhsandesh.in/christmas, https://subhsandesh.in/christmas-premium, https://subhsandesh.in/christmas-ultra. Exactly one link each, exact URLs, copied to `batchMeta.templateUrls` in that order. One further `TEMPLATE_LINKS` page is allowed only if it helps (2–4 internal links in total). No `/blog/` links.
- Anchor text is descriptive, describes THAT page, and varies between your posts: build it around what someone would search, e.g. for /christmas "interactive Christmas card", "playable Christmas card with photos and music"; for /christmas-premium "Christmas surprise website", "Christmas House page with photo baubles"; for /christmas-ultra "Christmas website for your partner", "online advent page for your girlfriend". Never "click here" or the bare name. Print each full template name once near its link.
- Make each link earn its place: tie it to something this post is about (the letter, the photos, the countdown, the video call) and say one concrete thing the page does. Put them after the reader has had value, never in the first paragraph; spread over at least two places when it reads naturally, not a three-item ad block.
- Ultra is written for a partner: in friends, family, kids, work and card rows say so honestly ("for a husband, wife or partner") instead of suggesting it for the wrong person. Grief row: keep all three to one quiet, plainly optional passage near the end.
- Mention SubhSandesh by name at least once and name one case where it is the wrong choice. `categorySlug` = `festive-beats`.

## 3. First-party data
- Read `content/facts.md`. **Do NOT run `npm run facts`** (it reads the live production database and breaks older posts).
- There is NO Christmas usage data. Never state or imply how many Christmas pages were made or opened. Use current (2026-09-24) platform-wide lines only where they truly bear on the question. Raksha Bandhan lead-time lines (n = 89) may be used only with both disclosures printed (different festival, small sample). Never use the archived vintage.
- `batchMeta.factsUsed` = byte-verbatim facts.md lines; the body paraphrases them accurately. If fewer than 3 facts genuinely fit, record the gate as failed. Do not force platform figures into a table beside rows they do not measure: that table item is then failed (structural).

## 4. SERP method
- Use one WebSearch (mode "standard", US index) per row, **max 2**; 200 is the cap for the whole session. Record the tool you actually used, the date and the top 10. Result order is not a Google position. AOL/Yahoo pages often 403/404: read the next editorial page.
- Fetch pages with `ctx_fetch_and_index` + `ctx_search`. On 403/429 read the next editorial page and say so. No browser tools.
- Any page in the top 10 is a competitor: never cite or link it. Nor any greeting-card brand, gift retailer or listicle publisher.
- Never claim what "most pages" do unless you counted: "of the five pages we read on 18 Dec 2026, …".

## 5. Sources
- `node content/batches/2026-12-18-christmas-b2/findpapers.mjs "<query>"` (Crossref + Europe PMC). Search your row's `phenomenon`, not the keyword.
- At least 2 sources truly about the subject, at least 1 peer-reviewed open access (or, for quote/language/history/calendar rows, a primary text, dictionary or official reference; say which). Fetch every source; abstract-only is stated. Max 1 generic statistic; Wikipedia 0–2 for entities.
- **Never cite:** Frontiers, SAGE, Taylor & Francis (incl. Routledge, Dove, F1000), Elsevier (incl. ScienceDirect, Cell Press), arXiv, predatory journals (IJSR, IJRASET, IJCRT, IJFMR, IJNRD, JETIR, CCSE…), competitors. Check each paper's publisher.
- **Caps in this batch:** a URL/paper in ≤2 posts; a domain or a journal in ≤3 (PLOS ONE, Scientific Reports, each MDPI and BMC title count separately). Link papers via europepmc.org, not doi.org. Exempt hosts are in `verify.config.json`.
- Check `content/batches/*halloween*/blogs` for the paper: do not reuse a source to make the same point.
- **Every non-exempt source used in Christmas batch 1 is banned here** (`capcheck.mjs --list` prints them). Run capcheck and jcheck before choosing sources; other writers are adding at the same time. gov.uk, usps.com, consumer.ftc.gov fill fast: use them only where the row needs an official rule.
- If a site refuses a request (400/403/429), use another source. Never pose as a search or social crawler to get in.
- Outside requests carry a generic client name only: never the project name, an email or any personal detail in a User-Agent, URL or payload.

## 6. Writing rules
- Direct answer in the first 150 words; exact keyword in H1, metaTitle (starting within the first five words) and first 100 words. Where the exact keyword is ungrammatical, small joining words or punctuation in the H1 are fine.
- Body **1,500–1,800 words** (whitespace split) without FAQs; 8–12 FAQs only in `article.faqs` + FAQPage, never in the markdown. One comparison table, 3–5 rows, real values. 3–6 outbound links; end-of-post Sources list is plain text.
- Every prose paragraph 2–3 sentences: no one-sentence lead-ins, no 4+ blocks. Copyable lines go in bullets/blockquotes.
- Every H2 has a specific number, date, price or named source. metaDescription 150–160 characters: count it. Count your own lists before stating a number. No "Best/Top/Ultimate" in metaTitle unless in the keyword.
- **All offered lines are original**, unless a sourced public-domain quotation (author, work, year, link to gutenberg/archive/wikisource/loc.gov that you opened). Extra per-quote links beyond 6 are structural. Common jokes and puns are folk material: write fresh ones, and never lift a competitor's list. No song lyrics under copyright, no film quotes, no "— Unknown", no unverified attribution.
- Language rows: English body, native lines plus pronunciation and gloss, every word checked in a dictionary; native review is owed and recorded.
- Design your table, H2s and closing section around YOUR angle. No shared "when not to" or template-tier section wording between siblings. H2s name the topic, not a teaser.
- Write plainly: no stock phrases, no filler openings, few em dashes.

## 7. Hygiene
- Scratch files only in /private/tmp/claude-501/s/566814725640/scratchpad, named `<slug>-<purpose>.*`.
- Write `blogs/<slug>.json` as soon as a full draft exists, then refine. Build on a partial file if one exists.
- Read siblings on disk and your row's `analogs` (paths in PLAN.json; "christmas-b1" ones are live siblings on near topics): reuse no line, table design, H2 or research point.
- Audit honestly: checklist strings byte-verbatim (items wrap across lines), `passed`/`failed` disjoint and complete. Check the paragraph, character-count and first-100-words items by script.
- Write only your `blogs/<slug>.json` and `research/<slug>.md`. No git, no edits to shared files.
- Finish with, from the repo root: `node scripts/verify-batch.mjs content/batches/2026-12-18-christmas-b2` (ignore sibling problems and missing files), and in this folder `capcheck.mjs`, `jcheck.mjs`, `ngram.mjs <slug>` (target 0 shared 8-word runs except names and quoted PD lines).

## 8. Report (under 120 words per row)
slug, words, FAQ count, SERP tool, weak pages in top 10, main gap closed, sources (domain/journal), audit failures, one-line honest assessment, any brief claim found false.

## 9. Lessons from batch 1 (remediators had to fix these: get them right first time)
- Read all five competitor pages in full. In your report give "pages read in full: N" per row, honestly.
- Do not auto-pass audit items by script. `factsUsed` under 3 is acceptable and recorded as failed; never pad with platform figures.
- Count every list by script before printing a number. Compute every weekday. Editorial estimates of time, cost or age are labelled as ours.
- A row with `ownUrl` has an older live post on the same topic: read it, make yours clearly different and better, and note in the research file whether the owner should merge or redirect.
- Content about Santa on pages children may read must not give Santa away.
- Platform limits, postal rules and helplines: verify at the operator's page, date-stamp the check, and list it for an autumn 2027 recheck.
