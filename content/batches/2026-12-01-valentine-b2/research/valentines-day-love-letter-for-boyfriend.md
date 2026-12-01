# Research brief: valentines-day-love-letter-for-boyfriend (PLAN row 96)

- Target query: "valentines day love letter for boyfriend". Anchor keyword: "valentines day for him 2027".
- Lane: how to write the letter (structure, 3 samples, what to avoid). Phenomenon: written affection and relationship quality.
- Measured 2026-12-01.

## Phase 0: first-party facts
There is no Valentine's-specific data. The nearest real letter-writing data is the /missyou-gf segment (n = 214, live since 2026-07-28):
- 88-word median letter, 1,024 words at most
- 92.1% add at least one "open when" note (3.2 on average, 6 at most)
- 86.4% add a memory (4.5 on average)
- 28.0% set a reunion date
- 13.6% record a voice note

The platform-wide 48.3% phone-open share is also used. The gate passes: 6 relevant facts, 3 of them in the first 150 words (214 letters, 88 words, 92.1%). The body states the miss-you / not-Valentine caveat.

## Phase 1: SERP
Search method:
- One WebSearch on the US index. The first attempt failed on an account usage limit and was retried after the reset.
- Before the retry, DuckDuckGo returned a captcha and two Bing fetches came back off-topic.
- Firecrawl was denied by the permission classifier.

| # | URL | Format / why it ranks | Where it lags |
|---|---|---|---|
| 1 | theknot.com/content/happy-valentines-day-message-for-boyfriend | Brand authority, card-message intent | 403 to our fetch; card lines, not letters (snippet) |
| 2 | bestlifeonline.com/love-letters-for-him | 11 samples, big domain | 403 (Cloudflare); occasion mix, no sizing |
| 3 | paired.com/articles/love-letters-for-him | 75 samples, FAQPage, definition + key-elements H2s | Published 2024-05-10, never updated; generic samples; no numbers or sources |
| 4 | grammarly.com/blog/writing-tips/love-letter-for-valentines-day | Step-by-step how-to (gather thoughts, specifics, memories, future), examples by relationship, FAQ | Its "how long?" FAQ gives no number; only one partner example; no research; no 2027 date |
| 5 | template.net/.../valentines-day-letter-to-boyfriend | Exact-match title, editable template | Thin (about 880 words of chrome); a competitor (template builder) |
| 7 | momjunction.com/articles/love-letters-for-boyfriend_00752965 | 70+ samples, FAQ schema, infographic; published 2021, modified 2025-03-14 | Repetitive openers; no sizing; no date |
| also | lovetoknow.com (published 2010, modified 2023), hallmark ideas (modified 2025-09-23), theknot how-to (403) | Sample lists plus a how-to | Stale; no numbers |

- Ranks 6 and 8 are duplicate URLs. Rank 9 is a Yahoo quotes listicle and rank 10 is The Knot's girlfriend page.
- Weak count: of the 5 top-10 pages we could read on 1 Dec 2026, none gives a length number, none cites research, and none states the 2027 date.
- Cannibalisation: 1 shared URL with b1 valentines-day-cards and 2 with b2 valentine-day-love-letter-for-wife-in-hindi. Both are below the 4-URL gate.

## Phase 2: gap and angle
- **Table stakes:** what a love letter is, how to start and end it, and samples.
- **Gap:** no ranking page sizes the letter, and none labels its samples with word counts. None gives evidence for "leave complaints out", and none dates Valentine's 2027 (Sunday 14 Feb).
- **Fan-out questions:**
  - how long should it be
  - how to start or end it
  - handwritten or digital
  - whether to mention fights
  - what if we've only just started dating
  - when to give it
  - WhatsApp
  - what if he doesn't write back
- **Angle:** see batchMeta.angle. It sizes the letter against 214 real letters and gives three original samples labelled 87, 166 and 125 words, in formats (short note, five-part letter, reasons list) that differ from the wife-Hindi post's past/present/future samples and the b1 cards post's relationship-stage sections.

## Phase 3: sources
| Source | Type | Verified claim | Notes |
|---|---|---|---|
| europepmc.org/article/MED/21401225 | Lambert & Fincham 2011, *Emotion* (APA) | Expressing gratitude raises comfort voicing concerns, mediated by positive partner perception; 4 studies | Abstract only |
| europepmc.org/article/PMC/PMC8053415 | Jiang, Chiu & Liu 2021, *J Happiness Stud*, open access | 14-day diary, 54 married couples; support → gratitude → lower stress; actor effect only | jcheck: this is the 3rd post in the journal (at the cap). Fails the swap test (general gratitude) |
| archive.org/details/lettersofrobertb01browuoft | 1899 Smith, Elder edition, public domain | RB's letter of 10 Jan 1845 opens "I love your verses with all my heart"; EBB's reply of 11 Jan 1845 calls "the exchange of sympathy for gratitude… the most princely thing" | ~480 words is our count of the OCR text |

### Search log
Searched through findpapers.mjs and the Europe PMC REST API:
- "affectionate writing romantic partner"
- "expressing gratitude to romantic partner relationship"
- "affectionate communication men relationship satisfaction"
- "written expression of love couples"
- "public and private displays of affection…"
- "gratitude romantic relationship satisfaction"
- TITLE:"love language"
- Floyd K affection

### Sources rejected
- **Floyd 2007** (HCR, affectionate writing and cholesterol): 403 at doi.org.
- **PLOS ONE, BMC Psychol, Sci Rep, Behav Sci:** these journals were already at the batch cap.
- **PSPB, SPPS, Health Psychol Open, Psych Sci:** SAGE journals, which the brief bans.
- **Frontiers:** banned by the brief.
- **Behav Med and Health Commun** (Floyd 2007): Taylor & Francis, banned by the brief.

## Internal links
- /missyou-gf: long-distance; the letter split across "open when" notes
- /dedication: a voice letter
- /love-gf: suits the reasons-list sample

All three are described only from template-spec.md. The body says plainly that the templates are named for a girlfriend and that there is no Valentine's template.
