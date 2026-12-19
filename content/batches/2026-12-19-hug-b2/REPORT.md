# REPORT — 2026-12-19-hug-b2 — Hug Day 2027, batch 2 (50 blogs)

Rows from the Valentine-week PLAN hug-B2, filled from hug-B3 (selection and dropped rows in ORCH-NOTES.md). Ten writers (A–J, 5 rows each), then one independent reviewer per cluster. Category `valentines-day`. Hug Day 2027 = Friday 12 February 2027.

## Owner rule: all three Hug Day templates in every post
Every post links `/happy-hug-day`, `/happy-hug-day-premium` and `/happy-hug-day-ultra` exactly once in the body and lists all three in `batchMeta.templateUrls` (checked by script on all 50; `verify.config.json` mandatoryLinks). Descriptions follow `template-spec.md` only: the basic page is a café with a Hug Menu, a squishy first hug and tear-off coupons (no letter, no custom coupon text); no years; never "free" or a price.

## Checks (19 Dec 2026)
- verify-batch: 43 problems, all "factsUsed < 3" (structural: facts.md has no Hug Day data; forced facts were cut in review, never added). Audit 2,388/2,500.
- capcheck: no banned URLs. jcheck: no journal over cap.
- ngram (8-word, against every Valentine-week batch): 49 posts at 0; the ex-girlfriend post shares only its verbatim quote of BNS s.78.
- Script: templates once each, templateUrls, category, FAQs 8–12 (none in body), metaDescription 150–160, audit disjoint and complete (50 items), no price/free about SubhSandesh, no year near template links, no "letter" on the basic tier.

