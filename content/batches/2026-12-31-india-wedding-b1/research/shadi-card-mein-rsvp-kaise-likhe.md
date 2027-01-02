# Research brief: shadi card mein rsvp kaise likhe (row 50, writer J)

Date: 31 December 2026. Category: big-fat-weddings.

## Phase 0: first-party data
Used the 11.1 average views per created page (an all-template average, not presented as a wedding figure) and the 48.3% phone views figure, both measured 2026-09-24. facts.md has no RSVP rates. Two facts, which is a structural fail.

## Phase 1: SERP (WebSearch, US index served, not Google India)
| Page | What it covers | Why it ranks | Errors / gaps |
|---|---|---|---|
| vistaprint.com/hub wedding-rsvp-wording (24 Sep 2024) | Essentials, optional extras, tips; deadline 4–6 weeks before | Printer authority | US mailed cards only; we cannot cite it (printer) |
| theknot.com wedding-rsvp-wording-ideas (9 Jun 2025) | 5 elements, formal/funny/online examples; about 4 weeks | Authority | No India, no multi-function wording |
| zola.com guide to RSVPs (updated 16 Dec 2026) | Paper vs online, 3–4 week deadline, envelopes | Freshness, authority | US etiquette; envelopes irrelevant to WhatsApp links |
| shutterfly.com RSVP wording (10 Dec 2026) | Traditional, casual, meal, online wording | Freshness | Printer; no Hindi |
| jotform.com RSVP wording | — | — | HTTP 410 (gone) |

Others: theknot how-to-respond, zola how-to-rsvp, withjoy, adobe acrobat (guest side).

## Phase 2: gaps
No result covers a Hindi RSVP form, per-function replies for Haldi/Sangeet/reception, joint-family head counts with children, elders who reply by phone, Hinglish lines, or any evidence beyond rules of thumb. These became the H2s, the 12 samples, the wording table and the FAQs.

## Phase 3: sources
- Wiktionary "RSVP" (raw wikitext, cap-exempt): the etymology, the "please RSVP" redundancy, and the UK vs US usage note.
- McGregor, Oxford Hindi-English Dictionary (DSAL, cap-exempt): उपस्थिति p.129 "presence; attendance"; सूचित p.1034 "made known… to inform". Also checked कृपया (p.212, = kṛpā karke) and उत्तर (p.121); neither is cited.
- Edwards PJ et al., Cochrane Database Syst Rev 2023, MR000008.pub5, PMC10687884, CC BY. ABSTRACT read (long structured abstract), not the full text. 670 postal + 88 electronic RCTs, searched to Dec 2021. Postal: telephone reminder OR 1.96; shorter questionnaire 1.58; pre-contact 1.36; personalised materials 1.15. Electronic: deadline 1.18. jcheck: Cochrane Database Syst Rev 0 posts. The post frames the evidence as questionnaire research, not wedding research.
- Europe PMC searches for "RSVP" return RSVP = rapid serial visual presentation (neuroscience), so they were unusable.

## Templates (wedding-template-spec.md)
Shaadi Card: "Joyfully accepts / Not sure yet / Regretfully declines", per function, can be switched off, optional meal question (veg/non-veg/Jain), optional phone field. Premium: RSVP always on, max 5 functions. Royal Wedding Invitation: always on, max 8. Reception: max 4 parts, always on. Palace Door: per function, max 8. Party size cap 1–10 (default 4); note up to 300 characters; "Kindly reply by" is text only and the form does not close; email per reply (a digest when more than 10 arrive in an hour); dashboard totals, per-function head count and CSV; no guest-list matching. Royal Indian Wedding has no RSVP.

## Lines
All 12 samples are original and written in Roman script with meanings; no Devanagari sentences. Example date: 14 February 2027. No native-speaker review.

## Phase 8 review (2026-12-31)
- Every RSVP line re-checked against wedding-template-spec.md. Fixed: the "Joyfully accepts / Not sure yet / Regretfully declines" labels, 1–10 cap with default 4 and 300-character note are spec'd for the shared `_wedding`-kit sites (Premium, Royal), so they now sit with those templates; the Animated Shaadi Card is described as the spec puts it (yes / maybe / no, creator cap 1–10, function ticks when more than one function, optional phone number and note from the guest, RSVP can be switched off, meal question). The "couple can allow an optional phone number" wording was wrong (the guest adds it).
- Reply-by behaviour (text only, form stays open) and the >10-an-hour digest confirmed; the FAQ that said this for all of SubhSandesh now names the kit sites. No WhatsApp RSVP claim anywhere; /wedding-shaadi has no RSVP.
- Cochrane 2023 abstract re-read on Europe PMC: 670 postal / 88 electronic trials, search to Dec 2021; deadline OR 1.18 (electronic), telephone reminder OR 1.96, pre-contact 1.36, shorter 1.58, personalised materials 1.15 (postal) — all exact. "Abstract only" is recorded, so that checklist item now passes.
