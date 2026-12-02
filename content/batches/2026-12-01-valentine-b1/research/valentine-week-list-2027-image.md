# Research brief — valentine week list 2027 image (PLAN n=34)

Slug: `valentine-week-list-2027-image` · Batch: 2026-12-01-valentine-b1 · Written 2026-12-01

## Phase 0 — data gate

facts.md has **no Valentine-specific data** (BRIEF §3). Platform-wide lines that genuinely bear on a shareable image:

- 48.3% of shared pages are opened on a phone (27,725 of 57,456 views) — the screen the image is read on.
- 48.4% of views are on a touch device — same point, includes tablets.
- 38.5% of creators password-protect their page — privacy contrast with a status image every contact sees.
- Raksha Bandhan 2026 lead time (n = 89): 49.4% built on the day itself — labelled analogue for "make the image before 7 Feb".

Gate passes on relevance (4 lines), with the caveat that none is Valentine data. Derived: 51.7% of views are not on a phone (29,731 of 57,456), computed from the 48.3% line.

## Phase 1 — SERP (searched 2026-12-01)

Tool: WebSearch (US-geo results) x2 for the keyword and an India-leaning variant ("... download whatsapp status 2027 rose day to valentine day"); 1 WebSearch restricted to Meta/WhatsApp help domains for platform specs. DuckDuckGo HTML fallback returned a bot challenge (unusable). No browser tools.

| # | URL | Words (approx, article body) | Direct answer position | Year printed | Image on page | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|---|
| 1 | checkiday.com/…/valentines-week | ~300 | Top: "annually for 8 days starting on February 7th"; 2024–2028 date list | 2027 present (date range only) | Site logo + generic tile, no calendar graphic | Exact-entity page, multi-year dates, Article schema, dateModified 2026-11-30 | No weekdays, no image to share, single source is a 2018 NDTV link |
| 2 | republicworld.com/…/valentine-week-2026-calendar… | ~400 | List after ~150 words of intro | 2026 only (published 30 Jan 2026) | One 1280×720 stock photo credited "Image: X"; no calendar image | News domain authority, NewsArticle schema, Anti-Valentine list (unlabelled as folklore) | Wrong year for a 2027 query; no weekdays; no image or sizes; repeats Lupercalia claim with "as per reports" |
| 3 | latestly.com/…/valentines-day-2026-date-and-week-calendar | not read (HTTP 502) | — | 2026 in title | Snippet only | News authority, "calendar" in title | 2026; judged from snippet only |
| 4 | freepressjournal.in/…/valentines-week-2026-calendar… | ~270 | List after ~60 words | 2026 (published 5 Feb 2026), 2026 weekdays (Sat 7 Feb) | None in article body | Freshness at the 2026 peak, NewsArticle + Speakable schema | 2026 weekdays are wrong for 2027; no image; no sizes |
| 5 | indiatvnews.com/…/valentine-day-week-2026… | not read (HTTP 403) | — | 2026 in URL | Snippet only | News authority | 2026; judged from snippet |
| 6 | boldsky.com/…/full-week-calendar-for-2026 | ~880 | Dated list after ~90 words | 2026 | Freepik stock photos per day ("Photo Credit: Freepik") | Longer, meaning per day | 2026; stock photos are decoration, not a shareable calendar |
| 7 | zeenews.india.com/…/valentine-s-week-2026… | not read (HTTP 403) | — | 2026 | — | News authority | 2026 |
| 8 | shibboleth.idm.home.nyu.edu/… (scraped mirror) | not fetchable | — | 2026 | Per search summary, a 1080×1080 "Valentine Week List 2026" graphic | Scraped mirror ranking for "image" | Wrong year; mirror of someone else's graphic |

Weak count (top 8 seen on 1 Dec 2026): **6 of 8 print 2026 rather than 2027**; **0 of 5 readable pages** give any image dimension, any WhatsApp/Instagram size, or any guidance on text legibility; the only images present are stock photos or logos. None measured: alt text or a text equivalent for the list.

