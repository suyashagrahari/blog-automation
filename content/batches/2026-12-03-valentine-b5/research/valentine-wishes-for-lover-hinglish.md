# Research brief: valentine wishes for lover in hinglish

- Row: PLAN.json 239 · slug `valentine-wishes-for-lover-hinglish` · anchorKeyword `valentine day wishes for lover`
- Measured: 3 December 2026 · 1 WebSearch (US, standard) · 0 Firecrawl calls

## Phase 0: first-party data

There is nothing in facts.md about Hinglish or Valentine's Day. SubhSandesh does not store a page's language or script. I used three platform-wide lines where they bear on the question:

- 48.3% phone opens (27,725 of 57,456 views). Hinglish is typed and read on phones, and it sets line length.
- 38.5% of creators password-protect their page (2,000 of 5,199). Romantic Hinglish lines are private.
- love-gf is the most-viewed template, 29.7% of views (17,093). Love pages are what people open most.

The gate passes: 3 facts, 2 of them in the first 150 words. The facts are only loosely relevant, so I recorded that honestly.

## Phase 1: SERP

| # | URL | Format, length, answer position | Why it ranks | What it misses |
|---|---|---|---|---|
| 1 | geeksforgeeks.org/?p=1147513 | Unreadable: redirects to the homepage, directly and via r.jina.ai. Title: "Happy Valentine's Day Wishes 2024: 60+ Quotes & Messages for Love" | Domain authority | Stale 2024 title; English only; a coding site |
| 2 | thequint.com (AMP), 13 Feb 2021 | About 480 words, 2 headings, image captions marked "English" or "Hindi", generic intro, no FAQ | News authority, "Hindi" in captions | Text is English even where labelled Hindi; 2021; no Hinglish, no sources |
| 3 | trykaiwa.com, 26 Apr 2026 | About 930 words. Key-takeaways box, 20 numbered H3s that each give Devanagari, romanization, meaning and use, then an FAQ | The only page with Roman-script Hindi; consistent, extractable structure | Textbook Hindi rather than Hinglish (no English mixed in); single phrases, not wishes; endearment meanings with no source; no research |
| 4 | adobe.com/express/discover/wishes/valentines | About 7,300 words including nav. An H2 per recipient, 120 English wishes, tips, card-maker CTA | Adobe authority, broad intent | No Hindi or Hinglish, no India context, no sources |
| 5 | patrika.com, updated 13 Feb 2025 | About 900 words. Devanagari shayari under an H2 per recipient, ads, no answer paragraph | Hindi news authority | Stamped 2025; Devanagari only; no glosses; no sources |

Ranks 6–10 (title and URL only): eduyush (English wishes for a lover), successcds (Hindi), adobe.com/in, quillbot, weddingwire.in. **Weak count: 10 of 10.** None of the ten is actually written in Hinglish.

**Cannibalisation gate:** this top 10 shares 4 URLs with b2 `valentines-day-wishes-for-girlfriend-in-bangla` and 3 each with several b1 and b3 Hindi wish posts. The overlapping URLs are generic listicles. I narrowed the angle to Roman-script Hinglish, code-mixing research and a glossary. The overlap is recorded in structuralLimitations.

## Phase 2: gaps and angle

- **Table stakes:** romantic lines for a partner, grouped by tone, plus core vocabulary (jaan and similar).
- **Gaps:** actual Hinglish lines; how much to mix; Roman vs Devanagari; checked meanings for slang (yaar, babu); gender verb endings; correct 2027 date; any research at all.
- **Fan-out questions:**
  - How do I say it in Hinglish?
  - Is Hinglish too casual?
  - Roman or Devanagari?
  - What does jaan, yaar or babu mean?
  - What changes if a woman sends it?
  - tu, tum or aap?
  - When is Valentine's 2027?
- **Angle:** see `batchMeta.angle`.

## Phase 3: sources (all fetched and read in full)

1. Sengupta, Das, Akhtar et al. (2024), *Humanities and Social Sciences Communications* 11:606, open access, CC BY 4.0. nature.com/articles/s41599-024-03058-6
   - 262,578 tweets from 16,710 Delhi and Mumbai users, 2014–2022.
   - Code-mixed tweets rose from 42% (2015) to about 60% (2020).
   - Users preferring Hinglish rose from 44.9% to 56.3%; English-only users fell from 23.3% to 11.2%.
   - Switched words are mostly written in Roman script. Devanagari use grew from 35% to 82%.
   - Defines the CMI formula.
2. Srivastava, Bali, Choudhury (2020), LREC 2020 CALCS workshop, aclanthology.org/2020.calcs-1.5
   - 859,296 classified Delhi tweets: Roman 617,438 (71.85%), Devanagari 213,113 (24.8%), mixed script 28,745 (3.35%).
   - 208,008 of the 227,429 code-mixed tweets were in Roman script.
   - Switching script is intentional, used for emphasis or disambiguation. Example: Roman "the" can be the English word or Hindi थे.
3. Wiktionary Hindi entries (cap-exempt), read 3 Dec 2026:
   - इश्क़ (love, passion)
   - यार (friend; also "paramour, lover")
   - बाबू (papa, clerk, sir, little boy; no romantic sense)
   - जान, दिल and पागल were checked too, but are not linked.

**Not used:**
- aclanthology W14-3914 / D16-1121 and the Lifespans and Styles 2017 paper, already used by b1 girlfriend-in-hindi.
- The Elsevier Hinglish emotion paper (banned publisher).
- The Cambridge "Decoding Bollywood" paper (doi.org access blocked; not read).
- No peer-reviewed study of Hinglish in romantic or private messaging turned up. Both studies measure Twitter, and the post says so.

**Caps:** nature.com and aclanthology.org are each in 1 b5 post (this one). capcheck shows no overage. verify-batch passes clean apart from the expected batch.json mismatch mid-batch.
