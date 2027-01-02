# Research brief — e invite wedding website (row 1, writer A)

## Phase 0 — first-party data
facts.md has no wedding-specific line. Two platform-wide lines answer this reader: 48.3% phone views (stated as all shared pages) and 38.5% password use (used where the post discusses the password option). 90.9% / 11.1 not used (they do not answer a website-building question). factsUsed = 2 → accepted structural fail.

## Phase 1 — SERP (WebSearch, 1 January 2027; US index served, "India" added)
| # | Page | Notes |
|---|---|---|
| 1 | wedmegood.com — How to Make a Wedding Invite (21 Apr 2026) | ~350 words, sales page for WedMeGood e-invites + card-designer directory; H2s = "Create e-invites", "Find designers", "Why WedMeGood"; no steps, no table, no FAQ. Ranks on domain authority. |
| 2 | wedmegood.com — 10 amazing e-invitation templates (10 Sep 2021) | Instagram embeds of studios + template screenshots; pandemic framing ("past year and a half"); stale. |
| 3,5 | wedmegood.com AMP duplicates | — |
| 4,8 | lbb.in — websites for wedding e-vites (undated, c. 2020) | Long list: Paperless Post, Minted, Wedding Wishlist, Canva, Greetings Island, studios. Format-of-delivery notes are useful; prices dated (Paperless Post coins in USD, "INR 60/card"); US tools unsuited to multi-function Indian weddings. |
| 6 | fiverr.com gig | product page |
| 7 | evite.com Indian wedding gallery | US template gallery, 23 designs; RSVP tracking via Evite |
| 9 | peerlist.io Invitima | product page |
| 10 | manus.im template | product page |
Fifth page read: urbancompany.com wedding invite wording guide (position 13) — wording samples with 2017 dates; no website guidance.

Why they rank: brand authority (WedMeGood), list format (LBB), product-gallery intent match. Errors/gaps: stale years and prices; no explanation of what a wedding website must contain; no WhatsApp sending guidance (forwarding limits, personal links); nothing on elders/accessibility; no honest limits; no comparison with concrete values.

## Phase 2 — gap and angle
Table stakes: what an e-invite is, formats, sharing on WhatsApp/email, design choice. Gap: a build checklist, design choice by real function limits, dated WhatsApp limits, accessibility for older guests, honest list of what a link cannot do. Fan-out: what is a wedding website / vs PDF; what to include; how to make; which design; how to share on WhatsApp; elders; downsides. Angle in batchMeta.angle.

## Phase 3 — sources (all fetched 1 January 2027)
- europepmc.org PMC12827046 — Garland et al. 2026, npj Complexity (CC BY, full text read): WhatsApp experimented with limiting mass forwarding "particularly in regions like India"; forwarding limits as a classic friction example. (Replaced the two WhatsApp blog posts after blog.whatsapp.com hit the 3-post domain cap.)
- w3.org/WAI/older-users/ — age-related declines in vision, dexterity, cognition (cap-exempt domain).
- support.google.com/youtube/answer/171780 — age-restricted videos cannot be watched on most third-party sites.
Scholarly: npj Complexity 2026 (above); no study of Indian wedding e-invites found.

## Template facts used (wedding-template-spec.md)
Elegant: 5 functions, 12 photos, jharokha, EN 900 + HI 700, AI writer. Premium: 5 functions, 20 photos, 5 story moments, ornament Ganesha/Lotus/Rings/None. Royal: 8 functions, 40 photos, gateway with jaali and elephants. Shaadi Card: PNG with QR + Ganesh line, .ics, guest voice notes. Palace Door: 8 functions, PNG without QR, share bar. Reception: max 4 parts, PNG. All: no MP3 upload, no PDF, RSVP by email + dashboard/CSV, ?to= links one at a time, no guest-list upload, no open tracking. "Edit after publishing" deliberately not claimed (BINDING lesson 16c).

## Phase 8 review (1 January 2027, reviewer A)
- Body had 0 inline outbound links although 3 sources were registered; all 3 now linked inline (europepmc PMC12827046, w3.org/WAI/older-users, support.google.com/youtube/answer/171780). All re-fetched and quotes confirmed (PMC full text via NCBI E-utilities; Europe PMC fullTextXML returned an empty shell).
- PMC12827046 is a conceptual/perspective paper (no sample). Row 1 now uses it for the India-focused forwarding experiment and "one classic example" of friction; row 4 uses its "spread locally rather than globally" point.
- Forwarding limit re-worded from present tense ("caps") to "has deliberately limited". RSVP cell re-worded to the spec (email per reply, digest when many, CSV). Music step now says it plays only after the guest's first tap (spec).
- H2s and 3 FAQs renamed to avoid near-duplicates with b2/b3/b6/b8 posts. No native-speaker review of Hindi kinship terms in sample lines.
