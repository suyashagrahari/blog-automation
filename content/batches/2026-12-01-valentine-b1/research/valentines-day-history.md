# Research brief: valentines-day-history (PLAN row 13)

- Anchor keyword (batchMeta.keyword): `valentines day`. The SERP measured is "valentines day history", which is what the post actually targets.
- Measured 2026-12-01. 3 WebSearch calls in total: 1 for the keyword SERP, 1 to find the Gutenberg/Skeat edition, 1 to find the Vatican News URL. The top 5 pages were fetched with ctx_fetch_and_index.
- Head-term flag: "valentines day" is a head term this domain cannot win. The post goes after the long tail instead: "valentines day history", "who was saint valentine", "did chaucer invent valentine's day", "valentine's day lupercalia myth".

## Phase 1: SERP, top 5

| # | URL | Words | Updated | Where the answer sits | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|
| 1 | history.com/topics/holidays/history-of-valentines-day-2 | 2,085 | 6 Feb 2026 | First paragraph | Brand authority, 2009 URL, table of contents, video, a sources list (OCA, Aleteia, The Conversation, Bourne 1725) | Still says "In 2026, it falls on Saturday". Repeats the 1415 Charles d'Orléans Tower valentine as fact. Quotes no primary text with line numbers. No Martyrology wording. No epilepsy patronage. |
| 2 | yahoo.com (Martha Stewart syndication) | 508 | undated | Buried after the Lupercalia scene-setting | Domain authority; the title matches the intent | States a Lupercalia "communal lottery" as fact. Says Gelasius "formally declared" 14 Feb. Cites nothing. |
| 3 | nbcnewyork.com/holidays/history-behind-valentines-day | 742 | 14 Feb 2025 | Second section | News authority; question-style H2s | Dates Chaucer to "1375". History.com is its only source. |
| 4 | ideas.hallmark.com/?p=129281 | not measured (fetch timed out) | 23 Jan 2025 | Third paragraph | Card-maker brand; bulleted legends; slideshow | Has Gelasius acting in "5 A.D." for a martyr of "3 A.D.". Says "In 1375". Commercial. No sources. |
| 5 | nationalgeographic.com/.../saint-st-valentines-day | not measured | 9 Feb 2023 | After the intro | Authority; names historians (Lenski, Oruch) | Not updated since 2023. Oruch is cited through a JSTOR paywall. No Middle English text. No Paston, Pepys or René attribution. |

Weak count: every one of the top 5 has at least one stale or wrong item. Positions 6–10 (proflowers, KQED, mymodernmet, thecollector, caymancompass) were judged from snippets only. Proflowers is a florist, so it is a competitor.

## Phase 2: gap

- **Table stakes:** the identity of the saint(s); Lupercalia; Chaucer as the first romantic link; Charles d'Orléans; printed cards and Howland; modern customs.
- **Gap (none of the 5 have it):**
  - the Middle English lines with line numbers from a named edition
  - the 1382 date and the reasoning behind it (Skeat)
  - the exact Martyrology wording, plus the Placidus 346–347 date conflict
  - the 1842 editor's attribution of the "Valentinée" rondel to René of Anjou
  - Paston 1477 and Pepys 1667
  - the name lottery traced to French and English Valentine customs (Goujet), not to Plutarch's Lupercalia
  - the epilepsy patronage
- **Stale data:** "1375" (2 pages); "In 2026" (1 page); a page last updated in 2023.
- **Fan-out queries, each mapped to an H2 or FAQ:** who was St Valentine; when did it become romantic; did Chaucer invent it; is it Lupercalia; what is the oldest valentine; why 14 Feb; did he marry soldiers; patron of epilepsy; first American cards; 2027 weekday.
- **Angle:** see batchMeta.angle.

## Phase 3: sources (all fetched and read on 2026-12-01)

