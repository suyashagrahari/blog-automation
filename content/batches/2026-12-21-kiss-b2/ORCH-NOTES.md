# ORCH-NOTES — 2026-12-21 kiss-b2 + rose-b3 + teddy-b3 (150 Valentine-week posts)

## Row selection (2026-12-21)
Source: valentine-week PLAN.json kiss-B1..B5, rose-B1..B5, teddy-B1..B5 (new-page rows only).
Checked against 2,974 live Strapi slugs (fetched 2026-12-20) + 2,282 on-disk blog files by content-token overlap,
then by hand. Rows whose sub-intent already has a live/on-disk post were dropped (e.g. kiss quotes by language/recipient
already live; rose quotes/status/colour-meaning general; teddy quotes, shayari, gift pages). Picked: Kiss 50 of ~70
uncovered (13 are types-of-kisses sub-intents — each owns one angle), Rose 50 of ~55, Teddy 50 of ~55.
Skipped on purpose: date / "kab hai" / "is today" rows (cannibalise live date posts), foreign-city gift-shopping rows
(teddy bear gift karachi / qatar / sri lanka / pakistan), sexual-slang kiss rows (rainbow kiss), K-pop "stayc edition".
Build: `build-plan.py` (writes PLAN.json, batch.json, BRIEF.md, scaffold copies for all three; day blocks in day-blocks.json).
Each batch dir has `existing-<day>-slugs.txt` (all earlier slugs for that day, disk or LIVE only).

