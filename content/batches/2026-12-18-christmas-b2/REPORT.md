# REPORT — Christmas 2027, batch 2 of 2 (50 blogs)

Branch `batch/2026-12-18-christmas-b2`. Written 18 Dec 2026: 10 writers, then a separate reviewer per group of five.

## Owner rule: all three template links
Every post links https://subhsandesh.in/christmas, /christmas-premium and /christmas-ultra **exactly once each** in the body, after the reader has had value, with descriptive anchors that differ between posts. `batchMeta.templateUrls` lists all three, so each post's "Create a surprise" card shows them too. Ultra is offered for a partner only; friends, family, work and kids posts say so. The grieving post keeps all three to one quiet passage before its help section. Verifier rule: `mandatoryLinks` in `verify.config.json`.

The six Christmas and New Year templates were added to the CMS picker on 18 Dec 2026 (dilse-cms PR #3). The three New Year pages were added to the studio's `TEMPLATE_LINKS` (blog-automation PR #35).

## Checks (final)
- `verify-batch`: 40 problems, all `factsUsed < 3`: there is no Christmas usage data. Nothing else failed. Audit 2,329/2,500 passed. passed/failed are disjoint and complete in every post.
- Words 1,513–1,799. FAQs 9–11 (494 in total), none in the body. Category festive-beats on all 50.
- `capcheck`: no source reused from batch 1, no domain over 3, no paper over 2. `jcheck`: PLOS ONE, Sci Rep, IJERPH and Commun Psychol at 3 (the cap), none over.
- `ngram`: 43 posts at 0 shared 8-word runs. The rest are source titles, one journal name and public-domain quotations (Dickens, Browning, Alcott).
- No "free" wording or price about SubhSandesh.
- SocArXiv preprint in christmas-date-ideas-at-home: labelled "not peer reviewed" in the body. It is not arXiv.

## Per post
| # | slug | words | FAQs | audit | open failures |
|---|---|---|---|---|---|
| 51 | merry-christmas-wishes-2027 | 1796 | 10 | 47/50 | 1P facts, 1P table, swap test |
| 52 | merry-christmas-and-happy-new-year-wishes | 1762 | 10 | 46/50 | slug stop word, peer-reviewed, 1P facts, 1P table |
| 53 | christmas-quotes-in-a-christmas-carol | 1799 | 10 | 47/50 | 1P facts, 1P table, slug stop word |
| 54 | christmas-card-messages-for-family-and-friends | 1792 | 10 | 47/50 | 1P facts, 1P table, slug stop word |
| 55 | christmas-ideas-for-teens | 1684 | 10 | 46/50 | slug stop word, 1P facts, 1P table, swap test |
| 56 | what-christmas-gift-for-boyfriend | 1706 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 57 | what-christmas-gift-for-girlfriend | 1624 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 58 | christmas-date-ideas-at-home | 1728 | 9 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 59 | christmas-date-ideas-for-teens | 1684 | 10 | 47/50 | 1P facts, 1P table, slug stop word |
| 60 | christmas-traditions-for-couples-without-kids | 1697 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 61 | christmas-card-messages-for-business-customers | 1797 | 10 | 47/50 | 1P facts, 1P table, slug stop word |
| 62 | christmas-puns-for-kids-one-liners | 1785 | 9 | 47/50 | 1P facts, 1P table, slug stop word |
| 63 | christmas-traditions-to-start-with-family | 1697 | 10 | 45/50 | 1P facts, 1P table, slug stop word, subject test, swap test |
| 64 | christmas-captions-short | 1728 | 10 | 47/50 | 1P facts, 1P table, swap test |
| 65 | merry-christmas-in-german | 1647 | 11 | 47/50 | 1P facts, 1P table, slug stop word |
| 66 | christmas-long-distance-quotes | 1797 | 10 | 46/50 | 1P facts, 1P table, outbound links, swap test |
| 67 | christmas-message-for-boyfriend-long-distance | 1797 | 10 | 47/50 | 1P facts, 1P table, swap test |
| 68 | christmas-message-for-girlfriend-long-distance | 1714 | 10 | 47/50 | 1P facts, 1P table, swap test |
| 69 | christmas-wishes-for-husband | 1789 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 70 | christmas-wishes-for-love | 1792 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 71 | christmas-wishes-for-boss | 1679 | 10 | 47/50 | slug stop word, 1P facts, 1P table |
| 72 | christmas-card-messages-with-new-baby | 1678 | 10 | 47/50 | 1P facts, 1P table, slug stop word |
| 73 | christmas-wishes-for-sister | 1675 | 10 | 47/50 | slug stop word, 1P facts, 1P table |
| 74 | christmas-gift-ideas-for-wife | 1674 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 75 | christmas-gift-ideas-for-mom | 1587 | 10 | 46/50 | slug stop word, 1P facts, 1P table, swap test |
| 76 | what-christmas-gift-for-husband | 1717 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 77 | christmas-gift-ideas-for-parents | 1639 | 10 | 46/50 | slug stop word, 1P facts, 1P table, swap test |
| 78 | christmas-gifts-for-women-in-their-20s | 1661 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 79 | christmas-traditions-around-the-world | 1627 | 10 | 47/50 | 1P facts, 1P table, slug stop word |
| 80 | christmas-card-messages-religious | 1602 | 9 | 48/50 | 1P facts, 1P table |
| 81 | christmas-card-messages-short-and-sweet | 1556 | 9 | 47/50 | 1P facts, 1P table, slug stop word |
| 82 | christmas-ideas-without-gifts | 1558 | 10 | 46/50 | slug stop word, 1P facts, 1P table, swap test |
| 83 | christmas-letter-ideas | 1658 | 9 | 47/50 | 1P facts, 1P table, swap test |
| 84 | christmas-letter-to-santa | 1667 | 9 | 47/50 | 1P facts, 1P table, slug stop word |
| 85 | christmas-card-with-photo | 1594 | 9 | 47/50 | 1P facts, 1P table, slug stop word |
| 86 | christmas-traditions-in-germany | 1732 | 11 | 47/50 | 1P facts, 1P table, slug stop word |
| 87 | christmas-eve-traditions-for-families | 1654 | 10 | 47/50 | 1P facts, 1P table, slug stop word |
| 88 | christmas-2027-federal-holiday | 1665 | 10 | 48/50 | 1P facts, 1P table |
| 89 | long-distance-christmas-ideas-for-family | 1630 | 10 | 46/50 | slug stop word, 1P facts, 1P table, swap test |
| 90 | first-christmas-with-boyfriend | 1631 | 10 | 46/50 | 1P facts, 1P table, slug stop word, outbound links |
| 91 | christmas-message-for-girlfriend-long-paragraph | 1756 | 10 | 48/50 | 1P table, swap test |
| 92 | christmas-message-for-boyfriend-long-paragraph | 1713 | 10 | 48/50 | 1P table, swap test |
| 93 | flirty-christmas-texts-for-your-crush | 1795 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 94 | christmas-morning-texts-for-your-partner | 1695 | 10 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 95 | first-christmas-together-ideas | 1544 | 9 | 47/50 | 1P facts, 1P table, swap test |
| 96 | first-christmas-as-a-married-couple-ideas | 1513 | 9 | 45/50 | 1P facts, 1P table, slug stop word, outbound links, peer-reviewed |
| 97 | christmas-wishes-for-mom-and-dad | 1700 | 10 | 46/50 | slug stop word, swap test, 1P facts, 1P table |
| 98 | christmas-message-for-someone-who-is-grieving | 1784 | 9 | 46/50 | 1P facts, 1P table, slug stop word, swap test |
| 99 | christmas-traditions-in-the-uk | 1536 | 11 | 47/50 | 1P facts, 1P table, slug stop word |
| 100 | merry-christmas-in-different-languages | 1589 | 11 | 47/50 | 1P facts, 1P table, slug stop word |

"1P facts" and "1P table" (first-party data) close after a usage query of the database in January 2027. "Slug stop word" comes from the fixed PLAN slugs. "Swap test" failed where no allowed, subject-specific source exists; the searches tried are in each research file.

## What the reviewers caught (examples)
- Federal holiday: the list of presidential orders giving 24 Dec off was wrong; rebuilt from the Federal Register.
- A Christmas Carol: two speaker labels wrong; "every traveller has a home" traced to Dickens's 1854 speech.
- Germany: 6 Jan holiday only in Bavaria, Baden-Württemberg and Saxony-Anhalt.
- 2027 wishes: eclipse not visible from North America; wrong study number.
- Boss: federal gift rule now matches 5 CFR 2635.304 and is limited to federal staff.
- Ultra described wrongly in two posts (photos: 6 on the tree, 6 behind doors).
- Grieving post: three hurtful lines rewritten; helplines and emergency numbers checked at operators today.
- A paper co-authored by Francesca Gino was removed from traditions-to-start.
- Santa-revealing cues removed from the Christmas Eve, letter-to-Santa and puns posts.

## Owner before publishing
1. Release the 3 Christmas templates (and the 3 New Year ones) in /admin/templates: they were still hidden on 18 Dec 2026.
2. Readers with the right experience: grieving post (bereavement professional); new-baby cards (a bereaved, NICU or adoptive parent); German post (native German); languages post (native speakers).
3. Open in a browser (they block scripts): https://academic.oup.com/hcr/article/12/4/469-493/4587676 and the Europe PMC links.
4. Confirm the templates' built-in wording is English (the German and languages posts say so).
5. Keep the live gift-ideas-for-boyfriend-christmas and christmas-gift-for-girlfriend posts. Redirect only if Search Console shows the new pages competing for the same queries by Nov 2027.
6. Site issue: /blog/<unknown-slug> returns HTTP 200 "Post not found" with index,follow (a soft 404).

## Recheck Oct–Nov 2027
OPM holiday table, eCFR $10 gift limit, Federal Reserve/NYSE/USPS holiday pages, any presidential order for 2027; USPS Operation Santa and Royal Mail dates; Royal Mail/gov.uk £39 and £135 gift limits, US customs; FedEx 2027 dates; helpline hours (988, Cruse, Samaritans, The Silver Line, The Mix); ICO email guidance (under review); FTC penalty figure, IRS gift limit; Apple send-later limit and Army mail page; NORAD hours; UK bank holidays; Striezelmarkt dates; National Parks pass price, Citizens Advice; all prices (our estimates, Dec 2026).

Full working notes: ORCH-NOTES.md.
