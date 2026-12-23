# Orchestrator notes — Rose / Chocolate / Teddy b4 + b5 (2026-12-22)

Request (owner, 2026-12-22): "now create rose day choclate day and teddy day create all remaning batch 4th and 5th so totaly you create 300 blogs make that and in each blog add there realted template link".

## Row selection
- 3 curation subagents, one per day, picked 100 rows each from the ac-<day>-* autocomplete harvests (+ PLAN ranks where
  not near-duplicate), checked against 164 rose / 152 chocolate / 151 teddy existing slugs (live 2026-12-20 + disk).
  rows.py in each <day>-b4 dir. build-plan.py (this dir) generates all six batches.
- Rose: b4 languages/regional/international/recipients; b5 how-to, formats, gifts, fun. 99 harvest + 1 PLAN.
- Chocolate: b4 kids/school/creative/DIY; b5 languages, relationships, questions. 16 PLAN rows (also in harvest).
- Teddy: b4 make/celebrate/format; b5 recipients and meaning. 3 PLAN rows.
- Borderline rows to watch in review: rose wishes-telugu/-malayalam (vs quotes pages), rose ai-image-prompts vs ai-video,
  happy-rose-day-in-advance vs next-day-wishes; chocolate school board/chart/poster trio, sad shayari vs emotional-quotes,
  handmade card vs gift-card; teddy images-girlfriend / captions-girlfriend (vs -love), who-invented-teddy-day (vs live
  teddy-day-meaning — keep to "no documented origin" + 1 line of bear history).
- Every row links all three tiers of its own day (verify.config mandatoryLinks).

