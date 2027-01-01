# ORCH-NOTES — India wedding 600 (2026-12-31)

User request 2026-12-31: research 600 India wedding keywords (all religions/regions) in 12 batches, then write all 600 with the same pipeline as the US run, and merge into main (explicitly authorised for this run).

- Keyword run committed fa4fbca7; plans 2a2c2d85. Branch batch/2026-12-31-india-wedding (from main dd92fcd3).
- Task files and queue: /private/tmp/claude-501/s/753266747633/scratchpad/wed/t/ (wtask-b<n>-<W>.txt, rev-b<n>-<W>.txt, queue.txt). caffeinate PID 2568.
- Sweep: python3 -I content/batches/2026-12-31-india-wedding-shared/sweep.py <ID>
- Writers b1: A=abc291bcf085445a8 B=abb81ce7efd541c5d C=ae4df94589b3bbec3 D=aee49eee352e900ec E=af152338b8271daa9 F=ab2c30a5a17ec6b86
- b1-B done (rows 6-10). rev b1-B launching.
  rev b1-B = a202fe506280de55a
- b1-A done (1-5). rev b1-A launching.
  rev b1-A = a0965d3c0d8a088df
- b1-C done (11-15). rev b1-C launching.
  rev b1-C = ae1657317c7c3be48
- b1-E done (21-25). rev b1-E launching. NOTE muhurat count differs by panchang (Drik 96 vs AstroSage 91) — posts attribute.
  rev b1-E = a9bae7a4dcd73af30
- b1-D done (16-20). drikpanchang cap exemption removed b1-b12 (was in 10-12 b1 posts); reviewers told to keep only in date rows. rev b1-D launching.
- b1-F done (26-30). rev b1-F launching. 3 muhurat rows in b1 — differentiate (planner / panchang-count / shadi).
  rev b1-D = aec1dafda51a6bef6
  rev b1-F = a351ec1c356686f67
- rev b1-A done (NIMHANS misquote fixed, Kilkari NFHS-4 reframed, Wiktionary overstatement fixed, forced facts cut). launching writer b1-G.
  writer b1-G = a53b139fd71805459
- rev b1-B done (drik cut from ladki/ladke/poti; timing aligned with kitne-din; India Code bot-gated → Acts named only). launching writer b1-H.
  writer b1-H = a3d671e680863f986
- rev b1-C done (Vannoy Behav Sci gratitude paper; India Code gov.in handle works; Royal Indian Wedding language claim fixed). launching writer b1-I.
  writer b1-I = ab558ae7b7253e5bb
- rev b1-E done (muhurat counts credited to AstroSage, Drik named unlinked; nakshatra error fixed; template ?to= claims fixed; forced facts cut). launching writer b1-J.
  writer b1-J = ae953a2101238267b
- rev b1-D done (drik removed from 5; Raj 2018-19 data fixed; Pew figures verified; viral metaTitle made true). launching writer b2-A.
  writer b2-A = a7bd356a6230ab111
- rev b1-F done (muhurat planner re-angled, 6 dup FAQs replaced; PIB merged; forced figures cut; dup example dates fixed). launching writer b2-B.
  writer b2-B = a57601de9f068ed66
- b1-G done (31-35: muhurat months). rev b1-G launching.
  rev b1-G = aa9bb25e6d69fd72d
- b1-I done (41-45). indiacode.gov.in made cap-exempt (official statutes) all batches. rev b1-I launching.
  rev b1-I = acbdda8e398a181c7
- b1-H done (36-40). rev b1-H launching.
  rev b1-H = aa0c803ce56c28317
- b2-A done (5 Marathi posts). rev b2-A launching.
  rev b2-A = ad3bcc2b123e90b63
- b2-B done (6-10). rev b2-B launching.
  rev b2-B = a65aade127ce18e50
- b1-J done (46-50). ALL 50 b1 written. rev b1-J launching.
  rev b1-J = ad74d89468af880f3
- rev b1-G done (Dec night-window count fixed 4→5; PanchangBodh method claim fixed; dup sections replaced). launching writer b2-C.
  writer b2-C = ae7f44a9333aefdef
