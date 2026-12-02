# Research brief: unique-valentines-day-ideas (PLAN row n=137)

- **Targeted query (batchMeta.keyword):** unique valentines day ideas (slug + task instruction)
- **anchorKeyword (PLAN.json):** good valentine's day ideas (SERP not measured; budget was 1 search)
- **Lane:** unusual, non-cliché ideas with why each works; phenomenon = novelty and self-expansion
- **Measured:** 2026-12-02, 1 WebSearch (US). Pages read with ctx_fetch_and_index / r.jina.ai inside ctx_execute.

## Phase 0: first-party data gate

facts.md has no Valentine's-specific data. Lines that bear on "unique vs default" (all occasions, measured 2026-09-24):
5,199 pages across 21 page types; digital bouquet 22.9% (1,190); "I love you" page 22.7% (1,182); Darling 8.8% (457);
48.3% opened on a phone; 11.1 average views per page. Use: even with 21 formats one tap away, almost half of pages are one of
two familiar romantic formats, so defaults pull hard. Gate passes (3+ relevant, 2 in first 150 words), with the explicit
caveat in body prose that these are platform-wide, not Valentine's figures.

## Phase 1: SERP, "unique valentines day ideas", 2 Dec 2026

Top 10 returned: adobe.com/express/discover/ideas/valentines-day; theknot.com/content/valentines-day-ideas; rd.com/?p=393790
(rd.com/list/valentines-day-ideas); yahoo.com/lifestyle/just-t-traditional-valentine-day-113000693 (Women's Health syndication);
time.com/3707126/valentines-day-date-ideas; aol.com/skip-dinner-two-try-one-145300769; goodmenproject.com 14-surprising-valentines-ideas;
discounts.aaa.com/discounts-articles/valentines-day-ideas; camillestyles.com/?p=257006; aol.com/fun-valentines-activities-help-celebrate-200900011.

| # | Page | Words / format | Answer position | Dates / data | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|
| 1 | Adobe Express discover page | not readable (403 direct and via jina) | n/a | n/a | brand authority, template gallery intent | judged from snippet only; it is a design-template gallery (competitor: e-card builder), not ideas |
| 2 | The Knot, "95 Romantic, Unique and Spicy Valentine's Day Ideas" | ~4,100 words, 95 numbered H3s in 6 H2 groups, budget tiers in $ | intro then list; no direct answer | published 2023-01-31; body still says 14 Feb 2025 is a Friday; no study cited | domain authority, breadth, jump links | stale year; "unique" section is pottery, planetarium, getaway, concert, cooking class, museum, movies, spa, camping, dance, paint-and-sip; US-only $; no why |
| 3 | Reader's Digest, "50 Valentine's Day Ideas for 2026" | ~3,300 words, 50 H2s | intro then list | published 2022-02-03, title re-stamped 2026; no sources | authority + freshness-stamped title | recreate first date, rock climbing, camping, karaoke, scavenger hunt, thrift gifting: standard set; no costs; no India |
| 4 | Yahoo / Women's Health, "...List Of Unique Ideas" | ~3,500 words, 45 items | intro then list | 2024-02-02; no study | syndication authority | pottery, cooking class, rock climbing, flea market, salsa, skates; no costs in ₹; no why |
| 5 | TIME, "8 Fun, Non-Cheesy Ways" | ~900 words, 8 bold items | short intro | 13 Feb 2015 (11 years old) | domain authority | stale; generic (create something, volunteer); jina returned 503, first fetch read directly |
| (10) | Good Men Project, "14 surprising" | ~1,800 words | | 2022-02-11 | | paint nails, pretend strangers, swap clothes, recreate first date |

Observations (dated, of the 4 readable top-5 pages): 2 suggest a pottery class (Knot, Yahoo); 2 say recreate your first date (Knot, RD; GMP in the top 10 also);
none links a study (regex "study|research|survey" returned zero on Knot, Yahoo, RD; TIME 2015 also none); none mentions India or ₹; none has a 2027 date;
none of the 4 mentions kites, the space station, sign language, open mic, geocaching, trampoline parks or riding to the last stop.

**Cannibalisation gate:** my top 10 shares 4 URLs with b1 valentines-day-ideas (adobe, knot, rd, time), 4 with b1 valentines-day-date-ideas-2027
and 4 with b2 valentines-day-date-ideas-usa (knot, time, aaa, aol-fun); 3 with b3 free-valentines-day-ideas and valentines-day-surprise-ideas.
Sharpened: every idea is checked against the site corpus (b1+b2+b3 bodies + FAQs, grepped 2026-12-02) and against the 4 readable SERP pages; the
post is organised by the novelty ingredient each idea supplies, not by budget/stage (b1 ideas) or date logistics (date-ideas posts).

## Phase 2: gap

- Table stakes: a numbered list of ideas; budget hints; something at home and something out.
- Gap: (1) ideas that are actually new to the reader, not the recycled pottery/cooking/first-date set; (2) why each idea works, with a study;
  (3) India + US costs in ₹ and $; (4) 2027 calendar (Sunday 14 Feb, Vasant Panchami Thu 11 Feb); (5) when novelty is the wrong plan.
- Stale data: Knot still on 2025, RD 2022 article stamped 2026, TIME 2015.
- Fan-out sub-queries: what makes an idea unique; cheap unique ideas; unique ideas for shy partner; long-distance version; why new experiences
  bring couples closer; how to find ISS passes; is kite flying safe; how far ahead to book; what if it flops.
- **Angle:** wins by being the only post that gives seven ideas absent from every top-5 page and from the rest of this site, each tied to the
  novelty ingredient that makes it work (Heller 2020, Büssing 2025), using SubhSandesh's own 22.9% / 22.7% default-format split to show how hard
  defaults pull.

## Idea dedup (grep of b1+b2+b3 blogs, 2026-12-02)

kite 0, space station 0, sign language 0, open mic 0, geocach 0, trampoline 0, last stop 1 (a voice note "played at the last stop" of a hunt: not
the idea). Dropped after grep: go-karting (b2 ideas-for-him), heritage walk (b3 free ideas), blindfold tasting (in Knot and Yahoo), rock climbing,
planetarium, pottery (SERP).

## Phase 3: sources (all fetched 2026-12-02)

1. Heller AS et al. 2020, Nature Neuroscience, PMC9169417 (europepmc, cap-exempt). Full text read: 132 participants aged 18–31, New York and Miami,
   GPS tracked 3–4 months (mean 104.6 days); daily roaming entropy associated with positive affect; PA on day t did not predict next-day roaming
   entropy. jcheck: Nat Neurosci 0 posts in b3.
2. Büssing A, Wilhelm J, Rodrigues Recchia D 2025, IJERPH, PMC12652522, CC BY. Abstract read: 491 adults; experience of nature r = 0.56 with
   awe/gratitude; awe/gratitude r = 0.42 with wellbeing; mediation; "merely being in nature does not substantially affect well-being". jcheck: IJERPH 2
   posts before this one (3rd = at cap; re-run before finish).
3. NASA Spot the Station (spotthestation.nasa.gov): official app; sightings within a few hours of sunrise or sunset; ISS looks like an airplane or a
   very bright star moving; inclination 51.6°, never directly overhead north of that (e.g. Alaska). No publication date.
4. ISLRTC (islrtc.nic.in, cap-exempt): established 28 Sep 2015 under Ministry of Social Justice and Empowerment; links ISL Dictionary website and Sign
   Learn app (Android, iOS). No publication date.
5. timeanddate.com Vasant Panchami 2027 in India: Thu 11 Feb 2027. Date/festival reference (timeanddate is at 3 posts in b3, so exemption marker used).
6. Wikipedia Basant (festival), Q16056269: Punjabi spring festival "primarily associated with flying kites". Entity only.

Searched and rejected: SAGE (JSPR, PSPB, SPPS: relational boredom, date-night planning, tailoring novelty to attachment), Frontiers, PLOS ONE /
Sci Rep / Behav Sci / JPSP (full in b3), PMC11761567 (URL at cap), Aron 2000 JPSP (journal full). No open-access couples-specific novelty
experiment outside banned/full journals was found; this is recorded as a limitation.
