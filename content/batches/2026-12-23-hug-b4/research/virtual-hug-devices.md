# Research — virtual-hug-devices (row 21, keyword "virtual hug device")

## Phase 0 — first-party data
facts.md (2026-09-24 block) holds no hug-device or Hug Day data. No line answers how hug gadgets work, so none is used (factsUsed = []). Accepted structural fail per BRIEF.

## Phase 1 — SERP (24 Dec 2026)
`scripts/serp-ddg.mjs "virtual hug device" --region in-en` parsed nothing. One WebSearch "virtual hug device India" (US index, not Google India).

Top 10 (order returned): pressreader Free Press Journal 2021 (paywall); darpanmagazine (2014 IANS Frebble copy); bibliotecadigital.ipb.pt thesis PDF (off-intent); voicendata Hug smartwatch (off-intent); business-standard 2014 IANS Frebble; analyticsindiamag haptic armband (two URLs); digitaltrends Parihug (CES 2016); hydkhabar; trendhunter Heartfelt (2021). CuteCircuit HugShirt page also returned (position 11) and was read.

| Page | Main points | How written | Why it ranks | What it misses |
|---|---|---|---|---|
| business-standard (IANS, Jul 2014) | Frebble hand-squeeze pod for Skype; Kickstarter | 250-word wire news, answer in para 2 | Domain authority, exact "feel your lover's hand" phrasing | 12 years old; no evidence; product status unknown |
| analyticsindiamag (2021/22) | Haptics definition; USC/Stanford armband research; Lechal shoes | 900-word explainer, Atwood quote | Topical "haptic armband hug" match | No device comparison; no consumer advice; no consent |
| digitaltrends Parihug (Jan 2016) | Paired bear vibrates when squeezed; founders met at hackathon; LDR origin | First-person CES hands-on | Brand authority, hands-on tone | One product; 2016; no study |
| trendhunter Heartfelt (Mar 2021) | Lexus Design Award concept reading body temperature | 150-word trend blurb | Exact "send virtual hugs" title | Concept only, not buyable; no evidence |
| cutecircuit HugShirt | 12 actuators, app, real-time or recorded hugs, invented 2002, TIME 2006 | Maker landing page with FAQ | Brand + exact product | Maker claims only; no independent evidence |

Weak: 9 of 10 (stale, off-intent, paywalled or single-product news). Table stakes: name real products, explain pairing via app, LDR use case. Gaps: device-type comparison; actual study results (incl. null results); faint-signal problem; consent/removability/app data; no-hardware alternative.

Competitors in the top 10 are not cited or linked (CuteCircuit named without a link; its 12-actuator figure labelled as the maker's claim).

## Phase 2 — angle
Wins by being the only result that sorts hug devices by what they transmit and checks each type against peer-reviewed evidence.

## Phase 3 — sources (all fetched 24 Dec 2026; europepmc cap-exempt; journals checked)
- Erk, Toet & Van Erp 2015, PeerJ (PeerJ Inc., OA CC BY) — PMC4636404. Full text read. N = 37 (23 F/14 M, 19–50), TNO Netherlands; Frebble squeeze vs visual feedback; no difference in sadness recovery, affect or trust; introverts / low touch receptivity felt better understood with touch. Scripted partner.
- Vasseur et al. 2024, Nursing Reports (MDPI, OA CC BY) — PMC10885019. Full text read. 5 devices (Hey bracelet, hug pillow/robot, warm hand, weighted collar, music strap), 3 Dutch care facilities, early 2021, 14 care professionals; bracelet/pillow signals too subtle; held objects preferred over worn ones (control).
- de Lagarde et al. 2025, PNAS (OA CC BY-NC-ND) — PMC12087968. Abstract only: 4 online experiments; sonified touch gestures and 6 emotional intentions recognised above chance.
findpapers queries: "haptic mediated social touch", "mediated social touch device hug", "remote touch long-distance couples haptic". Rejected: Frontiers papers (banned), PLOS ONE tactile emoticons (journal full in batch), PMC7795437 (used by virtual-hug-meaning), Hugvie PMC8301655 (used by virtual-hug-ai for the gadget point).
Prior-use grep: none of the three IDs appear in any content/batches/*/blogs/*.json before this post.

## Overlap
priorOverlap read (H2s + sources): virtual-hug-meaning, virtual-hug-tagalog, virtual-hug-malay; also virtual-hug-ai (has a Hugvie gadget section — not repeated). ngram.mjs: 0 shared 8-grams.
