# wedding-invitation-link-creator — research brief (writer H, 2 January 2027)

## SERP (WebSearch "wedding invitation link creator India", US index served; 2 January 2027)
1 fiverr.com Indian wedding website gig · 2 peerlist.io Invitima · 3–5 paperlesspost.com Indian category/group/Nirvi · 6 manus.im Indian wedding invite & RSVP (Hindi) template · 7 paperlesspost.com wording blog · 8 paperlesspost.com Ipsa · 9 evite.com Indian wedding · 10 paperlesspost.com card. Also: superprofile.bio (MyPatrika, Animated Shaadi Invite), filmora (Wondershare, banned), wedmegood e-invite templates (2021).

| Page | Words | Structure | Direct answer | Why it ranks | Errors / gaps |
|---|---|---|---|---|---|
| peerlist.io Invitima | — | 403 | — | exact "link" product | unreadable; not retried |
| superprofile.bio ×2 | — | 429 | — | listings | unreadable; not retried |
| manus.im template | ~900 | AI demo story | none | fresh (Dec 2026), exact match | demo for studios; no couple checklist or steps; RSVP via WhatsApp pre-fill |
| evite.com Indian | grid, 23 designs | product filters | none | brand | US platform; no Indian function guidance |
| paperlesspost.com Indian | grid, 94 designs | product filters | none | brand | email-first; no steps; no personal-link explanation |
| wedmegood e-invites (10 Sep 2021) | ~400 | vendor showcase | none | brand | stale, pandemic-era |

Table stakes: one link for all functions, RSVP, WhatsApp sharing, templates.
Gap: what to collect first; exact steps; the message to send with the link; how ?to= personal links behave and why names look encoded; preview card; honest card vs image vs link comparison; downsides.
Fan-out: what is it, how to create, details needed, edit after sending, personal links, odd-looking names, RSVP on WhatsApp, card vs image vs link, download, preview.

## Sources (all cap-exempt standards)
- RFC 3986 §2.1 percent-encoding (%20 = space). Sibling wedding-invitation-link-website uses §3.4 for the query; different point.
- WHATWG URL Standard: component percent-encode set + UTF-8 = encodeURIComponent. Examples computed: "Sharma family" → Sharma%20family; "Mehta & family" → Mehta%20%26%20family; मौसी → 36 chars (Wiktionary: maternal aunt).
- ogp.me: four required properties og:title, og:type, og:image, og:url.
- Rejected: developers.google.com Maps URLs (domain at cap 3 in b11), faq.whatsapp.com click-to-chat (JS shell, empty), HKS Misinformation Review 2020 WhatsApp images (political misinformation, off subject), Buana 2024 digital invitation (Indonesia; sister batches used it for the same point). No scholarly source → structural fail.
- Prices: none given; vendor/printer quotes excluded by rule 16d.

## Templates (spec)
/wedding-invitation: jharokha opening, 5 functions, 12 photos, "Send personal invites" list box, AI writer, guests per reply 1–10 default 4, reply-by text only, social title "💌 You're invited…". /wedding-invitation-premium: 20 photos, 5 story moments, RSVP always on, social title "💍 A wedding website…". Edit after publish: Valentine engine (Elegant, Premium) and wedding-tier designs (Garden, Floral) only. /shaadi-card: PNG 1080×1350 with QR + Ganesh line; forwarded link drops ?to=. /reception: PNG, max 4 events, forwarded link keeps ?to=. /garden-: gate + lotus seal; /floral-: wax-seal envelope; 8 functions, 40 photos, 3 light themes. 40-char name cut on wedding-tier designs, shaadi-card, reception.

## First-party
38.5% password, 48.3% phone, 48.4% touch — all page types, none in the first 150 words.

## Sample
Hiral and Mihir, Silvassa; sangeet Saturday 18 September 2027, wedding Sunday 19 September 2027 (weekdays computed; names/city/dates grepped across b1–b12, zero prior use).

## Phase 8 review (2 January 2027)
- RFC 3986 and ogp.me are NOT cap-exempt per orchestrator: rfc-editor.org was in 4 b11 posts (RFC 3986 also in wedding-invitation-link-website) and ogp.me's four-required-tags point is already made in b9/b10. Both removed.
- Added: ECMA-262 §19.2.6 encodeURIComponent (tc39.es, read 2 Jan 2027; unused elsewhere in this run) and Mossano et al. 2023, EuroUSEC (ACM, CC BY-NC-ND), abstract only via Semantic Scholar (ACM PDF 403): n=200, 71–76% phishing URL detection, 4–5 s attention helped. WHATWG re-read (component set incl. &, urlencoded parser splits on &).
- Cut 48.4% touch fact and the "most of the remainder on computers" inference. FAQs/H2s duplicated across b2/b3/b8/b9/b10 renamed. One WebSearch used (faq.whatsapp.com link previews; page is JS-rendered, not citable).
