// Journal-cap checker (added 2026-12-01 after Valentine b1, where capcheck — which counts hosts — let
// BMC Psychol reach 5 posts). Resolves every europepmc PMC/MED id in blogs/*.json to its journal title via the
// Europe PMC REST API and lists journals in 3+ posts. Usage: node content/batches/2026-12-31-india-wedding-b10/jcheck.mjs [extraPMCID ...]
import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const dir = path.join(path.dirname(fileURLToPath(import.meta.url)), "blogs");
const ids = {};
for (const f of fs.readdirSync(dir)) { const j = JSON.parse(fs.readFileSync(path.join(dir, f)));
  for (const s of j.batchMeta?.sources || []) { const m = (s.url || "").match(/(PMC\d+)/i) || (s.url || "").match(/MED\/(\d+)/);
    if (m) (ids[m[1].toUpperCase()] ||= new Set()).add(f.replace(".json", "")); } }
for (const x of process.argv.slice(2)) (ids[x.toUpperCase()] ||= new Set()).add("(candidate)");
const jt = {};
await Promise.all(Object.keys(ids).map(async (id) => {
  const q = id.startsWith("PMC") ? `PMCID:${id}` : `EXT_ID:${id} AND SRC:MED`;
  try { const r = await (await fetch(`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=${encodeURIComponent(q)}&format=json&resultType=lite`, { signal: AbortSignal.timeout(60000) })).json();
    const t = r.resultList?.result?.[0]?.journalTitle || "?"; (jt[t] ||= new Set()); for (const p of ids[id]) jt[t].add(p);
  } catch { (jt["(lookup failed)"] ||= new Set()).add(id); } }));
let any = false;
for (const [k, v] of Object.entries(jt)) { const n = [...v].filter((x) => x !== "(candidate)").length;
  if (n >= 3 || v.has("(candidate)")) { any = true; console.log(`${n > 3 ? "OVER" : n === 3 ? "FULL" : "ok  "} ${k}: ${n} posts — ${[...v].join(", ")}`); } }
if (!any) console.log("no journal at 3+ posts");
