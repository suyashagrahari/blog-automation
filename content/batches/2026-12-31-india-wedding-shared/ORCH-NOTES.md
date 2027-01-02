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
- b5 committed 0889738e + pushed.
  writer b6-H = a38d2da98938e6c03
- b6-C done (11-15; ebible.org full; ta.wikisource swap). rev b6-C launching.
  rev b6-C = aba7cbd8cbcac5480
- b6-E done (21-25). Lobo PDF & Okamitsu at URL cap — writer b6-F warned. rev b6-E launching.
  rev b6-E = a38e202f8f721d678
- rev b6-C done (verses verified char-by-char; Joseph 2026 Exchanges verified; CC BY-SA credits added; Tamil post outbound links 2→3). b6 caps FULL: en.wikipedia, ebible.org, wordproject.org (3). Writers D/F/G/H warned. launching writer b6-I.
  writer b6-I = a214eb5d88c8ddf24
- b6-F done (26-30). rev b6-F + writer b6-J launching.
  rev b6-F = ad19265f52d72a1df. b6-J pushed back (6 running).
- b6-D done (16-20). capcheck b6: wordproject/ebible/vatican.va exactly 3 (ok). rev b6-D launching. 2026 journals (JEHE, ILN) flagged for legitimacy check.
  rev b6-D = aa325b71041373642
- b6-H done (36-40). rev b6-H launching (b6-J still queued; 6 running).
  rev b6-H = ab4c88d90684fdb72. b6-J back on queue.
- rev b6-E done (Thirukkural default replaceable per spec; edit-after-send only Holy Matrimony; Goa charter re-fetched 200 OK; Lobo peer review unconfirmed stated). launching writer b6-J.
  writer b6-J = a4341c507a53feedd
- b6-G done (31-35). ALL 50 b6 written except J (running). gutenberg is cap-exempt (capcheck list). rev b6-G launching.
  rev b6-G = a31888da874f55faa
- rev b6-F done (48.3%% wording fixed; Scroll Edition forwarding line matched to spec; password-in-forwarded-message advice fixed; 3rd outbound sources added).
- lesson 16 (b5-b6 review lessons) appended to all 60 b7-b12 writer tasks.
  writer b7-A = ab89515d0d43203de
- rev b6-H done (₹50 cut; ICMA s.4 exact via indiacode API; livestream window differs per template: chapel doors 30m/3h, Holy Matrimony 30m/2h; logo code points verified). launching writer b7-B.
  writer b7-B = a8e6c9c7e36d6285f
- rev b6-D done (2026 journals verified in DOAJ; verses char-matched; Tamil line ambiguity fixed; metaTitle 69 stays failed — keyword 60 chars). launching writer b7-C.
  writer b7-C = ace337406f6ec2cf8
- b6-I done (41-45). rev b6-I launching.
  rev b6-I = a5f748f6d3d9e0c90
- rev b6-G done (SAGE paper removed — banned publisher; overused verses swapped; ICMA s.12/s.26 scoped to licensed ministers; '30 lines'→16). launching writer b7-D.
  writer b7-D = a6746d19353926585
- rev b6-I done (Marathi-script claim corrected per spec; Gutenberg BCP = 1912 Edinburgh printing; couple-as-ministers framed Latin-rite + CCC 1623 via scborromeo; Paperlust Saturday error confirmed). launching writer b7-E.
  writer b7-E = a1dfdd104c40dcec8
- b7-B done (6-10). walima near-duplicate pair flagged. rev b7-B launching.
  rev b7-B = a0a5a8fd964cadbaf
- b7-A done (1-5). rev b7-A launching (6 shayari posts across A/B flagged).
  rev b7-A = ad10c6e15fb75c3c0
- b6-J done (46-50). ALL 50 b6 written. rev b6-J launching.
  rev b6-J = ab938de6adc1d2a95
- rev b7-A done (6 couplets + ~22 FAQs de-duplicated across shayari siblings; unsourced Zaidi quote cut; Open Linguistics 'little variation' respected). launching writer b7-F.
  writer b7-F = a65dfb50a2191e120
