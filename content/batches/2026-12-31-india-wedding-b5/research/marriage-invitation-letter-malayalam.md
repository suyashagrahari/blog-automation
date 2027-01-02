# Research — marriage invitation letter in malayalam (row 36, writer H)

Keyword: `marriage invitation letter in malayalam` · intent: wording · slug `marriage-invitation-letter-malayalam` (not in all-existing-slugs.txt or live-blog-posts.tsv; the Strapi slug API refused the connection on 2027-01-01, so the orchestrator's slug list is the check).

## Phase 0 — first-party data
facts.md (2026-09-24, above the manual marker) has no wedding or Malayalam figure. Two lines genuinely fit: 48.3% phone views (guests read the letter on a phone) and 38.5% password use (a family wedding page kept private). Both are in the first 150 words. Third fact not forced → structural fail.

## Phase 1 — SERP (WebSearch, US index served, 2026-12-31)
| # | URL | What it is |
|---|---|---|
| 1 | willloynesah.blogspot.com/2023/04/kerala-hindu-wedding-invitation-wording-in-malayalam… | Blog, Apr 2023, ~600 words of content |
| 2 | freepressjournal.in — ration-card invitation | Viral news, Feb 2025 |
| 3 | imarriages.com/malayalam-matrimony | Off-intent matrimony |
| 4 | pikaaso.com/video/smm/232631 | Video template listing |
| 5 | craftyartapp.com/k/malayalam-kerala-wedding-invitation | Invitation maker |
| 6 | keralakaumudi.com news 890097 | CPM wedding letter news, Aug 2022 |
| 7 | pikaaso.com/video/smm/193254 | Video template listing |
| 8 | deccanchronicle.com literary invite | News, Mar 2019 |
| 9 | gktoday.in Malayali wedding (Hindi) | GK note |
| 10 | template.net marriage-invitation-letter | Generic English letter editor |
Also seen: ling-app.com (two posts), wedmegood, weddingwire, deccanherald.

### Top 5 read in full
| Page | Length / structure | Direct answer | Why it ranks | Errors and gaps |
|---|---|---|---|---|
| willloynesah.blogspot (2023) | H1 + 2 H2 (traditional / modern), 9 quoted phrases | Buried after intro | Exact-match title | **Phrases are not Malayalam** ("Kanyakaarana chiriyuvaan", "Niranja vivaham, nadannu nalku"); no script, no order of parts, no senders; image credits scraped from other blogs |
| craftyartapp (2025, ~5,000 words) | Design names, FAQ schema | None (product pitch) | Volume, FAQ | No letter text at all; competitor (maker) |
| ling-app malayalam-wedding-traditions (2023, upd. Nov 2025, ~1,800) | Attire, rituals H3s | n/a | Domain authority | Zero invitation wording |
| template.net | Editor shell | n/a | Domain authority | English only, nothing Kerala |
| freepressjournal (2025, ~560) | News | n/a | Freshness | One creative example only |

## Phase 2 — gap analysis
- Table stakes: Kerala context, Malayalam terms (muhurtham, sadya, thalikettu), example wording.
- Gap: a usable letter, the order of its parts, letters by sender, meanings, a check on the words, bilingual advice, how a digital page handles Malayalam script.
- Error fixed: invented "Malayalam" phrases on #1 — the post checks its key words on Wiktionary and flags the rest for native review.
- Fan-out: how to start the letter; Malayalam word for invitation; muhurtham window; Manglish vs script; who signs; mention the sadya?; does the page translate; Christian/Muslim weddings; RSVP; printing.
- Angle: wins by being the only post with letters by sender + Manglish + meanings + verified words + a sourced case for bilingual letters, against the 48.3% phone-view share.

## Phase 3 — sources (all fetched)
- en.wiktionary.org താലി = "wedding string"; കല്യാണം = "marriage"; അനുഗ്രഹം = "blessing" (REST API, 2026-12-31). Cap-exempt reference instrument.
- Kaczmarek-Subramanian (2020), *Etnografia Polska* 64, DOAJ, double-anonymous peer review; full PDF read: 50 interviews, Kochi, 2014–2018; five Konkani-speaking caste communities; Konkani first language, Malayalam the state language; quote "Same ceremonies we continue … more the language influence". Subject test: language mix of Kerala guests. Planned second use: konkani-wedding-songs-invitation-video (cap 2).
- Tried and dropped: Discover Global Society 2024 "Age at marriage … Kerala and Bihar" (Springer client challenge, not readable); Gundert via DSAL (no hits for വിവാഹം/സദ്യ in its old spelling); indiacode (JS-gated).
- Searches tried (Europe PMC, DOAJ, Crossref): "Kerala wedding", "Malayalam wedding", "Kerala marriage", "Kerala Hindu marriage", "Malayali wedding", "thali tying" — no OA paper on Kerala wedding invitations exists.

## Notes
- Native script limited to verified single words and the template's own strings (ക്ഷണക്കത്ത്, from wedding-template-spec.md). All Manglish lines original; **no native-speaker review** (recorded in audit).
- Template claims from wedding-template-spec.md only: English 20–1,500 + Malayalam ≤700; nilavilakku invocation; presets; per-function RSVP by email + dashboard/CSV; `?to=Name` one at a time; password; no PDF; Lotus = EN+HI only; Premium max 5 functions; Reception PNG 1080×1350, max 4 parts.
- Example date Sunday, 25 April 2027 (weekday computed by script). No muhurat dates given (keyword is not about dates).

## Phase 8 review (2027-01-01)
- "Invented Malayalam" line neutralised: now "phrases we could not match to any Malayalam dictionary entry".
- Etnografia Polska (full PDF re-read): this post keeps only the first-language-at-home / Malayalam-as-state-language point and the interviewee quote; row 39 uses the 16th-century / <50,000 point.
- 5 H2s and 6 FAQs rewritten to remove overlap with b2–b5 siblings; ക്ഷണക്കത്ത് etymology dropped (unverified); placeholder-date note added (25 April 2027 = Sunday, checked). metaTitle corrected to 4 model letters. Manglish lines: no native-speaker review.
