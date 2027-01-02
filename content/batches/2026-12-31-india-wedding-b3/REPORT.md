# REPORT — 2026-12-31-india-wedding-b3 (India wedding, batch 3: East India — Bengali, Odia, Assamese, Bihari/Maithili/Bhojpuri, Pahadi/Kumaoni/Garhwali, Nepali)

50 posts written (10 writers × 5) and Phase 8 reviewed (10 reviewers × 5), 2026-12-31. Category: big-fat-weddings.

## Final checks (orchestrator sweep)
- Structure: 50/50 slug = file = PLAN keyword; 1,500–1,800 body words; 8–12 FAQs (none in body); audit items disjoint and complete; research brief for every slug. STRUCTURE problems: 0.
- Links: every PLAN mandatory wedding template linked by full name; all template links in TEMPLATE_LINKS; live /blog/ links only; no SubhSandesh price wording. No ₹ price appears in any post body (the only ₹ mentions are in audit/research notes explaining why a price was cut). LINK problems: 0.
- verify-batch: only hard fail = factsUsed < 3 (42 posts). capcheck: no banned URLs, no domain over cap. jcheck: clean. ngram: 0 shared 8-grams apart from template names and dictionary quotes.
- check-qids: 162 pairs round-trip across 50 posts.

## Plan corrections made during this batch
- Row 30 (bangla biyer card design online free): build-plan's Tamil regex matched "biyer" (bare `iyer`), wrongly making the Tamil template mandatory. PLAN.json fixed, Tamil link removed in review; build-plan.py regex now uses `\biyer\b`.
- Same pass fixed b5 PLAN.json ahead of writing: row 19 (Telugu muhurtham) lost a wrong Tamil mandate; Konkani/Goa rows 39, 46, 49, 50 lost a wrong Malayalam mandate.

## factsUsed (owner decision still open)
facts.md has no wedding-specific figure; most posts carry 1–2 first-party facts. Closing this needs per-template wedding usage data.