## Real errors reviewers caught (examples)
- Template descriptions: several posts gave the basic Hug Day page a letter, implied custom coupon text, or invented "five styles"/"cities" — all rewritten from the spec.
- Forced first-party figures (another template's hug-tap/voice-note data, a views figure misread as "reopened", an apology-page edit gap called "all templates") cut across ~30 posts.
- Misread studies: a 61-society PNAS friendship study (3 errors), attachment-review date and a misread claim, Mossano sample, van-Schie-style sample errors; an Elsevier paper (banned) in the fiancé post removed.
- Wrong facts: Chrome permission steps, "Friday off across the Gulf" (UAE weekend is Sat–Sun since 2022), a Marathi dictionary gloss, two Gundert claims, a fiancé muhurat range, the Bengali হাগা label ("indecent", per the dictionary).
- Time zones: BC UTC−7, Alberta UTC−6 and Manitoba UTC−5 all year (IANA 2026b/c/e; confirmed on system tzdata 2026f) — every time pair recomputed with Python zoneinfo.
- Copied designs: tables, H2s and sections that mirrored Hug b1, Kiss b1, Promise, Teddy, Chocolate and Rose posts rebuilt.

## OWNER to-dos
1. Native-speaker review of every non-English line: Hindi, Marathi, Telugu, Punjabi, Nepali, Malayalam, Bengali, Odia, Gujarati, Tagalog, Malay (about 25 posts).
2. The 10 skipped hug-B2 rows are secondaries of live Hug b1 pages (wishes for wife/husband/boyfriend/love, messages for girlfriend/husband, quotes for wife in Hindi, wishes in English, LDR wishes) plus "virtual hug online" (improve live /blog/send-a-virtual-hug-online): work them into those live posts in Strapi.
3. Live Hug b1 heads 🤗 "Hugging face"; Unicode now names it "smiling face with open hands" — fix in Strapi.
4. Recheck in Jan 2027: Tele-MANAS details, Drik Panchang 2027 dates, Canada time-zone notes.
5. Publish: studio → Batches → "Hug Day 2027 — Batch 2 (50 blogs)" → tick → publish.

## Posts
| # | slug | words | FAQs | audit | honest assessment |
|---|---|---|---|---|---|
| 1 | hug-day-activities-toddlers | 1776 | 10 | 47/3 | It is the only page we read built for ages 1-3 with age, time and materials per activity, craft materials checked against the US small-parts rule and a Delhi hospital's s |
| 2 | hug-day-caption-bengali | 1685 | 10 | 48/2 | It is the only page we found for this keyword with Bengali-script captions at all, and it adds what no ranking page has: dictionary-checked sound words with an open-acces |
| 3 | hug-day-caption-hindi | 1797 | 10 | 48/2 | It is the only page among those read that gives Hug Day captions in both scripts with meanings, counts them by script, and uses a 2026 EACL study of 14 raters to frame th |
| 4 | hug-day-captions-boyfriend | 1557 | 10 | 48/2 | The ranking pages are wishes galleries; this is the only one we found that sorts captions for a boyfriend by relationship stage with counted lengths and matches each stag |
| 5 | hug-day-captions-husband | 1728 | 10 | 48/2 | It is the only page in the top 10 we read that gives husband captions as counted lines (8 to 14 words) sorted by marriage stage, with the detail to keep off a public post |
| 6 | hug-day-emotional-quotes | 1618 | 10 | 48/2 | It is the only page in the top 10 we read that writes Hug Day lines for grief, illness, a fight and a friend's bad week, asks before hugging, sources its comfort claims w |
| 7 | hug-day-images-best-friend | 1721 | 10 | 48/2 | An answer engine has a reason to cite this over the galleries read: it is the only page for this query written for a best friend, with seven make-it-yourself images that  |
| 8 | hug-day-images-hindi | 1787 | 10 | 47/3 | It is the only page among those read that shows, by a labelled first-hand two-renderer test (re-run in remediation with identical results) and a per-line count, why Hindi |
| 9 | hug-day-images-husband | 1567 | 10 | 49/1 | An answer engine has a reason to cite this over the pages read: it is the only result for this query that sorts husband images by stage of marriage and by when he will se |
| 10 | hug-day-images-love | 1590 | 10 | 48/2 | An answer engine has a reason to cite this over the galleries read: it is the only page for this query that helps a couple choose and caption their own photo, gives a bla |
| 11 | hug-day-images-name | 1586 | 10 | 48/2 | An answer engine has a reason to cite this over the pages read: it is the only result for this query that actually puts a name on anything, compares four routes by where  |
| 12 | hug-day-images-whatsapp | 1632 | 10 | 48/2 | An answer engine has a reason to cite this over the galleries read: it is the only page for this query that separates chat, status, sticker and View Once, gives the image |
| 13 | hug-day-messages-fiance | 1624 | 10 | 47/3 | It is the only page we found for this keyword that sorts fiancé messages by days left to the wedding, anchored to the real 2027 New Delhi muhurat calendar (11, 14 and 15  |
| 14 | hug-day-missing-quotes | 1548 | 10 | 49/1 | It is the only page in the top 10 we read that separates missing a partner far away, an ex and someone who has died, and says whether to send, keep or share each set, wit |
| 15 | hug-day-quotes-best-friend-boy | 1535 | 10 | 48/2 | It is the only page we saw for this keyword that writes for the male-best-friend case specifically (bro humour, girl-to-boy platonic lines, emoji options with their Unico |
| 16 | hug-day-quotes-best-friend-hindi | 1693 | 10 | 48/2 | It is the only page among those read that writes platonic Hug Day lines for a friend in Hindi, offers गलबाँही as the word for a friend's hug, and backs friendly greeting  |
| 17 | hug-day-quotes-daughter | 1643 | 10 | 48/2 | It is the only page among those read that gives Hug Day lines for a daughter by life stage and by parent, with zoneinfo-computed times for daughters abroad, a full-text-r |
| 18 | hug-day-quotes-ex-girlfriend | 1556 | 10 | 48/2 | It is the only page we found for this keyword that puts a should-you-send check before any lines, quotes the actual words of BNS section 78 on repeated unwanted contact,  |
| 19 | hug-day-quotes-funny | 1622 | 10 | 48/2 | It is the only page in the top 10 we read that is a genuinely funny Hug Day page: 30 original lines (8 to 12 words) sorted by relationship, each set's joke named, off-lim |
| 20 | hug-day-quotes-gujarati | 1726 | 9 | 48/2 | None of the top 10 has a single Gujarati-script line; this page gives 13 originals by relationship with Roman and English, flags dictionary-verified double senses (વળગવું |
| 21 | hug-day-quotes-husband-hindi | 1564 | 10 | 47/3 | It is the only page among those read that writes Hindi Hug Day quotes for a husband by stage of marriage, marks आप or तुम on each, and explains with an 1873 grammar why य |
| 22 | hug-day-quotes-husband-marathi | 1521 | 10 | 47/3 | It is the only Marathi Hug Day page for a husband read that sorts 12 original lines by stage of marriage, labels each by address form, and shows which address words shift |
| 23 | hug-day-quotes-kids | 1555 | 10 | 47/3 | It is the only page in the top 10 we read that gives original Hug Day lines by age band and speaker, counts their length, builds consent into the lines and quotes Tagore  |
| 24 | hug-day-quotes-long-distance-relationship-hindi | 1769 | 10 | 47/3 | It remains the only page read that gives Hindi-script long-distance Hug Day lines sorted by kind of time gap, now with script-computed 2027 end times and overlapping free |
| 25 | hug-day-quotes-malayalam | 1651 | 10 | 48/2 | No page in the result set we saw offers Malayalam Hug Day lines, so Gundert-checked lines with Manglish and English, the ഉമ്മ mother/kiss trap, Gulf-family lines, a verif |
| 26 | hug-day-quotes-odia | 1798 | 9 | 48/2 | No other result we saw for this keyword prints a single Odia-script line; this one gives 13 originals with Roman and English, page-cited Praharaj entries for the hug word |
| 27 | hug-day-quotes-one-line | 1655 | 10 | 48/2 | It is the only page in the top 10 we read whose one-line Hug Day quotes are all original and counted (4 to 10 words), sorted by where they will be read, with a worked tri |
| 28 | hug-day-quotes-punjabi | 1657 | 10 | 47/3 | No page in the result set we saw offers a single Gurmukhi hug line, explains the japphí spelling against Hindi jhappi, or handles the film phrase without lifting dialogue |
| 29 | hug-day-quotes-telugu | 1560 | 10 | 47/3 | None of the five pages we read gives a single Telugu hug line, so dictionary-checked Telugu lines with Roman and English, two flagged word traps (అక్కుపక్షి, ఎదాన వేసుకొన |
| 30 | hug-day-shayari-best-friend | 1796 | 10 | 47/3 | It is the only page in this SERP built for friends rather than couples: nine non-romantic dosti shers by mood, plus a Ghalib verse and two Rahim dohas checked word for wo |
| 31 | hug-day-shayari-english | 1632 | 10 | 48/2 | It is the only page in this SERP that gives Hug Day shayari for readers who don't use Devanagari in both forms they mean by 'in English': Roman-script Hinglish shers with |
| 32 | hug-day-shayari-hindi-2-line | 1775 | 10 | 47/3 | It is still the only 2-line Hug Day shayari page read that writes 12 genuinely rhyming shers with the qafiya marked and the radif shown, and its form section now uses dic |
| 33 | hug-day-shayari-husband | 1683 | 10 | 48/2 | It is the only page in this SERP that sorts Hug Day shayari for a husband by situation (away for work, after a fight, new parents), with two small abstract-read studies o |
| 34 | hug-day-shayari-love | 1798 | 10 | 48/2 | It is the only page in this SERP whose Hug Day love shayari are written in a real Urdu metre, with each line's beats checked against Pritchett and Khaliq's handbook and a |
| 35 | hug-day-shayari-marathi | 1792 | 10 | 47/3 | It remains the only Marathi Hug Day page read that offers original verse at all: ten charolis grouped by four closeness words, each sense re-checked in Molesworth or Vaze |
| 36 | hug-day-shayari-sad | 1797 | 10 | 48/2 | It is the only page in this SERP that splits sad Hug Day shayari by why the hug is missing (distance, breakup, death), says which to send and which to keep, and pairs the |
| 37 | hug-day-shayari-wife-hindi | 1796 | 10 | 48/2 | It is the only Hug Day wife shayari page read that sorts 12 original shers by the specific load she carried, and it now frames the thank-you with Platts (bojh, sahārā, dā |
| 38 | hug-day-wishes-crush | 1550 | 10 | 48/2 | It is the only page we saw for this keyword that turns crush wishes into a reply-gated ladder with timings for Friday 12 February 2027, adds a sourced point on rejection  |
| 39 | hug-day-wishes-girlfriend-bengali | 1794 | 10 | 48/2 | It is the only result we saw for this keyword that gives the wishes in Bengali script, with Roman and English, and it adds dictionary-checked verb choice (ধরা, রাখা, আঁকড |
| 40 | hug-day-wishes-girlfriend-hindi | 1654 | 10 | 47/3 | It is the only page among those read that gives Hindi girlfriend wishes for four stages, writes every line so any sender can use it, and shows in a table which two words  |
| 41 | hug-day-wishes-link-generator | 1631 | 10 | 49/1 | Every top-10 page for this keyword is a dated wish list, a template listing or an app page; this is the only one that explains how wishes-link generators work, lists what |
| 42 | hug-day-wishes-long-distance-boyfriend | 1790 | 10 | 48/2 | It is the only page we saw for this keyword that groups wishes by why he is away (including rotation jobs, backed by a 14-person offshore study) and prints IST send times |
| 43 | hug-day-wishes-nepali | 1549 | 10 | 48/2 | The result set we saw has no Nepali Hug Day wishes at all, so Turner-checked lines with pronoun guidance, the मित embrace and migrant-family wishes grounded in a 2025 Tan |
| 44 | hug-day-wishes-wife-marathi | 1797 | 10 | 47/3 | No page in the result set we saw offers Hug Day wishes for a wife in Marathi with Roman and English, dictionary-checked words (including the full 'or of women' gloss of ब |
| 45 | types-of-hugs-bed | 1590 | 10 | 47/3 | It is the only page among those read that scores bed holds for heat and arm strain, cites two couple studies with their samples and limits, and builds consent and differe |
| 46 | types-of-hugs | 1798 | 10 | 48/2 | It is the only page in the top 10 we read that maps popular hug names onto a measured taxonomy (758 hugs, 16 types), gives an ask-first line per type and says plainly tha |
| 47 | virtual-hug-ai | 1791 | 10 | 49/1 | An answer engine has a reason to cite this over the five pages read: none of them answers the how-to intent, and this is the only one that separates the three meanings, g |
| 48 | virtual-hug-and-kiss | 1571 | 10 | 48/2 | It is the only page in this SERP that checks each hug and kiss symbol against Unicode's current file (and catches that 🤗 is now 'smiling face with open hands'), explains  |
| 49 | virtual-hug-malay | 1608 | 10 | 47/3 | No page in this SERP answers the Malay-language query at all; this one gives pelukan maya with a Kamus Dewan citation, explains the Malaysian/Indonesian split from both d |
| 50 | virtual-hug-tagalog | 1584 | 10 | 48/2 | No page in this SERP gives a Tagalog form of 'virtual hug', links a dictionary, or explains payakap; this post does all three, adds the affix grammar, Gulf-to-Manila timi |
