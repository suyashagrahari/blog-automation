# Research brief — valentine-week-days-in-indian-languages (PLAN row 148)

- **Target keyword / anchor:** valentine week list in english
- **Lane:** the 8 Valentine Week day names in English and in Hindi, Tamil, Telugu, Bengali, Marathi, Kannada, Malayalam, Gujarati (native script + transliteration; translated vs transliterated)
- **Phenomenon:** loanwords and English in Indian languages
- **Measured:** 2 December 2026, 1 WebSearch (standard, US). AI Overview not observable.

## Phase 0 — first-party data
facts.md (2026-09-24 vintage) has no language, script or Valentine data. Cited in the body, not in the first 150 words (brief §3: do not force): 48.3% phone opens (script-rendering advice), /bouquet-gf 1,190 pages (Rose Day link), love-gf 17,093 views (Valentine's link). **Gate fails honestly** for "2 in first 150 words".

## Phase 1 — SERP (top 10)
1. newsable.asianetnews.com web story (4 Feb 2025)
2. lokmattimes.com "Valentine's Week Full List 2025" (6 Feb 2025)
3. wikipedia.com/wiki/Valentines
4. indiatvnews.com 2026 list (403, also via r.jina.ai)
5. testpwa.zeenews.com 2024 schedule (host does not resolve; zeenews.india.com equivalent 404)
6. indiatvnews.com 2018 list · 7. dev.to/theunitedindian · 8. learningenglish.voanews.com · 9. geeksforgeeks · 10. marriage.com

| # | Covers | Why it ranks | Where it lags |
|---|---|---|---|
| 1 Asianet | 8 slides, one line per day + Feb date | exact "complete week list" title, list answer on slide 1 | 2025; no weekdays; ~300 words; no sources; no Indian-language names |
| 2 Lokmat Times | Claudius legend intro, then 8 days, rose colours | brand authority, "full list" match, byline | 2025; answer after legend intro; unsourced legend; no translations |
| 3 Wikipedia | general Valentine's Day | entity authority | doesn't answer the list query |
| 4 India TV | 2026 list (snippet only) | freshest, brand | unreadable (403); says 2026 |
| 5 Zee | 2024 schedule (title only) | brand, exact slug | dead page; 2024 |

**Weak count:** 5 of 5 lag (none shows 2027; none gives a single day name in an Indian language; 2 unreadable).
**Table stakes:** the 8 days in order with dates. **Gap:** no top page gives the names in Indian languages or says which are translated vs borrowed; none dated 2027.
**Overlap gate:** 2 shared top-10 URLs with b1 `valentine-week` (dev.to, marriage.com); 0 with `valentine-week-list-2027`, `valentine-week-in-hindi`, `happy-valentines-day-in-different-languages`. Under 4.
**Prior posts read:** b1 `happy-valentines-day-in-different-languages` (28 greetings, research table on L1 vs L2) and `valentine-week-in-hindi` (Hindi body, day/digital-option/platform table). No line, table design or source reused.

## Phase 2 — angle
Wins by being the only page for this query that gives all 8 day names in 8 Indian scripts with transliteration, marks each translated or borrowed against Wiktionary/Wikidata, and counts native-word coverage (Kiss 8/8, Rose 7/8, Promise 6/8, Hug 5/8, Propose 3/8, Chocolate 0/8, Teddy 0/8). Fan-outs: "X day in Hindi/Tamil/…", "Valentine's Day in Telugu/Bengali", "why English names", "which to write".

## Word verification (en.wiktionary raw entries + Wikidata labels, 2 Dec 2026)
- Rose: hi/mr गुलाब, gu ગુલાબ, bn গোলাপ (all Persian), ta ரோஜா (Portuguese rosa), te గులాబి, kn ಗುಲಾಬಿ; ml only the loan റോസ് (translation table).
- Kiss: hi/mr चुंबन, gu ચુંબન, bn চুম্বন, ta முத்தம், te ముద్దు, kn ಮುತ್ತು, ml ചുംബനം (ta/te/kn cognates noted in Wiktionary).
- Promise: hi वादा (Arabic)/वचन, mr वचन, bn প্রতিশ্রুতি, ta சத்தியம் (promise, oath), te ఒట్టు (oath), ml വാഗ്ദാനം. kn ಭರವಸೆ = "hope" (rejected); gu વચન no entry → cut.
- Hug: hi आलिंगन (formal), झप्पी; mr मिठी; gu આલિંગન; te కౌగిలింత; ml ആലിംഗനം. ta/bn/kn not found → cut. हगना = defecate (verified).
- Proposal: hi प्रस्ताव, bn প্রস্তাব, gu પ્રસ્તાવ; others not found → cut. Wikidata Q7250378 bn label প্রস্তাব দিবস.
- Chocolate: loan in all 8 (bn/gu entries say from English); Wikidata Q195 labels.
- Teddy: Wikidata Q213477 labels ta டெடி கரடிக்குட்டி, te టెడ్డీబేర్, bn টেডি বিয়ার, kn ಟೆಡ್ಡಿ ಬೇರ್, ml ടെഡി ബെയർ; hi label is Latin script.
- Valentine's Day (Wikidata Q37587): hi वेलेण्टाइन दिवस (wiki title वैलेंटाइन दिवस), ta வேலன்டைன் நாள் (alias காதலர் தினம்), te ప్రేమికుల రోజు, bn ভালোবাসা দিবস, mr व्हॅलेन्टाईन्स डे, kn ಪ್ರೇಮಿಗಳ ದಿನಾಚರಣೆ, ml വാലൻന്റൈൻ ദിനം (alias വാലന്റൈൻസ് ദിനം), gu વેલેન્ટાઇન્સ ડે.
- Hindi homographs: रोज़ = daily (Persian روز), किस = oblique of क्या.
- Loan-form spellings (रोज़ डे etc.) are phonetic; no usage corpus was available — flagged in structuralLimitations.

## Phase 3 — sources
1. Sengupta et al., Humanit Soc Sci Commun 11:606, 10 May 2024, CC BY — https://www.nature.com/articles/s41599-024-03058-6 — 262,578 tweets / 16,710 handles (Delhi, Mumbai), code-mixed share 42% (2015) → 60% (2020), stable after. Peer-reviewed, open access, full text read via r.jina.ai (direct fetch hit a JS challenge).
2. Bali, Sharma, Choudhury, Vyas, ACL Code-Switching Workshop, 25 Oct 2014 — https://aclanthology.org/W14-3914.pdf — 6,983 posts; 23.7% of Hindi matrices have ≥1 English embedding; borrowing/mixing continuum; vote/party/team ambiguous. Full text read.
3. Wikidata Q37587, Q7250378 (labels; undated).
4. en.wiktionary ரோஜா, रोज़ (cap-exempt dictionary).
Searches tried (findpapers): "English loanwords Hindi", "English borrowing Indian languages code-mixing", "loanwords Tamil English", "Hinglish code-mixing", "lexical borrowing Bengali English", "transliteration Indian languages Roman script". Rejected: Ilomata "English Loanwords in Tamil" (venue doubtful), ELT Journal 2011 (paywalled), SSRN preprints.
No generic context statistic. No Wikipedia body link. No competitor cited.
