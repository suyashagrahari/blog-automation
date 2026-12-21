# Research brief — kiss-day-wishes-link (row 121, writer E)

Keyword / anchor: "kiss day wishes link". Angle (PLAN): sending Kiss Day wishes as a link — what it is, vs an image, privacy, how to send on WhatsApp/Instagram. Phenomenon: digital greeting and link sharing.

## Phase 0 — first-party data
No Kiss Day data in facts.md. Genuinely relevant platform-wide lines: 48.3% phone-open share; 38.5% password share. Both in the first 150 words. Not used (would be forced, or used by rose-b2/rose-day-wishes-link for the same point): 11.1 views/page, 90.9% publish rate, 2.5-hour edit gap, Raksha Bandhan lead time. factsUsed = 2 → gate fails honestly.

## Phase 1 — SERP (21 Dec 2026)
`node scripts/serp-ddg.mjs "kiss day wishes link" --region in-en --n 10` → exit 1, "no results parsed". One WebSearch ("kiss day wishes link India", US index), 17 results.

Top 10: asianet 2022 gallery; indiatvnews 2025; thehansindia 2025; indiatvnews 2026; asianet 2026; aajtak 2024; giftstoindia24x7 (gift shop); newsx 2026; indiatvnews /topic/images (image index); astroyogi wishes blog.

| # | Page | Main points | How written | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | asianet 2022 | Date, "quotes" credited to Billie Holiday / Ingrid Bergman (film dialogue), wishes | Photo-gallery slides, ~600 words, answer after 2 slides | Authority, exact "wishes"+"WhatsApp" match, aged URL | 2022, copyrighted film line, contested attributions, no link/how-to, no consent, no sources |
| 2 | indiatvnews 2025 | 13 Feb (Thursday in 2025), 5 wishes, images, status | ~500 words, list after 2-para intro | News authority, "WhatsApp and Facebook status" match | Same "trick designed by nature" line printed twice in two wordings; 2025; no sending/privacy |
| 3 | thehansindia 2025 | Wishes and messages for a partner | ~600 words, In-Short box then list | News domain | 2025, generic lines, no link intent, no consent |
| 4 | indiatvnews 2026 | Wishes split by girlfriend/wife vs boyfriend/husband, English + Hindi | ~900 words, H2 per recipient | Freshest big-domain page | 2026 date, no link/privacy, no sources |
| 5 | asianet 2026 | 50+ one-line wishes, Gemini images | Gallery | Count in title, freshness | Copy-paste, no how-to, no consent, no 2027 |

Weak count: 10/10 off-intent (plan said 6). 7 titles carry a 2022–2026 year. None explains a link, who can open it, or how to send privately.

Table stakes: Kiss Day date (13 Feb), wishes for a partner, WhatsApp/Instagram mention. Gaps closed: what a wishes link is; link vs image vs text; who can open a link (capability URLs); scam-lookalike problem in India; shortener advice; DM vs Story/Status; consent; 2027 weekday.

Fan-out sub-queries → H2s: what is a wishes link / link vs image (comparison H2); can others open it (W3C H2); will it look like spam (JMIR + Chakshu H2); how to send on WhatsApp/Instagram (sending H2); how it leaks (4 H3s); which template (templates H2); consent / when not to (closing H2).

## Phase 3 — research
findpapers queries: "capability URL unguessable link privacy sharing"; "phishing link clicking trust message sender"; "e-card electronic greeting recipient". No study of personal greeting links found.
1. W3C TAG, Good Practices for Capability URLs, FPWD 18 Feb 2014 (Jeni Tennison) — full text read: URLs grant access to anyone who has them, cannot generally be kept secret; exposure via URL bar, history, synced histories, ISPs/email, URL shorteners; risk "very high" in a browser. w3.org is cap-exempt.
2. Oakley et al., JMIR 2026, PMC13505598 — abstract read (full-text XML HTTP 500): 3 RCTs, UK adults N = 569/596/1,993; clear host-identifiable link and text-embedded link raised trust vs control; bit.ly shortened link did not (β 0.01). Health email, not greetings — stated in the post.
3. DoT Sanchar Saathi Chakshu page — read: report suspected fraud by call, SMS or WhatsApp; KYC update, impersonation examples. Undated.

Overlap: read rose-b2/rose-day-wishes-link (structure: tap walkthrough, minute build table, 7 checks, 19-country study, Story 24h) and LIVE personalized-virtual-kiss-link-tracking-download (tracking, download, UTM). Neither structure nor sources reused. ngram.mjs final: 0 shared 8-grams.
