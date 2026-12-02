# Research brief: schedule-valentines-message-online

- **Keyword:** schedule valentine's day message online (anchor: valentine's day online message)
- **Measured:** 3 December 2026, 1 WebSearch (US, standard), 18 links. 73 days to Sunday 14 February 2027.
- **Method:** top 5 distinct pages plus Lovepop (#6, the only on-intent page) read in full with ctx_fetch_and_index / r.jina.ai; structure stats by script (word count, headings, counts of schedule / time zone / midnight / WhatsApp / iMessage / research / year stamps). 0 Firecrawl calls.

## Phase 1: SERP

| # | URL | Format, length | Where the answer sits | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | adobe.com/uk/express/discover/messages/happy-valentines | Message list by recipient, ~3,600 words incl. nav, H2 per category, CTA to card maker; second person, light | Nowhere: 0 mentions of scheduling | adobe.com authority, exact "Valentine's Day message" match, long copyable lists | Scheduling, apps, time zones, midnight, sources, dates |
| 2 | adobe.com/in/express/discover/messages/valentines-day | Same template, India locale, ~2,000 words, short "how to craft" tips | Nowhere | Same | Same; one stale 2026 mention |
| 3 | ifttt.com applet Y5RqJmLA | Applet page: reminds YOU 10 days before Valentine's Day; 11 users | First paragraph | "schedule/automation" intent, authority | Sends nothing to the partner; no apps, wording or time zones |
| 4 | adobe.com/uk/express/discover/messages/valentines-day | Message list, ~2,800 words | Nowhere | Same as #1 | Same as #1 |
| 5 | paperlesspost.com/blog/valentines-day-card-messages-and-quotes | "100 card messages" + quotes, ~2,700 words; one CTA "Schedule your Valentine's Day online cards" | One product CTA at the end | E-card brand with a send-later feature | Only its own scheduler; no chat apps, time zones, evidence; 2026 stamps |
| 6 | lovepop.com/blogs/pop-up-cards/valentines-day-cards-schedule-send-words-of-love | ~1,050 words; 5 lines, personalisation tips, 4 steps to choose a delivery date for a physical pop-up card | 4th H2 | Only page with "schedule" in title/H2 | Physical delivery only; no apps, time zones, reply timing |

Rest of top 10: evite.com/pages/valentines-day (invitation page, ~970 words, no scheduling text found), evite.com/cards/valentines-day, paperlesspost.com/cards/section/valentines, ifttt.com/explore/valentines-day-automations (not fetched; card-shop / automation listings by title and snippet).

**Weak in top 10: 10 of 10** — none explains scheduling in an app the reader already uses, none gives time-zone guidance, none cites evidence.

**Cannibalisation gate:** max shared top-10 URLs with any prior post's `batchMeta.serp` = 3 (the three Adobe pages; shared with b2 sorry-message-on-valentines-day, b3 valentines-day-surprise-messages, b5 valentine-wishes-with-name, b5 valentines-card-message). Below the 4-URL gate.

## Phase 2: gaps and angle

- **Table stakes:** copyable message lines; a nod to sending ahead. Covered with 4 original lines written for a scheduled send, and the whole post on sending ahead.
- **Gaps closed:** WhatsApp's scheduler (two weeks, not in WhatsApp Business); iPhone Send Later (14 days, recipient can't tell, delivered while offline); Instagram chat scheduling (phone/tablet only); Gmail Schedule send (time zone, few-minute lag, 100 cap); 14 Feb 2027 midnight converted across IST/GMT/EST/PST with US/UK standard-time reasoning; when the window opens (31 Jan); research on response speed; SubhSandesh's own lead-time data.
- **Fan-out H2s:** what can be scheduled; how, app by app (4 H3s); midnight across time zones; does reply speed matter; when to write; putting a page link in the message; lines to schedule; when scheduling is wrong.
- **Angle:** wins by being the only post that covers the schedulers already inside WhatsApp, iMessage, Instagram and Gmail with December 2026 limits, converts 14 Feb 2027 midnight across zones, and argues from response-time research that the sender must be awake when it lands, grounded in Raksha Bandhan 2026 lead-time data (86.1% built within 24 hours).
- **Overlap check:** b3 valentines-day-surprise-messages has an iPhone Send Later paragraph and an India-to-New York offset inside a teaser sequence; b5 valentines-surprise-for-boyfriend has a midnight timeline. This post reuses no line, FAQ or table design from either (the table converts four cities into three sender clocks; neither prior post has a multi-city grid).

## Phase 3: sources (all fetched 3 Dec 2026)

1. **Templeton et al. 2022, PNAS 119(4), PMC8794835** (peer-reviewed, OA, CC BY-NC-ND: cited and linked, nothing reproduced). Full text read via Europe PMC REST. Study 1: 66 participants, 322 ten-minute conversations in six round-robin groups; faster response times predicted felt connection across and within conversations, for strangers and (Study 2) close friends; driven mainly by partner responsivity; effects at < 250 ms; Study 3: third-party listeners rated faster-response versions as more connected. **Limit:** spoken conversation, not texting; stated in body.
2. **WhatsApp Help Center "How to schedule a message"** (faq.whatsapp.com/26520821867570209): up to two weeks ahead; press and hold send; E2E encrypted; groups only reach members present at drafting; not available for WhatsApp Business; view/delete via profile picture > Scheduled messages. Undated.
3. **Apple iPhone User Guide "Schedule a text message on iPhone to send later"**: up to 14 days; needs iMessage; recipient any device, won't know; delivered even if all devices offline; sender must be online to edit/reschedule/delete. Undated.
4. **Instagram Help Center "Schedule a message in a chat on Instagram"** (3738724653058102): available on Android, iPhone, iPad apps, not on computers. Lead time not stated on the page read. Undated.
5. **Gmail Help "Schedule emails to send"** (9214606): sends based on the time zone you schedule in; may send a few minutes late; up to 100 scheduled; down arrow next to Send > Schedule send. Undated.
6. **GOV.UK "When do the clocks change?"**: 2027 clocks go forward 28 March, so GMT on 14 Feb. Undated.
- Not linked: 15 U.S.C. 260a (law.cornell.edu) — DST begins second Sunday of March (14 March 2027). Telegram scheduled messages (telegram.org blog, 5 Sep 2019) verified but cut for the link budget.

**Searches for texting-specific reply-latency research (none usable):** findpapers.mjs "response latency texting perceived interest", "text message response time romantic relationship"; Europe PMC REST: response time + texting/instant messaging + interest/attraction; chronemic/response latency + messaging; online dating + response time; expectancy violation + texting; Crossref "chronemics texting reply latency". Hits were clinical messaging, a Frontiers ghosting trial (banned publisher) and SAGE chronemics work (banned). BMC Psychol PMC11844058 (couples' messenger empathic accuracy) read and rejected: not about reply time.

## Phase 0: first-party facts used

- 48.3% of shared pages opened on a phone (2026-09-24) — first 150 words.
- Raksha Bandhan 2026: 86.1% of the 79 in-time pages built within 24 hours (n = 89, labelled as nearest occasion analogue) — first 150 words.
- Raksha Bandhan 2026: 49.4% built on the day; none more than 7 days ahead.
- Median first-save-to-last-edit gap 2.5 hours (apology dashboard, n = 1,396).
- 38.5% of creators password-protect.

## Audit notes

- Failed (structural): "At least one table column uses first-party data" — no first-party send-time data exists.
- Templates: template-spec documents no scheduling or timed-unlock feature on any Valentine page; the post says SubhSandesh has no delivery timer and names that as a loss.
