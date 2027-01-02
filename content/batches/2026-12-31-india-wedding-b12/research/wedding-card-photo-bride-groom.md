# Research brief: wedding card with photo of bride and groom (row 45, writer I)

Date: 2 January 2027. Slug: wedding-card-photo-bride-groom.

## Phase 0: first-party data
facts.md has no photo or wedding figure. I used two all-page figures: 48.3% phone views, for previewing text over a photo, and 38.5% password use, for keeping a photo card private. I did not force in 90.9% or 11.1. factsUsed = 2, an accepted structural fail.

## Phase 1: SERP (one WebSearch, US index, exact keyword, 2 Jan 2027)
| # | Page | Date | Direct answer | Structure | Why it ranks | Errors / gaps |
|---|---|---|---|---|---|---|
| 1 | greetingcarduniverse.com "your photograph here" congratulations card | n/a | — | Product | Exact phrase in title | A congratulations card, not an invitation; fetch blocked (403) |
| 2 | zazzle.com elopement "Just Married" photo invitation | n/a | — | Product options (size, corners, paper) | Marketplace authority | US elopement announcement; nothing on choosing or placing the photo |
| 3 | shutterfly.com/ideas/custom-wedding-invitations-photos | n/a | — | — | Authority | Returned 404 on fetch |
| 4 | photos3.walmart.com/about/wedding-gifts | n/a | — | Gift hub | Retail authority | Banners, canvases and photo books; not invitations |
| 5 | canva.com wedding-invitations/templates/photo | n/a | — | Template gallery | Authority | Bot check (403); no guidance |

All ten results are product or template listings (US, UK, Swiss). Gaps I filled:
- ideas sorted by effort (photos you own, a planned shoot, printed layouts, digital layouts);
- a style table;
- choosing the photo (smile, background, light);
- keeping names readable over a photo;
- who owns a photographer's picture;
- when to leave faces off;
- briefing the photographer;
- a sample layout.

Sibling overlap check: b11 wedding-card-photo-prompt covers AI photo prompts, 4:5 framing, the ACL 2023 text-rendering paper and AI safety. This post avoids AI prompts entirely and shares no H2 or FAQ with it (verify-batch FAQ/heading check is clean). The caricature posts (b10/b11) cover drawn portraits.

## Phase 3: sources (fetched 2 Jan 2027; capcheck and jcheck run, no flags)
1. **Valuch, Pelowski, Peltoketo, Hakala & Leder 2023, Royal Society Open Science 10(10).** PMC10598417, doi 10.1098/rsos.230413, CC BY. Full text read via the PMC OA BioC service; the publisher site and Europe PMC PDF returned 403.
   - Sample: 124 people from a University of Vienna database: pilot N = 12, and two experiments with N = 56 each. Mean ages were 23.5 and 24.2; half were men and half women.
   - Stimuli: AI-edited neutral and slightly smiling versions of the same portraits, with European and East Asian faces.
   - Findings: the smiling versions were kept more often in a swiping task and got higher beauty ratings after 6 seconds of viewing. In open answers, participants named background, exposure, colours, camera angle and framing.
   - Outside India, labelled in the post. 0 prior uses in b1–b12, and no R Soc Open Sci posts flagged.
2. **W3C, Understanding SC 1.4.3 Contrast (Minimum), WCAG 2.2.** Used for three points: 4.5:1 for normal text, 3:1 for large text, and that a wide border around letters "acts as a halo and would be considered background". The domain is exempt. Earlier posts used this page for contrast on backgrounds; the point used here is the halo/band behind names over a photo.
3. **The Copyright Act, 1957, Chapter I as enacted (Wikisource parse API).** Two quotes used:
   - s.2(c)(i): a photograph is an artistic work "whether or not any such work possesses artistic quality".
   - s.2(d)(iv): the author of a photograph is "the person taking the photograph".
   - The Chapter_1 page had 0 prior uses. I avoided s.17(b), which b-series caricature-wedding-invitation-video-free already used. The post labels the text as-enacted, notes that amendments may differ, and advises reading the contract.

Tried and dropped:
- Hoogeveen 2022 (Nature, blocked).
- Mirror-image preference studies: none were open access and on-topic without being clinical.
- McGregor तस्वीर/चित्र entries: would have been forced in.
- DPDP Act: I avoided legal interpretation.

## Sample names and dates
Anwesha and Rishav of Chaibasa, Jharkhand. Script grep over b1–b12 found 0 hits for Anwesha, Rishav and Chaibasa. The wedding is on Tuesday 14 March 2028; the weekday was computed with a script and the date does not appear in b1–b12. No muhurat claim.

## Audit notes
No regional-language lines. No religious ruling. No price wording (ideas are sorted by effort). Template photo limits are taken from the template entries:
- Elegant: 12 photos, shared between the portrait, 3 story chapters and the gallery; the portrait can replace the illustrated couple; no PNG.
- Premium: 20 photos, with photo 1 as the cover; no PNG.
- Royal: a pool of 40, including a family photo for each side; no PNG.
- Shaadi Card: bride, groom and couple photos (croppable), an album of 16, a 1080×1350 PNG, and AI that reads a printed card.
- Reception: a cover photo, 2 portraits, a gallery of 24, a PNG, and AI that reads a printed card.


## Phase 8 review (2 January 2027)
- Opening rewritten as a 57-word direct answer with the W3C 4.5:1 figure. Copyright Act now cites s.2(c) and s.2(d)(iv), labelled the as-enacted 1957 Wikisource text, with "not legal advice" in body and FAQ. Valuch 2023 samples confirmed (two experiments of 56; images viewed 6 s in the rating task). Four H2s renamed (b1/b6 near-duplicates), FAQ 10 rephrased; one-sentence paragraph fixed. Distinct from b11 wedding-card-photo-prompt (prompts vs layouts). Words 1,590.
