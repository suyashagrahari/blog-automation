#!/usr/bin/env node
// ─────────────────────────────────────────────────────────────────────────────
// Batch verifier — the orchestrator's Phase 7 gate.
//
//   node scripts/verify-batch.mjs content/batches/<id>
//
// Checks the things that have actually gone wrong in past batches, in the way
// they actually went wrong:
//
//   · word band measured by PLAIN WHITESPACE SPLIT (`wordCount()` in
//     app/lib/batches.ts strips markdown and reads 20-40 words HIGHER — trusting
//     it once nearly cost three posts real content)
//   · FAQ count, and FAQs present ONLY in article.faqs / FAQPage JSON-LD
//   · FAQ vs body-heading duplication on MEANING (token overlap), not on exact
//     string match — an exact check missed three of these in one wave, where a
//     heading differed from its FAQ by two words and read as the same question
//   · audit: |passed| + |failed| == 50, passed ∩ failed == ∅, and every item
//     string byte-verbatim against publish-checklist.md after collapsing
//     internal whitespace to single spaces (three strings in one wave kept raw
//     newlines from the source file)
//   · source caps counting DISTINCT POSTS, not URL occurrences, and counting
//     EVERY outbound URL in the body — not just the ones registered in
//     batchMeta.sources. A past check missed an unregistered wikipedia link that
//     put that domain in a 4th post.
//   · reuse against USED-SOURCES.md
//   · factsUsed quoted verbatim against content/facts.md
//   · internal links resolve to TEMPLATE_LINKS, and no link to a known-dead slug
//   · pricing claims, because facts.md ships an EMPTY Pricing block
// ─────────────────────────────────────────────────────────────────────────────

import { readFileSync, readdirSync, existsSync } from "node:fs";
import path from "node:path";

const dir = process.argv[2];
if (!dir) { console.error("usage: verify-batch.mjs content/batches/<id>"); process.exit(2); }

const ROOT = process.cwd();
const problems = [];
const notes = [];
const P = (slug, msg) => problems.push(`${slug}: ${msg}`);
const N = (slug, msg) => notes.push(`${slug}: ${msg}`);

