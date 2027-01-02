# Research brief — wedding invitation website with music (row 5, writer A)

## Phase 0
No music or wedding-specific line. Used 48.3% phone views (all page types, said so) in the testing section. factsUsed = 1 → accepted structural fail.

## Phase 1 — SERP (WebSearch 1 January 2027; US index served, "India" added)
Top 10: github.com/vinitshahdeo/wedding-website; filmora.wondershare.com; github.com/arungop/akhiarya; fiverr.com gig; paperlesspost.com (x2); flexclip.com; peerlist.io; superprofile.bio MyPatrika (HTTP 429 — dropped, no retry workaround); weddingwire.in wedding-invitation-songs c11539.
Read: GitHub vinitshahdeo (Hindi animated site code for one couple, 8 June 2022), WeddingWire songs list (20+ songs for invitation videos and "musical wedding invitation hampers"; no website/autoplay guidance), Framer "Shaadi Ka Ghar" (position 13; published 27 Nov 2026; paid template; 15 sections, RSVP page; no music detail), FlexClip (video maker, stock music).
Why they rank: exact-match repo titles, video-maker sales pages. Gap: nothing on autoplay blocking, stop button/accessibility, song choice across generations, start time, or what each design's music options are.

## Phase 2
Angle in batchMeta.angle. Fan-out: why no autoplay; accessibility rules; choosing the song; start time; design-by-design music; setup steps; testing; WhatsApp sending; video vs website; mistakes.

## Phase 3 — sources (read 1 January 2027)
- developer.mozilla.org Autoplay guide (last modified 10 Sep 2026): autoplay only if muted / user interacted / allowlisted / permissions policy.
- w3.org WCAG 2.2 Understanding SC 1.4.2 Audio Control: >3 s auto audio needs pause/stop or independent volume; "interferes with screen readers"; G171 sounds only on user request. (w3.org is cap-exempt; no sister wedding batch used this page.)
- europepmc.org PMC13798091 — Turnbull et al., PNAS 2026 (CC BY, full text read; saved at scratchpad wedding-invitation-website-music-PMC13798091.txt): undergraduates, northeastern US (labelled), song condition n=233; 12 of 15 "wedding" memories cued by older songs.
- Dropped: YouTube Help embed page (sister b3 and b9 already use its age-restriction and embedding-off points).
Template facts (spec): music Off / soft melody / suggestions / any YouTube link with start time; audio only, video hidden; starts on first tap; no MP3 upload. Elegant santoor + 12 songs; Premium chime + Din Shagna Da default; Royal bell + shehnai, 12; Palace Door knock, default Saajanji Ghar Aaye; Shaadi Card own track "Ratein", 10 songs, shehnai default; Reception "Reception Waltz", 9 songs.
Sample: Mitali and Sourav, Indore, Fri 21 – Sun 23 January 2028 (weekdays checked; names/city/dates unused by siblings).

## Phase 8 review (1 January 2027, reviewer A)
- Body had 0 inline outbound links; MDN autoplay, W3C Understanding 1.4.2 and europepmc PMC13798091 now linked inline. All re-fetched: MDN "last modified on Sep 10, 2026" and the four autoplay conditions; W3C SC text, "Sound distracts some people…", G171; PNAS (Turnbull et al., not a health study; Europe PMC first publication 16 Nov 2026, publishedDate corrected from 2026-11-01) — 233 undergraduates, "college students in the northeastern United States", 12 of 15 "wedding" memories from older songs.
- Spec fixes: built-in option is a soft melody or the design's own instrumental (Reception Waltz has no soft melody); stop control described as play/stop or mute (shaadi-card/reception have a mute button). Unsourced "hearing aids" and "many couples switch music off for Nikah/church" generalisations softened or cut.
- Weekdays checked: 21 Jan 2028 Fri, 23 Jan 2028 Sun.
