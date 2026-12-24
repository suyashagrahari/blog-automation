# Research — promise-day-ai-image-prompt (row 6, writer B)

Keyword: promise day ai image prompt · Phenomenon: text-to-image generation · Date: 24 Dec 2026

## Phase 1 — SERP
Method: serp-ddg.mjs parsed nothing (once); DuckDuckGo HTML = 202 challenge; one WebSearch "promise day ai image prompt India" (US index). keyword-inventory ranking_urls for this row are Hug Day pages, not inherited.

| # | Page | Words | Answer position | Format | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 (pos 11, only on-intent) | media.io Gemini Promise Day prompts | ~3,500 | prompts after a short intro | 20+ prompt cards, steps, FAQ | exact-match title, copyable prompts, domain authority | "fourth day" (it is the fifth), 2026 in every prompt, Western scenes, no hand/finger or spelling advice, no consent, no AI label |
| 2 | indiatvnews Republic Day 2026 Gemini prompts | ~900 | after intro | steps + 5 prompts | news authority | off-intent; no failure fixes |
| 3 | sundayguardianlive Independence Day 2026 prompts | ~850 | first para | 12 prompts + tips | volume of prompts | off-intent; long on-image text lines with no warning they misspell |
| 4 | republicworld Republic Day 2026 prompts | ~340 | immediate | 5 short prompts | news authority | thin, off-intent |
| 5 | freepressjournal Independence Day 2025 ChatGPT prompts | ~560 | after intro | list | authority | stale, off-intent |
| (6) | dreamina Independence Day prompt | ~1,700 | mid | 3 prompts + product copy | CapCut domain | upsell, off-intent |

Weak: 10/10 (9 off-intent; the on-intent page has a wrong day number and 2026 dates).

## Phase 2 — Gap
Table stakes: copyable prompts, 9:16/square ratios, "Happy Promise Day" text, couple scenes, steps for Gemini/ChatGPT.
Gap: nobody explains the two failures every Promise Day prompt hits — fingers in a pinky swear and misspelt greeting text — or gives a fix; no Indian settings; no labelling or consent.
Fan-out: why does AI mess up hands / pinky promise; how to get text right; negative prompts; ratio for status; is it OK to use partner's face; should I label AI; image vs page.
Angle: only post designing every prompt around documented hand and spelling failures (CVPR 2024, ACL 2023, Google's 25-character guidance) with Indian settings and a labelling step.

## Phase 3 — Sources (all fetched 24 Dec 2026)
1. Narasimhaswamy et al., HanDiffuser, CVPR 2024 (openaccess.thecvf.com) — abstract: hand artefacts (irregular poses, wrong finger counts, implausible orientations). Abstract only.
2. Liu et al., Character-Aware Models Improve Visual Text Rendering, ACL 2023 (aclanthology.org) — abstract: models lack character-level features; char-aware encoders win on WikiSpell/DrawText (30+ points). Abstract only.
3. Google Cloud Imagen prompt guide — subject/context/style; text ≤25 characters, ≤3 phrases; negative prompts describe plainly, avoid "no".
4. OpenAI Help: provenance signals (updated ~12 Dec 2026) — images carry Content Credentials + SynthID; metadata can be removed by platforms/edits/conversions.
Rejected/avoided (already used in Valentine-week twins): GenEval, DALL-Eval, SCoFT, MeitY 2026 IT Rules, Gemini policy pages, SynthID page, Firstmonday 14304, ICWSM 42721, CHI prompt-interview paper, EMNLP 2023 bias paper, PMC13361910. Liu & Chilton CHI 2022 (dl.acm.org) 403.

## Twins diffed
rose-day-ai-image-prompts, kiss-day-ai-image-prompt, chocolate-day-ai-image-prompt, teddy-day-ai-photo-prompts, propose-day-ai-prompt, ganesh-chaturthi-ai-prompts — different section order, table (failure/fix/fallback), sources, prompt ideas (terrace shadows, papercut, paper-star jar, red thread, slippers + toran, walking sticks, steamed mirror, own-hands restyle).