- rev b1-I done (PMC claims narrowed to abstract; Bengali row sourced Banglapedia; HMA s.7(2) linked; dup FAQs replaced). launching writer b2-D.
  writer b2-D = a0e7c7150ea200606
- rev b1-H done (Dowry Act quoted exactly via NCW PDF — indiacode JS-gated for scripts; Sumanto 2017 DOAJ closes scholarly on ganesh design; invented PNG claim removed). launching writer b2-E.
  writer b2-E = a01d7f42c5cff5d48
- rev b2-A done (Raj uncles 29.8% nuance; Hu abstract narrowed to 4-5yo; Pal quote exact; PNG claim fixed). launching writer b2-F.
  writer b2-F = a3baa6a22dac771a1
- rev b2-B done (rival ₹299 cut; Warli precision overclaim fixed; Pune/Mumbai nuance; madhe differentiated). launching writer b2-G.
  writer b2-G = a89e3d012745bf533
- rev b1-J done. ALL 50 b1 reviewed. launching writer b2-H; running b1 sweep.
  writer b2-H = a38a50b223d05eda2
- b2-F done (26-30). rev b2-F launching.
  rev b2-F = aa0f9fc86e5e3d8a0
- b2-E done (21-25; Gupte 1911 Prabhu source). rev b2-E launching.
  rev b2-E = aa55418e1bc07be5d
- b2-C done (11-15). rev b2-C launching; writer b2-I launching (slot).
  rev b2-C = a95cb81a9e67705f0 (b2-I NOT launched: 6 running; returned to queue)
- b2-G done (31-35). rev b2-G launching.
  rev b2-G = ab8d8196210425d4e
- b2-D done (16-20). rev b2-D launching.
  rev b2-D = a5c96c8d5966c36c8
- b2-H done (36-40). PLAN FIX: marathi template removed from mandatory on non-Marathi b2 rows (11,12,14-19,29-46,49,50); BRIEF note added; reviewers C,D,F,G messaged; rev b2-H launching.
  rev b2-H = ad0fc846f9b766ba8
- rev b2-E done (Gupte quotes/pages verified, 'among Prabhus in 1911' framing; 'most guests' → about half). Gupte cited in 5 posts, different pages (archive.org exempt) — note in REPORT. launching writer b2-I.
  writer b2-I = a45515cf558398458
- rev b2-C done (marathi link removed rows 11,12,14,15; akshata date moved to a real window; voice-note claim fixed). launching writer b2-J.
  writer b2-J = a11a32f2d7f5f46cb
- rev b2-G done (marathi link removed 31-35; Royal = sandstone gateway w/ jaali per spec; Census/Gold exact). launching writer b3-A.
  writer b3-A = ad35f93358dedb5e2
- rev b2-H done (marathi link removed 36-40; ₹259 removed; Pantano abstract exact). launching writer b3-B.
  writer b3-B = a164737be713ef484
- rev b2-F done (kelvan Palghar paper → Gupte p.11; reception now SMA s.12(2) + Maharashtra Reg Act s.6; rituals order sourced Gupte pp.15-16; marathi link removed 29,30). Gupte now 7 b2 posts (different pages, archive.org exempt) — REPORT note. launching writer b3-C.
  writer b3-C = add17274a07c4418f
- rev b2-D done (marathi link removed 16-19; Raj cut from sagai → Pandya 2015; Speed Post ₹47 corrected; 4 pheras + saptapadi distinct; thalassemia caste freqs dropped). launching writer b3-D.
  writer b3-D = aaeb6c24e3c227caa
- b3-A done (1-5 Odia/Nepali). rev b3-A launching.
  rev b3-A = a08369aff35687273
- b2-I done (41-45). rev b2-I launching.
  rev b2-I = a8e30772209449883
- b3-C done (11-15). rev b3-C launching.
  rev b3-C = ac4b09286778e75b9
- b3-B done (6-10 dates/video). rev b3-B launching.
  rev b3-B = adb77c51d5dbf8149
- b3-D done (16-20). rev b3-D launching.
  rev b3-D = aae15c9539fb476df
- rev b3-A done (PRS bill not 'official'; Sukhili fix; Odisha IGR Form V added as 3rd source). launching writer b3-E.
  writer b3-E = accfaa68a19c9ab55
