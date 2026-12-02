# Research brief: valentines-day-quotes-for-husband (PLAN row 131)

- **Target keyword (batchMeta.keyword):** valentine's day surprise quotes for husband
- **anchorKeyword:** valentine's day surprise quotes for husband
- **Lane (PLAN angle):** attributed English quotes about marriage and husbands from public-domain writers, plus originals. b2 `valentines-day-wishes-for-husband` owns wishes.
- **Phenomenon:** literary depictions of marriage
- **Measured:** 2026-12-02, 1 WebSearch (US). Pages fetched with a plain fetch script (status, word count, headings, dates, author-name counts, Gutenberg-link counts). The Knot via r.jina.ai because the direct fetch returned 403.

## Phase 1: SERP (top 10 as returned)

1. theknot.com/content/happy-valentines-day-message-for-husband
2. adobe.com/express/learn/blog/valentines-day-quotes-for-her (off-intent: written for her)
3. lovetoknow.com/celebrations/special-occasions/valentines-day-quotes-husband
4. stylecraze.com/articles/valentines-day-ideas-for-husband (surprise ideas, not quotes)
5. theknot.com/content/happy-valentines-day-message-for-wife (off-intent)
6. yahoo.com/lifestyle/16-romantic-quotes-messages-her (syndicated)
7. arizonasports.com/…/10-things-every-husband-needs-to-do-on-valentines-day
8. parenting.firstcry.com/articles/romantic-valentines-day-quotes-for-your-husband
9. latintimes.com/valentines-day-messages-husband-25-quotes-love-man-your-life-430814
10. yahoo.com/lifestyle/65-heartfelt-valentine-day-quotes

Also returned below 10: simplynoted.com (hubby quotes, Mar 2026), sandjest.com (now 404), lovepop, marriage.com, rd.com.

| Page | Words (raw) | Structure | Where the answer sits | Dated? | Named authors w/ source | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|---|
| The Knot (husband) | ~1,660 | How to write a card; touching / funny / romantic quotes; letter example; 3 poem examples | after a 100-word intro | Published 2023-12-19 | Hepburn x1, no work or year | Domain authority, wedding brand, broad intent match | No sources, no year, quotes unattributed beyond a name, nothing on surprise placement |
| LoveToKnow | ~1,480 | Romantic / funny / Instagram / famous "I love my husband" quotes | after intro | 2023-01-16, not updated | "Unknown" x3, Maya Angelou, Tolkien, Browning; no work, year or link | Exact-match title, list format | 2023 stale; "Unknown" filler; Browning's "Grow old along with me" framed as spousal when the poem is about age and God |
| StyleCraze | ~3,160 | 16 surprise ideas (H3 list) + FAQ | list starts immediately | 2020, modified 2025-01-27 | Twain x1 | Matches the "surprise" half of the query; FAQ schema | Not quotes at all; generic ideas; no costs, no 2027 date |
| FirstCry Parenting | ~2,310 | One H2, 40 quotes | after intro | 2018, updated 2025-01-23 | Rumi x2, Seuss x1, Nicholas Sparks x1; no work or link | Indian domain authority, count in title | Rumi lines with no translator or edition; no structure by situation |
| Latin Times | ~1,185 | 25 messages | after intro | 2018-01-18 | none | Old, exact-match URL | 8 years stale; no attribution at all |
| Simply Noted (outside 10) | ~2,250 | Romantic / heartfelt / funny / short / famous; handwriting section; FAQ | after intro | 2026-03-11 | Hepburn x1 | Fresh; card-writing angle | Seller of handwritten cards; famous quotes unsourced |

Measured observation (2 Dec 2026): of the 5 quote pages fetched (The Knot, LoveToKnow, FirstCry, Latin Times, Simply Noted), **0 link a public-domain text for any quote**, and none gives a work and year. 3 of the 5 carry "Unknown"/Rumi/Seuss-type unsourced attributions. 2 of the 5 carry a 2018 or 2023 publication date with no update since.

**Weak count in top 10:** 7 of 10 are weak for this query (2 off-intent "for her/wife", 1 ideas-only, 1 sports listicle, 2 stale 2018 pages, 1 syndicated Yahoo).

**Cannibalisation gate:** max overlap with a prior post's `batchMeta.serp` = 3 URLs (b1 `valentine-day-shayari-for-husband`, b2 `valentines-day-wishes-for-wife`, b1 `valentine-day-shayari-for-wife`). Below the 4+ threshold; recorded in structuralLimitations. b2 `valentines-day-wishes-for-husband` shares 2.

## Phase 2: gap analysis

