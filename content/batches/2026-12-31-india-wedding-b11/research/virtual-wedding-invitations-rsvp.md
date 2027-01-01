# Research brief — virtual-wedding-invitations-rsvp

Keyword: virtual wedding invitations with rsvp · Row 26 · Writer F · 2 January 2027

## Phase 0 — first-party data
facts.md (above the manual marker) has no RSVP or wedding-specific line. Used, labelled as all-page figures: 38.5% password (2,000 of 5,199) and 48.3% phone views (27,725 of 57,456), both measured 2026-09-24. 90.9% / 11.1 not used (do not answer this reader). factsUsed = 2 → accepted structural fail.

## Phase 1 — SERP (WebSearch, US index served; "India" added), 2 January 2027
| # | Result | Type |
|---|---|---|
| 1 | entrepreneur.com — MailMyCard press release (23 Nov 2026) | paid advertorial |
| 2 | manus.im — Indian Wedding Invite & RSVP (Hindi) template | AI site demo |
| 3 | evite.com — Indian wedding invitations | US maker gallery |
| 4–8 | paperlesspost.com cards/groups | banned maker galleries |
| 9 | peerlist.io — Invitima | product page |
| 10 | paperlesspost.com Nirvi; below: wedmegood.com 2021 blog, fiverr, weddingwire.in listing, greenvelope | makers/portals |

Top 5 read in full (ctx_fetch_and_index):
| Page | Structure / length | Direct answer | Why it ranks | Errors / gaps |
|---|---|---|---|---|
| entrepreneur.com PR | ~900 words, 3 H2s, no table/FAQ | feature list in para 1 | domain authority, freshness (Nov 2026) | paid press release; vendor claims ("host sees who has replied", reminders) unverifiable; no how-to |
| manus.im template | product story, screenshots | "one place to answer" | exact-match title (Indian wedding invite RSVP) | demo only; no wording, privacy, forwarding or non-replier guidance |
| evite.com | gallery of 23 designs | none | brand authority | US-centric, no WhatsApp, no functions guidance, no rupees |
| paperlesspost.com Indian group | gallery, 94 designs | one-line intro | brand authority, many internal pages | no guidance; US-centric; RSVP tracking claim only |
| wedmegood.com 2021 blog | ~400 words + Instagram embeds | none | portal authority | stale ("past year and a half"), self-promotional, zero RSVP content |

Table stakes: RSVP per function (haldi/sangeet/wedding), meal choice, mobile opening without app/login, multiple designs.
Gaps fixed: what the guest fills in; where replies land (email + dashboard + CSV, never WhatsApp); reply-by date does not close the form; forwarded-link name behaviour per template; WhatsApp message wording; honest limit (no non-replier list, no reminders).
Fan-out: how does RSVP work on a virtual invitation; can guests reply per function; do replies come on WhatsApp; can I see who hasn't replied; does the form close; which template for 8 functions; password or not.

## Phase 2 — angle
Wins by being the only post that follows the invitation from the guest's tap to the couple's CSV, compares six templates on RSVP off switch / function cap / phone field / forwarded name, and applies Cochrane 2023's electronic brief-letter and picture findings to the WhatsApp message.

## Phase 3 — sources (all fetched 2 January 2027)
1. Edwards PJ et al. 2023, Cochrane MR000008.pub5, Europe PMC PMC10687884 — abstract read (full text XML returned 500). Electronic: brief letter OR 3.26; picture in email OR 3.05 (88 trials). Survey methodology, not weddings, mostly outside India — labelled. b1 used this review for postal reminders/deadline; this post uses different findings.
2. Mehdipour, Eslami & Allami 2015, Applied Research on English Language 4(2) (DOAJ-listed) — full PDF read: 100 cards (50 US, 50 Iranian); RSVP via couple's website/reply card was an optional move in the American set only. Outside India — labelled.
3. Wiktionary "RSVP" raw wikitext — usage note UK vs US (cap-exempt). Sibling rsvp-wedding-invitation-online-free uses the etymology; this post uses the usage note.
Search terms tried with little yield: "digital wedding invitation India", "WhatsApp family group India", "e-invitation adoption", DOAJ title searches for wedding/WhatsApp/RSVP. India Code (DPDP Act 2023) was unreachable (TLS failure) and not used. Emily Post returned 403 — dropped. WhatsApp FAQ is JS-rendered — dropped.

## Template facts (wedding-template-spec.md)
RSVP kit: yes/maybe/no, party size 1–10 (default 4), per function, optional meal, note 300 chars, change-my-response per device, reply-by text only (form stays open), email per reply (digest when >10/hour), dashboard totals + per-function heads + CSV; no WhatsApp alerts, no non-replier tracking. Elegant: RSVP off switch, 5 functions, "Send personal invites" list not saved. Premium: RSVP always on, 5 functions, Hindi can be switched off. Shaadi Card: off switch, 8 functions, optional phone, PNG 1080×1350 with QR, forwarded link drops ?to=. Reception: always on, 4 parts, optional phone, keeps ?to=. Garden/Floral: 8 functions, 40 photos, no phone field.

## Sample data
Ilisha & Pranit, Karimnagar, sangeet Friday 25 February 2028, wedding Sunday 27 February 2028 (weekdays computed; names/city/dates grep-checked against b1–b12).


## Phase 8 review (2 January 2027)
Cochrane (Edwards 2023, PMC10687884) CUT — health-research methodology, consistent with b10. Replaced by Liu & Inchausti 2017, Survey Practice 10(1), https://www.surveypractice.org/article/2791-… — full article read: 8,876 SurveyMonkey customers (US), embedded-question invite click 32.0% vs 26.2%, completion 29.1% vs 24.4%. Labelled US customer survey. 48.3% phone-view fact cut as forced (sibling card post owns the screen point); factsUsed = 1. Paragraph fixes (2 four-sentence paragraphs split); 4 FAQs + 1 H2 reworded to avoid near-duplicates with b2/b4/b11 siblings.
