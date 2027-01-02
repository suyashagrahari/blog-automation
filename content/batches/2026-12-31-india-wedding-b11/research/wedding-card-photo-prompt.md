# wedding-card-photo-prompt — research brief (writer H, 2 January 2027)

## SERP (WebSearch "wedding card with photo prompt", US index served; 2 January 2027)
1 hallmark.co.uk photo upload wedding card · 2 magichour.ai thank-you card from a photo · 3 veed.io wedding card · 4 shutterfly.com wedding photography cards · 5–8 hallmark.co.uk variants · 9 theknot.com photograph thank-you cards · 10 hallmark.co.uk variant. Also paperlesspost photo invitations, zazzle, walmart photos, carat.im prompt gallery, nationsphotolab.

| Page | Words | Structure | Direct answer | Why it ranks | Errors / gaps |
|---|---|---|---|---|---|
| hallmark.co.uk | product | UK greeting card with photo slot | none | brand, "photo upload" match | not an invitation, no prompt |
| magichour.ai | ~300 | one fixed prompt, 3 steps, FAQ | fixed prompt | exact "from a photo" | names baked into the image ("Eva & Jamie"); FAQ says text can't be changed |
| veed.io | landing | generator | none | "wedding card" + prompt | invents designs; does not use your photo |
| shutterfly.com | catalogue | US printed cards ($) | none | brand | no prompt, US-only |
| carat.im (8 Jul 2026) | gallery | generic prompts | none | "prompt" match | invents people; no face-keeping line |

Table stakes: photo slot, templates, a prompt.
Gap: face-preserving edit prompts; why text must be typed (spelling); checking an edit; Indian function styling; where the real photo goes; consent/labelling.

## Sources
- Google AI for Developers, Gemini image generation (?hl=en): "features ... remain completely unchanged" template; SynthID on all generated images; 4:5 in aspect-ratio table. ai.google.dev not capped in b11.
- Liu et al. 2023, "Character-Aware Models Improve Visual Text Rendering", ACL 2023 long papers (peer-reviewed, OA), doi 10.18653/v1/2023.acl-long.900. Full PDF read: DrawText Spelling, 10 models × 2,000 images, OCR; dropped/repeated/merged/misshapen glyphs across all model types; spelling doesn't generalise beyond English. Labelled US team. aclanthology.org now 3/3 in b11 (different paper from W14-3914).
- OpenAI API image generation guide, Limitations: text rendering "can still struggle with precise text placement and clarity".
- Not used: cloud.google.com Imagen guide (b11 caricature post already used it; domain 2/3), deepfake/health studies (banned type), IT Rules amendment (used by sibling animated-video-prompt).
- No vendor prices.

## Templates (spec)
Elegant: 12 photos; couple portrait replaces illustrated couple in rose-garden hero. Premium: 20, photo 1 = cover between gazebo and peacock, drag/zoom crop. Floral: optional portrait under drape on invitation card, 40. Garden: NO portrait field, hero always illustrated, 40. Shaadi-card: couple photo in haldi mandap, bride/groom/couple crops, album 16, PNG 1080×1350. Reception: cover + 2 cropped portraits + 24 gallery, PNG. Edit after publish: 4 Valentine-engine designs only. No PDF.

## First-party
48.3% phone views (all page types), for the on-phone check.

## Sample
Esha and Ayaan, Davanagere; haldi Saturday 21 August 2027, wedding Sunday 22 August 2027 (weekdays computed; grepped b1–b12: zero prior use). Prompts original.

## Phase 8 review (2 January 2027)
- Re-verified Gemini doc ("Ensure the woman's face and features remain completely unchanged"; "All generated images include a SynthID watermark"; 4:5 in ratio table), OpenAI limitations line, ACL 2023 PDF (10 models, 2,000 images each; dropped/repeated/merged/misshapen glyphs across all model types; "does not generalize well beyond English" refers to character-blind encoders). Dates added in body.
- Removed the inference that 48.3% of views equals the share of guests; renamed the 5-check H2/FAQ (near-duplicate of sibling ai-wedding-invitation-card-generator).