- **Table stakes:** romantic, funny and short quotes for a husband; some card-writing guidance.
- **Gap:** no page gives a single quote's source. None separates by marriage stage (newly married, long marriage, apart, funny). None tells the reader that a widely shared "husband" line (Browning's "Grow old along with me") is from a poem about old age and faith. None covers the surprise mechanics of the quote: length for a sticky note vs a phone screen, how to flip a quote written by a husband into a wife's voice, how to write the credit line.
- **Stale data:** LoveToKnow 2023, Latin Times 2018, FirstCry 2018 (2025 refresh).
- **Fan-out sub-queries:** short quote for husband card; quotes from wife to husband by famous writers; funny marriage quote for husband; quote for husband away on Valentine's Day; how to put a quote in a Valentine surprise; who said "if ever two were one"; is "grow old along with me" about marriage; can I change he/she in a quote; when is Valentine's Day 2027.
- **Angle:** This post wins by being the only one in the measured top 10 that gives every husband quote its writer, work, year and a public-domain link (Bradstreet, Abigail Adams's letters at the Massachusetts Historical Society, Eliot, Hardy, Moore, Stevenson, Twain), sorted by marriage stage, with SubhSandesh's 48.3% phone-open share setting the length rule.

## Phase 3: sources

Quote texts (primary, public domain; each line located in the text file on the Gutenberg mirror on 2026-12-02 because gutenberg.org itself returned 503 "maintenance" that day):

- Bradstreet, "To my dear and loving Husband" and the sign-off "Thy loving Love and Dearest Dear, / At home, abroad and everywhere." Both quoted in Helen Campbell, *Anne Bradstreet and Her Time* (1891), Gutenberg #6854. Campbell says the second edition of the poems was published after Bradstreet's death.
- Abigail Adams to John Adams, 25 July 1775 ("I need not say how much I want to see you…") and 31 March 1776 ("I wish you would ever write me a Letter half as long as I write you"; "Do not put such unlimited power into the hands of the Husbands"). Read on the MHS Adams Family Papers electronic archive (manuscript transcription), cross-checked in Gutenberg #34123 (1876 edition).
- George Eliot, *Adam Bede* (1859), Chapter LIV: "What greater thing is there for two human souls than to feel that they are joined for life…" Gutenberg #507.
- Thomas Hardy, *Far from the Madding Crowd* (1874), Gabriel Oak: "And at home by the fire, whenever you look up, there I shall be—and whenever I look up there will be you." Gutenberg #107.
- Thomas Moore, "Believe Me, if All Those Endearing Young Charms", *Irish Melodies*: "the heart that has truly loved never forgets, / But as truly loves on to the close". Gutenberg #8187.
- R. L. Stevenson, *Virginibus Puerisque* (1881): "marriage is like life in this—that it is a field of battle, and not a bed of roses." and "To marry is to domesticate the Recording Angel." Gutenberg #386.
- Mark Twain, *Eve's Diary* (1906): Eve, "Forty Years Later": "It is my prayer, it is my longing, that we may pass from this life together"; Adam at Eve's grave: "Wheresoever she was, THERE was Eden." Gutenberg #8525.
- Robert Browning, "Rabbi Ben Ezra": "Grow old along with me! / The best is yet to be, / The last of life, for which the first was made: / Our times are in His hand". Gutenberg #16376 (with its editor's note that the poem's ideas come from Rabbi Ben Ezra's writings).

Not reused: every Gutenberg book in b1 quote posts and b2 husband wishes (43089, 1524, 1513, 1514, 1041, 1279, 1342, 105, 768, 2002, 135, 6686, 216, 57342, 885, 2944, 1322, 205, 1260, 158, 3600, 58585, 6524, 145, 2397, 972, 844, 854, 1519). None of those quotes appear here.

Peer-reviewed:
- Shujja S., Adil A., "Affectivity and satisfaction in the relationship of Pakistani couples is mediated by dyadic coping-based gratitude", *PsyCh Journal*, first published 2023-12-27, CC BY, Europe PMC PMC10990800. 300 married couples, both partners surveyed; dyadic coping-based gratitude mediated between affectivity and relationship satisfaction; husbands' positive affect predicted wives' satisfaction through it. Abstract read; full text not read. jcheck: Psych J 0 posts.

Searched without usable result: findpapers "literary depictions of marriage" (only legal-divorce and unrelated literary papers), "marriage nineteenth century novel", "reading fiction poetry romantic relationships love", "affectionate communication written messages couples"; Europe PMC title search love AND literature/novel/poetry (5 hits, none relevant). The gratitude candidates I rejected: PMC10516740 and PMC12446720 (SAGE, banned), PMC11671809 and PMC12246941 (Frontiers, banned), PMC11387639 and PMC9271060 (Scientific Reports, full), PMC8053415 (already used in b2 husband wishes), PMC12678730 (SAGE).

No scholarly open-access paper on literary depictions of marriage was found that passed the publisher rules. The literary half of the research requirement is met by the public-domain primary texts themselves (brief §5 allows this for quote rows).

## Phase 0 facts used
48.3% phone opens; 29.7% of views on /love-gf; 38.5% password-protect; median 2.5 h first-save to last-edit; 90.9% published; Raksha Bandhan 2026 lead time (labelled analogue, n = 89). There is no Valentine-specific usage data.
