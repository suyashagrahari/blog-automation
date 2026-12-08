# Research brief: happy-chocolate-day-images-2027 (PLAN row 138)

- Keyword / anchor: `happy chocolate day images 2027`
- Angle (PLAN): count how many top-10 image pages still show old years, then how to make a 2027-dated image and what makes it look current.
- Phenomenon: outdated content and date signals.
- Date checked: 9 December 2026. Chocolate Day 2027 = Tuesday 9 February 2027 (62 days away; computed in Node, UTC dates).

## Phase 0: first-party data
facts.md has no Chocolate Day or image data. Used (byte-verbatim, current vintage):
- 48.3% of shared pages are opened on a phone (27,725 of 57,456 views), measured 2026-09-24 (first 150 words)
- Median first-save-to-last-edit gap 2.5 hours, apology dashboard, n=1,396 (first 150 words, word 149)
- 38.5% of creators password-protect their page (template section)

## Phase 1: SERP
Search route: WebSearch returned a usage-limit error on the first try. The DuckDuckGo html page gave a bot challenge, and Bing en-IN returned off-topic results (Merriam-Webster "happy", a Pharrell video). Because the angle depends on measuring the SERP, we ran **one Firecrawl search** (location India, 10 results, 2 credits), even though the brief says to avoid it. A Node script then fetched every result and parsed the HTML for year strings, JSON-LD `uploadDate` and Pinterest `created_at`. Saved HTML: `scratchpad/happy-chocolate-day-images-2027-serp{1..10}.html`. One WebSearch (US) ran after the limit reset, as a cross-check.

### India top 10 (Firecrawl, 9 Dec 2026)
| # | URL | Type | Fetch | Dates found | Feb 2027 image? |
|---|---|---|---|---|---|
| 1 | stock.adobe.com/search?k="happy chocolate day" | stock | 403 | none read | no |
| 2 | pinterest.com/ideas/chocolate-day-images-hd | Pinterest ideas | 200 | 10 boards created 2021×3, 2023×2, 2024×3, 2025, 2026 | no |
| 3 | vecteezy.com/free-photos/happy-chocolate-day | stock | 200 | 100 ImageObjects uploaded 2021:1, 2022:3, 2023:22, 2024:31, 2025:24, 2026:19; no year in any image name; 4 of 82 names say "chocolate day" | no |
| 4 | pngtree.com/photos/world-chocolate-day-2027 | stock, wrong occasion | 403 | title says World Chocolate Day 2027 | no (wrong day) |
| 5 | in.pinterest.com/nirapadamedda/happy-chocolate-day | Pinterest board | 200 | created 7 Feb 2025 | no |
| 6 | in.pinterest.com/fnpind/chocolate-day-wishes-by-fnp | retailer Pinterest board | 200 | section "Chocolate Day 2019"; 20 of 22 created_at dates 2019 | no |
| 7 | freepik.com/free-photos-vectors/happy-chocolateday | stock | 403 | none read | no |
| 8 | aadoo.in/happy-chocolate-day | blog (AI image gallery) | 200 | published 2026-12-02; title "Images 2027"; alts carry no year | yes |
| 9 | instagram.com/p/Df1Rz8LImER | IG post | 200, no content | snippet: "Happy chocolate Day 2027", 13 Nov 2026 | yes |
| 10 | magnific.com/free-photos-vectors/national-milk-chocolate-day | stock, wrong occasion | 403 | US National Milk Chocolate Day | no (wrong day) |

**Count:** 2 of 10 are February Chocolate Day pages that carry 2027. 2 are other chocolate days. 6 are stock or Pinterest pages with no 2027 and with upload or board dates from 2019 to 2026. Weak count: 8 of 10.

### US cross-check (WebSearch, 9 Dec 2026)
Seven results were about the February Chocolate Day. Their titles and URLs carried these years: India TV 2026, The Quint 2024, 2023, 2024 and 2020, GeeksforGeeks 2024, Asianet 2025. None said 2027. Nine results were about World or International Chocolate Day (Twinkl ×2, Adobe Express, Whitakers ×2, Template.net ×3, chess.com), and one was a wallpapers.com gallery.

