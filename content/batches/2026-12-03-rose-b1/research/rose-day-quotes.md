# Research brief — rose-day-quotes

- Keyword: `rose day quotes from poets` · anchor: `rose day quotes` · slug: `rose-day-quotes` · language: en
- Phenomenon: rose symbolism in English poetry (public-domain primary texts)
- Measured: 3 Dec 2026 · searches used: 1 WebSearch (US). India SERP attempted (orchestrator note): DuckDuckGo `kl=in-en` returned a bot challenge, Bing `mkt=en-IN` returned unrelated results, a jina-proxied DDG retry was blocked by the permission classifier. Top 5 is therefore the US SERP.

## Phase 0 — first-party facts
facts.md has no Rose Day or quote data (BRIEF §3). Used, platform-wide and genuinely bearing on quote length on a small screen:
- 48.3% of shared pages are opened on a phone (27,725 of 57,456 views) — measured 2026-09-24 (first 150 words)
- Median miss-you letter length: 88 words … n=214 — measured 2026-09-25 (first 150 words, labelled as a different template)
- 48.4% of views are on a touch device (phone or tablet) — measured 2026-09-24

## Phase 1 — SERP (top 10, US, 3 Dec 2026)
1. 1800flowers.com/blog/flower-facts/rose-quotes · 2. 1800flowers ?p=50305 (duplicate) · 3. en.wikiquote.org/wiki/Roses · 4–7. Wikiquote Lilac, Azalea, Magnolias, Flower · 8. goodreads.com/work/quotes/213075 · 9. Wikiquote Wildflowers · 10. proflowers.com/blog/quotes-about-roses. Distinct top 5 read in full: 1800flowers, Wikiquote Roses (via r.jina.ai after 429), Goodreads Li-Young Lee 'Rose', Proflowers, Goodreads tag 'roses'.

| Page | Length / structure | Answer position | Formats | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1800flowers | ~1,960 words; 52 quotes in 4 themed bullet sections + Q&A headings | Quotes start after a 2-paragraph intro | Bullets, product cards, question H2s; modified Jun 2026 | Brand authority, freshness, answer-shaped Q&A ("most iconic: Romeo and Juliet") | 0 of 52 quotes dated; no source links; in-copyright modern lines; 3 Rumi lines with no poem; no Burns/Herrick/Rossetti; no Rose Day context; no lengths or context warnings |
| Wikiquote Roses | Very long alphabetical compendium | No answer, a reference list | Per-quote citations | Wikimedia authority, coverage incl. Burns, Moore, Rossetti, Herrick | No curation, lengths, mood or Rose Day use; Burns dated to 1799 printing |
| Goodreads work 213075 | 24 quotes from Li-Young Lee's *Rose* (1986) | n/a | User quotes | Domain authority + 'Rose' title | Off-intent, in-copyright, mostly not about roses |
| Proflowers | ~2,050 words; 72 numbered quotes in 5 themes | After 1 intro paragraph | Numbered list, one blurb per theme | Big number, themes, brand authority | 13 of 72 'Anonymous', 3 Rumi with no poem; no years, no links; no Burns or Shakespeare; no Rose Day context |
| Goodreads tag roses | 291 user-tagged quotes, 30/page by likes | n/a | Like counts | Authority, volume, social proof | No dates, user-supplied attribution, copyrighted modern lines lead |

Tone across the florists: third person, upbeat, hedge-free but fact-free. Weak in top 10: 6 (duplicate, four other-flower Wikiquote pages, off-intent Goodreads collection).

## Phase 2 — gap analysis
- Table stakes: Shakespeare's "What's in a name?"; themed grouping (love / thorns); a short-quote suggestion for cards.
- Gaps (none of the 5 do these): a year and an openable public-domain text per line; Burns (absent from both florist lists); word/character counts for card vs status; context warnings (Moore's Last Rose is a lament, Herrick ends "go marry", Juliet's line is about a family feud); Rose Day 2027 framing; original lines; honest copyright/attribution rules (no "Anonymous", no untraced Rumi).
- Fan-out sub-queries → H2s: what counts as a real poet quote; the quotes with source; which fits which message (table); lines that don't mean what people think; original lines; card/status/page placement; when a quote is wrong.
- Angle: wins by being the only post that gives each rose line its work, year and an openable public-domain source, with lengths and context warnings, framed by SubhSandesh's 48.3% phone-open share.

## Phase 3 — sources (all fetched)
- gutenberg.org/ebooks/1279 — Burns, Poems and Songs; "A Red, Red Rose" in the 1794 section (read via PG mirror gutenberg.pglaf.org; www.gutenberg.org 503 to sandbox).
- gutenberg.org/ebooks/1513 — Romeo and Juliet, Act 2 Sc 2 text (mirror).
- folger.edu Romeo and Juliet page — Q1 1597, Q2 1599 basis of modern editions, 1623 Folio.
- gutenberg.org/ebooks/22421 — Herrick, Hesperides; poem 208; 1648 title page and intro (mirror).
- gutenberg.org/ebooks/16950 — Rossetti, Goblin Market … ; "Consider the Lilies" in the 1862 Goblin Market section; Rossetti d. 1894 (mirror).
- archive.org/details/irishmelodies00moor_0 — Moore, Irish Melodies 1823: Fifth Number contents (Last Rose p.103, Farewell p.113), advertisement dated December 1813. Wording checked in archive.org cu31924013527050 (1866).
- en.wiktionary (sco): luve = love, gang = to go, bonie = bonny (verified, not linked).
- Peer-reviewed: none found. findpapers.mjs "rose symbolism in English poetry" and "rose symbol Victorian poetry flower language" → paywalled JSTOR/MUSE or off-topic Europe PMC. Quote row relies on public-domain primary texts (BRIEF §A).

## Overlap checks
- Siblings on disk: rose-day-quotes-for-boyfriend uses Shakespeare Sonnet 54 (wikisource) → Sonnet 54 dropped here; rose-day-quotes-for-girlfriend uses Waller's "Go, lovely Rose" → not used. Batch also plans best-rose-day-quotes-indian-poets and rose-day-quotes-in-english (not on disk at writing).
- Prior posts rose-day-gift-for-girlfriend, virtual-rose-day-gift-for-girlfriend (Strapi): no poet quotes; no shared H2s/FAQs.

## Brief claims checked
- Burns 'A Red, Red Rose' 1794: Gutenberg files it under 1794; Wikiquote dates the printing to Posthumous Pieces (1799). Post says "files this song under 1794".
- Rose Day 2027 = Sunday 7 Feb 2027: consistent with sibling timeanddate checks; not re-cited (date only mentioned).
