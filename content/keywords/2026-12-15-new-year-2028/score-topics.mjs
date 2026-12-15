// Scores topics.txt (curated: 1 line = 1 post) -> keyword-inventory.csv, batches/, PLAN.json.
// Shared by the Christmas 2027 and New Year 2028 runs (2026-12-15): node score-topics.mjs <runDir> <christmas|newyear>
// Demand = live Google autocomplete prefix_hits (client=firefox), US full + UK partial (CA/AU/IE/DE 403'd).
// Weak counts = serps.md archetypes (WebSearch, US-served, measured 2026-12-15). Bands / CTR / win-prob are
// the verbatim gates.md tables (same as the Halloween-global scorer, so runs stay comparable).
import { readFileSync, writeFileSync, existsSync, mkdirSync } from "node:fs";
import path from "node:path";

const [runDir, kind] = process.argv.slice(2);
const R = (p) => path.join(runDir, p);
const MID = { 5: 20000, 4: 6500, 3: 2000, 2: 650, 1: 150 };
const WINP = (w) => (w >= 5 ? 0.6 : w >= 3 ? 0.4 : w >= 1 ? 0.15 : 0);
const WINSC = (w) => (w >= 5 ? 5 : w >= 3 ? 4 : w >= 1 ? 2 : 1);
const BAND = { 5: "10,000+/mo", 4: "3,000-10,000/mo", 3: "1,000-3,000/mo", 2: "300-1,000/mo", 1: "under 300/mo" };
const minus = (iso, d) => { const x = new Date(iso + "T00:00:00Z"); x.setUTCDate(x.getUTCDate() - d); return x.toISOString().slice(0, 10); };
const ttr = (w) => (w >= 5 ? 56 : w >= 3 ? 84 : 182);

const CFG = {
  christmas: { event: "2027-12-25", peak: "2027-12-01..2027-12-25", head: "christmas", tpl: "/christmas, /christmas-premium, /christmas-ultra",
    own: { "what christmas gift for boyfriend": "https://subhsandesh.in/blog/gift-ideas-for-boyfriend-christmas", "what christmas gift for girlfriend": "https://subhsandesh.in/blog/christmas-gift-for-girlfriend" } },
  newyear: { event: "2028-01-01", peak: "2027-12-26..2028-01-01", head: "new year", tpl: "/happy-new-year, /happy-new-year-premium, /happy-new-year-ultra",
    own: { "new year gift for girlfriend": "https://subhsandesh.in/blog/new-year-gift-for-girlfriend" } },
}[kind];

