# Research brief — gurudwara wedding timing (row 29, writer F)

## Phase 0 — first-party data
facts.md read (not regenerated). No wedding or timing figure. Used with "every page type" framing: 48.3% phone views, 38.5% password use, 11.1 average views (2026-09-24).

## Phase 1 — SERP (WebSearch, 1 January 2027, US index served)
1 zola.com/wedding/pargatraman/event · 2 zola.com/wedding/simranandneil/wedding_party · 3 appycouple.com/wedding/mariahandsahaj/travel · 4 theknot.com couple site · 5 form.jotform.com/251896109565064 · 6 guidesforbrides.co.uk/wedding-ideas/sikh-weddings · 7 sikhs.org/wedding · 8 religion.fandom.com/wiki/Anand_Karaj · 9 sikhiwiki Attending_a_Sikh_Wedding · 10 tourmyindia sikh-wedding

| Page | Content | Why it ranks | Gaps |
|---|---|---|---|
| Zola pargatraman | one couple's 2022 San Jose schedule (Baraat 8:15, ceremony 9:00, lunch) | exact-match schedule words | one family, not guidance |
| Zola simranandneil | attendants list | — | nothing on timing |
| AppyCouple | travel notes | — | nothing on timing |
| The Knot couple site | one wedding | — | nothing general |
| JotForm reservation | gurdwara booking form; facility 9 am–2 pm; rules for bookings from 1 Jan 2028 | booking intent | no ceremony order |
guidesforbrides and sikhiwiki: HTTP 403 (JS challenge), not worked around. sikhs.org read briefly (illustrated sequence, no times).

## Phase 2 — gap
Nobody gives evidence beyond one family's schedule. Added: a gurdwara's published multi-booking 2027 calendar, order of service, times to print, IST conversion table (zoneinfo-checked), Anand Marriage Act s.6 registration clause.

## Phase 3 — sources
1. gurdwaraswh.com booking page (Houston): bookings Wed 3 Mar 2027 8:00–5:00; Fri 26 Mar 7:00–5:00; Fri 2 Apr 8:30–4:30; Thu 21 Oct 7:00–5:00; booked 19 Sep 2026, 12 Jul 2026, 10 Apr 2026, 13 Mar 2026. Date confirmed only after form + deposit. Couple names on the page not reproduced.
2. ontariokhalsadarbar.ca Anand Karaj page: Ardaas → Hukamnama → palla → four Lavan → Anand Sahib + Ardaas → Hukamnama → Karah Prashad → langar.
3. India Code, Anand Marriage Act 1909 (handle 496431), s.6 (2012 amendment) incl. s.6(3), read via DSpace API (item 528026).
Gurdwaras named generically in text (Texas, Mississauga) per the placeholder rule. Vostok/Oriens 2024 reserved for gurudwara-wedding-rituals (URL cap). No OA peer-reviewed timing study found.

## Checks
Weekdays and time zones script-checked (Python datetime/zoneinfo). No livestream/edit claims beyond spec: Sikh page livestream 30 min before main function → 2 h after; Reception from 30 min before; Premium livestream = optional link button; no edit-after-publish claim.

## Phase 8 review (2027-01-01)
- Forced facts cut (all three); factsUsed empty, accepted fail.
- Intro no longer says "most families plan the forenoon"; body, takeaways and FAQs now say the booking/timing evidence is from two North American gurdwaras (Sugar Land/SW Houston, Texas; Mississauga, Ontario) and tell Indian readers to confirm their own gurdwara's slot.
- GSSWH page re-read 1 Jan 2027: four 2027 bookings and weekdays correct; booked dates 9/19/2026, 7/12/2026, 4/10/2026, 3/13/2026 (US m/d).
- IST table re-checked with Python zoneinfo on IANA 2026f: America/Vancouver is on permanent UTC−7 (MST) from Nov 2026, so 10:30 IST on 21 Feb 2027 = 10:00 pm Saturday (unchanged); the note "no daylight saving in North America" was corrected to explain BC.
- Anand Marriage Act s.6(1) and 6(3) re-read via India Code discover API (item 123456789/528026): quotes exact.
