# Report — 2026-12-01-valentine-b1 (Valentine's Day 2027, Batch 1)

Source: `content/keywords/2026-10-21-valentine-week/batches/valentine-batch-1.md` (50 keywords). 9 rows were marked
`secondary-on-cluster-page`; each became the anchor for a distinct sub-intent post (PLAN.json `angle`) so no two
posts compete for one SERP. **50 new blogs.** Every writer measured its own SERP (top 5 read), recorded why each
page ranks and where it lags, and closed those lags. Phase 8 remediation ran on every post with failures.

**Gates (2026-12-01):** `verify-batch.mjs` ✔ no problems · audit **2,423 / 2,500** passed, 77 items open (all
structural, each with a blocker and a close condition) · capcheck: no banned URLs, no URL over 2 posts, no domain
over 3 · journals resolved via Europe PMC: none over 3 posts (4 journals were at 4–5 mid-batch; fixed) ·
crossover clean (slug = PLAN, keyword = PLAN, no FAQ heading in body, passed ∩ failed = ∅) · 31 pick-up lines and
21 Hindi lines rewritten to remove near-duplicates between sibling posts.

## Open items that need the owner
1. **No Valentine's first-party data.** facts.md has none, so most posts lean on platform-wide lines or Raksha
   Bandhan 2026 lead-time data labelled as an analogue. A read-only probe of pages built 1–14 Feb 2026 would close
   the commonest open failure across the batch (production reads are permission-blocked for agents).
2. **Slugs with stop words** (`for`, `in`, `is`, `how-to`, `of-the`, `at`) were set by PLAN.json. Slugs lock on
   first publish — re-slug now or accept.
3. **Native-speaker review** needed before publishing the Malayalam, Kannada (2), Marathi, Tamil, Tagalog, Spanish
   and Hindi (6) posts — every word was dictionary-checked, no full sentence was reviewed by a speaker.
4. **gutenberg.org was down (503)** during writing; re-check the Gutenberg links in `funny-valentines-day-quotes`
   before publish.
5. **Quote posts exceed the 3–6 outbound-link band** (per-quote source links, required by BRIEF §6) — recorded as
   structural by orchestrator ruling.
6. Studio `wordCount()` puts `valentines-day-2027-uk` (1,830) and `valentine-week-in-hindi` (1,818) over 1,800;
   the batch rule and verifier use the plain split (both under).

