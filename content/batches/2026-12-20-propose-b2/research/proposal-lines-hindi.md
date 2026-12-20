# Research brief — proposal-lines-hindi

Keyword: proposal lines in hindi (anchor: same). Writer C, batch 2026-12-20-propose-b2. Written 2026-12-20.

## Phase 0 — first-party data
- Usable current facts.md line: 48.3% of shared pages opened on a phone (2026-09-24). Used in the answer paragraph because the reader's line will be read on a phone screen.
- No Propose Day or per-language data exists. factsUsed = 1; the 3-fact gate fails honestly (structural).

## Phase 1 — SERP (20 Dec 2026)
- `node scripts/serp-ddg.mjs "proposal lines in hindi" --region in-en --n 10` → "no results parsed — DDG markup may have changed".
- One WebSearch "proposal lines in hindi India" (US index — Indian ranking may differ). Top 10:
  1. weddingwire.in/wedding-tips/proposal-lines--c2419
  2. weddingwire.in/wedding-tips/best-proposal--c6081
  3. weddingwire.in/wedding-tips/proposal-lines-for-girl--c2409 (serves the same article as #1)
  4. poetistic.com/moods/propose-shayari
  5. hindi.oneindia.com/dictionary/propose-meaning-in-hindi (off-intent: dictionary)
  6. weddingwire.in propose-day-quotes--c5933
  7. weddingwire.in wedding-day-quotes--c4005 (off-intent)
  8. weddingwire.in propose-day-quotes-for-boyfriend--c5631
  9. republicworld.com happy-propose-day-quotes-in-hindi
  10. bollywoodhungama.com/?p=951321 (2019 film lines)
- Read in full (ctx_fetch_and_index): #1/#3 WeddingWire, #4 Poetistic, plus the next on-intent pages indiatvnews.com (chat lines, Nov 2025) and indiacsr.in (proposal lines).

| Page | Structure / answer position | Hindi format | Why it ranks | What it misses |
|---|---|---|---|---|
| WeddingWire c2419 | 150+ numbered lines, 14 H2 sub-lists (Hindi, Bengali, Marathi, Tamil, Telugu…), photographer promos between lists | Roman only; Hindi section is film dialogue credited to films (Aashiqui 2, Om Shanti Om…) | Domain authority, length, many sub-intents on one URL | No Devanagari, no gloss, copyrighted film lines, no register guidance, no consent note |
| Poetistic propose-shayari | "What is propose shayari", ToC, shers by modern poets | Devanagari only | Updated Apr 2026; literary brand | Modern copyrighted poets (Jaun Elia, Bashir Badr), no Roman, no meaning, no relation sorting |
| India TV chat lines (Nov 2025) | Intro, then English lines by mood | English only | News domain, fresh date | No Hindi script at all |
| India CSR | "Propose Day 2024: 20 lines" | English | Old URL | Stale year, no Hindi |
- Weak count: 10 of 10 lack at least one of Devanagari + Roman + gloss together, original lines, address-word guidance, a consent note.

## Phase 2 — gap
- Table stakes: a numbered list of lines; lines for girlfriend/boyfriend; Hindi script.
- Gaps closed: Devanagari + Roman + English for every line; sorting by relation (colleague, friend, partner, LDR, marriage, arranged match); gender notes; मैं vs हम (none of the five mention it); शादी's first sense; consent built into lines; no film dialogue.
- Fan-out → H2s/FAQs: will you marry me in Hindi; simplest line; जान in a first message; Bollywood dialogues; प्रिय; arranged match; "सोचकर बताऊँगी"; rhyme; colleague; हम or मैं.
- Angle: wins by being the only top-10 post giving original Hindi lines in three layers sorted by relation, grounding मैं-over-हम and शादी-as-joy in a fetched 1893 grammar and 1884 dictionary.

## Phase 3 — sources (all fetched 20 Dec 2026)
1. Kellogg, *A Grammar of the Hindi Language*, 2nd ed., 1893 — archive.org/details/grammarofhindl00kell (djvu text read). §259: "The singular of the 1st person is to be preferred, in High Hindi, to the plural used in a singular sense; although herein usage varies." Public-domain primary text. Cross-batch check: chocolate-b3 cites §919, teddy-b2 wife cites §§271/277/397, teddy-b2 girlfriend cites §259 for the tū point — this post uses only the first-person point, so no repeated point. The tū/āp points were cut from the draft for that reason.
2. Platts 1884, entry شادی shādī (p. 716): "Pleasure, delight, joy, rejoicing, festivity; marriage; a wedding" — not cited in any earlier batch.
3. Platts 1884, entry प्रिय (p. 259): beloved, dear; priya-tam dearest, darling, lover, sweetheart, husband — not cited earlier (Molesworth प्रिया was, for Marathi).
- Rejected: Platts جان (used for the same "breath of life" point in 4 earlier posts); Ranjan 2002 Acta Orientalia Vilnensia (kinship terms, off-point); Pauranik 2019 Ann Indian Acad Neurol (Bengali honorifics in dementia — kept for the Bengali row); Kumar 2017 J. Politeness Research (closed access).
- findpapers.mjs queries tried: "Hindi pronouns of address politeness tum aap", "Hindi honorific second person pronoun", "terms of endearment romantic address India", "Hindi Urdu romantic love vocabulary ishq pyar"; Europe PMC '"aap" AND "tum" AND Hindi' — no usable open-access paper.

## Notes
- Brief said nothing false that this post relies on. Propose Day 2027 = Monday 8 Feb (python datetime; 50 days from 20 Dec 2026).
- No native-speaker review; stated in the body.

## Phase 8 remediation (20 Dec 2026)
- Phase 8 (20 Dec 2026): the one facts.md line the writer used was cut as a forced figure (orchestrator ruling), so factsUsed is empty and the 3-fact gate fails honestly; facts.md has no Propose Day or per-language data.
- Phase 8: Kellogg §259's remark that तू can turn contemptuous was considered for the table but left out, because teddy-day-wishes-girlfriend-hindi already cites §259 for that point; this post uses §259 only for मैं over हम and for तुम as a plural used for one person.
- Phase 8 findpapers.mjs queries 'Hindi pronoun aap tum politeness' and 'Hindi honorific address forms' returned Routledge and SAGE Open items (banned) and closed De Gruyter titles; the scholarly item passes on Kellogg (1893) and Platts (1884), public-domain scholarly works, as the brief allows for language rows.
- Phase 8 overlap check against live propose-day-quotes-in-hindi, propose-day-wishes-in-hindi, propose-message-in-hindi and propose-girlfriend-in-hindi: no shared line, H2 or table design (table rebuilt as a writing-to/word/verb-ending/source grid); ngram 0.
- Body words after Phase 8: 1781 (plain split).
- Phase 8 word checks (fetched 20 Dec 2026): Platts प्रिय (p. 259: beloved, dear; priya-tam dearest, sweetheart, husband), Platts شادی (p. 716: pleasure, delight, joy, rejoicing, festivity; marriage), Platts آپ (pron. rever.: You, Sir), Kellogg 1893 §259 djvu text ("The singular of the 1st person is to be preferred, in High Hindi…"). All match the post.
