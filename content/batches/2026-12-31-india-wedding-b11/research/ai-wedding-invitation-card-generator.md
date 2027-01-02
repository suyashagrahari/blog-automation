# Research brief — ai-wedding-invitation-card-generator

Keyword: "ai wedding invitation card generator" (row 50, writer J). Written 2 January 2027.

## Phase 0 — first-party data
Used 48.3% phone views (27,725 of 57,456; "a shade under half") and 38.5% password use (2,000 of 5,199), both labelled all page types. factsUsed = 2 (accepted fail).

## Phase 1 — SERP
WebSearch "AI wedding invitation card generator India", 2 January 2027 (US index served). Top 10 = filmora.wondershare.com prompts, dreamina.capcut.com ×6 (localised copies), magichour.ai template, pixa.com, digit.in ChatGPT prompts.

| Page | Read | Gap |
|---|---|---|
| Filmora | 20 prompts, claims bilingual Hindi | no mention of text-rendering errors |
| Dreamina | prompt gallery | no guidance on names/Hindi/editing |
| Magic Hour | upload photo → names → generate → download image | nothing on corrections |
| Pixa | HTTP 404 | — |
| Digit | long ChatGPT prompts with [NAME] placeholders | assumes text renders correctly |

## Phase 2 — gap and angle
Nobody says image models misdraw names and non-English text, nobody separates art from wording, nobody covers corrections after sending. Angle: art vs facts, evidence-backed. Close sibling b10 `ai-wedding-invitation-prompt` (prompt wording), plus b11 `wedding-card-photo-prompt` and the caricature posts; this post's point (text rendering + checks) differs. ngram = 0 apart from template names.

## Phase 3 — sources
- Zou, Zhang, Zhao 2025, J Imaging 11(9):289, PMC12470571, doi 10.3390/jimaging11090289, CC BY, DOAJ peer-reviewed; literature review. Quotes on English-centric text rendering and "underwhelming performance in multilingual text rendering tasks" for DALL·E 3, Imagen 3, SD3. Does not test Hindi. jcheck: J Imaging not full in b11; this PMC not used elsewhere in b11 (used in two b10 posts).
- huggingface.co SD-XL 1.0-base card: "cannot render legible text"; faces "may not be generated properly".
- huggingface.co SD 3.5 Large card: "improved performance in image quality, typography" (vendor claim).
huggingface.co not otherwise used in b11. Firecrawl not used.

## Template facts used
Classic/Premium: "Let AI write it", only names required, fills EN+HI invitation, story, dress codes, closing line, all editable; Premium 5 functions / 20 photos. Garden/Floral: "Describe your wedding" box, chips "Make it formal / warm", "Add Hindi", "Mention our families", "Keep it short", 8 functions. Shaadi Card/Reception: "read my printed card", 1080×1350 PNG; Shaadi Card Ganesh line switchable, PNG always carries it; Reception has no religious elements.

Sample: Chitrangada & Rajdeep, Dharamshala, Saturday 27 November 2027 (weekday computed). Names and city grepped across b1–b12: unused. No native-script lines beyond the template's own Ganesh line.