## Posts
| # | slug | keyword | words | FAQs | audit pass/open | category | templates |
|---|---|---|---|---|---|---|---|
| 1 | valentine-week-list-2027 | valentine week list 2027 | 1762 | 10 | 50/0 | modern-romance | /bouquet-gf /missyou-gf /date-invitation |
| 2 | valentines-day-2027 | valentines day 2027 | 1767 | 10 | 45/5 | modern-romance | /bouquet-gf /missyou-gf /dedication |
| 3 | happy-valentines-day-in-different-languages | happy valentines day 2027 | 1774 | 11 | 47/3 | modern-romance | /dedication /missyou-gf /love-gf |
| 4 | when-is-valentines-day-2027 | when is valentines day 2027 | 1761 | 10 | 47/3 | modern-romance | /missyou-gf /date-invitation /love-gf |
| 5 | valentines-day-ideas | valentine's day ideas | 1784 | 11 | 48/2 | modern-romance | /date-invitation /missyou-gf /love-gf |
| 6 | valentines-day-cards | valentine's day cards | 1762 | 10 | 49/1 | digital-gifts-romance | /love-gf /missyou-gf /photo-puzzle |
| 7 | valentines-day-quotes | valentines day quotes | 1721 | 10 | 49/1 | modern-romance | /love-gf /bouquet-gf /dedication |
| 8 | valentines-day-messages | valentines day messages | 1736 | 10 | 49/1 | modern-romance | /love-gf /missyou-gf |
| 9 | valentine-day-wishes | valentine day wishes | 1695 | 10 | 48/2 | modern-romance | /photo-puzzle /capsule /templates |
| 10 | galentines-day | galentines day | 1729 | 10 | 49/1 | modern-romance | /photo-puzzle /capsule /templates |
| 11 | how-to-reply-to-happy-valentines-day | happy valentines day | 1796 | 10 | 48/2 | modern-romance | /missyou-gf /bouquet-gf /templates |
| 12 | valentine-week | valentine week | 1618 | 10 | 50/0 | modern-romance | /bouquet-gf /missyou-gf /capsule |
| 13 | valentines-day-history | valentines day | 1793 | 10 | 48/2 | modern-romance | /photo-puzzle /dedication /love-gf |
| 14 | valentines-day-gifts | valentines day gifts | 1746 | 10 | 49/1 | digital-gifts-romance | /date-invitation /bouquet-gf /missyou-gf |
| 15 | valentines-day-pick-up-lines-to-ask-a-girl | valentine's day pick up lines to ask a girl | 1798 | 10 | 48/2 | modern-romance | /date-invitation /bouquet-gf |
| 16 | valentines-day-pick-up-lines-for-her | valentine's day pick up lines for her | 1749 | 10 | 50/0 | modern-romance | /court-of-love /love-gf |
| 17 | valentines-day-pick-up-lines-for-friends | valentine's day pick up lines for friends | 1772 | 10 | 48/2 | modern-romance | /streak /capsule /templates |
| 18 | valentines-day-pick-up-lines-for-him | valentine's day pick up lines for him | 1789 | 10 | 49/1 | modern-romance | /date-invitation /court-of-love /dedication |
| 19 | funny-valentines-pick-up-lines-for-friends | valentine's day pick up lines for friends funny | 1783 | 10 | 48/2 | modern-romance | /capsule /photo-puzzle /templates |
| 20 | valentines-day-pick-up-lines | valentine's day pick up lines | 1780 | 10 | 48/2 | modern-romance | /date-invitation /court-of-love |
| 21 | valentines-day-gifts-for-him-2027 | valentines day gifts for him 2027 | 1737 | 10 | 47/3 | digital-gifts-romance | /missyou-gf /date-invitation /court-of-love |
| 22 | valentines-day-date-ideas-2027 | valentine's day date ideas 2027 | 1786 | 10 | 50/0 | modern-romance | /date-invitation /court-of-love /missyou-gf |
| 23 | valentines-day-gifts-for-her-2027 | valentines day gifts for her 2027 | 1791 | 10 | 48/2 | digital-gifts-romance | /bouquet-gf /date-invitation /missyou-gf |
| 24 | valentines-day-pick-up-lines-tagalog | valentine's day pick up lines funny tagalog | 1783 | 10 | 49/1 | modern-romance | /missyou-gf /court-of-love /date-invitation |
| 25 | valentines-day-pick-up-lines-malayalam | valentine's day pick up lines malayalam | 1797 | 10 | 50/0 | modern-romance | /bouquet-gf /court-of-love /love-gf |
| 26 | valentine-day-wishes-for-wife-in-hindi | valentine day for wife in hindi | 1796 | 11 | 48/2 | modern-romance | /love-gf /missyou-gf /rewind |
| 27 | funny-valentines-day-pick-up-lines | valentine's day pick up lines funny | 1787 | 10 | 47/3 | modern-romance | /date-invitation /court-of-love |
| 28 | valentines-day-tinder-pick-up-lines | valentine's day pick up lines tinder | 1799 | 11 | 48/2 | modern-romance | /date-invitation /court-of-love |
| 29 | valentine-day-shayari-for-wife | valentine's day for wife quotes in hindi | 1791 | 10 | 47/3 | modern-romance | /dedication /love-gf /bouquet-gf |
| 30 | valentines-day-2027-uk | valentine's day 2027 uk | 1783 | 10 | 48/2 | modern-romance | /date-invitation /bouquet-gf /missyou-gf |
| 31 | cheesy-valentines-day-pick-up-lines-for-him | cheesy valentine's day pick up lines for him | 1729 | 10 | 49/1 | modern-romance | /court-of-love /loveflix |
| 32 | valentines-day-pick-up-lines-in-spanish | valentine's day pick up lines in spanish | 1775 | 10 | 50/0 | modern-romance | /dedication /bouquet-gf /photo-puzzle |
| 33 | valentine-day-wishes-for-husband-in-marathi | valentine day wishes for husband in marathi | 1756 | 10 | 49/1 | modern-romance | /dedication /court-of-love /capsule |
| 34 | valentine-week-list-2027-image | valentine week list 2027 image | 1781 | 10 | 50/0 | modern-romance | /bouquet-gf /court-of-love /hold-my-hand |
| 35 | valentines-day-2027-day-of-the-week | valentine's day 2027 day of the week | 1790 | 10 | 48/2 | modern-romance | /date-invitation /love-gf /capsule |
| 36 | valentines-day-wishes-for-boyfriend-in-kannada | valentine's day wishes for boyfriend in kannada | 1787 | 10 | 49/1 | modern-romance | /dedication /court-of-love /love-gf |
| 37 | valentines-day-wishes-for-girlfriend-in-kannada | valentine's day wishes for girlfriend in kannada | 1791 | 10 | 49/1 | modern-romance | /love-gf /bouquet-gf /dedication |
| 38 | valentines-day-ideas-at-home | valentine's day ideas 2027 | 1776 | 10 | 47/3 | modern-romance | /court-of-love /loveflix /photo-puzzle |
| 39 | how-long-until-valentines-day-2027 | how long until valentine's day 2027 | 1733 | 11 | 50/0 | modern-romance | /date-invitation /missyou-gf /streak |
| 40 | valentine-day-wishes-for-girlfriend-in-hindi | valentine day wishes for girlfriend in hindi | 1798 | 10 | 48/2 | modern-romance | /love-gf /missyou-gf /bouquet-gf |
| 41 | is-valentines-day-a-holiday | when is valentine's day 2027 holiday | 1601 | 10 | 48/2 | modern-romance | /date-invitation /missyou-gf /love-gf |
| 42 | how-many-days-is-valentine-week | how many days valentine's day 2027 | 1771 | 10 | 49/1 | modern-romance | /date-invitation /streak |
| 43 | valentine-week-in-hindi | valentine week in hindi | 1788 | 10 | 49/1 | modern-romance | /bouquet-gf /proposal /missyou-gf |
| 44 | valentine-week-list-2027-7-to-21 | valentine week list 2027 7 to 21 | 1766 | 10 | 50/0 | modern-romance | /missyou-gf /court-of-love /templates |
| 45 | inspirational-valentines-day-quotes | valentine's day 2027 quotes inspirational | 1782 | 10 | 48/2 | modern-romance | /love-gf /capsule /templates |
| 46 | valentine-day-wishes-for-husband-in-hindi | valentine day wishes for husband in hindi | 1789 | 10 | 49/1 | modern-romance | /court-of-love /missyou-gf /dedication |
| 47 | valentines-day-quotes-in-english | valentine's day 2027 quotes in english | 1793 | 10 | 47/3 | modern-romance | /love-gf /missyou-gf |
| 48 | valentine-day-shayari-for-husband | valentine day quotes for husband in hindi | 1781 | 10 | 49/1 | modern-romance | /dedication /photo-puzzle |
| 49 | valentines-day-quotes-for-husband-in-tamil | valentine's day quotes for husband in tamil | 1793 | 10 | 49/1 | modern-romance | /dedication /photo-puzzle |
| 50 | funny-valentines-day-quotes | valentine's day quotes 2027 | 1784 | 10 | 47/3 | modern-romance | /court-of-love /bouquet-gf |
