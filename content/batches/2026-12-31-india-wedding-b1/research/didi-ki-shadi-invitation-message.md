# Research brief — didi ki shadi invitation message

Writer F, 31 December 2026. Row 26, PLAN slug `didi-ki-shadi-invitation-message`.

## Phase 0 — first-party data
facts.md (generated 2026-09-24, lines above the manual marker). Relevant: 48.3% phone opens; 38.5% password; 90.9% published; 11.1 average views (all-template average, NOT a wedding figure). No wedding-specific SubhSandesh measurement exists — none invented.

## Phase 1 — SERP (WebSearch, 31 Dec 2026)
Query: "didi ki shadi invitation message". The search tool serves a US/global index, not Google India; results were dominated by WeddingWire India (10 listings, several URLs redirecting to one page).

Top 10 as served:
1. weddingwire.in/wedding-tips/indian-theme--c4331
2. weddingwire.in/wedding-tips/invitation-message--c3829
3. weddingwire.in/wedding-tips/english-wedding-invitation--c3135
4. weddingwire.in/wedding-tips/indian-wedding-invitation-cards--c1355
5. weddingwire.in/wedding-tips/indian-wedding-invitations--c1895
6. weddingwire.in/wedding-tips/indian-wedding-invitation-message--c4011
7. weddingwire.in/wedding-tips/wedding-invitation-message--c1197
8. adobe.com/in/express/discover/messages/card/congratulations/wedding
9. urbancompany.com/blog/the-best-wedding-invitation-wording-ideas-for-friends
10. eduyush.com/blogs/lifestyle/marriage-invitation-message (also paperlesspost.com Indian wording, nerdbot.com)

Top 5 on-intent pages read in full (ctx_fetch_and_index):

| Page | Length / structure | Direct answer | What it does well | Why it ranks | Errors and gaps |
|---|---|---|---|---|---|
| WeddingWire "invitation-message" (c3829; c4575 redirected to the same page) | ~6,000 words; H2s WhatsApp / short / text / card messages; numbered templates; vendor ads between every block | None; buried after intro | Volume of templates; one sister block ("my beautiful sister", "Jija Ji") | Domain authority, "2027 season" title freshness | No Hindi/Hinglish didi lines; sister lines lean on "booze"; quotes pasted without source; no card structure by sender; no RSVP/function guidance; heavy vendor promotion |
| Urban Company "wording ideas for friends" | ~1,400 words, samples 1–n | None | Combined wedding+reception insert with baraat/hast milap times | Old authority | Dated 28 Aug 2018; friends only; unattributed "Once in a while…" quote; nothing for siblings |
| Eduyush marriage invitation message | ~5,000 words, 150+ numbered lines | Etiquette paragraph lists couple, date, venue, time, RSVP | Lists by relationship incl. "Brother's wedding messages" | Length, list format | Generic English one-liners ("From sibling rivalry to wedding felicity"); no sister-as-bride angle; no Hindi; no channel advice |
| Paperless Post Indian wedding wording | long, US product page blog | Partial | Formal/casual card layouts | US domain authority | US-centric (EST times, 2021 dates); vendor; no Hindi, no didi, no WhatsApp |
| Adobe Express congratulations | short | n/a | Hindi wish "Shaadi ki shubhkaamnayein" | Authority | Congratulations, not invitations; off-intent |

smartsmssolutions.com (PLAN evidence page) returned HTTP 403 — dropped, not retried.

## Phase 2 — gap analysis
- Table stakes: couple, date, venue, time, RSVP; WhatsApp versions; formal vs casual.
- Gap: nobody sorts didi-wedding lines by WHO sends (parents vs brother vs younger sister vs the bride herself) with Hinglish + meaning; nobody explains why the card is in the parents' names; nobody covers relatives abroad (time zone, livestream), gauna/reception-host wording, or what to do when a forward is the wrong choice.
- Stale: Urban Company 2018; Paperless Post 2021 examples.
- Fan-out: what to include; lines by sender; length/channel; one link for all functions; reception/vidaai wording; when not to use WhatsApp; Hindi+English; RSVP on WhatsApp; personal links; printing.
- Angle: wins by being the only post that sorts didi-wedding lines by sender and tone with Hinglish meanings, covers gauna/reception-host wording from a 2025 Rajasthan study, and pairs it with SubhSandesh's 48.3% phone-open measurement.

## Phase 3 — sources (all fetched)
1. DROPPED after drafting — sibling post hindu-wedding-card-matter-english already uses it for the same parents-as-hosts point; kept here only as a record. Raj A et al. 2026, Contraception and Reproductive Medicine (BMC, CC BY-NC-ND) — https://europepmc.org/article/PMC/PMC13041412 — full text read via Europe PMC REST (fullTextXML; the europepmc.org HTML page answers 403 to scripts). N=1,192 married women 18–30, rural Maharashtra (CHARM2 baseline). 15.5% primary decision-maker on partner, 9.4% on timing; uncles 29.8% and fathers 20.8% on partner selection; fathers 66.0% on timing; 80.9% arranged. Cite + link only (NC licence — no reuse of text).
2. Gopalakrishnan L et al. 2025, Pilot and Feasibility Studies (BMC, CC BY) — https://europepmc.org/article/PMC/PMC12619424 — full text read. Rajasthan pilot, 42 newly married women; NGO staff describe "gauna" or "aana": bride moves to in-laws' home months to over a year after the wedding.
3. McGregor, Oxford Hindi-English Dictionary via DSAL — दीदी dīdī "elder sister".
4. Platts 1884 via DSAL — जीजा jījā "A brother-in-law".
Searches tried (findpapers + Europe PMC): "north Indian Hindu wedding invitation customs kinship", sibling ritual obligation India, WhatsApp family groups India, kanyadan/laja homa, wedding invitation card India, kinship terms Hindi. No open-access paper on sibling roles in North Indian weddings found; sacred-texts.com (Grihya Sutra) answered 403 — dropped.

## Templates (wedding-template-spec.md)
Mandatory: Royal Indian Wedding (no RSVP, no music on guest link, 6 fixed functions, Add to Calendar, no ?to= links); Animated Shaadi Card (8 functions, RSVP email+dashboard/CSV, EN/हिं toggle, PNG 1080×1350 with QR); Wedding Invitation ✦ Premium (5 functions, RSVP always on, 20 photos, English + optional Hindi). Related: Royal Wedding Invitation ✦ (8 functions, Shri Ganesh default), Palace Door (guest PNG card, no QR), Luxury Reception Night (max 4 parts, reception only).

Regional-language lines: Hinglish transliteration + meaning; no native-speaker review.

## Phase 8 review (31 Dec 2026)
Gopalakrishnan 2025 gauna passage re-verified in Europe PMC full text. Cut forced 90.9%/11.1 facts and the first-party table column (moved to failed). Example date changed to Sun 14 Mar 2027 (was shared with chacha post). Personal-link wording corrected (Royal/Palace Door take a name list). Hinglish lines: no native-speaker review.