// ── the checklist, byte-verbatim ─────────────────────────────────────────────
const collapse = (s) => String(s).replace(/\s+/g, " ").trim();
const checklistPath = ".claude/skills/blog-optimisation/references/publish-checklist.md";
const checklistRaw = readFileSync(path.join(ROOT, checklistPath), "utf8");
// Checklist items WRAP across lines in the source file, indented under the
// "- [ ]" marker. Parsing line-by-line truncates them and then reports a
// correctly-quoted audit string as "not byte-verbatim" — so accumulate each item
// until the next marker, blank line, or heading, then collapse its whitespace.
const CHECK = [];
{
  let cur = null;
  for (const line of checklistRaw.split("\n")) {
    const start = line.match(/^\s*[-*]\s*\[\s*\]\s*(.*)$/);
    if (start) { if (cur !== null) CHECK.push(collapse(cur)); cur = start[1]; continue; }
    if (cur === null) continue;
    if (/^\s*$/.test(line) || /^\s*#/.test(line) || /^\s*[-*]\s/.test(line)) { CHECK.push(collapse(cur)); cur = null; continue; }
    if (/^\s{2,}\S/.test(line)) { cur += " " + line.trim(); continue; }
    CHECK.push(collapse(cur)); cur = null;
  }
  if (cur !== null) CHECK.push(collapse(cur));
}
const CHECKSET = new Set(CHECK);
if (CHECK.length !== 50) N("batch", `publish-checklist.md parsed ${CHECK.length} items, expected 50`);

// ── facts ───────────────────────────────────────────────────────────────────
// FACTS SNAPSHOT — a batch may pin the facts it was written against by saving a copy at
// <batchdir>/facts-snapshot.md. `npm run facts` rewrites content/facts.md in place with
// today's numbers, which silently invalidates the byte-verbatim factsUsed check for every
// batch already written: on 2026-09-24 a single regeneration turned three previously clean
// propose batches into 486 failures, none of which was a real defect — the posts were
// accurate when written. A pinned snapshot keeps a batch auditable against the data it
// actually used. Falls back to the live file when no snapshot exists.
const snapPath = path.join(dir, "facts-snapshot.md");
const factsPath = existsSync(snapPath) ? snapPath : path.join(ROOT, "content/facts.md");
const factsRaw = readFileSync(factsPath, "utf8");
const FACTS = new Set(
  [...factsRaw.matchAll(/^-\s+(.+?)\s*$/gm)].map((m) => collapse(m[1])).filter((s) => s.length > 15)
);

// ── template links ──────────────────────────────────────────────────────────
const promptRaw = readFileSync(path.join(ROOT, "app/lib/prompt.ts"), "utf8");
// NOTE: slice to the array's own closing "];", not to the next "// ─" — there is a
// banner comment INSIDE the array (the 2026-09-02 additions) and cutting there
// silently drops 20 valid templates, which reads as "link not in TEMPLATE_LINKS".
const linkStart = promptRaw.indexOf("export const TEMPLATE_LINKS");
const linkBlock = promptRaw.slice(linkStart, promptRaw.indexOf("\n];", linkStart));
const TEMPLATES = new Set(
  [...linkBlock.matchAll(/\$\{SITE_ROOT\}(\/[a-z0-9-]*)/g)].map((m) => "https://subhsandesh.in" + m[1])
);
// slugs removed on 2026-09-02 for being 307 redirects
// SubhSandesh's OWN channels. The source caps exist to stop one third-party
// publisher carrying a batch ("nine posts citing the same PIB release"); a link
// to our own YouTube walkthrough or Instagram profile is not a research source
// any more than a link to subhsandesh.in is, and the loop below already skips
// that host for exactly this reason.
//
// Added 2026-09-10. The 2026-09-09-ganesh-10c batch reported 4 CAP problems that
// were all this one issue: the user asked for the Ganesh guide's video and
// profile links in every Ganesh post, which is a deliberate first-party
// cross-link, and the URL cap of 2 posts then fired on posts 3..n. Matching on
// the exact URL/handle rather than the bare host keeps the cap live for genuine
// youtube.com and instagram.com citations, which a post may still over-reuse.
const FIRST_PARTY = [
  "youtube.com/watch?v=mpWiv5T59QY",   // the Ganesh Chaturthi page walkthrough
  "youtube.com/@subhsandesh",
  "instagram.com/subhsandesh_official",
];
const isFirstParty = (u) => FIRST_PARTY.some((f) => u.includes(f));

const DEAD = ["/birthday-bestfriend", "/birthday-friend", "/birthday-parents", "/anniversary-gf",
  "/anniversary-parents", "/valentine-gf", "/valentine-bestfriend", "/missyou-bestfriend",
  "/sorry-gf", "/sorry-friend"];

// ── already-spent sources ───────────────────────────────────────────────────
// ── per-batch link policy ───────────────────────────────────────────────────
// Defaults reproduce the bouquet-wave rules so those batches verify unchanged.
const cfgPath = path.join(dir, "verify.config.json");
const CFG = existsSync(cfgPath)
  ? JSON.parse(readFileSync(cfgPath, "utf8"))
  : { mandatoryLinks: ["/bouquet-gf"], oneOfLinks: ["/love-gf", "/darling"] };
const CAP_EXEMPT = Array.isArray(CFG.capExemptDomains) ? CFG.capExemptDomains : [];

const usedPath = path.join(dir, "USED-SOURCES.md");
const SPENT = new Set();
if (existsSync(usedPath)) {
  const raw = readFileSync(usedPath, "utf8");
  // Read ONLY the closed section. The ledger also lists every URL used exactly
  // once ("one slot left each") — those are LEGAL, since the cap is 2 posts per
  // URL. Scanning the whole file marked 720 usable papers as spent and produced
  // three false positives on the first batch that hit it.
  const startRe = /^##.*(spent URLs|already used twice|closed)/im;
  const start = raw.search(startRe);
  let block = raw;
  if (start >= 0) {
    const after = raw.slice(start + 3);
    const nextHeading = after.search(/^## /m);
    block = nextHeading >= 0 ? after.slice(0, nextHeading) : after;
  }
  for (const m of block.matchAll(/^- (https?:\/\/[^\s(]+)/gm)) SPENT.add(m[1]);
}

// ── pricing language ────────────────────────────────────────────────────────
// Two tiers, because context decides and a blunt pattern is useless here. On a
// test run a blunt version flagged four posts and ALL FOUR were false positives:
// two were writers explicitly declining to state a price ("the site publishes no
// pricing data and this post will not invent any"), one was horticultural yield
// ("3.4 flowers per plant per month"), one was scheduling.
//
// HARD: an affirmative claim about what SubhSandesh costs. There is no innocent
// reading of these, so they fail.
const PRICE_HARD = /\b(free of charge|for free|totally free|completely free|absolutely free|100% free|no cost to (you|create)|zero cost|costs? you nothing|no delivery (charge|fee)|free (tier|plan|forever)|paid (tier|plan))\b/i;
// SOFT: might be a price claim, might be the post correctly refusing to make one,
// might be about a florist's prices or a yield figure. Reported for hand judgement.
const PRICE_SOFT = /(₹\s?\d|\brs\.?\s?\d|costs? nothing|subscription|\bpricing\b)/i;

const blogsDir = path.join(dir, "blogs");
const files = readdirSync(blogsDir).filter((f) => f.endsWith(".json")).sort();

// URL/domain -> set of slugs (post-counting, per the cap rule)
const urlPosts = new Map(), domainPosts = new Map();
const rows = [];

const tokens = (s) => new Set(String(s).toLowerCase().replace(/[^a-z0-9\s]/g, " ").split(/\s+/).filter((w) => w.length > 2));
// Jaccard, NOT intersection/min(): min() inflates any pair where one question is
// short, and flagged two genuinely different questions at 0.80 on a test run.
const overlap = (a, b) => { const i = [...a].filter((x) => b.has(x)).length; return i / (a.size + b.size - i) || 0; };

for (const f of files) {
  const slug = f.replace(/\.json$/, "");
  const j = JSON.parse(readFileSync(path.join(blogsDir, f), "utf8"));
  const a = j.article || j;
  const md = a.contentMarkdown || "";

  // ── words: plain whitespace split, FAQs excluded (they live in article.faqs) ─
  //
  // FIXED 2026-09-28: a plain whitespace split is unsatisfiable for a script with no
  // inter-word spaces. The batch's first Japanese body — 4,450 kana/kanji, roughly 1,780
  // English words of content — counted as 195 and could never reach 1,500 without
  // wakachi-gaki, which is not adult Japanese prose. No sibling had surfaced it because
  // no sibling was CJK. Latin-script behaviour below is bit-identical to before; the
  // branch only fires when the body is genuinely CJK.
  const cjkChars = (md.match(/[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uac00-\ud7af]/g) || []).length;
  const nonSpace = (md.replace(/\s+/g, "") || "").length;
  const isCJK = nonSpace > 0 && cjkChars / nonSpace > 0.2;
  let words, band;
  if (isCJK) {
    // Intl.Segmenter("ja", {granularity:"word"}) yields word-like segments (roughly
    // morphemes).
    //
    // BE HONEST ABOUT WHAT THIS BAND IS. It is calibrated on ONE document — the first
    // CJK body in this corpus, 3,089 word-like segments, whose content the writing agent
    // assessed at roughly 1,780 English-word equivalent (4,450 kana/kanji). That gives
    // ~1.74 segments per English word, and the band below is 1500-1800 scaled by it. The
    // calibrating document therefore sits inside the band BY CONSTRUCTION, which is
    // circular: this is a placeholder that makes the check meaningful instead of
    // unsatisfiable, NOT a validated equivalence. Re-derive it from several documents
    // before treating a near-edge CJK result as a real pass or fail.
    const seg = new Intl.Segmenter("ja", { granularity: "word" });
    words = [...seg.segment(md)].filter((s) => s.isWordLike).length;
    band = [2600, 3120];
  } else {
    words = md.split(/\s+/).filter(Boolean).length;
    band = [1500, 1800];
  }
  if (words < band[0] || words > band[1])
    P(slug, `word count ${words} outside ${band[0]}-${band[1]} (${isCJK ? "CJK word-like segments, Intl.Segmenter" : "plain split"})`);

  // ── FAQs ──────────────────────────────────────────────────────────────────
  const faqs = a.faqs || [];
  if (faqs.length < 8 || faqs.length > 12) P(slug, `${faqs.length} FAQs, need 8-12`);
  if (/^#{1,4}\s*(faq|frequently asked)/im.test(md)) P(slug, "FAQ section present in contentMarkdown — must live only in article.faqs");

  // ── FAQ vs heading, on meaning ────────────────────────────────────────────
  const headings = [...md.matchAll(/^#{1,4}\s+(.+?)\s*$/gm)].map((m) => m[1]);
  for (const q of faqs) {
    const qt = tokens(q.question || q.q || "");
    if (!qt.size) continue;
    for (const h of headings) {
      const o = overlap(qt, tokens(h));
      if (o >= 0.8) P(slug, `FAQ ~ heading ${o.toFixed(2)}: "${q.question || q.q}" vs "${h}"`);
      else if (o >= 0.6) N(slug, `FAQ~heading ${o.toFixed(2)} — judge by hand: "${q.question || q.q}" vs "${h}"`);
    }
  }

  // ── audit ─────────────────────────────────────────────────────────────────
  // the contract calls this batchMeta.auditReport; accept the older names too
  const audit = j.batchMeta?.auditReport || j.auditReport || j.audit || j.batchMeta?.audit || {};
  // entries are strings, or objects carrying the item plus a reason
  const itemOf = (x) => collapse(typeof x === "string" ? x : (x?.item ?? x?.name ?? x?.check ?? x?.text ?? JSON.stringify(x)));
  const passed = (audit.passed || []).map(itemOf);
  const failed = (audit.failed || []).map(itemOf);
  if (passed.length + failed.length !== 50) P(slug, `audit has ${passed.length}+${failed.length}=${passed.length + failed.length} items, need 50`);
  const inter = passed.filter((x) => failed.includes(x));
  if (inter.length) P(slug, `passed ∩ failed non-empty (${inter.length}): ${inter[0]}`);
  if (CHECK.length === 50) {
    for (const item of [...passed, ...failed]) if (!CHECKSET.has(item)) P(slug, `audit item not byte-verbatim in publish-checklist.md: "${item.slice(0, 70)}"`);
    const seen = new Set([...passed, ...failed]);
    const missing = CHECK.filter((c) => !seen.has(c));
    if (missing.length) P(slug, `${missing.length} checklist items absent from the audit, e.g. "${missing[0].slice(0, 60)}"`);
  }

  // ── facts verbatim ────────────────────────────────────────────────────────
  const factsUsed = (j.batchMeta?.factsUsed || j.factsUsed || a.factsUsed || []).map(collapse);
  if (factsUsed.length < 3) P(slug, `factsUsed has ${factsUsed.length}, need >= 3`);
  for (const fu of factsUsed) if (!FACTS.has(fu)) P(slug, `factsUsed not verbatim in facts.md: "${fu.slice(0, 70)}"`);

  // ── links ─────────────────────────────────────────────────────────────────
  // Scope this to what actually ships: the article plus the chosen templateUrls.
  // Scanning the whole record sweeps in batchMeta.honestAssessment and .notes,
  // which are review prose that never reaches Strapi — a mention of a dead slug
  // there is a comment about it, not a link to it.
  const shipped = JSON.stringify([a, j.batchMeta?.templateUrls || []]);
  const internal = [...new Set([...shipped.matchAll(/https:\/\/subhsandesh\.in(\/[a-z0-9-]*)/g)].map((m) => m[1]))]
    .filter((p) => !p.startsWith("/blog"))
    .concat((j.batchMeta?.templateUrls || []).map((t) => (t.startsWith("http") ? new URL(t).pathname : t)))
    .filter((p, i, arr) => arr.indexOf(p) === i);
  // Count BOTH absolute and relative markdown links. Writers legitimately use
  // `[anchor](/love-gf)`, which the absolute-only pattern could not see — it
  // reported "0 internal links" on two posts that each carried three correct ones.
  const bodyInternal = [...new Set([
    ...[...md.matchAll(/https:\/\/subhsandesh\.in(\/[a-z0-9-]*)/g)].map((m) => m[1]),
    ...[...md.matchAll(/\]\((\/[a-z0-9-]+)\)/g)].map((m) => m[1]),
  ])].filter((p) => !p.startsWith("/blog"));
  // The mandatory-link set is per batch, not global: the bouquet waves required
  // /bouquet-gf, the gift-bf batch deliberately excludes it. Declare it in
  // <batchdir>/verify.config.json as {"mandatoryLinks":[...],"oneOfLinks":[...]}.
  for (const need of CFG.mandatoryLinks || []) {
    if (!bodyInternal.includes(need)) P(slug, `mandatory ${need} link missing from body`);
  }
  if ((CFG.oneOfLinks || []).length && !CFG.oneOfLinks.some((l) => bodyInternal.includes(l))) {
    P(slug, `needs at least one of ${CFG.oneOfLinks.join(" or ")} in body`);
  }
  // Owner rule (2026-12-02): a Valentine Week post that links all eight day
  // templates (Rose → Valentine's) may carry up to 10 body links — the eight days,
  // the ✦ Premium mention and one other. Every other post stays at 2–4.
  const WEEK_DAYS = ["rose", "propose", "chocolate", "teddy", "promise", "hug", "kiss", "valentines"].map((d) => `/happy-${d}-day`);
  const linksWholeWeek = WEEK_DAYS.every((d) => bodyInternal.includes(d));
  // Owner rule (2026-12-26): topic batches that must link every template of their
  // topic (e.g. all birthday tiers + both bouquets) declare their own cap in
  // verify.config.json as {"maxLinks": N}. Default stays 4.
  const maxLinks = linksWholeWeek ? 10 : (Number(CFG.maxLinks) || 4);
  if (bodyInternal.length < 2 || bodyInternal.length > maxLinks) P(slug, `${bodyInternal.length} internal links in body, need 2-${maxLinks}: ${bodyInternal.join(" ")}`);
  for (const p of internal) {
    if (DEAD.includes(p)) P(slug, `links REMOVED redirect slug ${p}`);
    else if (!TEMPLATES.has("https://subhsandesh.in" + p)) P(slug, `link not in TEMPLATE_LINKS: ${p}`);
  }

  // ── outbound sources: every URL in the whole record, post-counted ──────────
  // Count registered sources PLUS every outbound URL in the body — a past check
  // looked only at batchMeta.sources and missed an unregistered body link that
  // put its domain in a 4th post.
  //
  // But do NOT scan structuredData: its `sameAs`/`@id` entity references point at
  // Wikipedia and Wikidata for disambiguation, are not citations, and counting
  // them reports en.wikipedia.org as breaching the cap in every post at once.
  // publish-checklist.md carves out ONE exemption from both the cap and the
  // spent-URL rule: "the date/festival reference (e.g. a panchang for the
  // festival date and muhurat). Every post in a festival batch may verify the
  // same date — that is a fact-check, not a citation, and it has no cap."
  // Writers mark these in the source entry; honour the marker.
  const rawSources = j.batchMeta?.sources || j.sources || [];
  const dateRefs = new Set(
    rawSources.filter((s) => typeof s !== "string" && /date\s*\/\s*festival reference/i.test(JSON.stringify(s)))
      .map((s) => s.url).filter(Boolean)
  );
  if (dateRefs.size) N(slug, `${dateRefs.size} source(s) claim the date/festival-reference exemption: ${[...dateRefs].join(", ")}`);
  const srcUrls = rawSources.map((s) => (typeof s === "string" ? s : s.url)).filter(Boolean);
  const out = new Set();
  for (const text of [md, srcUrls.join(" ")]) {
    for (const m of String(text).matchAll(/https?:\/\/[^"\\)\s>\]]+/g)) {
      let u = m[0].replace(/[.,;:)\]]+$/, "");
      if (u.includes("subhsandesh.in") || u.includes("schema.org")) continue;
      if (isFirstParty(u)) continue;  // our own channels — see FIRST_PARTY above
      out.add(u);
    }
  }
  for (const u of out) {
    if (dateRefs.has(u)) continue; // exempt from the spent-URL rule AND the caps
    // REFERENCE INSTRUMENTS — verify.config.json {"capExemptDomains":[...]}, default none.
    // The domain cap exists to stop one PUBLISHER carrying a batch's research ("nine posts
    // citing the same press release"). A dictionary, grammar, treebank, corpus or standards
    // document cited as the INSTRUMENT a line was verified against is not research
    // concentration — it is the method, and there is usually exactly one correct source for
    // it. On the 2026-09-24 propose batch six language posts each linked the same DSAL
    // dictionary while verifying their own script, which the cap read as concentration that
    // did not exist. Same reasoning as the doi.org resolver carve-out below.
    if (CAP_EXEMPT.length) {
      let eh = ""; try { eh = new URL(u).hostname.replace(/^www\./, ""); } catch {}
      if (eh && CAP_EXEMPT.includes(eh)) continue;
    }
    if (SPENT.has(u)) P(slug, `re-cites an already-spent URL: ${u}`);
    if (!urlPosts.has(u)) urlPosts.set(u, new Set());
    urlPosts.get(u).add(slug);
    let h = ""; try { h = new URL(u).hostname.replace(/^www\./, ""); } catch { continue; }
    // doi.org is a RESOLVER, not a publisher. The domain cap exists to stop one
    // publisher carrying the batch ("nine posts citing the same PIB release");
    // ten DOIs behind doi.org resolve to ten different publishers, so counting
    // the resolver host reports a concentration that does not exist. Verified on
    // the 2026-09-09 ganesh batch: 10 DOIs → springer, nature, mdpi, tandfonline,
    // degruyter, elsevier, emerald, redfame — all distinct. The URL cap still
    // applies to each DOI individually, which is the real anti-reuse rule.
    if (h === "doi.org" || h === "dx.doi.org") continue;
    if (!domainPosts.has(h)) domainPosts.set(h, new Set());
    domainPosts.get(h).add(slug);
  }

  // ── pricing ───────────────────────────────────────────────────────────────
  // Reader-facing surfaces only. Deliberately NOT the whole record: checklist item
  // "At least one specific number, date, price or named source per H2 section" must
  // sit byte-verbatim in auditReport.passed, so every compliant post contains the
  // word "price" — grepping the JSON would flag all of them. keyTakeaways, title and
  // metaTitle added after a writer pointed out they ship to the reader too.
  const surfaces = [md, a.title, a.metaTitle, a.metaDescription, a.excerpt,
    ...(a.keyTakeaways || []),
    ...faqs.map((q) => (q.question || "") + " " + (q.answer || q.a || ""))].join("\n");
  const hard = surfaces.match(PRICE_HARD);
  if (hard) P(slug, `COST CLAIM "${hard[0]}" — facts.md Pricing block is EMPTY, no post may price the product`);
  else {
    const soft = surfaces.match(PRICE_SOFT);
    if (soft) {
      const i = surfaces.indexOf(soft[0]);
      N(slug, `price-adjacent "${soft[0]}" — read it: …${surfaces.slice(Math.max(0, i - 70), i + 60).replace(/\s+/g, " ")}…`);
    }
  }

  rows.push({ slug, words, faqs: faqs.length, passed: passed.length, failed: failed.length,
    links: bodyInternal.join(" "), cat: (j.batchMeta?.categorySlug || j.categorySlug || "?"), sources: out.size });
}

// ── caps: DISTINCT POSTS, url <= 2, domain <= 3 ─────────────────────────────
for (const [u, s] of urlPosts) if (s.size > 2) problems.push(`CAP url in ${s.size} posts (max 2): ${u} — ${[...s].join(", ")}`);
for (const [h, s] of domainPosts) if (s.size > 3) problems.push(`CAP domain in ${s.size} posts (max 3): ${h} — ${[...s].join(", ")}`);
const at3 = [...domainPosts].filter(([, s]) => s.size === 3).map(([h]) => h);

// ── manifest ────────────────────────────────────────────────────────────────
const batch = JSON.parse(readFileSync(path.join(dir, "batch.json"), "utf8"));
const onDisk = files.map((f) => f.replace(/\.json$/, "")).sort();
const declared = [...batch.blogs].sort();
if (JSON.stringify(onDisk) !== JSON.stringify(declared)) problems.push(`batch.json blogs != files on disk\n  disk: ${onDisk.join(", ")}\n  json: ${declared.join(", ")}`);
const research = existsSync(path.join(dir, "research")) ? readdirSync(path.join(dir, "research")).filter((f) => f.endsWith(".md")).length : 0;

// ── report ──────────────────────────────────────────────────────────────────
console.log(`\n${dir} — ${files.length} blogs, ${research} research briefs\n`);
console.log("slug".padEnd(38) + "words  faq  audit    cat".padEnd(34) + "links");
for (const r of rows) {
  console.log(r.slug.padEnd(38) + String(r.words).padStart(5) + String(r.faqs).padStart(5) +
    `  ${r.passed}/${r.failed}`.padEnd(9) + r.cat.padEnd(24) + r.links);
}
// ── publisher-level concentration (a NOTE, not a failure) ──────────────────
// A remediator noticed doi.org is a resolver: two posts citing doi.org/10.1002/...
// plus two citing onlinelibrary.wiley.com put FOUR posts on Wiley, while hostname
// counting saw "doi.org 2, wiley 2" and passed. The checklist says "domain", so
// this is reported rather than failed — but the rule exists so a batch does not
// read as one source pool, which is exactly what this catches.
{
  const PREFIX = { "10.1002": "Wiley", "10.1111": "Wiley", "10.1046": "Wiley", "10.1034": "Wiley",
    "10.1371": "PLOS", "10.3389": "Frontiers", "10.1038": "Springer Nature", "10.1007": "Springer",
    "10.1177": "SAGE", "10.1080": "Taylor & Francis", "10.1016": "Elsevier", "10.1098": "Royal Society",
    "10.1523": "Soc for Neuroscience", "10.3390": "MDPI", "10.1186": "BMC", "10.4103": "Wolters Kluwer",
    "10.1017": "Cambridge", "10.1108": "Emerald" };
  const HOSTPUB = { "onlinelibrary.wiley.com": "Wiley", "journals.plos.org": "PLOS",
    "frontiersin.org": "Frontiers", "nature.com": "Springer Nature", "link.springer.com": "Springer",
    "journals.sagepub.com": "SAGE", "mdpi.com": "MDPI", "emerald.com": "Emerald",
    "journals.lww.com": "Wolters Kluwer", "jneurosci.org": "Soc for Neuroscience" };
  const pubs = new Map();
  for (const [u, slugs] of urlPosts) {
    let host = ""; try { host = new URL(u).hostname.replace(/^www\./, ""); } catch { continue; }
    let name = null;
    if (host === "doi.org" || host === "dx.doi.org") {
      const m = u.match(/10\.\d{4,5}/);
      name = m ? PREFIX[m[0]] || null : null;
    } else name = HOSTPUB[host] || null;
    if (!name) continue;                                  // unattributable: never guess
    if (!pubs.has(name)) pubs.set(name, new Set());
    for (const sl of slugs) pubs.get(name).add(sl);
  }
  const over = [...pubs].filter(([, v]) => v.size > 3);
  if (over.length) {
    console.log("\nNOTE — publisher concentration above 3 posts once DOIs are resolved:");
    for (const [name, v] of over) console.log(`  ${v.size}  ${name}: ${[...v].join(", ")}`);
    console.log("  passes the checklist (it counts hostnames); flagged because the rule's intent is source diversity");
  }
}

console.log(`\ntotal audit passed: ${rows.reduce((a, r) => a + r.passed, 0)}/${rows.length * 50}`);
console.log(`outbound: ${urlPosts.size} URLs across ${domainPosts.size} domains; ${at3.length} domain(s) at the cap of 3${at3.length ? ": " + at3.join(", ") : ""}`);

if (notes.length) { console.log(`\n── ${notes.length} to judge by hand ──`); notes.forEach((n) => console.log("  ? " + n)); }
if (problems.length) { console.log(`\n── ${problems.length} PROBLEMS ──`); problems.forEach((p) => console.log("  ✗ " + p)); process.exit(1); }
console.log("\n✔ no problems");
