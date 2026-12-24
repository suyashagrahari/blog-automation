# Research brief — kiss-day-tamil-kavithai (row 11)

Keyword: kiss day tamil kavithai · Phenomenon: modern Tamil puthukavithai · Writer C · 23 Dec 2026

## Phase 0 — first-party data
facts.md (read 23 Dec 2026) holds no Kiss Day, Valentine-week or language-level data. No line answers a reader choosing a Tamil poem, so factsUsed = [] (structural fail, per BRIEF §3). `npm run facts` not run.

## Phase 1 — SERP
`scripts/serp-ddg.mjs` → connect timeout to html.duckduckgo.com (not retried). One WebSearch "kiss day tamil kavithai India", 23 Dec 2026 — US index, not an Indian SERP.

| # | Result | Type | Read? |
|---|---|---|---|
| 1 | filmibeat — Kiss Day specials: Tamil cinema romance scenes (2025) | film list | full |
| 2 | giftstoindia24x7 /l/tadpatri/kiss-day | product listing | skipped (off-intent, counted weak) |
| 3 | giftstoindia24x7 /l/palamaner/kiss-day | product listing | skipped |
| 4 | en.wikipedia Kaadhal Kavithai (1998 film) | film article | snippet |
| 5 | filmibeat best kissing scenes of Tamil films (2015) | film list | snippet |
| 6 | giftstoindia24x7 /l/punganur/kiss-day | product listing | skipped |
| 7 | wikiwand Kaadhal Kavithai | mirror | skipped |
| 8 | outlookindia — Poems on International Kissing Day | English poems | full |
| 9 | thehansindia — Happy Kiss Day 2024 explainer | news explainer | full |
| 10 | wikipedia Kadhalar Dhinam (1999 film) | film article | snippet |
| 12 | countercurrents 2014 — Kiss of Love essay | essay | full (next on-intent) |
| 17 | goodreads author blog — Tamil kaadhal kavithai | blog | full |

Per page read in full:
- **filmibeat 2025** (~1,100 words): H2 per film (Hey Ram, Khushi, Vallavan, Bachelor, 3), one paragraph each, answer = list. Ranks on domain + "Tamil"+"Kiss Day" match. Misses: no verse, no Tamil script, no 2027 date, adult framing ("bold", "intense").
- **outlookindia** (~1,300): three modern English poems by Moumita Alam for International Kissing Day (a different observance); copyrighted; adult imagery. Ranks on "poems" + "kissing day". Misses: no Tamil, wrong observance, not family-safe.
- **thehansindia 2024** (~1,000 incl. chrome): date/history explainer, calls Kiss Day the seventh day; no poems. Ranks on domain authority. Misses: stale year, no verse.
- **countercurrents 2014** (~3,100): essay on Kiss of Love protests with an epigraph; no Tamil poem. Misses: intent.
- **goodreads blog 2019** (~300): a few Romanised Tamil love lines, unsourced, not Kiss Day.

Weak: 10/10. Why they rank: film titles containing "Kavithai", news-domain authority. Gaps: no Tamil kiss kavithai, no explanation of kavithai/puthukavithai, no PD Tamil verse, no consent line, no 2027 date.

## Phase 2 — gap & angle
Table stakes: Kiss Day date; a set of poems. Gap: actual Tamil verse with script/Roman/gloss; what the form is; a sourced classic.
Fan-out: what is kavithai / puthukavithai; kavithai for wife / new love / long distance; famous Tamil kiss poem (Bharathi); can I quote it; how to write one.
Angle: 6 original puthukavithai, each built on one free-verse move, + 2 Bharathi stanzas quoted exactly + 1934/1959 origin from a 2026 article.

## Phase 3 — sources (all fetched 23 Dec 2026)
1. Annalakshmi & Rajaseeli 2026, IJTLLS 8(2), zenodo.org/records/18535236 (CC BY, DOAJ per masthead) — scholarly item. Tamil body extracted with broken glyph mapping; read via mapped Tamil. pp. 14–16: Bharathi's vachana kavithai after Whitman; Pichamurthy's 1934 "Kaadhal" = first puthukavithai per researchers; Ka. Naa. Subramanyam first used "puthukavithai" in 1959 for "new verse"; Ezhuthu/Nadai/Vanambadi; features brief, dense, no line rule, prose-like.
2. Project Madurai pmuni0049 (Kannan Pattu) — PD primary text; two stanzas copied exactly (காதலி-1 st.3; குழந்தை st.5).
3. Mythreanbu 2022, IRJT 4(S-10) — abstract + PDF opening: free verse diverges from classical grammatical poetry; themes incl. "unity for love".
4. ta.wiktionary புதுக்கவிதை — definition (poem not following yappu; free verse).
5. en.wiktionary படிமம் — image/form.
Rejected: projectmadurai Kuruntokai (used by valentines-day-poem-in-tamil), Tamil Lexicon kavithai/kiss entries (used by propose-day-tamil-kavithai, kiss-day-quotes-tamil for the same points).
findpapers / OpenAlex queries: see structuralLimitations.

## Overlap check
propose-day-tamil-kavithai (Sangam landscapes, write-your-own steps), valentines-day-poem-in-tamil (Kuruntokai), kiss-day-quotes-tamil (Pillaitamil, Lexicon), kiss-day-wishes-tamil (register table): no shared poem idea, H2, table design or source. ngram: 0 shared 8-grams.
