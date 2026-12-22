# Orchestrator notes — Propose b3/b4/b5 (2026-12-22)

Request (owner, 2026-12-22): "create all the batch of propose day next 3 batch create 150 blogs like above type and make sure you put all the links related to propose day".

## Row selection
- valentine-week PLAN.json propose rows: 250; b1+b2 used 100. Of the other 150, 84 map to a near-identical live/disk post
  and most of the rest differ only by a generic word (romantic / unique / best / short). Writing them = cannibalisation.
- So rows came from the Propose autocomplete harvests (3,744 distinct queries, 3,369 with no slug covering every content
  word), curated to 150 single sub-intents: b3 languages/regional, b4 images/formats/creative, b5 proposal ideas/how-to.
- Every row links all three Propose Day tiers (verify.config mandatoryLinks).

## Writers (5 rows each, max 6 concurrent; resume a rate-limited one with SendMessage, never relaunch)
- b3 A–F launched 2026-12-22 (agent ids in the session transcript).
- b3 A done (5): wishes tamil/telugu/malayalam/kannada/gujarati. facts 2 structural; no PR paper on 3 language rows. b3 G launched.
- b3 B done (5): punjabi/nepali/odia/assamese/urdu. All 5 used 48.3% phone line — reviewers: check it is not forced. hamropatro Magh URL at 2. b3 H launched.
- b3 E done (5): meaning odia/nepali, proposal-lines tamil/telugu/malayalam. Reviewer: Matina Paru claim rests on unreferenced Wikipedia — verify or soften. b3 I launched.
- b3 F done (5): proposal-lines punjabi/gujarati/nepali, how-to kannada/tamil. Nepali SERP unmeasured. b3 J launched (all 10 b3 writers now launched).
- b3 C done (5): shayari gujarati/odia/nepali, tamil-kavithai, ukhane-marathi. Reviewer: ukhane cites mr.wikisource Tara Bhawalkar 2009 — modern author, check licence/quote length (no copyrighted text quoted). b4 A launched.
- b3 D done (5): meaning tamil/telugu/bengali/urdu/kannada. Wikidata Q7250378 at 2. Stock Telugu phrase shared by 2 siblings — reviewer check. b4 B launched.
- b3 H done (5): message bengali, caption marathi, shayari marathi gf/husband, wishes wife bangla. Reviewer: wife-bangla uses 2.5h edit gap; husband-marathi uses miss-you voice-note share — check not forced. Rows 38/39 share 8/10 SERP URLs. b4 C launched.
- b3 G done (5): how-to bengali/urdu, letters bangla/marathi, images bengali. PMC10231823 retracted (removed). mr.wikisource FULL. b4 D launched.
- b4 A done (5): my-love/couple/girl-to-boy/cartoon/rose images. en.wikipedia FULL in b4. Slug keyword fails where slug drops 'happy' (structural, PLAN-fixed). b4 E launched.
- b4 B done (5): good-morning images, gif, dp, wallpaper, poster. Reviewer: dp uses 38.5% password + 48.3% phone — check forced; gif table counts an ffmpeg test on a SubhSandesh promo clip as first-party — check the clip source is real and the claim is worded as a one-off test. b4 F launched.
- b3 I done (5): quotes tamil-gf, love telugu/kannada, wishes marathi-gf, pick-up-lines hindi. b4 G launched. b3 remaining: J.
- b3 J done (5): shayari english husband/wife/gf, funny, sad. ur.wikisource + en.wikipedia FULL in b3. ALL 50 b3 WRITTEN. b4 H launched.
- b4 C done (5): stickers, radha-krishna, ai-prompt, ai-images, drawing-easy. doi.org FULL in b4. drawing-easy research thin (subject test fail). b4 I launched.
- b4 D done (5): video-status, reels, capcut-template, song, status. Reviewer: capcut post — CapCut's availability in India is unclear (ByteDance app; not named in PIB 2020 lists per writer) — post must not imply it is available/legal in India; recommend in-app alternatives and say status unverified. PLOS ONE FULL in b4. b4 J launched.
- b4 F done (5): my-love-messages, girl-to-boy, funny-quotes, pick-up-lines, filmy-dialogues. Reviewer: girl-to-boy — check whether Hoelscher 2022 / Kreager 2014 / Ackerman 2011 / PMC13041412 are cited for the SAME point as live can-a-girl-propose-to-her-boyfriend (cross-batch rule) — reframe/replace; girl-to-boy, pick-up-lines, filmy-dialogues have only 2 outbound links — add a 3rd. b5 A launched.
- b4 G done (5): aesthetic, sad, sister, partner, will-you-marry-me. jcheck: PLOS ONE OVER cap in b4 (from other writers) — reviewers must bring to 3. b5 B launched.
- b4 E done (5): letters gf/bf, notes-instagram, thank-you, good-night. Reviewer: notes-instagram cites 4 about.fb.com pages — check b4 domain cap for about.fb.com (writer D also said FULL); good-night has 2 outbound links. b5 C launched.
- b4 H done (5): cake, nail-art, outfit, card-ideas, journal-ideas. Reviewer: outfit + journal have 2 outbound links; cake + card swap-test fail. b5 D launched.
- b4 I done (5): celebration, last-minute gift (keyword names Zepto; used once as query; keyword items failed — orchestrator ruling: OK, PLAN keyword names a shop, no link), jewellery, hashtags, for-friendship. Reviewer: for-friendship cites West 2025 (Comms Psych), used in 6 earlier posts — check same point; replace if so. b5 E launched.
- b4 J done (5): national-proposal-day-2027, uk, sms, ecard, images-wife. support.google.com FULL in b4. ALL 50 b4 WRITTEN. b5 F launched.
- b5 A done (5): mumbai, delhi, goa, dubai, new-york. Reviewer: delhi uses Raksha Bandhan lead-time line (forced — remove); dubai has 3 sources (no official UAE PDA page readable). PLOS ONE FULL in b5. b5 G launched.
- b5 D done (5): propose-a-boy, boy-on-chat, with-ring, promise-ring, for-engagement. Reviewer PRIORITY: a-boy, boy-on-chat, for-engagement have only 1 outbound link — add 2+ on-subject open-access sources each (fixable). b5 H launched.
- b5 C done (5): winter, vacation, private, quick, places. Reviewer: vacation — Baggage Rules 2026 claim rests on a Mangaluru Customs public notice; verify wording is accurate and scoped. quick-proposal-ideas has no OA peer-reviewed source. b5 I launched.
- b5 B done (5): london, toronto, sydney, paris, hawaii. Wikipedia/Wikidata 429 late. b5 J launched (LAST writer).
- b5 E done (5): ask-on-date, friendship-proposal, marriage-best-lines, boyfriend-for-marriage, love-proposal-husband. Reviewer PRIORITY: boyfriend-for-marriage has ZERO outbound sources (writer over-read the Hoelscher/West note — those may be cited for a DIFFERENT point than the live post; or find others); ask-on-date and love-proposal-husband 1 link; friendship + best-lines 2. sameAs QIDs unverified (Wikidata 429) — re-check. b3 review A launched.
- b5 F done (5): phone-call, letter, restaurant, instagram, college. Reviewer: instagram + college 1 outbound link, letter + restaurant 2 — add sources. Writer fetched NCRB/UGC PDFs with TLS verification off (public gov PDFs, read-only). b3 review B launched.
- b5 G done (5): colleague, after-long-friendship, with-a-song, photo-album, public-proposal. PNAS FULL in b5. Reviewer: public-proposal has 1 source; photo-album 2. b3 review C launched.
- b3 review B done: 48.3% cut in all 5; Urdu 1855 date corrected (letters undated; collection 1271-1276 AH); Rose Day FAQ fixed. Ruling: broadly similar section order across different-language posts accepted (headings/lines/tables distinct). b3 review D launched.
- b5 J done (5): introverts, second-marriage, older-couples, arranged-marriage, tell-parents. b3 review E launched. Writers left: b5 H, I.
- b5 I done (5): photos, candles, balloons, dog, sunset. Reviewer: all 5 use 48.3% + 38.5% — likely forced, cut where not answering. balloons adds /happy-valentines-day-premium as 4th internal link (allowed, max 4). b3 review F launched. Writers left: b5 H.
- b5 H done (5): budget, rooftop, in-car, park, cafe. SERP unmeasured rows 37-40. Sci Rep FULL in b5. ALL 150 WRITTEN. b3 review G launched.
- b3 review C done: 48.3% cut; Bhawalkar on mr.wikisource is CC BY-SA 4.0 (author relicensed, VRT ticket) — paraphrase only, licence credited. OWNER FOLLOW-UP: publish propose-day-shayari-nepali on/after 1 Jan 2027 (Lekhnath d. 1965/66; Indian 60-year term ends by 1 Jan 2027 at latest). b3 review H launched.
- b3 review F done: phone/touch figures cut; Gujarati હોકર claim verified, wording corrected to હોકાર/હકાર; PMC13586125 verified; H2s de-converged. b3 review I launched.
- b3 review A done: wishes cluster de-duplicated (were translations of one structure); Telugu శ్రీమతి/శ్రీవారు gloss corrected; Premanand dates cut. b3 review J launched.
- b3 review D done: meaning cluster de-converged; Telugu stock phrase replaced; Bengali 2017 claim verified via MediaWiki API; Kittel edition fixed. Urdu 'اور ایک سوال' not Platts-checked (native review). b4 review A launched.
- b3 review H done: forced facts cut in all 5; Marathi shayari pair and Bengali pair restructured apart; Keshavsut verified. b4 review B launched.
- b3 review E done: Matina Paru day backed by Nepal Minute (note-passing detail still Wikipedia-only, said so); BS date verified; Tarai abstract verified; Tamil/Telugu/Malayalam lines de-duplicated. NOTE: orchestrator commits sweep in-flight reviewer edits — final commit after all reviews captures final state. b4 review C launched.
- b3 review G done: retracted PMC10231823 fully gone; Urdu gets Dowson 1887 grammar; Schaffnit sample corrected; Tagore quote verified; forced facts cut. b4 review D launched.
- b3 review I done: tables rebuilt (shared design); Akka Mahadevi quote corrected (comma); USNO moon re-verified; pick-up-lines-hindi de-mirrored from b4. b4 review E launched.
- b4 review D done: CapCut post now says India status unverified, points to Meta Reels templates/Edits; PIB orders re-checked; PLOS ONE b4 = 3 (at cap); Tagore s.22 scoped; forced facts cut. b4 review F launched.
- b4 review A done: image cluster tables rebuilt (were mirroring live hug/teddy image tables); CC licence wording corrected; rose study misdescription fixed (Hůla & Flegr excluded roses); doi.org links resolved. b4 review G launched.
- b4 review C done: Met paintings verified PD; 'our own trial runs' false claim in drawing-easy relabelled as untimed estimates; prompts-not-run stated; 'recorded speech' removed from Normal tier description (template-spec says 'your speech' only) — FINAL CHECK: grep all 150 for recorded/voice claims on the Normal tier. b4 review H launched.
- b3 review J done: ALL 50 b3 REVIEWED. husband shayari de-overlapped from live b2 husband post; unconfirmed ranking cut from funny; Manalastas claims scoped to abstract. b4 review I launched.
- b4 review B done: gif clip confirmed (marketing/love-gf-viral-reel.mp4), worded as one-off test; NDSS numbers verified; good-morning rebuilt away from teddy/kiss twins; forced facts cut. b4 review J launched.
- b4 review E done: letters restructured away from rose/b3 letters; Darwin + R&J quotes corrected; about.fb.com = 3 posts (at cap); good-night got 3rd source. b5 review A launched.
- b4 reviews G, H, I, J done: Hardy quote errors fixed; WHO figure replaces over-used West 2025; NIFT INDIAsize 3rd link; cake swap test passes (PMC10009361); Premium 'recorded voice' wording removed where found; equinox/Pancake Day/SMS counts verified. b4 left: F (running). b5 reviews B-E launched.
- b5 review A done: city facts re-verified; NY sunset fixed; Dubai 4th source (unfccc COP28 note), wrong abra claim cut. OWNER FOLLOW-UP: re-check Lodhi Garden hours (NDMC 503) and UAE portal (u.ae 404) before publishing delhi/dubai. b5 review F launched.
- b4 review F done: ALL 50 b4 REVIEWED. Song of Songs 2:10 dropped from my-love-messages; same-point papers replaced; 3rd links added. FINAL-FIX TODO: my-love-messages cites JLTR (Academy Publication — on Beall's list, treat as predatory) — swap. b5 review G launched.
- b5 review B done: city facts verified (Sky Garden 18 Jan release etc.); NOAA times verified; QIDs re-checked. FINAL-FIX TODO: Toronto Normal tier says 'speech in your voice' — normalise to 'your speech'. b5 review H launched.
- b5 review C done: Baggage Rules 2026 verified on Mangaluru notice; Atithi wording fixed; Zhang & Epley over-used — replaced with Bioud 2022 eLife; overlaps with live best-proposal-ideas / simple-proposal-ideas-her removed. b5 review I launched.
- b5 review G done: public-proposal + photo-album now 3 sources (YouGov 2014, Gilovich 2000, Surrey 2022 photobook); POSH sections verified + s.6 added; claims scoped to abstracts. b5 review J launched (LAST).
- b5 review H done: RBI EMI scoped; CO facts verified; overlaps (park/picture-ideas sunset, cafe/restaurant ring) removed. Remaining: b5 D, E, F, I, J in flight.
- b5 review D done: a-boy / boy-on-chat / for-engagement now ≥3 on-subject sources each (Ross 2009, Ohnishi 2019, Pruchniewska 2020, Reed 2025, Sagarkar 2026); BIS overlap with b4 jewellery removed. Remaining: b5 E, F, I, J.
- b5 review I done: photos/candles/balloons/dog/sunset verified; facts cut. Remaining: b5 E, F, J.
- b5 review E done: boyfriend-for-marriage 0→3 sources (Hoelscher for a different point, Before I Do 2014, Delhi SMA 30-day notice); others ≥3. Ruling: love-proposal-for-husband peer-reviewed item must be FAILED (encyclopedia + report are not peer-reviewed) — final-fix agent. Final checks on b3/b4: tiers/words/FAQs/kw/tplUrls clean; 'free' only non-pricing; 'typed speech' accepted (editor input). Remaining: b5 F, J.
- b5 review F done: all 5 ≥3 sources; BNS s.78 gender wording corrected; UGC definition corrected; Browning quotes exact. Ruling: BNS PDF in 2 posts for different clauses — OK (at cap 2, statute). Remaining: b5 J + final-fix agent.
- final-fix done: JLTR removed (Farag 2026 TWPL working paper added, labelled); husband peer-reviewed item moved to failed.
- b5 review J done: ALL 150 REVIEWED. Reed/Wong switched to unused findings; no SMA notice claim (no official page read).
- FINAL: all checks clean except structural factsUsed; arranged-marriage + tell-parents Wikipedia sources linked in body (out 2→3); REPORTs written; PR opened.
