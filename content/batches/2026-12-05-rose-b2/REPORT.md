# Batch report — 2026-12-05-rose-b2 (Rose Day 2027, keywords 51–100)

**Status:** 50 blogs drafted and remediated. `verify-batch.mjs` → ✔ no problems. Audit 2,405 / 2,500 passed
(95 open, all structural with a named blocker). No banned URL, no URL/domain/journal over cap. Nothing published.

## What this batch did
- **Rose Day 2027 = Sunday 7 February 2027**, checked in every post. Day counts are date-anchored ("from 5 December 2026").
- **Deep SERP work per post:** each writer read the top 5 ranking pages in full (the next-ranked page when one
  403'd, redirected or was a duplicate) and recorded main points, structure, why each ranks and what it misses
  (`research/<slug>.md`, `batchMeta.serp`). Typical gaps: stale years (2020–2026) in 7–10 of the top 10; no Indian
  script/transliteration on the language rows; colour pages with no source per meaning; wishes-link pages that never
  explain a link; gift pages with no ₹ prices, lifespans or 2027 order-by dates.
- **Research per post:** peer-reviewed papers read in full where open access (abstract-only is stated), plus
  public-domain primary texts for quote/colour/language rows (Hale 1832/1856, Shoberl 1836, Hooper 1842, Dumont 1851/53,
  Nelson 1858, Ingram 1869, Tyas 1869, Burke 1886, de la Tour 1840, Dubois 1906, Tagore, Jibanananda Das, Balkavi,
  Keshavsut, Gurajada 1913, Chaucer, Shakespeare, Donne, Burns) and dictionaries (Brown 1903 Telugu, Kittel 1894 Kannada,
  Molesworth Marathi, Anderson 1920 Bengali).
- **Rose Day templates (owner requirement):** every romantic post links all three by full name in the body and in
  Linked Templates — **Rose Day** (/happy-rose-day), **Rose Day ✦ Premium — The Rose Garden** (/happy-rose-day-premium),
  **Rose Day ✦ Ultra — Seven Stems, Pressed for Keeps** (/happy-rose-day-ultra). Gift, long-distance, gift-link,
  gift-card and colour-count posts add **Build-a-Bouquet** (/bouquet-gf). The family (Hindi) and best-friend posts link
  Rose Day + photo puzzle + capsule and say plainly the Rose Day page is built for couples.
- **Category:** every post → `valentines-day`.
- **Distinct angles:** 7 secondary-on-cluster rows and the improve-existing row (69) became distinct sub-intents.
  The 8 colour keywords split into: love ladder · where meanings came from · 17-colour chart · by culture · real vs dyed
  (pigment science) · by relationship stage · personality (labelled folklore, with the test that confirmed 0 of 11
  claims) · combinations and counts. The 14 link/online keywords split into: what a link is · what "free" costs ·
  name-in-URL privacy · name+photo consent · photo choice · format comparison · sending to many · gift-link unwrapping ·
  gift card (both meanings) · editing per tier · DIY image · AI generator · ordering online. SERP overlaps of 4+ URLs
  between siblings are recorded in each post's `structuralLimitations`.

## Open items by checklist item
| item | posts | why |
|---|---|---|
| A table column uses first-party data | 50 | facts.md has no Rose Day / per-row data. Orchestrator ruling: platform-wide figures (48.3% phone, 38.5% password, 2.5-h edit gap, miss-you/Raksha Bandhan analogues) placed beside rows they don't measure do not count |
| Swap test | 21 | generic instruments (consumer law, calendar, flower dictionaries shared by colour posts, general messaging papers) |
| Slug stop words / keyword in slug | 13 | PLAN slugs — locked once published |
| 3–6 outbound links, all fetched | 8 | 403/bot walls (Wiley, ASHS, OUP, Serval, WhatsApp JS pages) → abstract-only or dated read; per-quote links on Marathi |
| 3 first-party facts, 2 in first 150 words | 3 | no colour/personality data |

## Fixes made in remediation (selected)
- Bengali wishes: CCSE (ccsenet) paper removed with every claim resting on it; Wikipedia fact-link removed.
- Hindi family: generic US-immigrant paper removed. English/Kannada: "Not measured" table rows replaced.
- Thank-you quotes: wrong claim that Ultra has loves-me-not corrected (per template-spec).
- Date links pointing at the wrong country calendar removed/fixed (gifts-for-wife: Poland; online-wishes: country 48; wishes-link: → India).
- Wishes-link: Instagram Stories 24 h now cited; WhatsApp Status softened. Wishes-online: WhatsApp broadcast figures dated "checked 12 October 2026".
- Gifts-online: G.S.R. 789(E) start date 1 Jan 2027 confirmed against the live PDF.
- Link-free: DPDP + MDN swapped for Englehardt & Narayanan (CCS 2016); metaTitle on 38.5% first-party figure.
- Colour posts: template blurbs, 13 FAQs and shared primary passages de-duplicated; Greenaway → Nelson 1858 in rose-day-for-boy;
  Wikipedia Hanakotoba fact-link replaced by a florist-supervised Zexy guide; unfetched Greenaway quote removed from what-rose-colors-mean.
- Wife posts (wishes/gifts/ideas): new-mother advice de-duplicated. Husband posts: wish lines and FAQs de-duplicated.
- Linked end-of-post Sources lists turned to plain text (outbound counts were inflated, e.g. 12 → 6).
- metaTitles rewritten around first-party numbers or sourced findings (wishes-for-wife, ideas-for-husband, link-free).
- rose-day-for-boyfriend trimmed 1,823 → 1,795 words. All bodies 1,662–1,799 words.

## Brief/plan claims the writers found false or unverifiable (corrected in posts)
Givers-showy/recipients-useful (Puente-Díaz 2026 found givers rate both higher) · pricier gifts not appreciated more
(Cho 2020 Korean replication found the opposite — both reported) · copying search images = infringement (s.52(1)(a)
fair dealing for private use) · blue GM rose "2004" (source read says 2007) · LDR "as much intimacy" (closed study;
softened) · "red for weddings" in India (sources support red sindoor only) · no Victorian rose colour means gratitude
(both 1853/1884 give agrimony) · Dumont edition is 1853 on archive.org · capitalization research is not open access from
allowed publishers · Nazrul not public domain.

## Caps
No URL over 2, no domain over 3, no journal over 3, no banned publisher. At cap: doi.org, en.wikipedia.org, osf.io,
theconversation.com, onlinelibrary.wiley.com; journals PLOS ONE, Sci Rep, Behav Sci, JPSP, Plants, PNAS, BMC Plant Biol,
J Consumer Research, J Exp Psychol Gen. Ruling: Jonauskaite 2021 linked via the Lausanne repository (first published
open access by PsychOpen; DOI now resolves to SAGE) — allowed and recorded.

## Owner items
1. **Link format** (`rose-day-wishes-link-with-name`): the post says SubhSandesh links end in a random 36-character code
   and the optional subdomain picker may suggest words built from the two names (taken from server code, hedged "as its
   code stood in December 2026"). Confirm before publishing.
2. **WhatsApp broadcast limits** (`rose-day-wishes-online`): 256 contacts, saved-number rule, up to 35 broadcasts a month —
   from a 12 Oct 2026 read; the help pages are JavaScript-rendered. Re-check in a browser.
3. **Tables to trim (optional):** 19 posts have a "SubhSandesh figure" column of platform-wide numbers beside rows they
   don't measure (e.g. a Raksha Bandhan timing figure beside "New parents"). They are recorded as failed; consider
   cutting the column or re-querying after 14 Feb 2027.
4. **No Rose Day first-party data** — closes all 50 table items; re-query after 7–14 Feb 2027.
5. **Slugs** — 13 contain stop words; rename before first publish or accept.
6. **Native-speaker review:** Marathi, Bengali (2), Telugu, Kannada, Hindi.
7. `rose-day-gift-for-girlfriend` (live) remains the improve-existing target for row 69; new `rose-day-for-girlfriend`
   takes the full-guide angle (day-by-day 7–14 Feb plan).
8. Word-count headroom is thin on many posts (1,786–1,799) — any edit needs a matching cut.