## Writers (5 rows each, max 6 concurrent; resume a rate-limited one with SendMessage, never relaunch)
- Wave 1 launched 2026-12-22: rose-b4 A,B; chocolate-b4 A,B; teddy-b4 A,B. Queue order after: rose-b4 C.., chocolate-b4 C.., teddy-b4 C.. interleaved, then b5s.
- teddy-b4 B done (5): card/craft/scrapbook/canvas/bookmark. V&A + Behavioral Sciences FULL in teddy-b4. card-ideas uses 1 fact (phone share) — reviewer check not forced. bookmark research link weak (PMC7137728 n mismatch noted). serp-ddg parsed nothing; Met search v1 retired (use v1.1). rose-b4 C launched.
- chocolate-b4 A done (5): board/chart/poster/wall-magazine/border. PLOS ONE FULL, icco URL at 2. wall-magazine demand unproven (no competitor page). chocolate-b4 C launched.
- chocolate-b4 B done (5): fancy-dress/ramp/outfit/baby-photoshoot/room-decoration. outfit dropped a PLOS paper (now 3 URLs, 2 domains, an opinion section). CDC choking URL at 2. PMC13203665 banned for all (overused). teddy-b4 C launched.
- rose-b4 B done (5): poetry urdu, shayari odia/punjabi/gujarati/nepali. All 5 use the 48.3% phone line — reviewer check not forced. rose-day-shayari-nepali quotes Lekhnath (d.1966): publish on/after 1 Jan 2027 (owner follow-up). rose-b4 D launched.
- teddy-b4 A done (5): sewing/crochet/knitting patterns, jointed bear, repair. Reviewer: PMC11790931 used for SAME attention point in crochet + craft-ideas — reframe one; slug-keyword fail where 'free' dropped (PLAN-fixed, structural); bis.gov.in unreachable. chocolate-b4 D launched.
- rose-b4 A done (5): wishes urdu/odia/malayalam/telugu/punjabi-gf. Malayalam + Telugu sources thin (dictionary only). Fixed BRIEF §7 scratch path in all 6. teddy-b4 D launched.
- rose-b4 C done (5): shayari assamese/bengali/marathi/haryanvi, ukhane marathi. REVIEWER MUST VERIFY: haryanvi cites MDPI Languages 12(1):1 'Mohan & Udaar, 22 Dec 2026' with odd DOI — confirm it exists, else remove. ukhane cites modern Lohia 2009/2011 (mr.wikisource) — ensure no long quote. rose-b4 E launched.
- chocolate-b4 C done (5): KG/toddler activities, quiz, worksheet, take-away. nhs.uk FULL. Reviewer: KG + take-away use a facts line (96.3%) — check not forced; quiz Round 4 rests on Wikipedia (find primary); toddler/worksheet/take-away 9 FAQs ok. chocolate-b4 E launched.
- rose-b4 D done (5): status tamil/telugu/malayalam/punjabi/marathi. Reviewer: malayalam uses 38.5% password line — likely forced, cut. aclanthology at 2. teddy-b4 E launched.
- teddy-b4 C done (5): drawing/calligraphy/fonts/poster/board. PLOS ONE FULL in teddy-b4. Reviewer: font-styles Devanagari note may repeat earlier Hindi posts; poster Snellen point vs diwali-b1. rose-b4 F launched.
- chocolate-b4 D done (5): speech/10-lines/rhymes/poem/presentation. npj Sci Learn FULL. Reviewer: poem uses 48.3% + 96.3% facts — likely forced, cut; rhymes + poem at only 3 sources.
- chocolate-b4 E done (5): drawing/calligraphy/coloring/nail/makeup. fda.gov at 2. Demand unproven on all 5. teddy-b4 F launched.
- rose-b4 E done (5): french/spanish/japanese/sanskrit, meaning-in-hindi (Hindi body). Sanskrit 'rose' = śatapatrī per MW (PLAN angle wrong). rose-b4 G launched.
- teddy-b4 D done (5): school celebration, preschool picnic, preschool crafts, coloring pages, quotes for kids. cdc.gov at 2 in teddy-b4. My Milne note was over-cautious (Milne d.1956 → PD in India since 2017; Shepard art still in copyright) — no harm, no Milne quoted. chocolate-b4 G launched.
- rose-b4 F done (5): bayko marathi, bangla funny/sad captions, wife telugu/tamil. bn.wikisource FULL. Reviewer: verify Tele MANAS numbers (14416 / 1-800-891-4416) against an official page. teddy-b4 G launched.
- teddy-b4 E done (5): celebration/decoration/picnic adults/games/cake. fda.gov at 2 in teddy-b4. rose-b4 H launched.
- chocolate-b4 F done (5): card/paper-craft/packing/under-200/props. Sci Rep + en.wikipedia FULL. Reviewer: gift-packing cites fat-bloom PMC11243742 — writer B said earlier posts use it for the same point; check/reframe. chocolate-b4 H launched.
- rose-b4 G done (5): sister/brother/mother/papa/bhabhi. Slug-keyword fails (PLAN-fixed slugs) accepted as structural, same as propose. Reviewer: bhabhi vs jiju structure parallel. teddy-b4 H launched.
- chocolate-b4 G done (5): recipes/cake/buffet/games/bouquet. fsis.usda.gov FULL. chocolate-b4 I launched.
- teddy-b4 F done (5): photo poses, AI prompts, couple/cartoon/good-night images. Reviewer: couple-images uses 38.5% password line — check forced; research thin. rose-b4 I launched.
- rose-b4 H done (5): jiju/teacher/crush/one-sided/life-partner. ur.wikisource at 2. Reviewer: rerun ngram on bhabhi (shared template phrase). teddy-b4 I launched.
- teddy-b4 G done (5): bouquet/rose box/voice-recording/heartbeat/name. poison.org FULL. Reviewer: verify kftrj 2026 DOI 10.5805/sfti.2026.28.2.154 resolves and says what's claimed. rose-b4 J launched.
- chocolate-b4 H done (5): photo-editing/AI prompt/IG story/reel/couple photoshoot. support.google.com FULL; help.instagram.com + ojs.aaai.org at 2. chocolate-b4 J launched.
- teddy-b4 H done (5): adults gifts/sleeping/display/storage/names. Reviewer: check gift-with-name vs name-ideas overlap; avoid Ko 2024 PMC11720695 (5 teddy posts). teddy-b4 J launched.
- chocolate-b4 I done (5): gif/wallpaper/couple-dp/emoji/stickers. support.apple.com FULL. rose-b5 A launched (first b5 writer).
- rose-b4 I done (5): kaise wish kare, dosti, funny shayari, jokes, motivational (Hindi). hi.wikisource FULL. FINDING: ngram.mjs regex strips Devanagari matras → false 8-gram hits on Hindi posts; final check must use a mark-preserving variant. chocolate-b5 A launched.
- teddy-b4 I done (5): gif/stickers/status video/dp/IG story. faq.whatsapp FULL in teddy-b4. teddy-b5 A launched.
- rose-b4 J done (5): nepal/korea/uk/national-rose-day/uae. ALL 50 rose-b4 WRITTEN. rose-b5 B launched.
- chocolate-b4 J done (5): letter gf/love notes/paragraph/wishes website/virtual gift. ALL 50 chocolate-b4 WRITTEN. Reviewer: J passes factsUsed — check facts are not forced (letter/notes/paragraph). chocolate-b5 B launched.
- teddy-b4 J done (5): poem/letter/paragraph/songs/hashtags. ALL 50 teddy-b4 WRITTEN → all 150 b4 written. Poem quotes Milne 1924 (Milne d.1956: PD in India since 2017; US PD 2020) — ok. teddy-b5 B launched.
- rose-b5 A done (5): how-to-wish/who-gives/without-rose/in-advance/next-day. REVIEWER: in-advance uses 3 Raksha Bandhan lead-time lines (exactly the forced-fact pattern banned in lessons) — cut; next-day uses 11.2% late-built line — check. rose-b5 C launched.
- chocolate-b5 A done (5): marathi captions/shayari/bf/gf, gujarati shayari (Kant d.1923 PD). Kirov 2024 URL at 2. Reviewer: shayari-marathi + gf-marathi cite only dsal (one domain) — consider adding a non-dictionary source. chocolate-b5 C launched.
- teddy-b5 A done (5): name history/who invented/gift meaning/colour/emoji. Reviewer: check emoji-meaning vs teddy-day-wishes-emoji (b5) overlap. teddy-b5 C launched.
- chocolate-b5 B done (5): bengali captions/shayari, punjabi/nepali shayari, nepali gf wishes. Reviewer: captions-bengali + wishes-gf-nepali cite only dsal — add a non-dictionary source if possible. chocolate-b5 D launched.
- rose-b5 B done (5): card/letter bf/poem bf/journal/IG notes. V&A at 2 in rose-b5. rose-b5 D launched.
- teddy-b5 B done (5): meaning kannada/urdu/nepali/bangla + kaise-wish-kare. Reviewer: kaise-wish-kare uses 48.3% phone line — check forced. teddy-b5 D launched.
- rose-b5 C done (5): craft/drawing/decoration/board/diy gift. Sci Rep FULL in rose-b5. Reviewer: board-decoration rose-hip vitamin C fact — check relevance (no health claim). rose-b5 E launched.
- chocolate-b5 C done (5): tamil/telugu wishes, tamil wife/husband quotes, kannada husband. Note for owner: Chocolate Premium template-spec copy is female-addressed ('her photo') — husband posts advise previewing. chocolate-b5 E launched.
- teddy-b5 C done (5): son/brother/jiju/mom/teacher. REVIEWER: jiju (Radcliffe-Brown) and teacher (KVS + DoPT) reuse sources for the SAME point as earlier rakhi/diwali posts — reframe or replace. Check jiju vs sali-ji overlap. teddy-b5 E launched.
- chocolate-b5 D done (5): 2-line/sad/attitude/husband/gf Hindi shayari. REVIEWER: sad-shayari shares PMC12396676 with teddy-b5 teddy-day-sad-shayari — writer reports near-copied sentences; teddy-b5 D warned via SendMessage; re-run ngram on both pairs. verify-batch FAQ-vs-heading check only counts Latin tokens. chocolate-b5 F launched.
- rose-b5 D done (5): school/kids/at-home/outfit/makeup. PLOS ONE FULL in rose-b5. rose-b5 F launched.
- QUEUED (user 23 Dec): after the 300 are done (reviewed, PR), start Promise 150 + Hug 150 + Kiss 150 (450), all three tiers linked per post, same pipeline.
- teddy-b5 D done (5): crush/ex/self-love/sad shayari (PMC12396676 dropped, restructured)/thank-you. teddy-b5 F launched.
- rose-b5 E done (5): poses/snap/reels/hashtags/DP. 4 posts have 9 FAQs (ok, >=8). support.google.com FULL in rose-b5. rose-b5 G launched.
- chocolate-b5 E done (5): wife/bf/best-friend/sister/funny shayari. REVIEWER: PMC12662943 in shayari-sister AND wishes-brother — check not same point. chocolate-b5 G launched.
- teddy-b5 E done (5): advance/group/emoji/radha-krishna/memes. REVIEWER: check wishes-emoji vs teddy-bear-emoji-meaning (both unicode, same batch) for same-point overlap. teddy-b5 G launched.
- chocolate-b5 F done (5): crush/daughter/mom/brother/ex. REVIEWER MUST CHECK: daughter claims 'CDC says no added sugar under age 11' — Dietary Guidelines say under age 2; verify against the cdc.gov page and fix. ex has 11 FAQs (ok). chocolate-b5 H launched.
- rose-b5 F done (5): ai-image/ai-video/gif/stickers/qr. MeitY PDF URL at cap 2. (rose-day-gif 'modified' was just my progress commit of its draft.) rose-b5 H launched.
- teddy-b5 F done (5): anniversary/bday gift gf/bday wishes/hug quotes/valentines images. PLOS ONE FULL teddy-b5. teddy-b5 H launched.
- rose-b5 G done (5): font/calligraphy/emoji text/png/animation. RNIB + OFL FAQ URLs at cap 2. 23-24 Dec: 5 writers hit usage limit, resumed via SendMessage. rose-b5 I launched.
- chocolate-b5 G done (5): bhabhi/jiju/papa/everyone/sali. Sci Rep FULL chocolate-b5. chocolate-b5 I launched.
- chocolate-b5 H done (5): myself/thank-you/pick-up/proposal/secret santa. chocolate-b5 J launched.
- rose-b5 H done (5): under-100/hamper/best friend/fiance/jewellery. OWNER FOLLOW-UP: BIS Oct-2026 brief lists 7 gold caratages + Rs75/article hallmark charge; live propose-b4 (6 grades) and propose-b5 (Rs45) may be stale. rose-b5 J launched.
- teddy-b5 H done (5): wife bengali (Tagore letter)/wife gujarati (Gandhi)/captions bangla/images marathi/images bengali. REVIEWER: compare 3 Bengali posts with G's husband-bengali. teddy-b5 I launched.
- teddy-b5 G done (5): kannada gf/bf, telugu gf quotes (Gurajada), nepali gf (Devkota), bengali husband (Tagore Streer Patra). bn.wikisource at 2. teddy-b5 J launched (last writer).
- Review prompt generator ready: scratchpad/rp.py <batch> <writer> (flags per slug from these notes). Reviews start as writer slots free (b4 first).
- rose-b5 I done (5): songs/memes/funny captions/attitude/anti. Behav Sci + BMC Psychology FULL in rose-b5. REVIEW PHASE START: rose-b4 A reviewer launched.
- chocolate-b5 I done (5): how-to-wish/meaning hindi/urdu/japan/us. en.wikipedia FULL chocolate-b5. Review: chocolate-b4 A launched.
- chocolate-b5 J done (5): stylish name/good morning/good night/radha-krishna/video status. ALL 50 chocolate-b5 WRITTEN. Behav Sci FULL chocolate-b5. Review: teddy-b4 A launched.
- REVIEW rose-b4 A done: 11 repeated wish ideas rewritten across languages; forced 48.3% cut (urdu); same-point Sahoo 2013 reuse cut (odia); Malayalam/Punjabi gloss errors fixed. Queue: scratchpad/review-queue.txt + nextrev.sh.
- REVIEW chocolate-b4 A done: 96.3%/38.5% cut everywhere; poster contrast table (dup of teddy poster) replaced with colour-blindness (IJO 2026); repeated H2s renamed.
- REVIEW teddy-b4 A done: banned IKEA-effect paper removed from jointed-bear (PLAN phenomenon was IKEA effect — DECISION: ban stands; OA-peer-reviewed fail accepted as structural). Unlinked size/vendor claims removed; repeated H2s/FAQs rewritten; PMC11790931 reframed.
- teddy-b5 J done (5): sali-ji/baby boy/cute quotes/themed gifts/price guide. Sci Rep FULL teddy-b5; bis.gov.in 3. FOR PROMISE/HUG/KISS RUN: ban Puente-Díaz 2026 PMC13603195 (in 25 posts). sali-ji cites Karve 1953 (not PD, d.1970) — reviewer: quotes must be short.
- rose-b5 J done (5): aesthetic/wallpaper/video maker/good morning/memories. ALL 100 ROSE WRITTEN. support.apple.com at 3 in rose-b5.
- teddy-b5 I done (5): shayari bf/captions gf/images bf/gf/best friend. ALL 300 WRITTEN (24 Dec). commons + creativecommons at 3 in teddy-b5.
- REVIEW rose-b4 B done: 48.3% cut x5; cross-language duplicate distance wish rewritten; Khabardar date fixed (1929 or 1941); nepali PUBLISH ON/AFTER 1 JAN 2027 note added.
- REVIEW chocolate-b4 B done: baby prop table de-duplicated vs rose; room CDC section cut (dup); praise study described accurately; slug-drops-'ideas' = PLAN-locked, accepted structural (standing decision).
- REVIEW rose-b4 C done: MDPI Languages Haryanvi paper VERIFIED real; 16 couplets rewritten (cross-language dup ideas); Luminos/Shulman chapter added to bengali+marathi (cap 2) — FINAL CHECK: chocolate-b5 shayari-bengali also cites a Luminos Shulman chapter; confirm different point.
- REVIEW teddy-b4 B done: 48.3% cut; same-point papers removed (PMC12937751, PMC11790931/PMC11830576 in craft); bookmark paper reframed to what it actually tested. 2 posts now fail OA-peer-reviewed (structural).
- REVIEW chocolate-b4 C done: 96.3% cut; quiz Round 4 rebuilt from Bristol museum note (Wikipedia gone); same-point reuse cleared (AAP, NHS, dot-to-dot trial, teacher survey, gift-swap). icco.org at 3.
- REVIEW teddy-b4 C done: Snellen + JEMR same-point cut (poster); font-styles Devanagari dup cut, new angle (Art.343 numerals); drawing table rebuilt. FINAL SWEEP: teddy-day-card-ideas-diy '3 circles and 2 ovals' overlaps teddy-day-easy-drawing circles method.
- REVIEW chocolate-b4 D done: 96.3%/48.3% cut; same-point sources replaced with dccd.gov.in (TLS chain incomplete — note), Katz 2021; quotes re-checked.
- REVIEW rose-b4 D done: 38.5% cut (malayalam); same-point reuse cleared (ഇഷ്ടം, PMC9041283, chillu, हुरहुर, ਸੱਜਣ); consent lines; H2s varied.
- REVIEW teddy-b4 D done: 96.3% cut; Saskatoon/Tehran/Milne same-point reuse cleared; Premium wording aligned to spec ('squeeze him to hear your letter'); cost mismatch fixed.
- REVIEW rose-b4 E done: FR/ES cross-translated wishes rewritten; Ngram/Sant Jordi/giri-choco/Unicode same-point cut; Patience 2018 added (ES). FINAL SWEEP (consistency): rose-day-wishes-hindi + -sanskrit count a DICTIONARY (McGregor/Monier-Williams) as the 'peer-reviewed OA' item = passed — every other post treats dictionaries as NOT satisfying it. Move back to failed (structural) in final pass.
- REVIEW chocolate-b4 E done: 48.3% cut; coloring/makeup same-point vs teddy/rose siblings cleared, tables rebuilt; unsupported claims cut.
- REVIEW rose-b4 F done: Tele MANAS 14416 / 1-800-891-4416 VERIFIED (telemanas.mohfw.gov.in); Kural 53 quote corrected to Wikisource text; Marathi grammar note fixed; tamil/telugu wife cross-dup rewritten.
- REVIEW teddy-b4 E done: 48.3% cut; decoration/game/cake tables rebuilt (dup chocolate); Dunbar replaced; metaTitle overclaim fixed.
- REVIEW chocolate-b4 F done: fat-bloom PMC11243742 replaced (Hou 2025); PMC12595072 same-point cut; 48.3% cut; Gujarat study 'matched' corrected; Reich&Azar described accurately. Foods at 3 chocolate-b4.
- REVIEW rose-b4 G done: bhabhi rebuilt (no longer mirrors jiju); family posts cross-dup wishes replaced; study figures verified.
- REVIEW teddy-b4 F done: 38.5% cut; Ward 2018 same-point replaced (Samsung support); invented template details cut ('plays your letter', 'six spreads').
- REVIEW teddy-b4 G done: kftrj DOI VERIFIED (185 analysed, p=.027); heartbeat poison.org same-point replaced with FDA (fda.gov cap 3); rose-box 'fully open' error fixed. Reviewer wildcard-mv'd other scratch files (restored) — rule added: no wildcards in scratch.
- REVIEW chocolate-b4 G done: long-distance point dedup'd; laughter paper + Chocolate Curriculum same-point cut; buffet figures corrected to medians; thermocol removed (banned by cited release). fsis.usda.gov at 3.
- REVIEW chocolate-b4 H done: 48.3% cut; story/reel same-point Instagram claims cut; tables rebuilt. OWNER FOLLOW-UP: help.instagram.com claims (story/reel) in chocolate-day-instagram-story-ideas + reel-ideas couldn't be re-verified by script — check in a browser before Feb.
- REVIEW rose-b4 H done: jiju rebuilt (thorn/petal/stem/bud); teacher table dedup; crush Wiktionary same-point cut, NCW 14490 verified; one-sided table rebuilt; life-partner template desc corrected.
- REVIEW teddy-b4 H done: kidult date + Yap&Grisham facets corrected; sleep trial wording accurate; name-ideas author affiliation fixed (York, not Macquarie).
- REVIEW rose-b4 I done: kaise-wish-kare rebuilt (was copying rose-b5 how-to-wish structure); 48.3% + Floyd 2018 cut; cluster section order varied.
- REVIEW teddy-b4 I done: 48.3% cut; GIF89a/ACL/PMC7538578/IG resolution same-point reframed or replaced (ICOMACS 2018); false 'under 15 chars' claim fixed. OWNER FOLLOW-UP adds WhatsApp/IG help-page claims in teddy status/dp/story posts (script-rendered, unverifiable by fetch).
- REVIEW chocolate-b4 I done: 48.3% cut; Groggel 2023 same-point cut; tables/pairs dedup'd; invented 'lift the cloche'/'advent box' removed.
- REVIEW rose-b4 J done: ROSE-B4 ALL REVIEWED. 48.3% cut (nepal, uae); Zonta yellow rose sourced; UK Alexandra Rose date claim removed; House rule claim corrected per CRS R44431.
- REVIEW chocolate-b4 J done: CHOCOLATE-B4 ALL REVIEWED. 48.3%/38.5%/2.5h/88-word forced facts cut; Margery Brews quotes verified vs Gutenberg; Wiktionary paragraph same-point replaced w/ UNC handout; 'every top result sells chocolate' corrected to 9 shops + 1 Wikipedia.
- REVIEW teddy-b5 A done: emoji-test.txt same-point swapped for emoji-list v18; who-invented Ngram table rebuilt Teddy-only (Propose already used); colour code dedup; PIB/PLOS/SciRep at 3 in teddy-b5.
- REVIEW rose-b5 A done: Raksha Bandhan lines + 11.2% + 48.3% cut; PMC12968602/Forster PMC8222305/EDEN PMC8247875/Galentine Wiktionary same-point cut; Creed et al. conclusion corrected. Dou PsyArXiv preprint kept, labelled un-reviewed (not arXiv; not counted as peer-reviewed) — FINAL SWEEP: confirm it isn't counted for peer-reviewed item. iana.org tz URL at 2 in rose-b5.
- REVIEW rose-b5 B done: Hansom&Guerrero 20-min timing cut (same-point); Barrett 1845 letter order fixed; roses-are-red origin replaced w/ Hood/Baum versification; card/journal provenance corrected. Reviewer ran one read-only git diff --stat (harmless).
- REVIEW teddy-b4 J done: TEDDY-B4 ALL REVIEWED (all b4 = 30/30). Quenty-Quee quote corrected to DEAREST; hashtags rebuilt (mirrored propose-day-hashtags); 48.3% cut; Highfield&Leaver 2014 added. Sci Rep at 3 in teddy-b4. Hindi film credits in teddy-day-songs not rechecked — FINAL SWEEP.
- REVIEW chocolate-b5 A done: split-bar idea dedup'd; Kirov 2024 verified; shayari-marathi Bhawalkar 2009 scholarly book (Wikisource) counted as 'scholarly OA' — accepted (checklist says 'peer-reviewed or scholarly'; it's scholarship, not a dictionary). mr.wikisource at 2 in chocolate-b5.
- REVIEW rose-b5 C done: rose-hip '8x oranges' cut (426mg/100g USDA verified); 'seven days of Valentine Week' error fixed (7-14 Feb = 8 days); Barkai 2026 same-point replaced by Kozlov 2021 Ann Bot PMC8225282 (abstract only).
- REVIEW chocolate-b5 B done: Das&Gambäck 2014, Asghar 2021, Pokharel 2025, Toffin 2006 added (OA items pass); Punjabi 1935 edition fixed; Nepal '9 Feb offices open' claim removed; cross-post couplet overlaps rewritten. aclanthology + en.wikipedia at 3 in chocolate-b5. Luminos/Shulman not re-fetchable (403) — still on FINAL SWEEP list.
- REVIEW teddy-b5 B done: 4 meaning posts de-mirrored (wish ideas translated across languages dedup'd); 48.3% cut; Larina 2019 added; dictionary-only OA items moved to failed (structural) in kannada/nepali/bangla; Bangla 'mummified' count corrected (2).
- REVIEW rose-b5 D done: prices labelled EST; 'seven photos Rose→Valentine' 8-day error fixed; makeup 5-25→5-20 min; Leeds/Shanghai sample corrected; helping-study description corrected. PLOS ONE + doi.org at 3 (already FULL).
- REVIEW chocolate-b5 C done: Tamil/Telugu/Kannada wish ideas deduped vs b1-b3; Smirnitskaya 2022 (Rhema, CC BY) new point (ನಲ್ಲ vs ಯಜಮಾನ); IruMozhi barred (same-point in propose-30c); OA item structural in 4.