- rev b2-I done (Speed Post ₹19 local/₹47 other per PIB; Mäder 27 interviews; Garlough/UNESCO exact; kankotri labelled common usage). launching writer b3-F.
  writer b3-F = acd9ce17dfdf266b2
- b2-J done (46-50). ALL 50 b2 written. rev b2-J launching.
  rev b2-J = adee74e957e57af95
- rev b3-C done (YouTube Unlisted exact; 3 template-spec errors fixed in bhojpuri; Glotto claim narrowed; Bihar Museum Kohbar added). PMC8519446 used in b2 mameru + b3 bihari card (cross-batch, different points). launching writer b3-G.
  writer b3-G = ac78856ae543ec0ab
- rev b3-D done (Gaenszle paraphrase fixed; 700-char limit corrected — lesson 14 added to remaining tasks). launching writer b3-H.
  writer b3-H = a87832acb86c593cf
- rev b3-B done (Drik in top10 for odia/bengali dates → rebuilt on PanchangBodh; pre-dawn 10→2; devuthani re-angled w/ Crooke 1896). panchangbodh at cap in b3. launching writer b3-I.
  writer b3-I = afd83fba3f0e6d103
- rev b2-J done. ALL 50 b2 reviewed. launching writer b3-J; b2 sweep.
- b3-F done (26-30). PLAN FIX: b3 r30 tamil removed (biyer~iyer); b5 r19 tamil removed (muhurtham), b5 r39/46/49/50 malayalam removed (konkani/goa); build-plan tamil regex fixed. rev b3-F launching.
  rev b3-F = a7228f271b56d198c
- b3-E done (21-25). rev b3-E launching.
  rev b3-E = a2374bada05c42b15
- b3-H done (36-40). rev b3-H launching.
  rev b3-H = a9d6cf62b3967e25a
- rev b3-F done (Tamil removed r30; HMA quote shortened for ngram; tel-baan community claims cut). b3-G done (31-35). 429 limit hit ~; resumed b3-I, b3-J writers and rev E, H via SendMessage. rev b3-G launching.
  rev b3-G = a47af0fb1bf4e26b7; launching writer b4-A.
  writer b4-A = ad8d296acfb373d9e
- rev b3-E done (shankh rarity ratio fixed to 1 in 6¼ million; NIMHANS audio figure context; contrast ratios verified). launching writer b4-B.
  writer b4-B = a0e2ca3632a05b1b7