1. **Vatican News, St. Valentin, Martyr on the via Flaminia (print page).**
   - Quotes the two Martyrology entries.
   - Puts the priest around AD 270 under Claudius Gothicus and the Terni bishop under Placidus, in office 346–347.
   - Concludes they were one person.
   - Links the lovers patronage to Chaucer.
   - The page shows no publication date.
2. **Tambourgi, Li & Sander, *Arq Neuropsiquiatr* 84(3), 7 Apr 2026, PMC13056432.** Peer-reviewed, CC BY 4.0. Full text read through the Europe PMC REST fullTextXML endpoint.
   - Martyrdom conventionally dated 269.
   - "Saint Valentine's disease" as a name for epilepsy.
   - Pilgrimages to Terni and the Rhineland, 15th–18th c.
   - International Epilepsy Day falls on the second Monday of February.
3. **Skeat (ed.), *Complete Works of Geoffrey Chaucer* vol. 1, Clarendon 1894 (archive.org OCR text).**
   - *Parlement* lines 309–310, 322, 386 and 680–683, and the colophon "in die sancti Valentini". The poem ends at line 699.
   - Skeat's chronology gives 1382, and he links the poem to the 1381 betrothal of Richard II and Anne of Bohemia.
   - The index also cites Compleynt of Mars, line 13.
4. ***Poésies de Charles d'Orléans*, Gosselin, Paris 1842 (archive.org posiesdecharles01dogoog).**
   - The ballade "Le beau souleil, le jour saint Valentin", read in full.
   - Charles was captured at Azincourt on 25 Oct 1415, aged 24.
   - The introduction attributes the rondel "Je suis desja d'amour tanné" ("Ma très doulce Valentinée") to René, roi de Sicile.
   - The glossary quotes Goujet on drawing lots on Saint Valentin's day.
5. **Gairdner (ed.), *Paston Letters* vol. III, 1872 (archive.org).** Letter 783, February 1477, Margery Brews to John Paston, with the "Voluntyn" address and signature. The year comes from Valentine's Day falling on a Friday.
6. **Plutarch, *Romulus* 21, Perrin translation (Perseus).** Describes Lupercalia as a purification feast with goats, a dog and thongs. There is no lottery and no Valentine.

Verified but not linked, to keep outbound links at 6:

- Pepys's diary entry for 14 Feb 1667 (archive.org diaryofsamuelpep0000unse_n7z9): Will Mercer, the name on blue paper in gold letters, and "it will cost me 5l."
- The Library of Congress Inside Adams post on Esther Howland (2016): born 1828; first *Worcester Daily Spy* advert in Feb 1850; cards at 5 cents to $1; $100,000 a year; cards existed in the US 50+ years earlier. The sibling valentines-day-cards already cites this URL.

Source checks:

- Gutenberg was returning HTTP 503 (maintenance), so the public-domain texts were read on archive.org and Perseus instead.
- Wikipedia is at the batch cap, so it is not used in the body.
- No predatory, Frontiers, SAGE, T&F or Elsevier sources. No competitor is linked.
- The findpapers searches run were "Chaucer Parliament of Fowls Valentine", "Saint Valentine medieval cult", "Lupercalia Valentine origins" and "valentine cards nineteenth century history". Only PMC13056432 was open access and on topic.

## First-party data (Phase 0)

There is no Valentine-specific data. The post cites five platform-wide lines: 5,199 pages, 48.3% opened on a phone, 90.9% published, 38.5% password-protected, and the 2.5-hour edit gap. They describe the modern form of the custom, not its history. The audit records this as a structural failure, as BRIEF §3 expected for history rows.

## Brief claims checked

- The PLAN angle has the Parlement at "c.1382". Skeat agrees (1382).
- The "1375" date that ranking pages print is contradicted by Skeat.
- The PLAN treats Charles d'Orléans as a writer of early valentines. The 1842 editor attributes the most-quoted "Valentinée" rondel to René of Anjou, so the post calls that attribution "Disputed".
