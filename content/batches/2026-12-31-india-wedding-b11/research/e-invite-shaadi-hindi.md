# Research brief — e-invite-shaadi-hindi

Keyword: "e invite for shaadi in hindi" (row 48, writer J). Written 2 January 2027.

## Phase 0 — first-party data
No language or wedding-page measurement in facts.md. Used: 48.3% phone views (27,725 of 57,456), as "just under half", all page types, to argue for checking Hindi letter wrap on phone and laptop. factsUsed = 1 (accepted structural fail).

## Phase 1 — SERP
Query as typed (WebSearch, US index served), 2 January 2027.

| # | Result |
|---|---|
| 1 | zeenews.india.com photo gallery, 10 invitation ideas |
| 2 | Indian wedding-portal tips, Hindu wedding invitation wording (c4087; banned portal, not named) |
| 3 | canva.com/hi_in shadi invitation cards |
| 4 | craftyartapp.com Ladki Ki Shadi Ka Card Matter In Hindi |
| 5 | craftyartapp.com wedding card shayari in Hindi |
| 6 | paperlesspost.com Indian wedding wording |
| 7 | portal c75 |
| 8 | portal c706 |
| 9 | manyavar.com card ideas |
| 10 | greenvelope.com blog |

| Page | Read result | Strengths | Errors / gaps |
|---|---|---|---|
| Zee News gallery | empty content (JS) | — | unreadable |
| Portal c4087 | ~3,500 words of templates + etiquette + FAQ | host/couple/venue etiquette list | "Hindu wedding wording" samples are English/Roman only for a Hindi query; no Devanagari; nothing digital |
| Canva hi_in | HTTP 403 (dropped, not retried, no UA spoofing) | — | — |
| Crafty Art template | product page, 1080×1920, paid, PDF/PNG/PSD/MP4 | format list | no wording, no guidance; fixed image text |
| Crafty Art shayari | same vendor gallery (not fetched separately) | — | — |

Fan-out: how to make a Hindi e-invite, Hindi wording, Devanagari typing, fonts, Hindi and English together, AI Hindi, share on WhatsApp.

## Phase 2 — gap and angle
Nobody explains how Hindi behaves on a digital page (toggle, what is translated, what is not), character limits in Devanagari, typing errors in names, or AI drafts. Angle in batchMeta.angle.
Overlap: sibling b11 `e-invitation-card-wedding-hindi` (order of card, hosts, vivah vs shaadi, dates/numbers in Hindi, image vs link) and b11 `wedding-invitation-captions-instagram-hindi`, plus b1 `vivah-nimantran-patra-hindi`, `wedding-invitation-message-hindi`, b10 `hindi-wedding-invitation-video-maker-free` (Unicode ch.12 for font breakage). This post's Unicode use is for character counting, a different point; no shared sections. ngram: only template-name runs remain.

## Phase 3 — sources
- Unicode UAX #29 (Unicode 18.0.0, 2026-09-01): grapheme clusters = user-perceived characters; क्षि = 4 code points, one cluster.
- WHATWG HTML, form control infrastructure: maxlength → "maximum allowed value length"; "maximum code-unit length".
- Unicode 16.0 core spec ch. 12: Devanagari consonants, independent vowels and dependent vowel signs "stored in logical (phonetic) order"; anusvara is a combining mark.
- Own measurement (2 January 2027, Node Intl.Segmenter 'hi'): शुभ विवाह 9/6; संगीत संध्या 12/6; स्वागत समारोह 13/8; शाम 7:30 बजे 12/10; ॥ श्री गणेशाय नमः ॥ 19/13 (code points / clusters). Phrases taken from wedding-template-spec.md.
Dropped: ACL CAWL 2023 "Distinguishing Romanized Hindi from Romanized Urdu" (aclanthology.org hit the 3-post cap when a sibling added it mid-write); Census of India language tables (not fetched; generic). Scholarly item fails honestly.

## Template facts used
Shared engine (Classic/Premium): EN/हिंदी toggle, fixed headings/buttons/forms switch, known function names auto-translate (Haldi→हल्दी, Mehendi→मेहंदी, Sangeet→संगीत संध्या, Reception→स्वागत समारोह, Wedding→शुभ विवाह), Hindi times "शाम 7:30 बजे", creator text stays as typed; Classic: English 900 / Hindi 700, Hindi page shows Hindi letter alone, Shri Ganesh off by default; Premium: Hindi on/off; Garden/Floral: "Opens in" हिन्दी, chips "Add Hindi", "Keep it short", Ganesh on by default; Shaadi Card Hindi 800, PNG with Ganesh line; Reception Hindi 700, no religious elements; no PDF anywhere.

Sample: Shubhra & Pratyush, Hajipur, Sunday 5 December 2027 (weekday computed); hosts Rekha and Aloke Ambastha, venue "Gulmohar Lawns" invented. Names grepped across b1–b12: unused. Hindi lines original, romanised, no native-speaker review.
