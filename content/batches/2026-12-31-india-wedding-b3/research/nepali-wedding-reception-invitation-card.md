# Research brief — nepali wedding reception invitation card (row 19, writer D)

## Phase 0 — first-party data
facts.md (2026-09-24, above marker): 48.3% phone views; 38.5% password use (invited-only reception). No reception/wedding/Nepali measurement → factsUsed = 2 (accepted).

## Phase 1 — SERP (WebSearch "nepali wedding reception invitation card", 2026-12-31; US index served)

| # | Page | Read? | Structure / answer | Why it ranks | Errors and gaps |
|---|---|---|---|---|---|
| 1–4 | zazzle (.com.au/.co.uk/.co.nz) Nepali cards | skimmed | product pages | retail authority, "Nepali" in title | banned; no wording; not reception-specific |
| 5 | etsy listing | 403 | — | marketplace | banned |
| 6 | risingnepaldaily.com/news/20149 (17 Dec 2022) | full | news feature | news authority | Kathmandu only; anecdote of 200 e-vites with voice messages for a reception; no guidance |
| 7 | craftyartapp.com Nepali invitation cards | full | template gallery + SEO text | exact match | banned maker; no reception wording; no Nepali lines |
| 8 | wikipedia Indian wedding invitations | full | encyclopaedia, multiple-issues banner | authority | nothing Nepali; nothing on reception cards |
| 9 | risingnepaldaily.com/news/26982 (20 May 2023) | full | opinion | news | generic e-vite advantages; Nepal only |
| 10 | adobe.com/in reception maker | full | 3-step maker | brand | banned; generic; pushes PDF/print |

Table stakes: hosts, couple, date/time/venue, RSVP; designs; e-vites cheaper/faster.
Gaps: no Nepali wording; no distinction between wedding and reception cards; no guidance on who hosts; nothing on joint/inter-community cards or post-court-marriage receptions; no head-count advice; no honest template comparison.
Fan-out: what to write; who hosts; Nepali word for reception; court-marriage reception wording; image download; events count; forwarded links; reply deadline; print.

## Phase 2 — angle
Only page separating reception vs wedding card via Turner (jagge vs satkār), with four wording sets (English + Roman Nepali) incl. joint inter-community and post-registration cards, a four-template comparison by numbers, and a sourced point on status pressure behind guest-list size.

## Phase 3 — sources (fetched 2026-12-31)
- Turner 1931, DSAL (exempt): jagge p.206 ("the pavilion in which the fire-ceremony of the Chetri marriage is performed"); satkār p.582 ("Entertainment, hospitality, welcome").
- Sinha & Subba 2022, HIMALAYA 41(1) (DOAJ; full PDF read, lines on inter-caste marriage): "strong opposition is to be expected if inter-caste marriage is held between an upper caste and lower caste"; couples may face social boycott. (Row 16 cites the same paper for the khukuri point — different claim.)
- Kathmandu Post, Ankit Khadgi, 18 Feb 2020 (not in this keyword's top 10; it was in row 16's SERP, where it is not cited): sociologist Lalita Bashyal, "wedding celebrations have always been a symbol of status".
- Rejected: PIB Speed Post tariff (already used in sister batches for the same point); India Code HMA page JS-gated (no Act quoted); food-waste searches (no on-subject OA paper).
No ₹ price is printed.

## Template facts (wedding-template-spec.md)
Reception: max 4 parts; gallery 24 + cover + 2 portraits; English 1,200 + second box 700; PNG 1080×1350, QR, .ics; tap-to-load embedded map; RSVP always on per part; music Reception Waltz / 9 songs / YouTube, no MP3; no religious elements; forwarded links keep ?to=. Premium 5 functions / 20 photos; Royal and Pampas & Peony 8 / 40; none offer a PNG on the live page. Shaadi card PNG always has Ganesh line; Royal Indian Wedding no RSVP.

## Audit notes
Roman Nepali lines original; no native-speaker review. No native script used.

## Phase 8 review (2026-12-31, reviewer D)
- Re-verified: Kathmandu Post 18 Feb 2020 (via ctx_fetch; plain python fetch got 403, no UA set) — quote "In our context, wedding celebrations have always been a symbol of status" exact, Bashyal at Madan Bhandari Memorial College; HIMALAYA lines on inter-caste marriage; Turner jagge/satkār.
- Fixed: unsourced "often by the groom's family" removed; HIMALAYA paraphrase restored to "upper caste and lower caste" and "boycott by family members"; KP framed as about Nepal with an India (Sikkim/Darjeeling/Assam) bridge; "swagat bhoj" no longer presented as the fixed term; one-sentence paragraph fixed; overlapping FAQs renamed.
