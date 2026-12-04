# Research brief: rose day wishes with name edit

Row 17 · slug `rose-day-wishes-with-name-edit` · language en · measured 2026-12-03 · 1 WebSearch (US, standard)

## Phase 0: first-party data
No Rose Day usage data exists in facts.md (BRIEF §3). Used, verbatim:
- 48.3% of shared pages opened on a phone (27,725 of 57,456), measured 2026-09-24. This is the reason to size the name for a phone screen.
- 38.5% of creators password-protect their page, measured 2026-09-24. This matters for privacy once a name is on a page.
- Median first-save to last-edit gap of 2.5 h (apology dashboard, n=1,396), measured 2026-09-24. This is evidence that people keep editing after the first draft.
- Raksha Bandhan 2026 lead time (n = 89, 49.4% built on the day). Labelled in the body as the nearest occasion analogue.

## Phase 1: SERP (top 10)
| # | URL | Read | Length / structure | Answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | oneindia.com/quotes/rose-day-wishes-c77.html | 403 | "2025 … 50+ messages" (title) | n/a | Authority, list volume | Judged from the title: stamped 2025, no edit method |
| 2 | geeksforgeeks.org/?p=1123788 | redirect | Post gone; lands on the homepage | n/a | Legacy authority | Off-topic |
| 3 | thequint.com rose-day-2020 | yes | About 500 words, 1 H2, 4 wishes | After a 2-paragraph intro | Authority, exact match | 2020; no names, steps or Hindi |
| 4 | indiacsr.in happy-rose-day-messages… | yes | Long listicle, 75+ lines, H2 per recipient, images | After the intro | Line volume, "images" in title, year refresh | 2025; no personalisation or editing; no Devanagari |
| 5 | indiacsr.in/?p=142127 | dup | Same article as #4 | | | |
| 6 | freepressjournal.in rose-day-2021… | yes | About 600 words, italic wishes, Pinterest images | After the intro | News authority | Dated 2023 (URL says 2021); thin; no how-to |
| 7 | ftp.vedantu.com/blog/rose-day | no | Education mirror | | | Off-intent |
| 8 | thequint.com happy-rose-day-wishes-quotes-images | no | 2021 list (title) | | | Stale |
| 9 | thequint.com happy-rose-day-2024… | yes | About 800 words, H2 blocks of 5 bullets | Buried under 2 intro paragraphs | Authority | 2024; no names, no editing |
| 10 | riyabhorkar.com/?p=31471 | yes | About 2,100 words, first-person H3s, colour meanings, a 3-part wish formula, lists by recipient, a few Hindi lines | After the intro | Breadth, recent upload | No name-on-image method, no phone steps, no Devanagari rendering advice |

Weak count: 10 of 10. Every page answers "wishes" and none answers "name edit". Tone across all of them is listicle copy with hedged intros and no sources. Their table stakes are the 7 Feb date, the Valentine Week framing, colour meanings and lists sorted by recipient. This post keeps the date and the week framing, and skips the colour meanings because a sibling post covers them.

## Phase 2: gaps and fan-out
Fan-out sub-queries the top 10 leave open:
- How to add a name on iPhone.
- How to add a name on Android.
- Which font to use and where to put the name.
- How to make the name readable on a red rose.
- Why Hindi names break on images.
- How to make the same image for several people.
- Whether the name can be fixed after sending.
- Whether the name actually matters.
- Short wishes with a slot for the name.
- What to use instead of an image.
- When Rose Day 2027 falls.

Angle: the only top-10 page that shows the edit itself, with Markup steps for both platforms, a WCAG contrast number and a Devanagari conjunct test, sized for the 48.3% of pages opened on a phone.

## Phase 3: sources (all fetched)
1. Bao et al. 2023, SCAN 18(1), PMC10640853. Full text fetched; abstract and discussion read. n=25 EEG; own spoken name produced an SRN at 210–350 ms that friend and unfamiliar names did not. Licence CC BY-NC-ND, so it is cited and not reproduced. The stimuli were auditory, and the body says so.
2. Polman, Pollmann & Poehlman 2013, PLOS ONE, PMC3827308, CC BY. Abstract only. The abstract says the name-letter effect had been questioned; groups that shared initials performed better.
3. Apple, Markup "Add text": plus button → Add Text; controls for font, size, justification, style and colour.
4. Google Photos Help (Android): Edit → Markup → Text; fonts, alignment, background fill or outline; drag; Save as copy; 3 GB RAM and Android 8.0 needed for some features.
5. W3C WCAG SC 1.4.3: contrast of 4.5:1, or 3:1 for large text (18 pt, or 14 pt bold). Text inside a picture with significant other visual content is exempt.
6. Unicode Standard ch. 12: Devanagari is U+0900..U+097F; conjuncts are formed by the font; "hundreds of conjunct glyphs" in a good Indic font.

Search terms tried:
- findpapers "name-letter effect own name preference".
- Europe PMC REST `"name letter effect" AND OPEN_ACCESS:y`.
- `TITLE:"own name"`.

Excluded:
- Frontiers hits (PMC3457077, PMC8521069, PMC5101417), which the BRIEF bans.
- PMC9090867 and PMC5841813, already used by prior post valentine-wishes-with-name.

jcheck results: SCAN 1 post (rose-day-quotes-for-girlfriend, a different paper); PLOS ONE 0. capcheck run: no domain at cap.

## Overlap check
- Siblings on disk: rose-day-images (phone photography and licences) and rose-day-wishes. This post shares no sources, steps or table design with either. rose-day-wishes-with-name was not on disk yet.
- Prior post valentine-wishes-with-name covers fill-in lines, acrostics and Devanagari spelling. This post covers the image edit and font shaping, and uses no shared sources.
- Live posts rose-day-gift-for-girlfriend and virtual-rose-day-gift-for-girlfriend are about gifts and numbers of roses, with no overlap.
