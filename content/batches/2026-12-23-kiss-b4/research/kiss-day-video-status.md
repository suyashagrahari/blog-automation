# Research brief — kiss-day-video-status (row 11, writer C)

Keyword: kiss day video status · anchor: kiss day video status · phenomenon: short-form video consumption · language: en

## Phase 0 — first-party data
facts.md (2026-09-24 vintage) has no Kiss Day, Valentine or video data. No line answers "how do I make a status clip"; the 48.3% phone-open line is about SubhSandesh pages, not statuses, so it was not forced in. factsUsed = 0 (accepted structural fail). Original data instead: our own FFmpeg 8.1 encode test (24 Dec 2026).

## Phase 1 — SERP (24 Dec 2026)
- `node scripts/serp-ddg.mjs "kiss day video status" --region in-en --n 10` → no results parsed.
- One WebSearch "kiss day video status India" (US index). Top 10:
  1. dnaindia.com — "Under khakhi shadow, Kiss Day dies in Kochi and Mumbai" (2014 protest report; off-intent)
  2. indiatvnews.com — Happy Kiss Day 2025 wishes, WhatsApp and Facebook status
  3. newsable.asianetnews.com — Happy Kiss Day 2022 quotes and WhatsApp greetings
  4. indiatvnews.com/topic/kiss (hub)
  5. indiatvnews.com/topic/-kiss (hub)
  6. navbharatlive.com — International Kissing Day 2026, Bollywood kissing scenes
  7. newsable.asianetnews.com — Kiss Day 2026, longest onscreen kiss
  8. thehansindia.com — Happy Kiss Day 2024 date and background
  9. indiatvnews.com — Kiss Day 2026 wishes
  10. newsable.asianetnews.com — Happy Kiss Day 2026, 50 wishes

| Page | Length / structure | Answer position | Formats | Why it ranks | What it misses |
|---|---|---|---|---|---|
| indiatvnews 2025 | ~920 words; H3s Wishes / Images / WhatsApp and Facebook Status | Status lines are text, mid-page | Lists, images | Domain authority; "status" in title | No video at all; forehead/cheek/lips "meanings" stated as fact |
| asianetnews 2022 | ~1,300 words gallery | Gallery slides | Image cards | Authority, gallery format | 2022 date; no video, no how-to |
| thehansindia 2024 | ~1,080 words essay | Date/background first | Prose | Authority on "kiss day" | 2024; nothing on status video |
| freepressjournal 2025 | ~600 words | Explainer | Prose | Authority | One line "make a video" with no detail |
| indiatvnews 2026 | ~1,540 words; H2s by recipient | Wishes | Lists | Freshest year | No video; text only |

Table stakes: date (one line), something to post. Gaps closed: clip ideas that hide faces (family contact lists), length reasoning, on-screen word timing, file size, trimming steps, sound choices, audience/consent. Errors seen: Asianet 2026 calls Kiss Day "6th day of the Valentine Week" (it is the 7th of 8 days); all dated 2022–2026. Weak: 10/10 for this intent.

Sibling overlap: kiss-b4 siblings (reels, capcut, songs) not yet on disk when written. Same-format twins read for structure/sources: propose-day-video-status (table of platforms/length; shot list 0–30 s), promise-day-video-status (three 10-second takes; YouTube Audio Library), teddy-day-whatsapp-status-video (90 s / 24 h, WhatsApp music library, Atlantis study), chocolate-day-video-status (camera settings, melting ranges). This post avoids their table designs, sources and points: its table is a measured file-size grid; its research is a 2026 BMJ review and the BBC subtitle guide.

## Phase 3 — sources (all fetched 24 Dec 2026)
1. Arouch et al. 2026, BMJ Public Health (BMJ, CC BY-NC) — https://europepmc.org/article/PMC/PMC13599929 — full text: 519,101 records → 17 studies; heavier short-form video use associated with attentional fragmentation, lower executive control, emotional dysregulation; cross-sectional/self-report limits; possible bidirectionality. Subject test: short-form video consumption — pass. Peer-reviewed OA — pass.
2. BBC Subtitle Guidelines — https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/ — 160–180 wpm = 0.33–0.375 s/word; minimum ~0.3 s/word (1.2 s for 4 words); ~25 characters across a 90% region of 9:16 vertical video.
3. Apple Support 104968 — https://support.apple.com/en-in/104968 — Photos trim steps; Save Video as New Clip; Revert to Original.
Not usable: WhatsApp FAQ and help.instagram.com (title only / HTTP 400 to our fetchers) — no platform limit printed.

## First-hand test (FFmpeg 8.1, 24 Dec 2026)
H.264 libx264 CRF 23, yuv420p, 30 fps, synthetic lavfi sources:
- Plain colour card (pink, one solid box): 1080×1920 30 s 77,918 B (76 KB); 720×1280 30 s 49,621 B (48 KB); 15 s 39,725 B / 25,637 B.
- testsrc2 busy pattern: 1080×1920 30 s 25,034,324 B (23.9 MB); 720×1280 30 s 6,232,141 B (5.9 MB); 15 s 11,689,688 B (11.1 MB) / 2,847,605 B (2.7 MB).
(15 s rows trimmed and re-encoded from the 30 s files.)

## Angle
Wins by being the only kiss day video status post with no-face family-safe clip ideas, BBC word timing applied to vertical clips, and measured file sizes.

## Line-idea check
On-screen lines grepped across all batches' blogs: "Saturday's agenda" found in kiss-b1/kiss-day-quotes → replaced with "This Saturday: one mwah". Other lines and the mirror / paper-lips / shadow clip ideas not found in Valentine-week posts (one Halloween post mentions costume shadows on a wall — different occasion and use).