// theme -> [weak, intentFit, pageType, evidence note]. MEASURED = a serps.md row backs it; else archetype-inferred.
const T = kind === "christmas" ? {
  romance: [6, 5, "blog listicle", "MEASURED C1: boyfriend messages 6 weak (swifdoo, gauthmath, zazzle, spam)"],
  paragraph: [5, 5, "blog listicle", "MEASURED C11: long-paragraph SERP 5 weak — no page gives long paragraphs"],
  crush: [6, 5, "blog listicle", "inferred from C1/N10 romance archetype"],
  ldr: [6, 5, "blog listicle", "MEASURED C4: long-distance 6 weak (stale 2020–22 pages)"],
  first: [6, 5, "blog listicle", "MEASURED C9: first Christmas together 6 weak (jewellers, issuu, zazzle)"],
  date: [3, 4, "blog listicle", "MEASURED C5: date ideas head 3 weak (marriage.com, aol, apartment therapy)"],
  "date-niche": [4, 4, "blog listicle", "inferred: date-idea variants softer than the C5 head"],
  family: [3, 3, "blog listicle", "MEASURED C6: family wishes 3 weak (hallmark, adobe, calm)"],
  "family-niche": [5, 4, "blog listicle", "inferred: audience-specific wishes, few dedicated pages"],
  work: [4, 3, "blog listicle", "MEASURED C8: coworker card 4 weak (bestbuy, mixbook, alibaba)"],
  card: [2, 3, "blog listicle", "MEASURED C2: card-message head 2 weak (hallmark/paperless post/minted)"],
  "card-niche": [4, 3, "blog listicle", "inferred: card-message variants"],
  quotes: [3, 3, "blog listicle", "inferred from C7 head archetype (3 weak)"],
  "quotes-niche": [5, 3, "blog listicle", "inferred: niche quote use (letter board, Dickens text)"],
  grief: [5, 4, "blog listicle", "inferred: sensitive niche, few careful pages"],
  year: [5, 4, "blog listicle", "inferred from N7: year-tagged wishes refresh yearly (7 weak for 2027)"],
  captions: [1, 3, "blog listicle", "MEASURED C3: captions head 1 weak (adobe ×5, theknot, aol)"],
  "captions-niche": [3, 3, "blog listicle", "inferred: caption variants"],
  puns: [3, 3, "blog listicle", "MEASURED C7: puns 3 weak (scotsman 2020, ranker, beehiiv)"],
  jokes: [3, 2, "blog listicle", "inferred from C7"],
  games: [4, 2, "blog listicle", "inferred: games lists (parenting/party blogs)"],
  activities: [4, 3, "blog listicle", "inferred: activities lists"],
  traditions: [2, 2, "explainer", "MEASURED C10: traditions head 2 weak (history.com, time, ebsco)"],
  "niche-traditions": [4, 3, "explainer", "inferred: tradition variants"],
  "date-day": [4, 2, "explainer", "inferred: timeanddate/calendar sites; year pages expire"],
  language: [3, 2, "explainer", "inferred: translation SERPs (dictionaries, duolingo)"],
  letters: [4, 3, "blog listicle", "inferred: letter/newsletter templates"],
  product: [1, 5, "template page", "MEASURED C12: e-card SERP 1 weak — product fortress; Gate 2: blog cannot enter — serve via /christmas templates"],
  "gifts-own": [4, 4, "blog listicle", "existing SubhSandesh post — improve-existing"],
  gifts: [2, 3, "blog listicle", "inferred: retail gift guides dominate"],
} : {
  romance: [7, 5, "blog listicle", "MEASURED N2: boyfriend wishes 7 weak (swifdoo ×3, eduyush, spam mirrors)"],
  paragraph: [8, 5, "blog listicle", "MEASURED N11: girlfriend paragraph 8 weak — scraped spam, no real page"],
  crush: [7, 5, "blog listicle", "MEASURED N10: crush texts 7 weak (elitedaily 2018 titles)"],
  ldr: [8, 5, "blog listicle", "MEASURED N5: LDR message 8 weak (5 scraped-spam mirrors)"],
  date: [5, 4, "blog listicle", "MEASURED N1: NYE date ideas 5 weak (skiddle ×3, regain)"],
  "captions-couple": [5, 4, "blog listicle", "inferred: couple caption variant softer than N3 head"],
  "family-ideas": [5, 3, "blog listicle", "MEASURED N12: kids countdown 5 weak (nbc syndication, 2020 pages)"],
  kids: [5, 3, "blog listicle", "MEASURED N12"],
  messages: [3, 3, "blog listicle", "MEASURED N6: family messages 3 weak (calm, adobe, paperless post)"],
  "messages-niche": [5, 4, "blog listicle", "inferred: audience-specific messages"],
  work: [4, 3, "blog listicle", "inferred from C8"],
  year: [7, 4, "blog listicle", "MEASURED N7: 2027 wishes 7 weak — year pages refresh every cycle"],
  quotes: [3, 3, "blog listicle", "inferred from N3/N6 archetype"],
  captions: [3, 3, "blog listicle", "MEASURED N3: captions 3 weak by stale years (2017–2024 titles), high authority"],
  resolutions: [3, 3, "explainer", "MEASURED N4: resolution ideas 3 weak (nike, calm, betterup)"],
  "resolutions-niche": [5, 3, "explainer", "inferred: resolution history/meaning questions"],
  traditions: [2, 2, "explainer", "MEASURED N9: traditions head 2 weak"],
  "traditions-niche": [4, 3, "explainer", "inferred: country/luck tradition variants"],
  language: [3, 2, "explainer", "inferred: translation SERPs"],
  "date-day": [4, 2, "explainer", "inferred: calendar sites"],
  grammar: [4, 2, "explainer", "inferred: grammar SERPs (merriam-webster, grammarly)"],
  party: [4, 3, "blog listicle", "MEASURED N8: party at home 4 weak (retailers, 2020)"],
  card: [3, 3, "blog listicle", "inferred: card idea variants"],
  product: [1, 5, "template page", "inferred from C12: maker/online SERPs are product fortresses — Gate 2, serve via /happy-new-year templates"],
  "gifts-own": [4, 4, "blog listicle", "existing SubhSandesh post — improve-existing"],
  gifts: [3, 4, "blog listicle", "inferred: online gift SERPs (retail + gift sites)"],
  misc: [4, 3, "blog listicle", "inferred"],
};

// ── demand index ───────────────────────────────────────────────────────────
const parse = (line) => { const c = []; let cur = "", q = false;
  for (let i = 0; i < line.length; i++) { const ch = line[i];
    if (q) { if (ch === '"' && line[i + 1] === '"') { cur += '"'; i++; } else if (ch === '"') q = false; else cur += ch; }
    else if (ch === '"') q = true; else if (ch === ",") { c.push(cur); cur = ""; } else cur += ch; }
  c.push(cur); return c; };