- rev b7-B done (Ghalib/Zauq story corrected to Azad; couplet length promise fixed; PLOS hate-speech paper moved to failed scholarly; walima pair de-overlapped, row 9 now 5 formats). launching writer b7-G.
  writer b7-G = aa8452a4a4d153829 (b7-D told to avoid walima sibling overlaps)
- b7-C done (11-15). doi.org resolver at 4 posts in b7 → rev C to swap rows 11/12 to publisher URLs. rev b7-C launching.
  rev b7-C = a52a6ab709a091b09
- b7-D done (16-20). walima-build.mjs scratch collision reported — rev D to crossover-check. rev b7-D + writer b7-H launching.
  rev b7-D = a3a22e9103c9e7711
  writer b7-H = a58ebe6315edd3bf0
- rev b6-J done (gazetteers don't describe the roce → claims reframed; syro-malabar order fixed; Knanaya henna detail fixed). ALL 50 b6 reviewed. b6 sweep; launching writer b7-I.
- b6 committed 2ac49d1d + pushed (qids: 6 Nuptial Mass false positives, Q902451 verified).
  writer b7-I = af9b14aed357ff640
- rev b7-C done (doi.org links swapped to publisher pages; rukhsati absence claim worded per sources checked; forced 90.9%%/11.1 cut; HadeethEnc grades as stated). launching writer b7-J.
  writer b7-J = a8af935d39526d22c
- b7-E done (21-25). rev b7-E launching.
  rev b7-E = a4f07557df6d6f4d5
- rev b7-D done (crossover clean after scratch collision; Kayalı 2025 is about Indian Muslims, DOAJ — my brief mislabelled it Turkish; duplicated Platts/Mehdipour/Sadri points cut). writer b7-H told to rewrite 8-grams copied in kerala-muslim post. launching writer b8-A.
  writer b8-A = a52d07e16f284f337
- rev b7-E done (Al-Ahkam study = 4 sirri marriages, no longer generalised; 786 sourced to Wiktionary; hadith labelled second-hand via papers; school positions per Azkia). launching writer b8-B.
  writer b8-B = a1f6a2665236127a3
- b7-H done (36-40). rev b7-H + writer b8-C launching.
  rev b7-H = a74ea6dd9619d1ea4. b8-C pushed back. NOTE: recount shows 7 agents running (rev b7-H + writers b7-F,G,I,J, b8-A,B) — one over the 6 cap since b8-A launch; hold launches until back to 6.
- b7-G done (31-35). rev b7-G launching (still 7 running; b8-C held).
  rev b7-G = acf6857efd0b83949
- b7-F done (26-30). rev b7-F HELD until a slot frees (6 running: rev H, rev G, writers b7-I, b7-J, b8-A, b8-B).
- b7-J done (46-50). ALL 50 b7 written. rev b7-F launched = a26e0a1bf0e347dfb; rev b7-J held until next slot.
- rev b7-H done (Oppana gloss corrected — Gundert: coming-of-age songs; chillu example fixed; Bohra same-day two-city sample fixed; forced facts cut → factsUsed 1 on 4 posts).
  rev b7-J = a397678074064d4f2
- rev b7-G done (11.1/48.3 forced cuts; Beary 81.3%% relabelled as the study's health subgroup; unquoted Shariat Act + state-registration claims removed; masjid names → placeholders). launching writer b8-C.
  writer b8-C = a0a3f9635b64416ed
- b8-A done (1-5). rev b8-A launching (medical-genetics sources in Parsi posts flagged for subject test).
  rev b8-A = ab53a14666918c464. lesson 17 (no community health/genetics sources; placeholder worship places; no forced figures) appended to 47 remaining writer tasks.
- b7-I done (41-45). ALL 50 b7 written. rev b7-I launching (₹6 EST cut; medical-source subject test).
  rev b7-I = ace34b120fddb0622
- rev b7-F done (hadith point de-duplicated; forced 90.9%% cut; mubarakbad POS fixed). rev b7-F resumed to CUT PMC12878351 hypertension study (lesson 17).
- rev b7-F follow-up done: PMC12878351 removed from nikah-mubarak-card-urdu. Scan of b7/b8 PMC sources: b7 Memon genetics (rev J handling), b7 Kannada health study PMC11392249 → rev b7-G resumed to cut; b8 Parsi genetics (rev b8-A handling); b8 Jain posts cite Indian J Psychiatry reviews on marriage (PMC5270277, PMC3705692) — to judge in rev b8-B.
- scan b1-b6 for medical sources: most cite a custom or reading (betel-nut custom, patch test, refractive error for elders) — acceptable. Clear lesson-17 case: b2 gujarati-wedding-rituals-list cites Madan 2010 thalassemia carrier frequency (PMC2927789) — queue a fix (cut or reframe as premarital screening advice only if sourced neutrally) before PR. b5 konkani (GSB lineage history, labelled) kept.
- rev b7-G follow-up done: PMC11392249 + 81.3%% removed from muslim-wedding-card-kannada (Omniglot Beary facts instead).
  b2 thalassemia fix agent = a1c0b7cb65964f1b0 (gujarati-wedding-rituals-list)
- rev b7-J done (Memon thalassaemia section CUT; own religious rulings removed from manjha-islam; manjha trio de-duplicated). launching writer b8-D.
  writer b8-D = a224b82ba2f6ed2d4
- b2 fix done: Madan thalassemia source removed from gujarati-wedding-rituals-list (Vishwakosh rites section instead; Platts added; scholarly item now failed). Uncommitted — will commit with b7. launching writer b8-E.
  writer b8-E = afc0632331adef2c5
- rev b8-A done (Parsi genetic claims cut; Chaubey/Joshi now single labelled history lines; madav saro corrected per Modi; forced 90.9/38.5 cut). srigranth.org at cap 3. launching writer b8-F.
  writer b8-F = a1bc694eade4bbdcc
- rev b7-I done (JMS SKIMS calorie note cut; ₹60–300 estimate cut; PNAS vision study kept with sample stated; 1832 betrothal section corrected). ALL 50 b7 reviewed. b7 sweep; launching writer b8-G.
- b7 committed 820ebbde + pushed (with b2 gujarati fix). tplfix done; Beary QID fixed.
  writer b8-G = a9a021728e29038bd
- b8-B done (6-10). mdpi.com at 4 in b8 → writer b8-D told to drop from sikh-wedding-invitation-songs. rev b8-B launching.
  rev b8-B = a8e5a391957babf64
- rev b8-B done (Mooney misquote fixed; Ang 788 default-not-fixed; 'duas'→blessings in Sikh post; Mahajan narrowed to 2 Jain quotes; mdpi back to 3). launching writer b8-H.
  writer b8-H = a2bdf4dc1037814b9
- b8-C done (11-15). rev b8-C launching.
  rev b8-C = a09710572e2a6a042
- b8-E done (21-25). sgpc.net at 3 (cap). rev b8-E launching.
  rev b8-E = a73eda8ee66509006
- b8-D done (16-20; samaj/9014 dropped from row 20 for cap; mdpi dropped from row 16). rev b8-D launching.
  rev b8-D = af7c6f491ff020aec
- rev b8-C done; follow-up sent: remove Julka 2017 (endocrinology, Jain fasting) + Somasundaram 2016 (psychiatry) re-added by reviewer — rule 17. Holding new writer launch (6 active).
- b8-G done (31-35). rev b8-G launching. (rev b8-C follow-up still running)
  rev b8-G = aefb21848f79ad339
- b8-F done (26-30). rev b8-F launching. Rule-17 fix for Parsi posts (PMC5470188 Chaubey genetics, PMC4566354 Joshi endocrinology) launching. Holding writer b8-I.
  rev b8-F = ab53d1eaf657445a0; parsi rule-17 fix = aae8118b3186cc497. rev b8-C follow-up done (Julka + Somasundaram removed).
- rev b8-E done (forced 90.9 cut; Marathi grammar fixed; jaggo pair split; RSVP digest wording per spec). launching writer b8-I.
  writer b8-I = a25b2eebca487270c
- rev b8-D done (SRM quotes exact via page images; Dowry Act s.3(1) quoted; Patil Borkhade correction; Khp1 dropped from row 20 for swap; Baghdad Sci J kept — publisher Univ. of Baghdad, bepress is only host). launching writer b8-J.
  writer b8-J = a83d9e2ee0bd32881 (last b8 writer)
- Parsi rule-17 fix done (Chaubey + Joshi removed; Modi 1922, Pluralism Project, FEZANA instead). pluralism.org now at cap 3 in b8. launching writer b9-A.
  writer b9-A = a570f313ad8464429
- writer b9-A hit ENOTFOUND network error early; resumed via SendMessage.
- rev b8-F done (forced figures cut; N. American gurdwara timing labelled; chura correction; Vostok removed from chunni → capcheck misses doi.org vs publisher pairing, now 2 posts). anand-karaj-explanation-card's 17 Oct 2023 is attributed to the Vostok abstract (Tribune: 16 Oct meeting) — left, attributed. launching writer b9-B.
  writer b9-B = af533b76f8ad535be
- b8-H done (36-40). Raj 2026 Contracept Reprod Med flagged for rule 17. rev b8-H launching.
  rev b8-H = a66f56d88b4c4b1ff
- rev b8-G done (Kaur&Basra COVID study cut; Punjabipedia added → at cap 3; Navkar 'nine lines' claim removed; SMA sections quoted exactly; jai/jay de-duplicated). launching writer b9-C.
  writer b9-C = a03f1d7c497af76b5
- b8-I done (41-45). indiacode TLS errors for writer; Sorokowski (Arch Sex Behav, Bhotiya) flagged rule 17; Article 21 nuance flagged. rev b8-I launching.
  rev b8-I = a98cbfd9c0cf6d5da
- b9-A done (1-5). rev b9-A launching.
  rev b9-A = a510f154c52ca58c2
- rev b8-H done (Allendorf was in 3 posts — capcheck never flagged >2; cut from row 40. Raj 2026 kept only for marriage-type split in row 36, cut from 38. Noise rules quoted; table added to row 40). capcheck b8–b12 patched to print '!! OVER CAP' (URL >2, domain >3); b8 now none over. launching writer b9-D.
  writer b9-D = ab057960b3315f1c9
- b8-J done (46-50). ALL 50 b8 written. rev b8-J launching.
  rev b8-J = aa298b7870d828e70
- b9-C done (11-15). rev b9-C launching.
  rev b9-C = a8bcd88a181ca6a9d
- b9-B done (6-10). rev b9-B launching.
  rev b9-B = a33518a6ca6d6534e
- rev b8-I done (Sorokowski cut; Shafin Jahan para 21 quoted from SC PDF; India Code via bare host DSpace API works — indiacode.gov.in/handle/123456789/496400 & 496388). launching writer b9-E.
  writer b9-E = affc0ec851063c367
- rev b9-A done (opli claim corrected to its abstract; duplicate sample names/dates in whatsapp post replaced; Platts तिलक reduced; forced 38.5 cut). launching writer b9-F.
  writer b9-F = a11259ad27dca92a4
- rev b9-C done (Dirasat Jordan cut; Banglapedia timing hedged; RSVP date fixed; chooda giver per source; forced 38.5 cut). launching writer b9-G.
  writer b9-G = a30f103f7888da145
- rev b9-B done (phone-study misread corrected: 11 of 101 people, 11 of 57 women; tilak table replaced; forced 48.3 cut; rokka 3rd link). launching writer b9-H.
  writer b9-H = ad7fbe58e07b8b159
- rev b8-J done (Satyarth Prakash non-marriage quotes removed; swayamvara misframing fixed; own validity 'Yes' removed; Rajput→Rajasthani). ALL 50 b8 reviewed. b8 sweep; launching writer b9-I.
- b8 committed 96a5f249 + pushed. writer b9-I = a24e39c1c30f818b5. (b9–b12 capcheck patches will go in with their batches)
- b9-D done (16-20). rev b9-D launching.
  rev b9-D = a3bc1ba3ac764c59c
- b9-E done (21-25). rev b9-E launching.
  rev b9-E = a0ddfb8451917eab1
- b9-F done (26-30). rev b9-F launching.
  rev b9-F = aa801c8d229af0747 (capcheck b9: no OVER CAP at launch)
- rev b9-D done (forced 48.3 cut; duplicate sample names replaced; Noise Rules quoted via bare indiacode host; muh dikhai gender-role claims removed; Pampas livestream line corrected). PLoS One at 3 b9 posts (cap). launching writer b9-J.
  writer b9-J = a29339a1002326c8b (last b9 writer)
- rev b9-E done (Pakistani studies labelled; 26-line count made true; film-song echo removed; livestream timing corrected; duplicate samples replaced). launching writer b10-A.
  writer b10-A = ad59708785223e53d
- rev b9-F done (EthnoAnthropoZoom cut from groom post — same paper on two hosts = 4 posts; Afrin&Hasan not DOAJ → scholarly failed; Tripodos wording fixed). Writer b9-G told to drop it from haldi-invitation-card-background. launching writer b10-B.
  writer b10-B = a343051724f9c6a0d
- b9-H done (36-40). rev b9-H launching.
  rev b9-H = a21858d2ab7522f67
- b9-G done (31-35; EthnoAnthropoZoom removed from haldi background → paper now 2 posts). rev b9-G launching.
  rev b9-G = afb582f5e88339c08
- b9-I done (41-45). rev b9-I launching.
  rev b9-I = aab92c587408f86ff
- rev b9-H done (unlinked sources → 3+ inline links in all 5; Lohri date confirmed; no Lohri template said plainly; capacities per spec). NOTE: spec line 16 says the 3-template engine (Premium/Pampas/Garden) allows edit after publishing — lesson 16c ('only Holy Matrimony') was about the Christian pair; omissions by writer G are harmless. launching writer b10-C.
  writer b10-C = a27aa451b75b9a8b8
- rev b9-G done (contrast ratios verified; Kumar 2023 = flower drying, Taluja 2026 = phone-access survey, neither health; duplicate sample names/dates moved; black-henna H2 cut, one safety line kept). launching writer b10-D.
  writer b10-D = afbae8c7110e30a94
- rev b9-I done (Mehmood cut; order framed as one common N. Indian order; HMA/Dowry Act/Noise Rules quoted from India Code; 3rd links added; dates moved off b3 collisions). 45/50 b9 reviewed; waiting writer b9-J. launching writer b10-E.
  writer b10-E = a895f696b5e6beda2
- b9-J done (46-50). ALL 50 b9 written. rev b9-J launching.
  rev b9-J = a457ef84550d929b7
- b10-A done (1-5). rev b10-A launching.
  rev b10-A = a4b12686191253308
- b10-B done (6-10). rev b10-B launching.
  rev b10-B = a53119535cf84ee56
- rev b9-J done. b9 committed c1c68e96 + pushed (spec-wording rewrite in 12 posts; Pampas Ganesh toggle corrected).
  launching writer b10-F
  writer b10-F = ae4ea50335bebbd12
- rev b10-A done (NO inline outbound links in all 5 — verifier counts batchMeta.sources, so 3–6 links item was falsely passed; now 3 inline each). Follow-up sent: cut PMC10013129 (COVID misinformation, South Asian community) — rule 17. Pre-merge TODO: scan b1–b12 for posts with <3 inline external links.
- rev b10-A follow-up done (PMC10013129 cut, Wiktionary parivar as 3rd link). support.google.com at 4 b10 posts — assigned to reviewers of hindi-songs-wedding-invitation-video / reception-invitation-message-whatsapp (note appended to rev-b10-C..F).
  launching writer b10-G
  writer b10-G = a8422086a9189c408
- b10-D done (16-20). rev b10-D launching.
  rev b10-D = ae798815e41244dd5
- b10-E done (21-25). rev b10-E launching.
  rev b10-E = a42b9a5f10407a1c9
- rev b10-B done (25 song film/years verified; lyric cut; s.52(1)(za) quote corrected; church/nikah timings added to south-indian post). capcheck b10: no OVER CAP. launching writer b10-H.
  writer b10-H = aa93a635ae49857b2
- rev b10-D done (Hurd 2026 cut as near-rule-17 + duplicate point; PIB 10 Dec 2026 APK release added; 48.3 forced line cut; spec sentence rewritten). Told rev E to cut Hurd from rude post. launching writer b10-I.
  writer b10-I = ac3e452b6c20a3222
- b10-C done (11-15). rev b10-C launching.
  rev b10-C = a668c45c9e2569ff9
- rev b10-E done (Hurd cut from rude post → UT Austin release; SC 1.4.5 → 1.4.4 to avoid b4 dup; Shaengchart = consumer survey, kept). Follow-up sent: verify song film/years in hindi-songs-wedding-invitation-video. b10-J held until a slot frees.
- rev b10-E follow-up done (7 song film/years verified via Wikipedia/Wikidata). launching writer b10-J.
  writer b10-J = afeae6aa3a8fcd16d
- rev b10-C done (support.google.com cut from reception → RFC 5545; PMC13651359 outcome = internet use, kept; Seufert lab-test labelled). 5/10 b10 reviewed (A–E). launching writer b11-A.
  writer b11-A = a8e14c4fa2cd5e414
- b10-F done (26-30). rev b10-F launching (copyright s.27 vs s.22 flagged).
  rev b10-F = a22e6e7479eead7a8
- b10-G done (31-35). rev b10-G launching.
  rev b10-G = a2dc1073ff23827ff
- rev b10-F done (1966 recording table cut; s.22 leads; 2 stress/technostress papers cut (rule 17) → Right to Disconnect Bill 2018 via livelaw PDF + Platts). launching writer b11-B.
  writer b11-B = afc7ba458ea57f21c
- b10-H done (36-40). rev b10-H launching.
  rev b10-H = aa86c4ff6f79ecc6e
- rev b10-G done (PMC10424421 Danish health-survey trial cut; Punjabi post now covers Hindu/Sikh/Muslim/Christian functions; Sikh link framed for Sikh couples). launching writer b11-C.
  writer b11-C = a4ea435bfe78734d4
- b11-A done (1-5). rev b11-A launching (row 4 date collides with b10 hashtag post).
  rev b11-A = ab608b078e87fb051
- rev b10-H done (Ferraz PLOS Digital Health cut → W3C WAI Older Users; WeddingWire unnamed; forced 48.3 cut in 4 posts; music post 9 FAQs). launching writer b11-D.
  writer b11-D = a9558b2ed4aa8cec1
- b10-I done (41-45). rev b10-I launching.
  rev b10-I = a2f5f650f90d8844f
- b10-J done (46-50). ALL 50 b10 written. rev b10-J launching.
  rev b10-J = ae39d2886f15eafd6
- rev b11-A done (date collision → Wed 16 Jun 2027; s.17(b) 'first owner' fix; Bar & Bench read via publisher's own AMP page (plain fetch, not a block workaround) — accepted; Palampur→Solan). launching writer b11-E.
  writer b11-E = ae5898342ffe53054
- rev b10-J done (Nagata cut rule 17; 90.9 cut; Iyer b4 overlap removed). Orchestrator: Iyer muhurtham 16 Jun 2027 collided with b11 caricature-ideas (just moved there) → Iyer moved to Wed 30 Jun 2027. 9/10 b10 reviewed; waiting rev b10-I. launching writer b11-F.
  writer b11-F = a7a6552677691d348
- 2 Jan: weekly limit killed b11 B–F writers; resumed all 5 via SendMessage after /login. rev b10-I done (Bilaspuri→Punjabi census fix; #E34234 contrast; Iizuka not DOAJ; ₹5 India Post kept with EST label per BRIEF). ALL 10 b10 reviews done → final sweep.
- b10 committed 885e69ab + pushed.
- pre-merge fixes: spec wording rewritten in 9 committed posts (b2,b6,b7,b8; uncommitted). Link-fix agent a19ab07cb66df1448 adding 3rd inline link to b6 betrothal-invitation-card-christian + b8 party-after-court-marriage-invitation-message.
- b11-B done (6-10). rev b11-B launching; launching writer b11-G.
  rev b11-B = af5a318fe6f1b72b7
  writer b11-G = a4b27d206406a684e
- pre-merge commit ed74b1b7: spec/specification wording removed from 31 posts b1-b9; b6 betrothal Wikisource URLs %-encoded (parens broke link count); b8 party-after-court-marriage + Wiktionary reception link.
- b11-D done (16-20). rev b11-D launching; launching writer b11-H.
  (b11-H returned to queue: 6-agent cap)
  rev b11-D = a8f9fb03d1427edd0
- b11-E done (21-25). rev b11-E launching.
  rev b11-E = ab691b0c4557416a9
- rev b11-B done (1957 Copyright Act text only + amendment caveat; food-waste 'claimed' misread fixed; buffet 22% vs 20%). launching writer b11-H.
  writer b11-H = afc466a83e16d1337
- b11-C done (11-15). rev b11-C launching.
  rev b11-C = aeda4106abbb75ded
- b11-F done (26-30). rev b11-F launching.
  rev b11-F = a9cf4d448640a923f
- rev b11-E done (QR-template facts aligned; DENSO module size 0.33mm; goo.gl exact; YouTube blog link added to row 22 → 4 links). launching writer b11-I.
  writer b11-I = a0ca87b94825082b2
- rev b11-C done (blessings wall text-only fix; mute vs play/stop exact; spam-guard section; distinct angles). launching writer b11-J.
  writer b11-J = abcc02900107a5985
- b11-G done (31-35). rev b11-G launching.
  rev b11-G = a7a5254b6aa37b40c
- rev b11-F done (Cochrane cut → Liu & Inchausti 2017 Survey Practice; PMC9330930 'Convivial Quarantines' COVID cut → Koçak 2019 OJCMT). launching writer b12-A.
  writer b12-A = a1ffc01717b6315ac
- rev b11-D done (PMC7230834 swapped → Sahoo 2024 BHU wedding food waste PMC10239724; Holy Matrimony English-only fix; WhatsApp Business pricing labelled). launching writer b12-B.
  writer b12-B = a5ea7a4ca4587f2a6
- rev b11-G done (Kural 45 cut as b4/b8 dup; PMC9962419 cut (public-health journal) → PNAS 2022 forward-cap model; I4C/APK cut as b10 dup). NOTE for b11 sweep: south-indian-wedding-invitation-video-templates templateUrls = 3 mandatory + 4 South Indian pages (deviates from PLAN) — align PLAN at sweep. launching writer b12-C.
  writer b12-C = a90d67e17a5fa73e0
- b11-H done (36-40). rev b11-H launching.
  rev b11-H = ac09a4adabe45fbd4
- b11-I done (41-45). rev b11-I launching (row 43 reuses PMC9330930 COVID study — must cut).
  rev b11-I = a43efb4054434876c
- b11-J done (46-50). ALL 50 b11 written. rev b11-J launching.
  rev b11-J = a5fba8a06663f9de4
- b12-B done (6-10). rev b12-B launching (row 10 Wikipedia-only sources → replace).
  rev b12-B = ac13d54674650dbf9
- b12-A done (1-5). rev b12-A launching (row 1 Wikipedia-heavy; next to row 10).
  rev b12-A = a4288f12db00b37dd
- rev b11-I done (both COVID papers cut from livestream post → tzdb + EU Directive 2000/84; BC year-round UTC-7 fix; Aadhaar-format sample number removed). launching writer b12-D.
  writer b12-D = a66a404449e1df357
- rev b11-H done (8 reel songs replaced — all were b10 dups; RFC 3986/ogp.me swapped for ECMA-262 + Mossano 2023). CORRECTION: my rev-b11-H note said rfc-editor/whatwg/ogp.me are not cap-exempt — wrong; verify.config.json capExemptDomains lists them (standards). No harm. launching writer b12-E.
  writer b12-E = a2ab1264294dbc81e
- rev b11-J done (PMC12827046 moved off b10's points; Ambastha translation fix; Hindi toggle per design). ALL b11 reviewed. launching writer b12-F; running b11 final checks.
  writer b12-F = a69455f9b471b69e0
- b12-C done (11-15). rev b12-C launching (4 card-price posts in b12 — overlap watch).
  rev b12-C = a0922704d6cb37954
- rev b12-B done (Réponse attendue claim cut (unsourced); Platts for सपरिवार; Valentine/Parasher attribution fixed; per-piece now OpenStax + Kuhn ISO 216, 1 Wikipedia). launching writer b12-G.
  writer b12-G = afb3d0a6266b68e08
- rev b12-A done (rate list: Wikipedia removed → Virudhunagar profile + CPA 2019 s.2(47); Punjabi list HMA s.7(2) from India Code; Dowry para cut as dup). TODO: reviewers of bahu-aagman-invitation-after-wedding and b12 boss siblings must check overlap vs bahubhoj-card-matter and wedding-invitation-mail-boss-colleagues. launching writer b12-H.
  writer b12-H = a3f9a8fedb3e3b1bd (overlap note pre-set in rev-b12-E/H)
- rev b12-C done (recurring error: 'only two designs offer a PNG' — palace-door + both Christian pages also do; fixed in 3 posts. TODO final: grep b1–b12 for the same claim). launching writer b12-I.
  writer b12-I = a7a575d7e3864ba00
- PNG claim sweep b1–b12: 9 'only one/two' claims checked against the template facts (PNG = shaadi-card, reception, palace-door, christian-wedding, christian-wedding-2); 8 are correctly scoped to the pages linked; fixed b11 wedding-card-photo-prompt FAQ (unscoped 'only two designs').
- b12-D done (16-20). rev b12-D launching.
  rev b12-D = a5fab6af659092963
- b12-E done (21-25). rev b12-E launching (row 25 psychology journals → rule 17 check).
  rev b12-E = a84dadb2ac8b873cd
- b12-F done (26-30). rev b12-F launching.
  rev b12-F = a4a3617c6c698b57e
- b12-G done (31-35). rev b12-G launching (The Knot named; reception cluster overlap).
  rev b12-G = ab63cf321ce82b2d4
- rev b12-E done (Guohao/Dove + Xiao/Frontiers cut as banned publishers → Petitta 2023; CCS Rules 13(2) hedged; relatives-abroad lead time aligned to 8 months; Shintani split by finding). launching LAST writer b12-J.
  writer b12-J = ae96be288752b0383
- rev b12-D done (Report 287 title quoted; NRI Bill 'remains a bill'; Shen misattribution fixed; BHU review different point; forced facts cut). Banned-publisher scan b1–b12 (SAGE/Frontiers/T&F/Dove/Elsevier/arXiv/SSRN): ONE hit — b12 indian-wedding-reception-invitation-message SAGE Open 10.1177/2158244013503829 → sent to rev b12-G to cut.
- b12-H done (36-40). rev b12-H launching (Emily Post URL at 3 in b12 → row 39 must switch).
  rev b12-H = adac4b98233cb6e7a
- rev b12-F done (Sedlmeier kept: cross-cultural time cognition, non-health, samples exact; 3 Punjabi songs unused elsewhere, verified; s.22 added unlinked; ?to= share-button nuance per facts; 2 wrongly-passed scholarly items moved to failed).
- rev b12-G done (PMC11288408 friendship-health report cut; SAGE Open cut → McGregor; competitor names neutralised; Royal template named for elephant art; kharmas time difference vs b3 explained).
- b12-I done (41-45). rev b12-I launching.
  rev b12-I = af45903ed14cae02f
- rev b12-H done (HMA s.7 / Anand s.2 / Dowry s.3 reuse cut; Emily Post → Sherwood 1887 (gutenberg 8399); NBER labelled analogy; RSVP digest fixed). Note: full date uniqueness across 600 not achievable — names unique, weekdays checked, no clash with overlap posts.
- rev b12-I done (BMC Psychology kept: celebrity liking/forgiveness, non-health; relatives-abroad lead time 35 weeks; samples exact). Only writer b12-J remains.
- b12-J done (46-50). ALL 600 WRITTEN. rev b12-J (last) launching.
  rev b12-J = aa31c920d0dade66a
- rev b12-J done (statute points swapped to unused subsections; PeerJ claim narrowed; QR/Plus Codes rebuilt vs b11). ALL 600 REVIEWED. running b12 final checks.
