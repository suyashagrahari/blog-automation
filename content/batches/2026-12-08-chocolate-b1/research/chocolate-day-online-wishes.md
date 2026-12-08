# Research brief — chocolate-day-online-wishes (PLAN row 19)

- Keyword / anchor: `chocolate day online wishes` (en). Slug free in Strapi (checked 2026-12-08, total 0).
- Angle (PLAN): compare ways to send Chocolate Day wishes online — text, e-card, voice note, video call, interactive page — on effort, feel, privacy, time zones, with voice-vs-text research.
- Phenomenon: voice vs text communication and feelings of connection.
- Date: Chocolate Day 2027 = Tuesday 9 February 2027 (computed, Node Intl); 63 days from 8 Dec 2026.

## Phase 0 — first-party facts used (verbatim in batchMeta.factsUsed)
- 48.3% of shared pages opened on a phone (platform-wide, 2026-09-24) — first 150 words.
- 13.6% of miss-you senders record a voice note (29 of 214, /missyou-gf only, two months) — first 150 words, disclosed as one template.
- 38.5% of creators password-protect (platform-wide) — privacy section.
- Median first-save-to-last-edit gap 2.5 h (apology dashboard, n=1,396) — labelled as such in the page section.
- No Chocolate Day / Valentine data exists in facts.md (BRIEF §3). First-party table column: failed (structural).

## Phase 1 — SERP (1 WebSearch, US-only tool; DDG fallback skipped per BRIEF §A)
Top 10 seen 2026-12-08: thequint 2024 50+ (#1), geeksforgeeks ?p=1123539 (#2, redirects to homepage), thequint WCD 2023 (#3, off-intent), freepressjournal 2022 (#4), thequint 2024 WhatsApp status (#5), thequint WCD 2022 (#6, off), thequint amp WCD 2023 (#7, off), zeebiz WCD 2021 (#8, off), business-standard 2024 (#9), freepressjournal WCD 2025 (#10, off). Further: asianet newsable 2024 (#14), zeenews (#17, 404), businesstoday 2021 (#18).

| # | Page | Length / structure | Answer position | Formats | Tone | Why it ranks | What it misses |
|---|---|---|---|---|---|---|---|
| 1 | thequint 2024 50+ wishes | ~1,300 words incl. chrome; H1 + 2 H2s; one list of 50+ lines | Date (9 Feb) in sentence 1 | Bullets; no table, no FAQ, no sources | Third person, generic | News authority, exact-match title, published 8 Feb | No channel advice, no 2027, copied-feel lines, no voice/video/time zones |
| 4 | freepressjournal 2022 (upd. 2023) | ~500 words; H1/H2 only | Date in subhead | 8 lines as prose paragraphs | Light | Domain authority, "WhatsApp, Facebook, Instagram" in title | Thin; no structure; stale year |
| 5 | thequint 2024 WhatsApp status | ~870 words; H2 Wishes/Greetings/Status/Quotes | Date in sentence 2 | Bullets | Generic | Covers wishes + status + quotes in one URL | No how-to-send, nothing on privacy of status |
| 9 | business-standard 2024 | ~925 words; two numbered lists of 10 | Date in sentence 1 | Numbered lists | Neutral news | Authority, "best" list format | 2024 date; lines generic; no sources |
| 14 | asianet newsable 2024 | ~1,200 words; bold labels | Date sentence 2 | Quoted lines, "copy and paste into WhatsApp" | Generic | Freshness on the day | Lines near-identical to thequint #5; no channel/time zone/privacy |

Measured across the 5 read (plain fetch, keyword counts): 0 mention voice notes, video calls, e-cards or time zones; 0 cite any study; 0 FAQPage schema; all carry 2022–2024 in the title. Of the top 10, 6 are World Chocolate Day (7 July) pages.

Table stakes: date of Chocolate Day in sentence 1–2; copyable lines; WhatsApp/status framing. Gaps closed: which channel to use; voice-vs-text research; privacy of chat vs status vs link; time zones for the diaspora; 2027 date; original lines sized per channel.

SERP overlap: 5 shared top-10 URLs with chocolate-day-wishes → sharpened to channel comparison (table rows = channels).

## Phase 2 — fan-out sub-queries → H2s
best way to send online wishes (table) · voice vs text · video call vs voice note · time zones on 9 Feb 2027 · privacy · original lines per channel · page option · when wrong.

## Phase 3 — sources (all fetched)
1. Seltzer, Ziegler & Pollak 2010, Proc R Soc B — europepmc PMC2982050 (full text read on PMC). n=61 girls 7–12; contact 19 / phone 20 / none 22; phone voice gave strikingly similar OT and cortisol profile to in-person; touch faster. jcheck: Proc Biol Sci 0 posts before this.
2. Kraus 2017, American Psychologist — osf.io/y36nx preprint; abstract only (OSF API). 5 experiments, N=1,772; voice-only > vision-only and multi-sense for empathic accuracy. APA + Europe PMC returned 403.
3. Sherman, Michikyan & Greenfield 2013, Cyberpsychology 7(2) — cyberpsychology.eu/article/view/4285, full text. Composite cues 2.24 / 1.21 / −0.73 / −2.72; habit effect; typed laughter; video froze. Now at URL cap 2 (also in chocolate-day-wishes).
4. WhatsApp Encryption Overview v10 (30 Oct 2026) — PDF text extracted; messages incl. voice messages and calls use Signal protocol.

Tried and dropped: Vlahovic, Roberts & Dunbar 2012 JCMC (OUP 403); Kumar & Epley 2021 JEPG (journal already in batch; prefer others); Seltzer 2012 IM follow-up (Elsevier, banned); Schroeder/Epley voice papers (SAGE, banned); JLTR WhatsApp voice-vs-text 2025 (publisher quality doubtful). findpapers queries: "voice versus text communication social connection", "video chat phone text messaging happiness laughter relationship", "WhatsApp voice messages".

Time zones: computed with Node Intl (IANA tz) for 2027-02-08T18:30Z: London 18:30 Mon, Dubai 22:30 Mon, New York/Toronto 13:30 Mon, Singapore 02:30 Tue, Sydney 05:30 Tue.

## Brief claims checked
- Chocolate Day 2027 = Tue 9 Feb — true. Rose Day Sun 7 Feb, Propose Day Mon 8 Feb — true. No brief claim found false.