## Writers / reviewers
- Wave 1 launched 2026-12-21: kiss-b2 writers A–F (6 concurrent). Queue: kiss G–J, then rose A–J, then teddy A–J; reviewers per cluster after.
- kiss A done: how-many, pictures, meaning, hindi, tier-list. PMC3016097 + Gutenberg 27827 at URL cap 2. 5 types rows share 6+ top-10 URLs (recorded). hindi: no OA paper (structural). serp-ddg returned nothing; 1 WebSearch per row.
- kiss C done: lips, how-to, chocolate, valentine-week, ka-reply. nhs.uk + cdc.gov FULL (3). REVIEW: chocolate uses 2 Raksha Bandhan facts (check forced) + Wikipedia for facts + doi.org Wiley abstract-only; valentine-week doi.org Wiley; slug stop-word fails structural.
- kiss F done: crush, him, mother, baby-boy, LDR-gf. REVIEW: LDR-gf uses 3 facts (check not forced); EJIHPE MDPI Lisbon older men (relevance?).
- kiss E done: wishes-link, card-ideas, greeting-card, ai-photo-editing, wish-kaise-kare. card-ideas/greeting-card 9 FAQs (OK ≥8). Swap test failed on all 5 (generic research) — REVIEW. India Post: 24 Speed Post 6 metros book by Fri 12 Feb; 48 Speed Post by Thu 11 Feb. OA papers on-subject largely used up by earlier Valentine posts.
- kiss B done: bible, writing, wedding, give-boyfriend, girlfriend. PLOS ONE FULL (3). REVIEW: writing reuses Gilbert White 1763 letter (valentine-b5 valentines-day-words, same point) — ruling needed; girlfriend uses 2 facts (check forced).
- kiss D done: images-gf, good-morning, good-night, radha-krishna, ai-image-prompt. cdc.gov at 3 (cap). good-morning uses 3 facts + USNO sunrise (swap test failed) — REVIEW forced facts. BRIEF §2 Kiss Premium text has features beyond template-spec (voice/letter/strip) — template-spec wins; reviewers check.
- kiss G done: sad, one-line, motivational, simple, shayari-bf. sad/one-line/motivational/simple share 6+ SERP URLs (recorded). REVIEW: shayari FAQ~H2 flag reworded — hand check; one-line uses 48.3% phones (forced?).
- kiss I done: marathi shayari/gf/wife/captions, kannada gf. REVIEW: Farag 2026 working paper (not peer-reviewed?); captions-marathi overlapped valentine-b3 captions-in-marathi (writer fixed).
- rose B done: captions wife/husband, shayari husband, emotional quotes husband, messages fiance. PLOS One at 2 in rose-b3. REVIEW: emotional-husband uses 3 miss-you facts (check forced); captions-husband overlaps valentines-captions-for-husband (photo-type grouping).
- rose A done: captions bengali/myself/bestie/singles/girlfriend. Meta IG media ref URL FULL. 3 abstract-only replacements. Collabra in 3 posts? (check jcheck).
- kiss J done: bengali shayari/gf/wife, odia shayari, nepali gf. All 50 kiss drafts except H. Reviews start (cluster = writer group).
- Review kiss B done: Gilbert White cut (same point as valentine-b5); all facts cut as forced; Premium descriptions fixed to template-spec (BRIEF §2 Kiss Premium text was over-specified — corrected 2026-12-21).
- kiss H done: 2-line hindi, sad hindi, punjabi shayari/quotes, nepali shayari. telemanas domain at 3. ALL 50 kiss drafts written.
- Review kiss A done: forced facts cut, Premium fixed; hindi now has Schapper 2019 OA.
- Review kiss C done. FINAL-CHECK: types-of-kisses-chocolate now cites Hershey Community Archives (brand-affiliated; BRIEF bans a gift brand's own site) — decide at final check (replace or justify as archive history only).
- rose C done: emotional, one-line, kids, copy-paste, status-sad. PLOS ONE FULL in rose-b3. REVIEW: emotional uses 3 facts (apology page share etc — forced?), status-sad 2 miss-you facts.
- Review kiss D done: all facts cut; Shelley→Tennyson (valentine-b5 used Shelley); CC0 confirmed.
- Review kiss E done: wishes-link keeps 48.3%/38.5% (answer the link question); swap test structural on all 5.
- 5-hour usage limit hit (reset 6:40am IST); rose D/E writers + kiss reviews F/H/I paused, resumed via SendMessage after reset.
- rose E (4/5 before limit): messages-her, letter-gf, gift-message, roses-bf-birthday; book-and-rose-day pending. Sant Jordi 2027 = Fri 23 Apr.
- rose D (3/5 before limit): ex-gf, ex-bf, proposal-gf; Collabra FULL (3) in rose-b3. REVIEW: ex-gf cites Wiley 403 abstract; ex-bf cites PsyArXiv preprint of Collabra paper.
- Review kiss G done: facts cut; help lines verified; emoji claim corrected.
- Review kiss H done: Global Regional Review (HumaPub, fee-based dubious) cut; Muna Madan PD confirmed.
- Review kiss F done.
- Review kiss I done: Farag labelled working paper (peer-reviewed item failed); Rahaman sample corrected.
- rose E done (book-and-rose-day: Barcelona City Council sources; UNESCO 1995 vs 1996 both reported; Sant Jordi 2027 Fri 23 Apr).
- rose D done. REVIEW: proposal-quotes-gf and messages-girl at 2 outbound links (fixable: add cap-safe source); en.wikipedia FULL in rose-b3.
- rose G done: funeral, mom, cartoon, hand-pic, baby photoshoot. egfl PDF at URL cap. REVIEW: cartoon uses 3 facts (check forced).
- teddy A done: box, packing, wrap, tags, hamper. REVIEW: packing uses 2 Raksha Bandhan facts (forced?); swap test fails all 5; wrap has Wikipedia x2 + paywalled Howard 1992.
- rose F done: colour meanings hindi/tamil/bengali/marathi/new-beginnings. REVIEW: same 2 facts (22.9% digital bouquet, 48.3% phones) in all 5 — likely forced; Molesworth OCR inference on 2 glosses; Bengali legacy-font decode.
- Review rose A done: doi.org removed batch-wide (was 4); forced facts cut; Wiley + Collabra at 3.
- rose H done: hindi 2-line, shayari-bf (Subhadra Kumari Chauhan Mukul 1930 — d.1948, PD in India since 2009), emotional hindi, all-of-you (Tamaddun small journal), wishes-bf hindi.
- Review rose C done.
- rose J done: gujarati, assamese (needs native reader), bangla gf (Wiktionary-only sources), marathi bf, shayari-english. OWNER: Assamese native review first.
- Review rose B done. FINAL-CHECK: messages-fiance cites NFHS-6 63.6% women phone ownership from an Indian consulate page (check source quality).
- rose I done: tamil quotes/bf wishes, malayalam, kannada quotes/gf wishes. ALL 50 rose drafts written. irjt URL at cap; wiley at 3.
- Review rose D done: 3rd links added (nhm.gov.in peer-educator books).
- Review rose E done.
- teddy C done: gift-quotes, message-her, gift-captions, captions-instagram, captions-girls. REVIEW: gift-quotes/message-her no scholarly source & subject test fail; verify 'Bulchevy's Book of English Verse' on gutenberg; captions SERP overlaps.
- Review rose G done.
- teddy B done: kids, best-friend, chocolate, big-size, light. Sci Rep FULL. REVIEW: big-size research thin (PeerJ spider analogy).
- Review rose F done: forced facts cut; Marathi now has Stewart 2026 OA.
- Review rose H done. FINAL-CHECK: rose-day-shayari-hindi-2-line H1 changed — confirm keyword still in H1.
- Review rose J done (Tagore Sonar Tori couplets added to bangla gf).
- Review rose I done: IRJT/IOR Press dropped as dubious; ಗುಲಾಬಿ≠pink fixed. ALL 50 rose reviewed.
- teddy D done: valentines, india, gift-photo, card-messages, inspirational. REVIEW MUST: valentines cites Close & Zinkhan 2006 via SSRN (Elsevier-owned = BANNED) — replace with journal version or other source. bis.gov.in 1 slot left.
- Second 5-hour limit (reset 11:40am IST): teddy E–J paused; resumed via SendMessage on user 'continue'. teddy F: emotional + daughter done. PLOS ONE at 4 in teddy-b3?? — fix at review.
- teddy E done: images love/wife/husband/good-morning, photo-editing. REVIEW: images-husband 2 outbound links (fixable); wife Wiley 403 abstracts.
- teddy F done (wishes-line, ideas-bf, images-hindi after reset).
- Review teddy A done: Howard 1992 J Consumer Psychology (Erlbaum→T&F, banned) removed from wrap. FINAL-CHECK: grep all 3 batches for Journal of Consumer Psychology / T&F journals.
- Review teddy B done.
- teddy G done: LDR bf/gf, shayari gf/husband/love. REVIEW: gf-LDR inherited sibling SERP; shayari-gf uses apology-dashboard facts (forced?); customs only Australia 2008 notice.
- teddy H done: 2-line, urdu, tamil, malayalam, kannada-husband. ur.wikisource 1 slot left.
- Review teddy E done.
- teddy I done: marathi shayari/caption/love-quotes/gf-wishes, nepali. REVIEW: Bhojpuri Gupta 2015 used for Marathi rows (subject test); sameAs Bhojpuri QID unverified.
- Review teddy C done.
- Review teddy D done: SSRN removed (author full text instead).
- Review teddy F done.
- teddy J done: odia, bengali, gujarati, wife-hindi, hindi-meaning. ALL 50 teddy drafts written. hi.wikisource FULL.
- Review teddy H done (Pritchett translations replaced with own glosses; Mir sher exempt ruling).
- Review teddy G done.
- Review teddy J done.
- Review teddy I done. ALL 50 teddy reviewed.
- Final checks teddy done; REPORT written. All 150 complete.