- rev b3-H done (₹2,172 from #3 SERP retailer cut; six→five blocks; gamosa GI details verified). launching writer b4-C.
  writer b4-C = a2e402afb5cd780dd
- b3-I done (41-45). rev b3-I launching.
  rev b3-I = a9871aa9aea25afa7
- b3-J done (46-50). ALL 50 b3 written. rev b3-J launching.
  rev b3-J = a399469a9ad11e21a
- rev b3-G done (Islam metadata fixed; cgculture.in added as 3rd source; gaye holud table added + scholarly moved to failed). Parry MAS via LSE OA copy accepted as readable OA. launching writer b4-D.
  writer b4-D = ad966aa34c5f866b4
- rev b3-I done (assamese letter '5 letters' → 3 letters + 4 notes; Padavali 1979 archive.org copy copyright unclear — nothing quoted, link kept, REPORT note; HMA quote paraphrased). launching writer b4-E.
  writer b4-E = a85833fc60b394b0b
- rev b3-J done (IndiaMART #9 SERP prices cut; Rising Nepal quote credited to designer; aiburobhat/boubhat sourced). ALL 50 b3 reviewed. launching writer b4-F; b3 sweep.
  writer b4-F = ae9a8d669cb697c60
- b3 sweep: STRUCTURE 0, LINK 0, factsUsed<3 42, verify ✗ 0, capcheck none banned, jcheck clean; qids 162 pairs OK.
- b3 committed a3c43ad5 + pushed.
- b4-B done (6-10). rev b4-B launching (no slot for new writer; 6 running after).
  rev b4-B = ab0b02129089ba0d2
- b4-A done (1-5). rev b4-A launching.
  rev b4-A = a6461a4377f5e7a40
- b4-C done (11-15). rev b4-C launching.
  rev b4-C = a848a9f9d479d4031
- rev b4-B done (WeddingWire card prices + Picsart price cut; Chi./Sow. and lakkinam dupes with row 11 cut). launching writer b4-G.
  writer b4-G = a152be00c30ea9977
- rev b4-A done (MDPI claim rewritten to abstract; forced 38.5%% cut in 2 posts → factsUsed 1; row 5 sample date de-duplicated; shastras 'not Vedic' claim cut). ta.wikisource at 3 posts (cap-exempt anyway). launching writer b4-H.
  writer b4-H = a21183a3f8de58aa1
- b4-D done (16-20). rev b4-D launching.
  rev b4-D = ac8e9aba5807b287e
- rev b4-C done (ICTACT dropped from row 13; forced facts cut; PNG claims scoped — verified correct vs spec: of linked pages only /reception has PNG). b4-E done (21-25). rev b4-E + writer b4-I launching.
  rev b4-E = a83a4245e9daf6084; writer b4-I = ab7adda5c83a92100
- rev b4-D done (livestream window fixed vs spec; forced facts cut; gendered joke replaced; 'is SubhSandesh an app' FAQ limited to spec). launching writer b4-J.
  writer b4-J = a8b9adc6e88bd514d
- b4-F done (26-30). rev b4-F launching.
  rev b4-F = a59558c17eff50404
- rev b4-E done (Sri Lanka census report replaces Wikipedia; Iyengar acharya pairing softened; reception limits per spec). PLoS One at 3 in b4 (full, not over). launching writer b5-A.
  writer b5-A = ae9a82e5d8665df42
- rev b4-F done (HMA s.7 paraphrased; forwarded-link name behaviour per spec; engagement sample Lines column fixed; forced facts cut). launching writer b5-B.
  writer b5-B = ad6e913df1ef401c8
- b4-G done (31-35). rev b4-G launching.
  rev b4-G = a6f3335852b98f9a9
- b4-H done (36-40). Writer reported H-build.mjs scratch collision (may have overwritten another agent's builder). rev b4-H launching.
  rev b4-H = a25ba9a48b3e709eb
- b4-I done (41-45). caps checked by orchestrator: SAMAJ 8309 ×2, 9727 ×1, ICTACT ×2, PMC10445885 ×2 cited (row 35 mentions only in audit), Divya PDF ×2. rev b4-I launching.
  rev b4-I = a1de59c44eae5420d
- rev b4-G done (Drik not in own top 10, kept; livestream timing per spec; nalangu metaTitle 13→14 lines; ritual specifics softened). launching writer b5-C.
  writer b5-C = a935d9452b5c8a3c8
- b4-J done (46-50). ALL 50 b4 written. rev b4-J launching.
  rev b4-J = ad930e336c1f96399
- rev b4-H done (H-build collision harmless — all 5 JSONs own content; RGD fees re-checked; songs/indian tables cut to 5 rows; forced fact cut). launching writer b5-D.
  writer b5-D = a6c43b0710798898d
- rev b4-I done (s.7A named as TN Amendment Act 1967, no link, not legal advice; duplicate Lexicon points cut; Dowry Act s.2 via Wikisource). Open: muhurthakkaal Lexicon gloss in both row 8 and row 42 — accepted (dictionary, different posts' angles), REPORT note. launching writer b5-E.
  writer b5-E = a44c3f54de340c491
- rev b4-J done. ALL 50 b4 reviewed. launching writer b5-F; b4 sweep.
- b4 sweep clean (qids: 2 false positives verified). b4 committed e17dc897 + pushed.
  writer b5-F = a55a8ee9b9436fc52
- b5-A done (1-5). rev b5-A launching.
  rev b5-A = a20b4641807f3a7c9
- b5-B done (6-10). rev b5-B launching.
  rev b5-B = a8d2fea00c036a7be
- rev b5-A done (row 2 de-mirrored from row 1; metaTitle 60; 'free' only in keyword phrase; JMIR/Cureus points split). Orchestrator mixed-script scan b1-b5: clean. launching writer b5-G.
  writer b5-G = a1952e11e290832d0
- b5-C done (11-15). rev b5-C launching (told to cut unlinked competitor ₹ estimates).
  rev b5-C = a57cfd9a1a57b2f23
- rev b5-B done (foreign analogies labelled; 90.9%% cut in all 5; mirrored tables/FAQs vs b5-A replaced). Asked it to append research .md notes. launching writer b5-H.
  writer b5-H = a966a90728ee1a5dd
- b5-D done (16-20). rev b5-D launching.
  rev b5-D = a15fd7bdf2c232356
- b5-E done (21-25). rev b5-E launching.
  rev b5-E = a1fc68210bb58dc24
- b5-F done (26-30). rev b5-F launching.
  rev b5-F = a9c63d368c9beb649
- rev b5-C done (all ₹ cut incl. WedMeGood-sourced; KanCMD script claim corrected; Shorts quote replaced; 8 mirrored FAQs replaced). launching writer b5-I.
  writer b5-I = af906e1c71bea8377
- rev b5-D done (forced facts cut → 1 each; Telugu card 9-block order fixed to match own sample; Drik Hyderabad re-verified). launching writer b5-J.
  writer b5-J = aee4c7c73b8327372
- rev b5-F done (contraception paper dropped from 2 posts; Pampas & Peony theme claim fixed; Guruvayur attributed + confirm with temple). launching writer b6-A.
  writer b6-A = a98fbec4adae0450b
- rev b5-E done (₹ cut; Thurston quote not in Vol.1 removed; Kalam dropped from engagement post; after-midnight example fixed). ngram: residual 8-grams around shared 48.3%%/38.5%% fact sentences — note for sweep. launching writer b6-B.
  writer b6-B = ac3bbe02ba3413e24
- b5-G done (31-35). rev b5-G launching.
  rev b5-G = a066abc0512b24f65
- rev b5-G done (90.9%% cut in all 5; Gulf offsets all six states; ~17 duplicate FAQs replaced; HMA s.7 quoted exactly from Wikisource). Open: താലി gloss also in marriage-invitation-letter-malayalam (dictionary, accepted). launching writer b6-C.
  writer b6-C = af6e951be30673935
- b5-H done (36-40). rev b5-H launching (told to cut vendor ₹; KMS in 4 posts).
  rev b5-H = a5cacc3e67c2d4923
- b5-I done (41-45). rev b5-I launching (near-duplicate keyword pairs flagged).
  rev b5-I = afdbdeea23e7da965
- b6-B done (6-10). rev b6-B launching.
  rev b6-B = a26f03e1af0a35325
- rev b5-H done (₹ cut in 3 posts; KMS points de-duplicated across rows 31/32/37/38; '5 letters' → 4; DHNB five-script dupe removed). launching writer b6-D.
  writer b6-D = ad59d1e0bf1982cde
- b5-J done (46-50). ALL 50 b5 written. rev b5-J launching.
  rev b5-J = a9f94bfbe1e27d873
- b6-A done (1-5). CAP BREACH found by orchestrator: PMC3705692 in 4 b6 posts — rev A told to remove from row 2; writer b6-C told to drop from bible-verses. rev b6-A + writer b6-E launching.
  rev b6-A = aa6187238ec127438. b6-E pushed back (6 running).
- rev b5-I done (near-dup pairs de-overlapped; Kodava Wikipedia removed, taluk claim fixed; 90.9%% cut). launching writer b6-E.
  writer b6-E = a3bc3cbb1bc73f936
- rev b6-B done (ICMA s.10 with provisos; Pew sample size removed; othukalyanam no longer glossed; vatican.va back to 2). My brief mislabelled Potoczny as Polish analogy — reviewer correctly labelled it a Polish-language paper on the Knanaya (verified in posts). launching writer b6-F.
  writer b6-F = af721b7fa87481afd
- rev b5-J done (goa.gov.in 403 to scripted fetch → figures cut; Wikipedia fact source replaced by Omniglot; monsoon author/wording fixed; 11.1 stretched claim cut). ALL 50 b5 reviewed. launching writer b6-G; b5 sweep.
- rev b6-A done (PMC3705692 removed from row 2 → 2 posts; Rose removed from row 3; invented/real clergy names removed from pastor post; Kannada Bible labelled older PD translation). b5 sweep clean; qids 3 'Bengaluru' false positives (Q1355 enwiki = Bengaluru, verified). launching writer b6-H.
