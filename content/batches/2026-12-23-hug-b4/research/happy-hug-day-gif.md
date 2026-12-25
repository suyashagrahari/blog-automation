# Research brief — happy-hug-day-gif (row 26, writer F)

Keyword: happy hug day gif · anchor: happy hug day gif · phenomenon: animated GIFs in messaging · date 2026-12-24

## Phase 0 — first-party data
facts.md (2026-09-24 vintage) has no Hug Day, Valentine or GIF data. No platform line answers "where to find / how to make a Hug Day GIF". factsUsed left empty per BRIEF (accepted structural fail). First-hand data instead: our own FFmpeg 8.1 conversion test, 24 Dec 2026 (synthetic 3 s clip).

## Phase 1 — SERP (24 Dec 2026)
serp-ddg.mjs timed out (ConnectTimeout). One WebSearch "happy hug day gif India" (US index).

| # | Page | Words | Answer position / format | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | india.com 2018 Hug Day GIF roundup | ~440 (generic lifestyle index) | Article gone; URL serves index | Old authority, URL keywords | Everything |
| 2 | india.com 2022 roundup | ~440 (same index) | Gone | Same | Everything |
| 3 | news24online 2025 creative ways | ~965 | List; GIFs one line | Freshness, "GIFs" in title | How-to, sizes, consent, 2027 date |
| 4 | giphy.com/explore/happy-hug-day-clips | ~50 | Tag cloud | Inventory, authority | Any guidance; own clips |
| 5 | thehansindia 2025 types of hugs | ~810 | Prose list | News authority | GIFs entirely |
Others: tenor.com/hi and /mr (generic home pages), asianet 2022, socialsamosa 2024 brands, indiatvnews 2024.

Weak: 10/10. Table stakes: where to get a GIF quickly (picker). Gaps: making a loop from your own clip, seamless loop design, file size/frame rate, consent of people in a loop, stale dates, faceless ideas.

## Phase 2 — angle
Only result showing how to cut a Hug Day GIF from your own clip, with tested commands, measured sizes, faceless/consent-checked clip ideas and a scholarly reading of GIFs as fragments.

## Phase 3 — sources (all fetched)
1. Wagener A. 2020, Communication 37(1), Université Laval (OpenEdition), doi:10.4000/communication.11061 — read in full (French). Conceptual paper, no sample. GIF = animated, redundant loop restarting at its start; polysemic as an isolated fragment of a longer text; (drawing on Miltner & Highfield) represents affect and demonstrates cultural knowledge.
2. FFmpeg filters documentation — palettegen (one palette per stream; stats_mode=diff favours moving parts with a static background), paletteuse (default dither sierra2_4a), reverse filter.
3. Library of Congress fdd000133 (GIF 89a), updated 2024-05-07 — LZW lossless compression; palette-based colour, 256 or fewer shades; short animations.
Rejected: Bakhshi et al. CHI 2016 (ACM DL 403, no OA copy); Jiang 2018, Epilepsy Society, Openverse (virtual-hug-gif); PMC8389299 (promise GIF); GIF89a W3C spec (3 Valentine posts); Pause/Stop/Hide (rose-day-wish-animation); GIPHY/Tenor (competitors in top 10). Europe PMC/OpenAlex queries tried: "animated GIF communication messaging", "GIF reaction emotion expression chat", TITLE:"GIF".

## FFmpeg test, 24 Dec 2026 (FFmpeg 8.1, macOS)
Synthetic clip: 720x1280 static gradient, two coloured blocks moving together, light temporal noise (alls=3), 3 s at 30 fps; MP4 0.03 MB. Output 480x853, 30 frames:
- no palette step 0.23 MB · whole-clip palette 0.56 MB · stats_mode=diff 0.53 MB · 320 px diff 0.32 MB · 15 fps diff 0.72 MB · ping-pong (1.5 s forward + reverse) 0.55 MB.
