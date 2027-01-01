# Research — parsi-wedding-invitation-cards

Keyword: parsi wedding invitation cards · intent: create · writer A · 1 January 2027

## Phase 1 — SERP (WebSearch, US index served; "India" added; 1 Jan 2027)

| # | Result | Type | Notes |
|---|---|---|---|
| 1 | paperlesspost.com/cards/category/indian | product category | no Parsi content |
| 2 | blog.indianweddingcard.com/?p=102 (31 May 2012) | card-shop blog, ~1,000 words | one generic Parsi sentence ("exhibit the splendor and magnificence of rich Parsi culture"); no detail, no wording |
| 3 | m.indiamart.com wedding invites | vendor listings | generic cards, price listings (not usable per BRIEF) |
| 4 | paperlesspost.com Indian wording guide (18 Jan 2024, ~2,300 words) | wording guide | Hindu-centred: Ganesh, sangeet, mehendi; no Parsi, no lagan |
| 5 | paperlesspost.com Indian category p2 | product | — |
| 6 | paperlesspost.com Indian wedding group | product | — |
| 7 | venuelook.com card guide | vendor blog | says Parsi cards differ from Hindu ones, gives nothing Parsi |
| 8 | sites.google.com Vapi card shop | shop | — |
| 9 | paperlust.co Indian listing | product | — |
| 10 | zazzle.com Indian invitation | product | — |

Top 5 read in full: #2, #7, #4, #3, #1. Why they rank: domain authority and broad "Indian wedding card" matching; none is on-intent for Parsi cards.
Structure: #4 has H2s by function (sangeet, mehendi, wedding, reception) with sample blocks, no table, no FAQ schema; #2 is a 2012 list of card styles by religion; #7 a generic how-to-choose list.
Errors/gaps: no lagan time, no baug/agiary venue, no separate dinner line, no Gujarati line, no format comparison, nothing on relatives abroad or WhatsApp personal links; #4 assumes Hindu rituals; #2 unsourced generic praise.

## Phase 2 — Gap and angle
Table stakes: what to include, wording samples, design cues. Gap: everything Parsi-specific (7 lagan details, what to leave out, dinner line, Gujarati transliteration), a capability comparison (printed / image / link), sending plan with password etiquette.
Angle: see batchMeta.angle. Fan-out: what to include; English or Gujarati; symbols; who hosts; dinner line; WhatsApp; printing; which template; password; how early.

## Phase 3 — Sources (all fetched 1 Jan 2027)
- Chaubey et al. 2017, Genome Biology 18:110 — https://europepmc.org/article/PMC/PMC5470188 (full text; OA; peer-reviewed). Sanjan settlement, 7th-century migration, ~1,200-year admixture, "like sugar in milk", Parzor ~69,000 Zoroastrians in India.
- Joshi et al. 2015, Indian J Endocrinol Metab 19(5):680-682 — https://europepmc.org/article/PMC/PMC4566354 (full text; DOAJ journal). Major life events birth/Navjot/marriage; wedding menu incl. lagan nu custard; "Fasts are absent, and feasts abound."
- V&A O486369 — https://collections.vam.ac.uk/item/O486369/ (record via V&A API). Parsi sari made in China; black ground + Chinese embroidery mark it as Parsi.
Tried and dropped: India Code (Parsi Marriage and Divorce Act 1936) — indiacode.gov.in serves a JS shell to plain fetches, so the Act is not quoted in this post; iranicaonline.org returned 403 (dropped, no workaround).
Prices: no ₹ figures used (vendor listings excluded by BRIEF lesson 16d).
Regional line: Gujarati transliteration "Aapni hajri amara mate aashirvad chhe" — no native-speaker review; no Gujarati script printed.
Dates checked by script: 21 Feb 2027 = Sunday; 27 Feb 2027 = Saturday; 7 pm IST = 1:30 pm GMT (London, February).
Wikidata QIDs verified via wbgetentities: Parsis Q200263, Wedding invitation Q1192278, Zoroastrianism Q9601, Sari Q172827.


## Phase 8 review (2027-01-01)
- Re-verified by fetch: Europe PMC full text of PMC4566354, PMC5470188, PMC3705692, PMC13649809 (via pmc.ncbi.nlm.nih.gov); Modi 1922 djvu text on archive.org; SriGranth Ang 773/774/788 (Gurmukhi, transliteration, translation exact); V&A O164878 API record.
- Subject/swap test: medical/genetics papers kept only for one labelled, non-medical community fact; all genetic-admixture, health and demographic (marriage-age, population) statements cut. 90.9% (and where forced, 38.5%) first-party figures cut.
- Regional-language lines: no native-speaker review.

## Phase 8 follow-up (1 Jan 2027, rule 17)
- Rule 17: no medical, genetic or disease-risk study about a community may be cited, even for one history fact. Removed PMC5470188 (Chaubey et al. 2017, population genetics) and PMC4566354 (Joshi et al. 2015, endocrinology) from body, keyTakeaways, batchMeta.sources, angle and structuredData citation. The Parzor figure (about 69,000 Zoroastrians in India) was dropped with them.
- Replacements (fetched 1 Jan 2027): Modi 1922 (archive.org/details/religiousceremon00modi, djvu text, ch. II) — marriage celebrated "not quietly, but with some eclat", before an assembly (Anjuman) "who can bear witness to the event". Harvard Pluralism Project (pluralism.org/zoroastrians-in-india-and-iran) — refugees, many from Pars, "first began arriving in 936 to Sanjan, Gujarat". V&A O486369 kept.
- Caps after edit: pluralism.org 3 posts (navjote, this, wear), URL 2 posts; archive.org exempt; V&A unchanged. capcheck, jcheck clean; ngram 0; verify clean for this slug. Body 1,686 words, 10 FAQs.
- Scholarly OA item stays failed (structural), why rewritten: no peer-reviewed source remains. honestAssessment rewritten.
