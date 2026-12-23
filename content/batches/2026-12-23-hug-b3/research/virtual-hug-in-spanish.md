# Research brief — virtual-hug-in-spanish (row 41)

Keyword: virtual hug in spanish · phenomenon: virtual affection in Spanish-speaking cultures · writer I · 23 Dec 2026

## Phase 0
facts.md has no Hug Day, language or virtual-hug sender data. The miss-you "1,434 hug taps" line is already the point of hug-b1/virtual-hug-meaning and does not answer a translation query, so `factsUsed` is empty (structural fail, per brief). `npm run facts` not run.

## Phase 1 — SERP (23 Dec 2026)
serp-ddg.mjs → "no results parsed" (not retried). One WebSearch "virtual hug in spanish" (US index, not an Indian SERP).
Top 10: spanishdict.com ×9 (translate/examples: sending virtual hug, send a virtual hug, virtual hug, sending virtual hug, te envío un abrazo virtual, hug sent, abrazo mandado, sending hugs, sending hugs to you) · memrise.com phrasebook "the hug".

| Page | Structure | Answer position | Why it ranks | Lags |
|---|---|---|---|---|
| spanishdict translate ×2 | machine translation box + verb-phrase list | top | exact-match URL, dominant dictionary domain | 403 to our fetcher; judged from snippet: "enviar/mandar un abrazo virtual", no register, no alternatives |
| spanishdict examples ×3 | corpus example sentences | top | exact-match URL | one sympathy example ("Lamento que no te sientas bien. Te envío un abrazo virtual."); no guidance |
| memrise phrasebook | single phrase + audio | top | phrasebook template | "el abrazo" only; nothing on "virtual" |

Gaps (10/10 tool pages): no meaning of "abrazo virtual"; no alternatives (a la distancia, te mando un abrazo, abracito); no recipient/register guidance; no original lines; no emoji naming; no culture/research; no consent note.
Fan-out → H2s: ¿qué significa abrazo virtual?; 5 phrasings; why touch-greeting cultures needed the phrase (Lima study); 🫂 naming Spain vs Latin America; 14 lines by recipient; usted/tú; ask before a real hug; SubhSandesh pages (side option).

Sibling check: happy-hug-day-in-spanish (same batch) owns Feliz Día del Abrazo, abrazo/abrazote/apapacho/achuchón table, abrazo del oso, letter-closing history, "¿Te puedo dar un abrazo?", time zones, tú/usted FAQ. This post uses none of them (ask line is "¿Puedo abrazarte?", tú/usted is a short pronoun-agreement note, no FAQ). priorOverlap virtual-hug-meaning (emoji code points/versions, 2020 couples study, hug taps), virtual-hug-tagalog, virtual-hug-malay (word tables by dictionary) — this post's table is CLDR keyword lists by locale, a different design.

## Phase 2 — angle
Wins by being the only post that explains what "abrazo virtual" means, ranks five Spanish ways to send a hug by warmth, compares Unicode's Spain vs Latin American keyword lists for 🫂 🤗 😘 🥰, and grounds the need in a Lima study of 391 adults who stopped cheek-kiss greetings.

## Phase 3 — sources (all fetched 23 Dec 2026)
1. Borja-Villanueva CA et al. 2021, Rev Cient Odontol (Lima) 9(3):e070, Universidad Científica del Sur, PMC10919792 (europepmc) — full text (Spanish). n=391, Lima, 18–65, convenience sample via Facebook/WhatsApp. Cheek-kiss greetings considerably reduced 74.2%, reduced 14.3% (88/100); lip kisses considerably reduced 56%; smiles/voice largely unchanged. Measures loss, not virtual substitutes — stated in post.
2. Unicode CLDR Charts, Romance Annotations (latest) — es: 🫂 abrazo, adiós, despedida, gracias, personas abrazándose, saludo; es_419/es_MX/es_US: adds abrazarse, amistad, amor, reencuentro. 🤗, 😘, 🥰 also compared. Cross-checked against raw es.xml / es_419.xml on GitHub (not linked: github.com at domain cap).
3. Wiktionary "virtual" (Spanish) — senses: in effect not in fact; simulated in a computer; colloquial "best friend".
4. Wiktionary "abrazo" (Spanish) — hug, embrace; derived abracito, abrazote.
Vocabulary also checked in Wiktionary Spanish sections: distancia, mandar, enviar, fuerte, retraso, envío, huso horario, condición, despedida, reencuentro, amistad, lejos, abuela, pronto, cuenta. RAE DLE returned 403 for "virtual"/"distancia".
findpapers.mjs: "virtual hug COVID-19 Spain touch", "abrazo pandemic touch deprivation Spanish". Europe PMC direct: "abrazos AND (WhatsApp OR videollamada OR virtual)", "(Spanish OR Spain OR Mexico OR Argentina OR Colombia) AND (touch OR hug OR abrazo) AND (pandemic OR COVID) AND (video OR virtual OR digital)", "(Mexico OR Spain OR Latino OR Latina) AND 'physical affection' AND culture". Rejected: Frontiers items (banned), Sorokowska 2023 Sci Rep (in 8 posts), Current Psychology 2026 six-country DT study (no hug content).

Checks: capcheck/jcheck clean for this slug; verify-batch only factsUsed (structural); ngram 0.