Intent read: "image" queries are partly served by Google Images/Pinterest, which a text post cannot outrank there; the winnable sub-intent is *how to make / what to put on* the image. Answer engines cannot return an image file but can lift a spec table and a copyable text block.

## Phase 2 — gap

- **Table stakes:** the 8 days with dates (7–14 Feb). Kept to one copyable image-text block; weekday labels verified by date arithmetic (7 Feb 2027 = Sunday, 14 Feb 2027 = Sunday).
- **Gap:** canvas sizes (9:16, min 720×1280 per Meta, 1080×1920 working size), the 24-hour lifetime of a story and its consequence for posting, text size computed for a phone, contrast ratios, older viewers and blur, a text equivalent for screen-reader users.
- **Stale data:** every news page is 2026.
- **Fan-out:** what text goes on it · what size for WhatsApp status / Instagram story · square vs vertical · how big should text be · what colours stay readable · when to post · can I download one · does WhatsApp support 9:16 · is a single image or 8 daily images better · accessibility.

Angle: *This post wins by being the only page for "valentine week list 2027 image" that gives verified 2027 weekdays plus the canvas sizes, a computed minimum text size and WCAG contrast ratios for a phone-read image, using SubhSandesh's 48.3% phone-open measurement.*

## Phase 3 — sources (all fetched 2026-12-01)

| Source | What it says (used) | Date | Subject test | Swap test |
|---|---|---|---|---|
| Meta for Developers, *Sharing to stories* (.md view) | Background image minimum 720×1280; recommended ratios 9:16 or 9:18 | Updated 30 Jun 2026 | Platform behaviour (story canvas) | Specific to this post |
| Meta for Developers, *IG User Media* reference | Story image: JPEG, 8 MB max, 9:16 recommended to avoid cropping, sRGB | no date | Platform behaviour | Specific |
| Meta for Developers, *IG User Stories* reference | "Stories are only available for 24 hours" | no date | Platform behaviour | Specific |
| WhatsApp Help Center, *Troubleshoot image quality in status ads* | "WhatsApp Status supports a 9:16 ratio for both images and videos"; minimum recommended 500×320 (stated for status ads) | no date | Platform behaviour | Specific |
| W3C, *Understanding SC 1.4.3 Contrast (Minimum)*, WCAG 2.2 | 4.5:1 text, 3:1 large text; 18pt / 14pt bold ≈ 24px / 18.5px | no date (W3C living doc) | Text on images (it explicitly covers "images of text") | Specific |
| Wolfe, Dobres, Kosovicheva, Rosenholtz, Reimer (2016) *Age-related differences in the legibility of degraded text*, Cogn Res Princ Implic, CC BY, PMC5256463 (full text read) | Older (60–69) vs younger (20–29) cohorts, 16 each, lexical decision on blurred/noisy text at a glance; recommend designing for the ageing visual system | 2016-12-12 | Legibility of text on screens at a glance | Specific |

Rejected: Frontiers/T&F/SAGE candidates (BRIEF ban: Ergonomics 2016, i-Perception 2020, Frontiers font-size review); Facebook Stories paper (Yu & Chen 2020, MDPI Healthcare, PMC7711465) — relevant but would exceed 6 outbound links; Meta Business Help ads-guide pages (JS-rendered, unreadable); Instagram Help Center (HTTP 400).

Not verifiable: an official Meta figure for the story "safe zone" (help page not readable) — stated in the post as our working rule, not as Meta's; an official WhatsApp size for personal (non-ad) status — the 9:16 line comes from the status-ads page and is labelled so.

Templates (honest fit): /bouquet-gf (Rose Day), /court-of-love (its certificate downloads as PNG — the one template output that is itself an image), /hold-my-hand (Hug Day). Category: modern-romance.