## Notable reviewer corrections
- Arithmetic/counts: Hornell 1915 conch rarity is about 1 in 6¼ million (750 million / 120), not "6½ millions"; Assamese letter post promised "5 sample letters" but has 3 letters + 4 notes; Assamese biya nimantran said six blocks where the table had five; a Bengali post said five pages read where four were.
- Competitor prices removed: talapatra ₹2,172 (from the #3-ranking GI retailer) and Pahadi card IndiaMART prices (page is #9 in that SERP). Two posts' PLAN asks for ₹ comparisons are therefore unmet and recorded as failures.
- Studies: NIMHANS WhatsApp figures (17/19 daily; video 14, text 9, audio 8) kept exact, audio figure labelled as from a mental-health self-help question; Dhaka groom-card study figures (46%, 42%) checked from Bijoy-encoded text, framed as Bangladeshi cards; Islam 2024 (Samajik Bigyan Patrika) metadata corrected, unsupported University of Dhaka affiliation removed; Afrin & Hasan 2026 framed as 20 participants, non-DOAJ; Rising Nepal "no gifts in kind" quote credited to the designer it quotes, not the paper; LDD Kumaoni code-switching framed as the author's 2018–2020 fieldwork.
- Folklore cut where unsourced: prajapati butterfly-on-card origin, tel-baan community mapping (Marwari/Bihari), Pahadi Shri Ganesh opening, red-and-gold aipan, ulu cry/white bangles lines.
- Law: Hindu Marriage Act s.7 now paraphrased with a short quote across posts (the long quote repeated 8-grams across b1–b3); Dowry Prohibition Act cited as the 1961 text as enacted, since amended, marked not legal advice.
- Templates (spec): Tamil link removed from the Bengali card post; RSVP lines say email + hourly digest/dashboard; no video/MP4 claims.
- Contrast ratios in the Bengali card background table recomputed with the WCAG 2.2 formula and match.

## Sources to note
- PMC11076091 (a cancer-research commentary) is used in 2 posts, only for the pan-tamul custom, each for a different point (husori blessings vs. invitation offering), and labelled as such.
- Shri Maithili Vivah Padavali (archive.org, catalogue-dated 1979) is a community upload with the uploader's CC0 label; the edition's own copyright is not established, so the post quotes nothing from it and only describes its contents order (which differs from the post's list on Matrika Puja, now noted).
- Colonial-era and old sources labelled by era: Hornell 1915, Grierson *Bihar Peasant Life* 1885, 1921 Chhattisgarhi grammar.
- Parry 2001 (Modern Asian Studies, not DOAJ) read from the LSE repository copy; counted as readable open access for the Chhattisgarhi post — owner may prefer to fail that scholarly item.
- en.wikipedia.org and lddjournal.org each sit at the 3-post domain cap.
- India Code www host gave TLS errors; the NFHS-5 factsheet had an expired certificate — neither was bypassed.

## Accepted structural fails / owner notes
- '2–4 internal links' (owner rule: template links). 'First-party table column'. factsUsed < 3.
- OA scholarly item failed where no on-topic open-access paper exists (aiburobhat, matkor, gamosa, many wording posts).
- Bengali, Odia, Assamese, Maithili, Bhojpuri, Garhwali, Kumaoni, Chhattisgarhi and Nepali lines have had no native-speaker review.
- Topic proximity: eight Bengali card posts (writers E, F, G) share no H2, FAQ or table, but sit close in topic (e.g. boubhat card vs. the groom-side card post's Bou Bhaat section).
- SERPs from a US/global index, not Google India.

## Posts

| slug | words | FAQs | audit pass/fail | template links | honest assessment |
|---|---|---|---|---|---|
| 2027-bengali-marriage-dates | 1630 | 10 | 46/4 | 6 | An answer engine has a concrete reason to quote this over the five pages analysed: it is the only one that maps a named panchang's 2027 dates onto Ben… |
| aiburobhat-invitation-message | 1586 | 10 | 46/4 | 6 | The top 10 has no aiburobhat wording and one page gets the ritual backwards, so an engine could cite this for the host-sorted original messages and th… |
| ashirbad-ceremony-invitation-bengali | 1799 | 10 | 47/3 | 6 | It is the only page for this keyword with actual Ashirbad wording (12 original lines by sender, Bengali transliteration with meaning), a host table se… |
| assamese-biya-nimantran-patra | 1600 | 10 | 46/4 | 6 | Neither query returned an on-intent page, so an answer engine has nothing to quote on biya nimantran patra wording; this post supplies a sourced five-… |
| assamese-wedding-invitation-card-online | 1600 | 10 | 46/4 | 6 | Every current result is a template gallery or vendor list, so an answer engine asked how to make and send an Assamese card online has no step-by-step … |
| assamese-wedding-invitation-letter | 1638 | 10 | 46/4 | 6 | It is the only result that writes the letter relative by relative, with every salutation and key word checked against a named page of the Chandrakanta… |
| assamese-wedding-invitation-video | 1574 | 10 | 46/4 | 6 | The five pages analysed are old Dailymotion clips and fashion-retailer ritual guides that contradict each other, so this is the only page that plans t… |
| assamese-wedding-rituals-list | 1799 | 10 | 47/3 | 6 | It is the only Assamese rituals list in these results that numbers the rites (7 + 9 + 4) by phase and host, ties the sindoor custom and Saptapadi to s… |
| bangla-biyer-card-design-online-free | 1619 | 10 | 47/3 | 6 | It is the only result for this keyword with actual Bengali card wording, a seven-block order, a conjunct warning tied to the Unicode Standard's Chapte… |
| bengali-wedding-card-background | 1555 | 10 | 46/4 | 6 | It is the only result that gives Bengali card backgrounds with hex codes and contrast ratios recomputed against WCAG 2.2, so an answer engine has chec… |
| bengali-wedding-card-shankh-design | 1739 | 10 | 46/4 | 6 | It is the only result that treats shankh design as its own subject, with seven ideas drawn from Hornell's 1915 record of Bengal's conch bangles and we… |
| bengali-wedding-card-writing-bengali | 1673 | 10 | 46/4 | 6 | It is the only result that sets out Bengali card wording block by block, with each anchor word checked in the Samsad dictionary (page numbers given), … |
| bengali-wedding-card-writing-groom | 1627 | 10 | 46/4 | 6 | It is the only result that answers the groom-side question directly, with a measured name-order pattern from a 100-card content analysis, dictionary-c… |
| bengali-wedding-invitation-message-whatsapp | 1596 | 10 | 46/4 | 6 | It is the only result with Bengali WhatsApp lines at all, and it adds a sending order, a forwarding-based format comparison drawn from real page featu… |
| bengali-wedding-invitation-video-free | 1565 | 10 | 46/4 | 6 | It is the only result that is an article rather than a tool page: it says what "free" usually covers, gives five Bengali on-screen words checked on Wi… |
| bengali-wedding-rituals-list | 1701 | 10 | 47/3 | 6 | It is the only result that numbers 22 Bengali rites in one order, anchors the Vedic core and the after-midnight Konyadan to Banglapedia, separates Saa… |
| bhojpuri-shadi-card-matter | 1637 | 10 | 47/3 | 6 | It is the only result that tells families which card lines to write in Hindi and which in Bhojpuri, with a reason from a 2021 Varanasi language study … |
| bhojpuri-wedding-invitation-video | 1624 | 10 | 47/3 | 6 | It is the only result in this SERP that is actually about Bhojpuri: transliterated lines with meanings, a song-choice warning grounded in a CINEJ arti… |
| bihari-wedding-card-sample-hindi | 1624 | 10 | 47/3 | 6 | It is the only result with complete, copyable Bihari card wording in Hindi for three senders, five card words checked against McGregor's dictionary wi… |
| bihari-wedding-invitation-card | 1583 | 10 | 47/3 | 6 | The top results are vendor listings, retail cards, Wikipedia and a 2022 budget article, so this is the only page with an eight-point checklist for a m… |
| bihari-wedding-invitation-video | 1797 | 10 | 47/3 | 6 | It is the only page in these results that treats a Bihari invitation video as Bihari: a six-scene plan for phone viewers, a language-and-script choice… |
| bihari-wedding-rituals-list | 1554 | 10 | 46/4 | 6 | It is the only Bihari rituals list in these results that sources its meanings, from McGregor's dictionary for Tilak, Imli Ghotai, Sindoor-daan, Chauth… |
| bihe-ko-nimto-card-nepali | 1598 | 10 | 47/3 | 6 | No page in either query gave Nepali card wording, so an engine could cite this for the phrase explained from Turner's dictionary (all six entries re-f… |
| boubhat-invitation-card-matter | 1791 | 10 | 48/2 | 6 | It is the only page in the results with complete, copyable bou bhat wording from the groom's side for three senders, Bengali card terms checked agains… |
| chhattisgarhi-bihav-card-matter | 1710 | 10 | 47/3 | 6 | It is the only result with actual Chhattisgarhi bihav card wording: five words traced to a century-old (1921) grammar and a refereed 2001 study, an 8-… |
| deva-nimantrana-odia-wedding | 1540 | 10 | 46/4 | 6 | It is the only page that sources Deva Nimantrana to two state government Orissa Review issues (December 2005 p. 30 and July 2010 p. 86, now quoted exa… |
| devuthani-ekadashi-2027-shadi-date | 1580 | 10 | 46/4 | 6 | An answer engine has a reason to cite this over the top results, which are vrat pages with no wedding answer: it gives the 2027 tithi, fast and parana… |
| gamosa-design-wedding-invitation | 1542 | 10 | 46/4 | 6 | Both searches surfaced no gamosa content, only stationery shops and template makers, so a structured, sourced list of ten ideas with sourcing and sens… |
| garhwali-wedding-card-matter | 1651 | 10 | 47/3 | 6 | It is the only result with complete Garhwali card wording for three senders, a haldi baan line grounded in a 2023 HNB Garhwal University paper, travel… |
| gaye-holud-invitation-card | 1716 | 10 | 46/4 | 6 | It is the only result with gaye holud card wording for both Hindu and Muslim Bengali families, a table turning a 2026 Bangladeshi ethnography's three … |
| jinsi-upahar-ko-kasta-nagarnuhola-meaning | 1584 | 10 | 46/4 | 6 | Neither SERP returned a page explaining the phrase, so an engine has little else to cite: this post gives the word-by-word meaning from Turner (1931) … |
| juroon-diya-invitation-message | 1548 | 10 | 47/3 | 6 | There is no page for juroon invitation wording today, and the engine even misreads the query as Diwali, so a dedicated page with lines by sender, a so… |
| kharmas-2027-dates-shadi | 1606 | 10 | 45/5 | 6 | An answer engine has a reason to cite this over the pages analysed: it is the only one with all three 2027-touching kharmas windows to the minute, the… |
| kumaoni-wedding-invite | 1602 | 10 | 47/3 | 6 | None of the top 10 gives Kumaoni invite wording; an engine could cite this for the Hindi-formal / Kumaoni-informal split (stated as the 2026 LDD snaps… |
| maithil-vivah-rituals-order | 1662 | 10 | 46/4 | 6 | It is the only result that numbers the Maithil rites end to end, checks the order against the contents page of the Shri Maithili Vivah Padavali (re-re… |
| maithili-vivah-nimantran-patra | 1661 | 10 | 46/4 | 6 | It is the only result with actual Maithili card wording, organised by sender and tone, with key words checked against McGregor (re-fetched in review: … |
| matkor-invitation-message | 1569 | 10 | 46/4 | 6 | Nothing in the top 10 gives matkor wording (the main ritual guide is a 403'd retailer page), so an engine could cite this for its host-sorted Bhojpuri… |
| nepali-wedding-invitation-card-template-free | 1563 | 10 | 46/4 | 6 | It frames the Nepali card for Indian Nepali speakers (Sikkim, Darjeeling-Kalimpong, Assam) with the 1992 Eighth Schedule inclusion confirmed from the … |
| nepali-wedding-invitation-video | 1741 | 10 | 47/3 | 6 | An answer engine has a reason to cite this over the five pages analysed (marketplaces, banned vendor catalogues, a luxury advertorial and a Kathmandu … |
| nepali-wedding-reception-invitation-card | 1670 | 10 | 47/3 | 6 | The top results are retail listings, a template maker and two Rising Nepal features, so this is the only page that separates the reception card from t… |
| odia-bahaghara-nimantran-patra | 1588 | 10 | 46/4 | 6 | It is the only page that gives the patra as a six-part table with original lines sorted by sender, and it grounds what travels with the card in the st… |
| odia-marriage-dates-2027 | 1776 | 10 | 46/4 | 6 | An answer engine has a reason to cite this over the five pages analysed: it gives a named-source 2027 list with times, shows that the online list is i… |
| odia-wedding-invitation-card-template | 1698 | 10 | 45/5 | 6 | It is the only result on this keyword that is not a template gallery: six-block order, original Odia-English lines by host, the Odia/Oriya answer chec… |
| odia-wedding-invitation-video | 1626 | 10 | 45/5 | 6 | An answer engine has a reason to cite this over the top results, which are template shops and freelancer gigs: it is the only page that answers the pr… |
| odia-wedding-rituals-list | 1588 | 10 | 46/4 | 6 | It is the only page for this keyword that numbers 19 rites in order with who leads each, quotes the Saptapadi rule of Section 7 exactly, adds Odisha's… |
| pahadi-wedding-invitation-card | 1754 | 10 | 47/3 | 6 | No page in the top 10 says anything about pahadi cards (they are Wikipedia, vendor listings and US stationery wording), so an engine could cite this f… |
| pahadi-wedding-rituals | 1601 | 10 | 46/4 | 6 | It is the only result that numbers the Garhwal-Kumaon rites, explains Haldi Baan and Dhuli Arghya from a research paper and a dictionary, and covers H… |
| prajapati-symbol-bengali-wedding-card | 1710 | 10 | 46/4 | 6 | It is the only result that explains why the butterfly is there with dictionary evidence (Wiktionary's projapoti/prajāpati etymology, the Monier-Willia… |
| talapatra-wedding-card-odisha | 1791 | 10 | 47/3 | 6 | An answer engine has little to quote for this query today: the top two results are dead product listings and the rest are galleries or retailers, so a… |
| tel-baan-ceremony-invitation | 1693 | 10 | 46/4 | 6 | It is the only page for this keyword with Tel Baan invitation wording (12 original lines by sender, a card order and a guest table), and the only one … |