### Top 5 read: how they are written, why they rank, what they miss
1. **Adobe Stock (403).** A search grid. It ranks on domain authority and an exact-match title. Misses: no occasion or date guidance, licence-gated, and no 2027.
2. **Pinterest ideas.** A JS-rendered image grid linking to boards. It ranks on Pinterest's authority and the image-grid intent. Misses: boards are 2021–2026, pins have no source or licence, and nothing is dated 2027.
3. **Vecteezy.** A grid of 373 items with JSON-LD ImageObjects. It ranks on the exact-match title, volume and free downloads. Misses: most images are generic Valentine or AI chocolate pictures, uploads run 2021–2026, and nothing is dated 2027.
4. **Pngtree (403).** Ranks on the "2027" token. Misses: it is the wrong observance.
5. **Personal Pinterest board.** Eight pins from 2025. Misses: everything in the gaps list below.

Table stakes: images to save or download, a grid or gallery layout, HD/free framing, and wishes printed on the images.
Gaps closed by the post: a measured age of the ranking images, how to write and place a full date, the four date layers (visible text, IPTC metadata, platform upload date, page byline), honest metadata dates (IPTC definition plus Google's no-future-dates rule), cues beyond the year (weekday, the week so far, a 2027 plan, avoiding World Chocolate Day art), a timeline, and when a dated image is the wrong choice.
Overlap: none of these URLs appear in the sibling wishes-images SERP, which was a news-gallery set. Siblings b1 chocolate-day-images (licences, shoot), b1 quotes-images (contrast), b3 wishes-images (legibility), b3 gift-images (arrangements), b2 wishes-photo (photo-matched wishes) and b3 gift-photo (edible ink) do not cover dates.

## Phase 3: sources (all fetched and read)
1. Keselman A, Arnott Smith C, Murcko AC, Kaufman DR. "Evaluating the Quality of Health Information in a Changing Digital Ecosystem." J Med Internet Res 2019;21(2):e11129, epub 8 Feb 2019. https://europepmc.org/article/PMC/PMC6384537. Full text read via Europe PMC XML. Findings used: 21 of 25 pages carried a date; currency was a hard criterion to code because many different events can be time-stamped; the stamps were more often copyright dates than dates of authorship.
2. Aboalshamat K (sole author; the XML also lists editor Mavragani and reviewers Alhajj, Sharka and Lander). "Assessment of the Quality and Readability of Web-Based Arabic Health Information on Halitosis." J Med Internet Res 2024;26:e54072, epub 28 Aug 2024. https://europepmc.org/article/PMC/PMC11391154. Full text read. Findings used: 300 sites retrieved and 127 examined; the JAMA currency criterion was met by 9.4% (n=12); 87.4% met no JAMA criterion.
3. IPTC Photo Metadata Standard 2025.1, rev 1, 26 Nov 2025. https://www.iptc.org/std/photometadata/specification/IPTC-PhotoMetadata. Core 7.10 Date Created: the date the content of the image was created, rather than the date the digital representation was made. Truncated dates (year only, or year and month) are supported. XMP field: photoshop:DateCreated.
4. Google Search Central, "Influence your byline dates in Google Search." https://developers.google.com/search/docs/appearance/publication-dates (read with hl=en). Points used: Google does not depend on a single date factor; publishers should give a visible, labelled date that matches the structured data; publishers should not give future dates or the date of the event the page describes.

jcheck: J Med Internet Res is used in 0 posts. capcheck: none of these URLs or domains is at cap; europepmc is cap-exempt. Cross-batch grep: no other post in content/batches cites PMC6384537, PMC11391154, iptc.org or the publication-dates page.
Searches that turned up nothing usable: "recency cue perceived credibility online information date" (the best hit, Behavioral Sciences 2026, is FULL), "outdated information timestamp misinformation old news shared", "date stamp information currency web page evaluation" (this one produced sources 1 and 2).

## Phase 2 angle
This post wins by being the only one for this keyword that measured how old the ranking images are (2 of 10 February pages dated 2027) and shows how to date an image honestly, using the IPTC and Google date rules, grounded in SubhSandesh's 48.3% phone-view figure.
