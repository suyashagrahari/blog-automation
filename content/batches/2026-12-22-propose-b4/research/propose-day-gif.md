# Research brief — propose-day-gif

Keyword: `happy propose day gif` (anchor same). Row 7, writer B. Phenomenon: animated GIFs in messaging.

## Phase 0
facts.md: one applicable line (48.3% phone opens). No media-type data. Gate fails honestly. First-hand test added instead (below).

## Phase 1 — SERP (22 Dec 2026)
serp-ddg.mjs timed out on row 6 this session (not re-run per brief). ONE WebSearch "happy propose day gif India" (US index). No GIF host and no GIF page in results.

| Page | Format | Why it ranks | What it misses |
|---|---|---|---|
| indiatvnews 2023 "Twitter celebrates Propose Day" | embedded tweets, 2 paras | news authority, "memes" freshness in Feb 2023 | no GIF at all, no how-to, stale |
| weddingwire.in "90 quotes for 2025" | 9 static JPEG cards + quote lists | wedding-brand authority, long list | stale year, static images, competitor (not cited) |
| giftstoindia24x7 Valentine week article | retail article with product prices | gift retailer authority | off-intent, retail |
| indiacsr 2024 messages | list + stock images | exact-match title | stale, no GIF |
| indiatvnews 2025 wishes | lists + Freepik images | brand | no GIF, stale |
Also in top 10: en.wikipedia Propose_Day (not cited), two more giftstoindia listings, indiacsr proposal lines. Weak tally: 9 of 10.

## Phase 2 — gap
None explain how to make a GIF, sizes, platform limits, licences, consent. Angle: make your own loop with measured sizes.

## Phase 3 — sources
- GIF89a spec (W3C mirror, cap-exempt): 256-colour table, delay in 1/100 s, 31 July 1990.
- Logi & Zappavigna 2024, Language@Internet 22 art. 3 (peer-reviewed OA, Indiana University ScholarWorks) — read in full: 100 X posts; GIFs ≤ ~6 s, no audio, shared cultural references, in/out-group; cites Giphy 2022 top 25 (9 film/TV, 8 sport).
- GIMP 2.10 manual ch. 6: GIF export Loop forever, delay in ms.
- Rejected: Jiang, Fiesler & Brubaker 2018 "The Perfect One" (only OA copy on arXiv — banned; ACM PDF 403); "Never Gonna GIF You Up" (SAGE — banned); WeChat sticker study (Frontiers — banned); SHAREOK thesis (403).
- Could not read: faq.whatsapp.com and help.instagram.com (error pages), giphy.com/terms (403 on retry), support.giphy.com (403). No app limit printed.
- findpapers.mjs queries: "animated GIFs communication practices messaging", "GIF emotion expression computer-mediated communication"; OpenAlex searches: "animated GIF communication", "GIF instant messaging", "animated GIF reaction", "GIFs stickers emoji messaging", "stickers instant messaging WhatsApp", "animated images social media emotion".

## First-hand test (22 Dec 2026)
Source: /Users/admin/Desktop/Suyash/gifts/marketing/love-gf-viral-reel.mp4 (1080x1920, 30 fps, animated promo). 3 s from 0:03, ffmpeg:
- MP4 H.264 480x854, 90 frames, no audio: 58,362 B
- GIF default palette 320x569 10 fps (30 frames): 142,657 B; 15 fps: 196,613 B
- GIF default palette 480x853 10 fps: 273,340 B; 15 fps: 377,894 B
- GIF palettegen+paletteuse (default dithering) 480x853 10 fps: 797,653 B; 15 fps (45 frames): 1,102,125 B; 320 10 fps: 426,900 B
Caveat: one animated clip, not camera footage.

## Overlap
Siblings in b4 on disk at time of writing: propose-day-good-morning-images (mine), propose-day-couple-images, happy-propose-day-my-love-images (other writers). No GIF-specific prior post in any batch. ngram.mjs: 0 shared 8-grams.
