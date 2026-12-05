# Research brief: rose day quotes for girlfriend in bengali

- Batch: 2026-12-05-rose-b2, PLAN row 52, language `bn`
- Keyword / anchor: "rose day quotes for girlfriend in bengali"
- Slug: rose-day-quotes-for-girlfriend-in-bengali (Strapi check 5 Dec 2026: not taken)
- Phenomenon: poetry and emotional response / aesthetic chills from poems

## Phase 0: first-party data

facts.md holds no Rose Day, quote or Bengali data (this matches BRIEF §3). Used:
- 48.4% of views are on a touch device (phone or tablet), measured 2026-09-24. Directly shapes line length and the script-rendering check.
- Raksha Bandhan 2026 lead time (n = 89), 49.4% built on the day itself. Labelled as the nearest-occasion analogue.
- Miss-you template: 13.6% record a voice note; median letter 88 words. Different template, labelled as such.
Gate: fails honestly. Only one of these facts bears directly on a Bengali quote, and this is recorded in the audit.

## Phase 1: SERP (WebSearch US x1, 5 Dec 2026, 18 results)

Top 10: geeksforgeeks ?p=1123788 (redirects to homepage), oneindia (403/410), infinitylearn, vedantu, ftp.vedantu (duplicate), asianetnews web story, goodreads feb-7 tag, thequint 2020, weddingwire.in, aigift.alibaba.

| # | Page | Length / structure | Answer position | Formats | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | geeksforgeeks | No article served (homepage) | n/a | n/a | Authority, stale index entry ("40+ … 2024") | Everything |
| 3 | infinitylearn messages | About 3,900 words of page, 2 H3 lists + 1 FAQ | First list | Multi-line English poems divided by rules, BlogPosting schema | Exact "messages" match, edu authority | 2025 in title; no Indian language; no sources; generic lines |
| 4 | vedantu rose-day | About 1,840 words, 12 H2 / 24 H3 | Date first | Emoji bullets, Hindi quotes and shayari, 10 gifts, FAQ, Article schema | Broad intent, 2026 freshness | No Bengali; invents a "late 20th-century Western" origin; one-line girlfriend wishes; still 2026 |
| 6 | asianet web story | About 570 words, 15 slides | n/a | One quote per slide | News domain, web-story format | 2024; unsourced "Rumi" and "Unknown" quotes; duplicated slide; no Bengali |
| 11 | pratidintime | About 1,280 words, H2/H3 | Date in the dek | Colour meanings, Hindi quotes, captions | Regional news, freshness | No Bengali or Assamese; 2026; unsourced history |
| 12 | theecards (structure only) | About 8,000 words of page, 9 list H2s | n/a | Long English quote lists | Volume | No Bengali; no sources |

Measured: 0 Bengali characters on all 7 pages loaded. 5 of the top 10 carry 2020, 2024 or 2025 in the result title, and vedantu and pratidintime still say 2026. Weak in top 10: 10/10, because none answers the Bengali qualifier. 7 of these top-10 URLs also appear in the batch-1 rose-day-quotes-in-bengali SERP, which is a prior batch with a different keyword.

## Phase 2: gaps and angle

- Table stakes: short romantic lines for a girlfriend, the date, copy-friendly bullets.
- Gaps: Bengali script, Banglish and gloss; which poets are public domain (Nazrul is not); sourced lines with edition; lines tailored to her interests; why poems move people; where to put the key word; voice-note delivery; correct 2027 date (Sunday 7 Feb 2027).
- Fan-out became the H2s and FAQs: copyright and poets; why poems give goosebumps; lines by interest; comparison table; script vs Banglish vs voice; template fit; when it's wrong.
- Angle: this post wins by being the only post for the query that prints any Bengali at all, grouping 11 original and 3 copyright-checked lines by her interests, with a chills study turned into a placement tip.

## Phase 3: sources (all fetched)

1. Wassiliwizky et al. 2017, SCAN 12(8):1229–40, PMC5597896 (OUP, CC BY-NC). Full text read via the Europe PMC REST API. 27 poetry lovers; piloerection on video in 11 (40.7%); a follow-up of 30 non-enthusiasts found 76.7% had chills, including to unfamiliar poems; chills cluster at the ends of lines, stanzas and poems. jcheck: SCAN 0 posts in batch.
2. bn.wikisource: Jibanananda Das, "Banalata Sen" (Shreshtha Kobita, 1954, p. 48). The full text was read, and the poem has Banalata say "এতদিন কোথায় ছিলেন?" (apni).
3. bn.wikisource: Gitabitan Prakriti 79 "এসো নীপবনে ছায়াবীথিতলে" (1993 printing, p. 458).
4. bn.wikisource: Gitabitan Prem 142 "আমার পরান যাহা চায়" (pp. 326–7). Its second stanza imagines the beloved leaving.
5. en.wikisource Author:Jibanananda Das. He died in 1954, so his work is public domain wherever the term is life+71 or less; Banalata Sen (1942).
6. bn.wikisource লেখক:কাজী নজরুল ইসলাম (1899–1976). The page says most of his works are still under copyright and cannot be hosted, so Nazrul is excluded.
- Wiktionary word checks: বৃষ্টি, বই, গান, খিচুড়ি, ফুচকা, গোলাপ, পাতা, মিষ্টি, ছাতা. These are not linked.
- Tried and not used: the indiacode Copyright Act s.22 page (timed out), so the post does not state India's statutory term. Gitabitan Prakriti 129 was fetched but not used.
- Avoided reuse: batch-1 Tagore set (Prem 394, Prem 34, Prem o Prakriti 6, Gitanjali 88/6) and PMC6278217.

## Brief claims checked

- "Nazrul died 1976: check PD status" was confirmed. Bengali Wikisource says most of his work is in copyright, so he is excluded.
- The Rose Day 2027 date (Sunday 7 Feb) was confirmed as a Sunday by computing the calendar weekday (getUTCDay = 0); timeanddate was not fetched.
