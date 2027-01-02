# Research brief — separate-invitation-link-each-function

Keyword: "separate invitation link for each function" (row 46, writer J). Written 2 January 2027.

## Phase 0 — first-party data
facts.md (2026-09-24 block) has no wedding-template measurement. One line answers a reader question here: 38.5% of creators password-protect their page (2,000 of 5,199), used in the forwarding section with an explicit all-page-types caveat. 48.3% phone, 90.9% published and 11.1 views were not used: they do not answer how many links to make. factsUsed = 1 (accepted structural fail).

## Phase 1 — SERP
Query: `separate invitation link for each function wedding India` (WebSearch, US index served; India not selectable), 2 January 2027.

| # | Result | Type |
|---|---|---|
| 1 | US wedding-portal forum thread "Separate RSVP for each event" (25 Jan 2014) | forum (portal banned by BRIEF) |
| 2 | evite.com Indian wedding invitations | category page + FAQ |
| 3 | urbancompany.com/blog/?p=43986 | resolved to blog index |
| 4 | urbancompany.com/blog/?p=43988 | blog index |
| 5 | withjoy.com multi-event guest lists for Indian weddings (8 Jul 2026, upd. 2 Dec 2026) | vendor blog |
| 6 | manus.im Indian Wedding Invite & RSVP (Hindi) | AI site template |
| 7 | peerlist.io Invitima | project page |
| 8 | happiffie.com custom wedding websites Hyderabad | vendor page |
| 9 | zola.com couple FAQ | couple site |
| 10 | paperlesspost.com Indian wedding wording blog | vendor blog |

Top 5 read (ctx_fetch_and_index):

| Page | Length / structure | Direct answer | Strengths | Errors and gaps |
|---|---|---|---|---|
| Forum 2014 | question + short replies | none | real Indian need: close family first 2 days, everyone later | 12 years old; product tips only; no method |
| Evite | ~1,000-word FAQ under a card grid | FAQ: "many couples send separate invitations for each event" | mentions duplicating invitations per event | pushes one-per-event by default; no guest-circle logic; no forwarding; US product |
| Urban Company ?p=43986 | blog index | — | — | no article served (unreadable) |
| Joy | ~1,800 words, H2s by problem, timeline table, guest ranges per function | para 2: master list + per-guest visibility | best page: guest ranges by function, timeline | assumes per-guest logins/visibility; no WhatsApp forwarding; no merging of replies across pages; US vendor |
| manus.im | ~900-word product story | none | per-ceremony RSVP and meals demo | AI demo; no planning method |

Why they rank: brand authority (Evite, Joy), exact-match Indian multi-event wording, forum freshness signals. Fan-out sub-queries: how many links, how to hide functions from some guests, forwarding, RSVP per function, reception-only invitation, wording per link.

## Phase 2 — gap and angle
Table stakes: per-function details (date, time, venue, dress code), per-event RSVP, guest lists differ by function.
Gaps: nobody says the unit is the guest circle, not the function; nobody covers forwarding leaks on WhatsApp; nobody explains adding up replies from separate pages; no copyable lines per link; no honest statement of what a link-based page cannot hide.
Angle (batchMeta.angle): the only page that turns "a link for each function" into a guest-circle ledger, states per design function limits and forwarding behaviour, and shows the RSVP merge.

Overlap check: b9 `separate-invitation-each-wedding-function` (two-link method, wording per function, template per circle) and b9 `one-link-all-wedding-functions-invitation` were read by H2 and sources. This post avoids their framing: ledger by household, forwarding per design, CSV merge and de-duplication, reply-by caveat. ngram.mjs: 0 shared 8-grams after rewrites.

## Phase 3 — sources
- Garland et al. 2026, npj Complexity (DOAJ: single anonymous peer review), full text via Europe PMC PMC12827046: WhatsApp "experimented with limiting mass message forwarding to slow down virality, particularly in regions like India"; Melo et al. modelling. Perspective paper, no Indian sample. Used for why personal forwards still leak.
- Microsoft Support, Find and remove duplicates: Remove Duplicates permanently deletes; copy first.
- LibreOffice 26.8 Help, Removing Duplicate Values: Standard Filter → No duplications → Copy results.
Rejected: RFC 4180 (already used for the CSV point in free-wedding-website-rsvp-india); WhatsApp FAQ pages (client-rendered, text not retrievable without a browser, so unverifiable); Joy/Evite (competitors in top 10); SAGE WhatsApp-group paper (banned publisher).
Scholarly searches tried: Europe PMC `"Indian wedding"`, `(wedding OR marriage) AND India AND guests`, `"audience segregation"`, `"context collapse"`, `WhatsApp AND forwarding AND India`; Crossref `Indian wedding guests social obligation invitation kin network`. No OA study of wedding invitation links found.

## Template facts used (wedding-template-spec.md)
Premium 5 functions / 20 photos / RSVP always on; Classic 5 functions, RSVP per function, list-of-names personal links; Garden and Floral 8 functions, no share bar on live page; Shaadi Card 8 functions, PNG 1080×1350, forwarded link drops ?to=; Reception 4 parts, RSVP always on, keeps ?to= when shared; edit after publish for Classic/Premium/Garden/Floral (shared engine rules); reply-by is text only and form stays open (Classic/Premium shared engine); no guest-list upload, no open tracking; replies by email + dashboard + CSV, never WhatsApp.

Sample names/city/dates (Bhairavi, Lakshay, Bhiwani, 22–25 April 2027) grepped across b1–b12: unused. Weekdays computed with Python.
