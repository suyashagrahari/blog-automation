# Research brief — rose-day-aesthetic-images

Keyword: rose day aesthetic images (row 46, writer J). Phenomenon: visual aesthetics on social media.

## Phase 0
facts.md has no Rose Day, image or editing data. No platform-wide line answers "how do I make an aesthetic rose picture", so factsUsed is empty (honest structural fail, per BRIEF). The first-party element is our own measurement (below).

## Phase 1 — SERP (one WebSearch, US index, 2026-12-23; serp-ddg skipped per BRIEF live note)
Query: "rose day aesthetic images India".

| # | URL | Type | Answer position | Why it ranks | Misses |
|---|---|---|---|---|---|
| 1 | indiatvnews.com rose-day-in-february-2026 gift ideas | News, 1,048 words, 8 H3 gifts | n/a | Big news domain, "Rose Day" + 2026 | Off-intent: gifts, no images guidance |
| 2 | thehansindia.com rose day 2026 colour meanings | News | n/a | Freshness, domain | Off-intent (colours) |
| 3 | floweraura.com bouquet blog | Retailer | n/a | Retailer authority | Off-intent; competitor retailer |
| 4 | template.net/backgrounds/rose | Template library, ~2,000 words of boilerplate FAQ | Gallery first | Exact "rose" + "background" | Not Rose Day; generic definitions; AI generator upsell |
| 5 | newsable.asianetnews.com 2024 colours web story | Web story | n/a | Domain | Off-intent, stale 2024 |
| 6 | gulfnews.com 2025 colours | Web story | n/a | Domain | Off-intent, 2025 |
| 7 | asianet 2025 saree styles | Web story | n/a | Domain | Off-intent |
| 8 | wallpapers.com/rose-aesthetic-pictures | Image library, 1,287 images | Gallery | Exact "rose aesthetic pictures" | No editorial; "Wallpapers are for personal use only"; free HD 1280p, 8K behind Premium |
| 9 | indiacsr.in happy rose day 2025 messages + images | Listicle, 2,298 words | Messages first | Volume of lines | Titled 2025; images uncredited; no licence; nothing on "aesthetic" |
| 10 | indiacsr.in duplicate | — | — | — | — |
Also read: wallpapers.com/aesthetic-rose-pictures (1,174 images, same terms), capcut.com/explore/rose-day-photo-love (template gallery, boilerplate copy), wallpapers.com/terms (updated 1 Dec 2025). geeksforgeeks ?p= URL redirected to the home page (not readable).
Weak: 10/10 for this intent (6 off-intent; image libraries have no editorial text).

## Phase 2 — Gap analysis
- Table stakes: many pictures; a download or edit route.
- Gaps: nobody defines "aesthetic"; no named looks or edit values; no measured effect; licence never explained beyond "personal use only"; no consistency advice; no public-domain base images.
- Fan-out: what does aesthetic mean → H2 1; which looks → H2 2 (H3 x5); what do edits do → table H2; how on phone → Apple H2; where to get a free base → PD H2; is an image enough → limits H2 + templates.
- Angle: wins by being the only checked page that defines the aesthetic with published research and backs five named looks with our own before/after measurements on licence-checked public-domain paintings.

## Phase 3 — Sources (all fetched 2026-12-23)
1. Manovich, Instagram and Contemporary Image (2017, CC BY-NC-ND, scholarly, open access; full PDF read via pdftotext). Casual / professional / designed types; designed-photo traits (brightness, contrast, saturation up or down to near-monochrome, negative space, white backgrounds, diagonals, top-down view, single style across the gallery); mean brightness 99 (professional) vs 129 and 173 (designed sets); designed authors compete with peers for likes.
2. Apple iPhone User Guide, "Edit photos and videos on iPhone" (support.apple.com/en-in/guide/iphone/iphb08064d57/ios, no date): Adjust sliders incl. Exposure, Brilliance, Highlights; Photographic Styles 3 Texture: Soft Skin, Glow, Film + Grain; filters Vivid/Dramatic on models without Styles on.
3. Wikimedia Commons file pages read via API: Redouté Rosa gallica regalis (PD, 1824, LoC scan, 1,479 × 2,118); Fantin-Latour Roses in a Bowl (CC0, Met donation, 1883); Fantin-Latour Roses (PD, 1884, Minneapolis Institute of Arts).
Cross-batch: Bakhshi et al. filter study (ICWSM 2015) is already used in chocolate-b4 chocolate-day-photo-editing for "filters raise engagement" — not used here. Redouté Cleveland URL (at cap 2 in rose-b5, used for drawing/board points) not used; a different Commons file is used for a different point (measured brightness).
Searches tried (Europe PMC / Crossref): Instagram aesthetic photo colour; vintage/retro filter nostalgia; "visual aesthetics" social media images; colour preference saturation. Peer-reviewed hits were off-subject, SAGE (i-Perception, banned) or Frontiers (banned).

## First-party measurement (23 Dec 2026)
1,280-px Commons copies; ffmpeg signalstats, mean luma 0–255 (format=gray) and SATAVG (yuv444p). Edits: blush = eq brightness 0.08, contrast 0.9, saturation 0.7; film = curves all 0/0.08 1/0.94, saturation 0.75, luma noise 14; moody = brightness −0.10, contrast 1.15, saturation 0.85; mono = hue s 0.15.
- Redouté: 205.7 / 211.9 / 196.2 / 189.3 / 205.7 (sat 8.6 → 6.9 blush, 6.6 film, 8.1 moody, 1.2 mono)
- Fantin-Latour 1883 (Met): 62.6 / 85.8 / 73.5 / 30.6 / 62.6
- Fantin-Latour 1884 (Minneapolis): 98.8 / 118.4 / 103.7 / 70.7 / 98.8 (sat 25.2 / 17.7 / 16.5 / 21.5 / 3.5)

## Overlap check
rose-b1 rose-day-images (photographing a rose, CC licences, sizes), rose-b1 quotes-with-images (contrast/text size), rose-b5 ai-image-prompts, profile-picture, drawing-ideas, stickers, gif: no H2, table design or source shared. ngram.mjs: 0 shared 8-grams after rewrites.
