# Research brief: valentine day wishes for girlfriend in hindi

Row n=40 · slug `valentine-day-wishes-for-girlfriend-in-hindi` · cluster language · lang hi · measured 2026-12-01

## Phase 0: data gate

There is no Valentine's or Hindi-language segment in facts.md. These platform-wide lines genuinely bear on the reader's question (a private message read on a phone), and the first two sit in the first 150 words:

- 48.3% of shared pages opened on a phone (27,725 of 57,456 views), 2026-09-24
- 38.5% of creators password-protect before sharing, 2026-09-24
- Median miss-you letter 88 words, n=214, 2026-09-25 (long-distance stage; caveat in prose)
- 28.0% of miss-you senders set a reunion date, 2026-09-25 (same caveat)
- /love-gf is #3 with 1,182 created (22.7%); average 11.1 views per page; Raksha Bandhan 2026 lead time (n=89, labelled as a different occasion)

Gate: passed, but thin. Every fact is platform-wide and none is Valentine-specific.

## Phase 1: SERP (WebSearch, 1 search, 2026-12-01)

| # | Page | Words (page text) | Answer position | Dates | Format | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|---|
| 1 | hindi.asianetnews.com 75+ wishes | ~1,700 | Lines start after 'ye bhi padhein' links | 2026 ×6, pub 2026-02-13 | H2 per recipient, NewsArticle schema, byline | News authority, Hindi script, count in title | Mixes gf/bf/husband/wife/friends; no sources; no stage or script advice |
| 2 | dnaindia.com/hindi photo gallery | HTTP 403 | n/a | title only | Photo gallery | News authority | Not fetched; mixed audience according to its title |
| 3 | digit.in/hi 50+ wishes | ~1,700 | Intro first, lines later | 2026 ×4 | Mood H2s with emojis, no FAQ | Authority, Hindi, mood grouping | Not gf-specific; half the page covers status-video downloads |
| 4 | igstore.in wishes in Hindi | ~1,300 | Opens with the "2026 kab hai" section | 2026 ×18, prints "14 Feb 2026 (Saturday)" | FAQPage schema, Hinglish | Only page with FAQ schema plus a date answer | Stale year; gift shop (competitor); generic one-liners |
| 5 | hindi.astroyogi.com wishes & shayari | ~1,600 | Lines after the login chrome | 2026 in title | Hindi H2s with English in brackets, a table | Bilingual headings match English queries | Uses आप for a girlfriend; no date or author in schema |
| 6 | hindi.boldsky.com wishes for girlfriend | ~1,500 | Lines right away | 2026 ×22 in URL and title | Numbered 4-line shayari | The only gf-only page | Recycled forwarded couplets (e.g. "ना चांद की चाहत…"); no transliteration; no sources |

**Weak count:** 6 of 6 show 2026 and none shows 2027. 0 of the 5 fetched pages cite a source. 4 of those 5 mix girlfriend lines with other recipients.

**Language:** the top 3 are Hindi-script pages. Per BRIEF §6 the body is in Hindi (Devanagari), with Roman under every line.

## Phase 2: gap

- **Table stakes:** romantic Hindi lines for a girlfriend, Valentine's Day date, WhatsApp-ready length.
- **Gap:** none of them sorts lines by relationship stage. None says which script to send in (Devanagari, Roman or Hinglish). None gives a length band or names a case where a text beats a page.
- **Stale:** every page carries 2026 dates.
- **Fan-out sub-queries:** what to write; how long; Hinglish okay?; meaning of जान; long-distance; midnight or morning; date of Valentine's 2027; text or page; after a fight. Each became an H2 or a FAQ.

**Angle:** this post wins by being the only one for this keyword that sorts original Hindi wishes by relationship stage and says which script to send them in. That advice rests on code-switching research and on the 48.3% phone-open and 38.5% password rates.

## Phase 3: sources

| Source | Subject test | Read | Used for |
|---|---|---|---|
| Rudra et al., EMNLP 2016 (aclanthology D16-1121) | Hindi-English code-switching and sentiment, peer-reviewed | Full PDF | 430,000 tweets. English is preferred for positive opinion and Hindi for negative. Odds 1.5–6 vs 0.1–0.6 |
| Bali et al., 2014 (aclanthology W14-3914) | English-Hindi code-mixing on Facebook | Full PDF | 6,983 posts and 113,578 words. Roman is the largest script |
| Klingler, Lifespans and Styles 2017 (journals.ed.ac.uk) | Generational Hindi-English code-switching | **Abstract only** | Younger speakers alternate whole clauses. Older speakers insert English words. Groups of 3 |
| Wiktionary जान / जानेमन | Hindi words used in the lines (cap-exempt) | Wikitext | जान = "life, soul" (Persian). जानेमन = "darling, sweetheart, beloved" |

Searches run: findpapers "Hindi English code-switching romantic texting" and "code-mixing romantic relationships text messages emotion". No open-access study of code-switching in *romantic* messaging specifically turned up, which is why the swap-test audit item is recorded as failed.

Caps: aclanthology.org reaches 3/3 posts with this one. No generic statistic and no Wikipedia body link. timeanddate is at its cap, so the dates are computed (1 Jan 2027 is a Friday, so 14 Feb 2027 falls on a Sunday).

## Sibling overlap check

- `valentine-day-wishes-for-wife-in-hindi` uses a marriage-year stage list, a format table and PMC papers. This post shares none of its lines or papers, and its table is a stage × script × length table.
- `valentine-day-shayari-for-wife` is classical couplets (Ghalib, Mir, Rahim). No overlap.
- `propose-day-wishes-for-girlfriend-in-hindi` (2026-09-23-propose-30b) covers the तुम/तू/आप lane and film register. This post keeps pronouns to one sentence, has no FAQ on sender gender (that point is a single body line), and cites no film papers.