const n = (s) => s.toLowerCase().replace(/’/g, "'").replace(/\bxmas\b/g, "christmas").replace(/\s+/g, " ").trim();
const IDX = new Map();
for (const m of ["us", "gb"]) {
  const f = R(`ac-${m}/autocomplete.csv`); if (!existsSync(f)) continue;
  for (const line of readFileSync(f, "utf8").split("\n").slice(1)) { if (!line.trim()) continue;
    const c = parse(line); const k = n(c[0]); const e = IDX.get(k) || { hits: 0, markets: new Set() };
    e.hits = Math.max(e.hits, +c[2] || 0); e.markets.add(m); IDX.set(k, e); }
}
const STOPW = new Set("christmas xmas new year years year's eve for the a an to and of with in on my your our what is how do".split(" "));
const toks = (s) => n(s).split(" ").filter((t) => !STOPW.has(t)).map((t) => t.replace(/'s$/, "").replace(/s$/, ""));
const KEYS = [...IDX.keys()].map((k) => ({ k, t: new Set(toks(k)), len: k.split(" ").length }));
const look = (k) => {
  const ex = IDX.get(n(k)); if (ex) return { ...ex, via: "exact" };
  const want = toks(k); if (!want.length) return null; const L = k.split(" ").length; let best = null;
  for (const c of KEYS) { if (c.len > L + 2) continue; if (!want.every((t) => c.t.has(t))) continue;
    const e = IDX.get(c.k); if (!best || e.hits > best.hits) best = { ...e, via: "near: " + c.k }; }
  return best;
};

// ── score pages ────────────────────────────────────────────────────────────
const lines = readFileSync(R("topics.txt"), "utf8").split("\n").filter((l) => l.trim() && !l.startsWith("#"));
const pages = lines.map((l, i) => {
  const [theme, primary, sec = ""] = l.split("|");
  if (!T[theme]) throw new Error("unknown theme " + theme);
  const secs = sec.split(";").map((s) => s.trim()).filter(Boolean);
  const all = [primary, ...secs].map((k) => ({ k, d: look(k) }));
  const demand = Math.max(0, ...all.map((x) => x.d?.hits || 0));
  const markets = new Set(all.flatMap((x) => (x.d ? [...x.d.markets] : [])));
  const [w, iF, pt, note] = T[theme];
  const words = primary.split(" ").length;
  let band = demand >= 12 ? 5 : demand >= 7 ? 4 : demand >= 4 ? 3 : demand >= 2 ? 2 : 1;
  if (markets.size >= 2 && band < 5) band++;          // US + UK demand
  if (words <= 4 && demand >= 4 && band < 5) band++;  // short phrasing with real demand = broader
  if (demand === 0) band = Math.min(band, 2);         // unmeasured: never above band 2
  const own = CFG.own[primary] || "";
  const gate = theme === "product" ? "2-page-type" : "";
  const winp = gate ? 0 : WINP(w);
  const clicks = Math.round(MID[band] * 0.11 * winp);
  return { i, theme, primary, secs, all, demand, markets, w, iF, pt, note, band, clicks, own, gate, score: WINSC(w) * iF * band };
});
const seen = new Set(); for (const p of pages) { if (seen.has(n(p.primary))) throw new Error("duplicate primary: " + p.primary); seen.add(n(p.primary)); }

// rank by expected clicks (traffic goal), then intent fit, then demand; product-SERP rows go last.
pages.sort((a, b) => b.clicks - a.clicks || b.iF - a.iF || b.demand - a.demand);
const BLOG = pages.filter((p) => !p.gate); const TOP = BLOG.slice(0, 100); const DROP = [...BLOG.slice(100), ...pages.filter((p) => p.gate)];
TOP.forEach((p, i) => { p.rank = i + 1; p.batch = i < 50 ? 1 : 2; });

const cell = (v) => (/[",\n]/.test(String(v ?? "")) ? `"${String(v).replace(/"/g, '""')}"` : String(v ?? ""));
const HEAD = "keyword,cluster_id,source_url,source_domain,evidence_type,intent,page_type_required,est_volume,volume_source,weakness_count,gate_failed,bucket,priority_score,ranking_urls,category,action,own_url,own_position,expected_clicks,trend,peak_window,publish_by,demand_rank,requested_bucket,publish_rank,page_role,page_primary,secondaries,markets,note";
const rowFor = (p, inTop) => { const d = p.all[0].d || p.all.find((x) => x.d)?.d;
  return [p.primary, `p${String(p.rank || 0).padStart(3, "0")}-${p.theme}`,
    `https://www.google.com/search?q=${encodeURIComponent(p.primary)}&gl=us`,
    d ? `google autocomplete (${[...p.markets].join("/")}) + serps.md archetype` : "no autocomplete row (us/gb)",
    p.demand > 0 ? (p.all[0].d?.via === "exact" ? "AUTOCOMPLETE+SERP-ARCHETYPE" : "AUTOCOMPLETE-NEAR+SERP-ARCHETYPE") : "UNMEASURED-DEMAND",
    p.iF >= 5 ? "transactional" : p.iF >= 4 ? "informational-commercial" : "informational",
    p.pt, BAND[p.band], `EST (${kind === "christmas" ? "December" : "late-Dec/1 Jan"} peak)`, p.w, p.gate || (inTop ? "" : "6-rank-over-100"),
    !inTop ? "do-not-attempt-this-run" : p.gate ? "template-page-not-blog" : p.w <= 2 ? "hard-differentiator-only" : "winnable-next-cycle",
    p.score, "", p.theme, p.own ? "improve-existing" : p.gate ? "template-page" : "new-page", p.own, p.own ? "unknown (no Search Console)" : "none",
    p.clicks, "seasonal", CFG.peak, minus(CFG.event, ttr(p.w)), p.demand || "", inTop ? `B${p.batch}` : "cut", p.rank || "", "primary", p.primary,
    p.secs.join("; "), [...p.markets].join("|"), (p.all[0].d && p.all[0].d.via !== "exact" ? `[demand ${p.all[0].d.via}] ` : "") + p.note].map(cell).join(","); };
writeFileSync(R("keyword-inventory.csv"), [HEAD, ...TOP.map((p) => rowFor(p, true)), ...DROP.map((p) => rowFor(p, false))].join("\n") + "\n");

// batches + PLAN.json (master keyword plan for the blog batches)
mkdirSync(R("batches"), { recursive: true });
const name = kind === "christmas" ? "Christmas 2027" : "New Year 2028";
for (const b of [1, 2]) { const s = TOP.filter((p) => p.batch === b);
  const md = [`# ${name} — Batch ${b} of 2 (50 keywords)`, "",
    `Event: **${CFG.event}**. Ranks ${b === 1 ? "1–50" : "51–100"} of 100 · expected clicks at the peak (EST): **${s.reduce((a, p) => a + p.clicks, 0).toLocaleString()}/mo**.`, "",
    "| # | keyword | theme | weak/10 | demand | est. peak volume | exp. clicks/mo | publish by | action | variants |", "|---|---|---|---|---|---|---|---|---|---|",
    ...s.map((p) => `| ${p.rank} | ${p.primary} | ${p.theme} | ${p.w} | ${p.demand || "—"} | ${BAND[p.band]} EST | ${p.clicks} | ${minus(CFG.event, ttr(p.w))} | ${p.own ? "improve-existing" : p.gate ? "template-page" : "new-page"} | ${p.secs.join("; ")} |`)].join("\n");
  writeFileSync(R(`batches/batch-${b}.md`), md + "\n"); }
const plan = {}; for (const b of [1, 2]) plan[`${kind}-B${b}`] = TOP.filter((p) => p.batch === b).map((p) => ({ rank: p.rank, keyword: p.primary, theme: p.theme,
  cluster_primary: p.primary, secondaries: p.secs, band: BAND[p.band], weak: p.w, demand: p.demand, expected_clicks: p.clicks,
  publish_by: minus(CFG.event, ttr(p.w)), action: p.own ? "improve-existing" : p.gate ? "template-page" : "new-page", own_url: p.own || null }));
writeFileSync(R("batches/PLAN.json"), JSON.stringify(plan, null, 2) + "\n");

const by = (a, f) => a.reduce((m, x) => (m[f(x)] = (m[f(x)] || 0) + 1, m), {});
console.log(`topics ${pages.length} → top ${TOP.length} (cut ${DROP.length}) · unmeasured in top: ${TOP.filter((p) => p.demand === 0).length}`);
console.log("cut:", DROP.map((p) => p.primary).join(" | "));
for (const b of [1, 2]) { const s = TOP.filter((p) => p.batch === b); console.log(`B${b}: ${s.reduce((a, p) => a + p.clicks, 0)} clicks/mo EST · ${JSON.stringify(by(s, (p) => p.theme))}`); }
console.log("TOTAL:", TOP.reduce((a, p) => a + p.clicks, 0));
