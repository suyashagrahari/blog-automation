# Research brief — walima invitation in arabic (row 26, writer F)

Keyword: "walima invitation in arabic" · intent: wording · date 1 January 2027 · WebSearch served a US index (India not selectable).

## Phase 0 — first-party data
facts.md (above the manual marker, 2026-09-24) has no wedding, walima or Arabic measurement. Two site-wide facts genuinely help: 48.3% phone views (used to say "preview Arabic on a phone", stated as all shared pages) and 38.5% password use (used for the "never put the password in a forwarded message" advice). No third fact fits without forcing: recorded as a structural fail.

## Phase 1 — SERP (top 10, 1 January 2027)
1. zola.com traditional Muslim wedding invitation (US stationery seller, banned)
2. zola.com same article, second URL
3. wikipedia.org Walima
4. paperlust.co Muslim wedding invitations (printer blog, banned)
5. paperlust.co ?p=15583 (same)
6. en.wikipedia.org Arab wedding
7. seekersguidance.org fiqh of the walima (Hanafi fatwa)
8. islamqa.org/hanafi/daruliftaa/7670 (same fatwa)
9. dorar.net/en/feqhia/372 (HTTP 403 to a plain fetch; dropped)
10. wikiwand Walima mirror; below: zazzle listings, theknot Arab traditions

| Page | Length / structure | Direct answer | What it does well | Errors and gaps |
|---|---|---|---|---|
| zola.com | ~2,000 words; H2s: what wording, quotes, samples | Buried after shop grid | Host etiquette, Bismillah transliteration, English samples | No Arabic text at all; three verse quotes with no translator; US-centric; nothing walima-specific in Arabic |
| paperlust.co | ~4,500 words, tables, FAQ | "At a glance" box near top | Arabic-vs-English element table; calligraphy styles; walima-only English sample; send-ahead timing | Hadith quoted without collection reference; only Arabic shown is the Bismillah; US venues and Hijri-date advice without method; no India context |
| wikipedia Walima | ~700 words | First line | Definition, timing debate | No card wording |
| seekersguidance.org | ~2,500 words fatwa | Definition first | Etymology (walam = to gather), Bukhari hadith, timing, invitation ethics | A ruling page; no card wording |
| islamqa.org 7670 | Same text as above with hadith numbers | Same | Same | Same |

Why they rank: brand authority (Zola), long-form completeness and tables (Paperlust), encyclopedia and fatwa authority for the word "walima". Format match is weak: nobody supplies Arabic walima wording.

## Phase 2 — gap analysis
- Table stakes: Bismillah, a Quran verse with reference, the Nikah/Walima distinction, host naming, bilingual layout.
- Gaps: no Arabic invitation phrase anywhere; no closing line; no verb-agreement warning; no study of Arabic cards or wishes; no Indian-guest angle (Arabic for prayer, Urdu/English for addresses); no digital one-link option; verses given without Arabic text or translator.
- Fan-out: how to write walima in Arabic; best verse; whole card in Arabic?; "you are invited" in Arabic; what guests reply; does the template show Arabic; which template for a walima-only evening; bride's name; digital vs printed.
- Angle: see batchMeta.angle.

## Phase 3 — sources (all fetched 1 January 2027, plain fetch, no User-Agent set)
1. Al-Zubaidi, N. (2017) "Wedding Invitation Genre: Communicating Sociocultural Identities of Iraqi Society", Lublin Studies in Modern Languages and Literature 41(1). Full PDF read (journals.umcs.pl). 250 Iraqi cards, MSA, 1995–2015, Muslim couples. Used ONLY for the two Arabic phrases and the 30% bride-name omission. Sister batch b1 (best-compliments-wedding-card-meaning, shadi-card-par-upahar-na-laye-kaise-likhe) cites it for the seven-move counts and the 8% notification; b4 for design variety and titles — those points are deliberately not repeated. Not in DOAJ (API checked), so it is a subject source, not the scholarly item.
2. Ramajo Cuesta, A. (2017) "Expressing best wishes in Arabic: room for pragmatic failure?", Al-Andalus Magreb 24: 175–186. Full PDF read (revistas.uca.es). DOAJ-listed, double anonymous peer review (DOAJ API). Questionnaire, female Arab speakers 18–36, GCC + Syria + Palestine, collected in Abu Dhabi; sample size NOT stated (the post says so). Scholarly item.
3. Quranic Arabic Corpus, 51:49 and 1:1 Pickthall translations (corpus.quran.com); Arabic text from Tanzil quran-simple via api.alquran.cloud (1:1 and 51:49). quran.com is at the domain cap, so it was not used.
4. Wiktionary وليمة (exempt reference).
Rejected: Indian J Psychiatry 2013 (PMC3705692) — read; its Islam section carries unsourced conversion claims and outdated talaq description, unsuitable. El Harakah 2025 Cerenti walima paper — server TLS chain broken, could not read. JLTR, IJEL, Academy Publication, CCSE journals — not DOAJ. seekersguidance/islamqa/dorar — top 10.

## Template facts used (wedding-template-spec.md, read 31 Dec 2026)
/reception: max 4 events, keeps ?to= on forwarded links, guest PNG 1080×1350, RSVP always on (email + dashboard CSV), English + Hindi, no religious elements. /muslim-wedding-invitation: 7 quick-add presets incl. Walima, Duas wall, English + Urdu (Nastaliq), no Arabic mode or Hijri date, default 30:21 in Urdu translation, custom verse shows as typed, Bismillah switchable, forwarded link drops ?to=. /wedding-invitation-premium: ornament Rings/None makes default note neutral, max 5 functions. /garden- and /floral-: North-Indian Hindu art, Shri Ganesh on by default (switchable). No PDF anywhere; no WhatsApp RSVP.

## Notes
- Arabic native script used only for short standard lines verified on a source (Bismillah, 51:49, the two corpus lines, وليمة, three wish formulas). Transliterations and all English lines are the writer's own; no native-speaker review.
- No dates given (no muhurat/Hijri claims), so no weekday checks were needed.
- Wikidata QIDs verified by wbgetentities: Q2741263 Walima, Q13955 Arabic, Q1192278 Wedding invitation, Q273639 Basmala, Q428 Quran, Q2751419 Marriage in Islam.

## Phase 8 review (2027-01-01, reviewer F)
- Re-verified by fetch: see the post's auditReport and honestAssessment. Cross-cluster H2/FAQ duplicates renamed; Premium ornament wording corrected to "any ornament other than Ganesha (Lotus, Rings, None)"; forced 90.9% figure cut where it did not answer the reader; unsourced generalisations softened.
- Verified: Pickthall 51:49 exact on corpus.quran.com; Al-Zubaidi PDF (400 collected, 250 analysed, 1995–2015, all Muslim couples; 30% bride name omitted; glosses exact); Ramajo Cuesta PDF (Abu Dhabi questionnaires, women 18–36, GCC + Syria/Palestine; الله يبارك فيك listed among common responses for Qatar/Bahrain/Kuwait). Fixed the part-split sentence that contradicted the table; verb-agreement claim softened (VSO order keeps the verb singular; gloss names "the guardians").
