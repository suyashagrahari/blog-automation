# SubhSandesh wedding template feature spec (source: client origin/main, read 2026-12-31)

Purpose: so blog writers describe the 21 wedding templates exactly as built. If a feature is not listed here, do not claim it. "not seen in code" means the code shows no such feature. No pricing appears in this file on purpose — never write a price, "free" or "paid" claim about any template.

Engines at a glance:
- `_valentine` engine + `_wedding` kit (one-link wedding website, AI writer, RSVP per function with email + dashboard/CSV, blessings wall, `?to=Name` guest links, optional password): /wedding-invitation, /wedding-invitation-premium, /royal-wedding-invitation, /palace-door-wedding-invitation, /garden-wedding-invitation, /floral-wedding-invitation, /lotus-wedding-invitation.
- `_faith` engine (also on `_valentine` + `_wedding`): /tamil-, /telugu-, /kannada-, /malayalam-, /marathi-, /muslim-, /sikh-, /christian-wedding-invitation.
- Own editors: /christian-wedding (chapel doors), /christian-wedding-2 (scroll edition), /wedding-shaadi (older simple page), /shaadi-card, /reception (these two use parts of the `_wedding` kit), /court-marriage (a couple's keepsake, not an invitation).

Rules true for all 21 (from the fragments below): no MP3 upload by the creator; no print-ready PDF; no uploaded guest list; RSVP replies (where RSVP exists) reach the couple by email and an in-app dashboard, never via WhatsApp alerts.

## Shared rules: Valentine engine + `_wedding` kit — used by /wedding-invitation, /wedding-invitation-premium, /royal-wedding-invitation, and by many other wedding templates

Source: client repo origin/main (`app/(templates)/_wedding/*`, `_valentine/days/*`), server repo origin/main (`src/controllers/weddingGuest.controller.ts`, `src/config/weddingShared.ts`).

**Engine (all three):** draft → publish (sign-in + publish gate) → share link → optional password → edit after publishing. The guest opens one web link (no app, no login). The couple can keep editing after publishing.

**Kit tier limits (`WEDDING_TIER_LIMITS`):** Classic 5 functions / 12 photos / 3 story chapters / 3 "good to know"; Premium 5 / 20 / 5 / 3; Royal 8 / 40 / 8 / 6. The same Royal limits (8 / 40 / 8 / 6) apply to palace-door, garden, floral, sikh, muslim, christian, tamil, telugu, kannada, malayalam, marathi and lotus wedding invitations. Every one of these slugs has RSVP per function and the blessings wall switched on at the server.

**RSVP (`RSVPBlock`):**
- Guests do not log in. A guest picks "Joyfully accepts", "Not sure yet" (maybe) or "Regretfully declines". They enter their name and party size (up to the couple's "guests per reply" setting, 1–10, default 4). They tick which functions they will come to (per function). They can pick a meal (veg / non-veg / Jain) only if the couple turned that on. They can add a note to the couple (up to 300 characters).
- The phone-number field exists in the kit but these three templates do NOT turn it on.
- Each device keeps an edit token, so a guest can tap "Change my response" and update the same reply.
- The "Reply by" date only shows as text ("Kindly reply by …"). The form does NOT close after that date.
- Spam guards: a hidden honeypot field, a light profanity filter and per-IP limits.
- **How replies reach the couple:** (1) **Email** to the couple's account email: one email per RSVP with running totals. If more than 10 arrive in an hour, the couple gets a digest email instead, at most once an hour. (2) **RsvpDashboard**, the guest list for the couple, in the editor once the page is published AND in Profile → "Wedding guests". It shows totals (responses, attending, maybe, declined, head count incl./excl. maybes), head count per function, meal counts, search/filter, a list of every reply (name, party size, functions, meal, note), blessings moderation, and **Export CSV**.
- NOT in code: WhatsApp alerts to the couple, SMS, a guest list the couple uploads, or tracking which invited guest replied (no matching against an invite list).
- Head count: YES, total heads plus heads per function.

**Blessings wall (`BlessingsWall`):** guests post a name (60 characters) and a message (280 characters). The wall shows on the page for everyone, newest first, as tilted notes, and refreshes every 20 seconds. It is NOT pre-moderated: a blessing goes live right away (approved = true by default). The couple can **Hide / Show** any blessing from the dashboard. The couple also gets one email per blessing. Limits: 1,000 blessings per page; the page shows the latest 200.

**Countdown (`Countdown`):** live days · hours · minutes · seconds to the wedding date and time, in venue time (IST +05:30 by default). All three templates use the "flip" (split-flap) style. When the time passes it shows a done line ("Just married" style text). With reduced-motion it is plain.

**Calendar (.ics):** the kit has "Add to calendar" helpers (.ics file and Google Calendar link). **None of these three templates shows an Add-to-calendar button on the guest page** (only some other wedding templates — christian-wedding, christian-wedding-2, garden, reception, shaadi-card — use them). The Royal "Save all dates" option in the kit is not wired into the Royal page.

**Languages (i18n):** English and Hindi only (`Lang = "en" | "hi"`). An EN / हिंदी toggle at the top left switches every fixed heading, button, RSVP form and blessings form into Hindi. On the Hindi page, known function names are auto-translated (Haldi → हल्दी, Mehendi → मेहंदी, Sangeet → संगीत संध्या, Reception → स्वागत समारोह, Engagement → सगाई, Tilak, Roka, Baraat, Pheras, Cocktail, Wedding → शुभ विवाह), and times are said the Hindi way ("शाम 7:30 बजे"). Creator-typed text (venue, notes, story, families, dress codes) stays exactly as typed. The invitation letter switches to the separate Hindi message the creator (or AI) wrote. No Tamil, Telugu, Marathi, Bengali or other script in these three templates.

**Themes:** the kit has six palettes (Blush Pink, Champagne, Powder Blue, Royal Maroon, Black & Gold, Emerald & Gold) and a `ThemePicker`. **These three templates do NOT offer a theme choice to the creator.** Each one renders one fixed hand-painted palette. Any stored theme id (including the old dark ones) is drawn in that palette.

**Music (engine):** options are No music, a built-in soft melody, or a YouTube song (tap one of 12 suggestions or paste any YouTube link, with an optional start time). It plays as audio only (the video is hidden), behind one small round play/stop button. **No MP3 upload.**

**Other shared rules:**
- AI writer: YES. "Let AI write it" asks a few wedding questions (only the names are required), then fills the whole form (English + Hindi invitation, story, dress codes, closing line). Every line stays editable.
- Personal guest links: YES, `?to=Name`. The opening greets "Dear <name>" and pre-fills that guest's RSVP name. The names are not saved on the server and there is no per-guest open/reply tracking.
- Password: YES, optional. Guests type it to open the page.
- Shagun (UPI): optional. It is a `upi://pay` link plus a copyable UPI ID. The site never handles the money.
- Family contacts: tap to call, plus a WhatsApp button that opens a chat with that relative.
- Livestream: an optional link button.
- Pre-wedding film: an optional YouTube link, embedded on the page.
- Download/print: NO. No PNG card, no PDF, no print-ready file in code for these three.
- Voice recording: NO.

## Shared rules: wedding-tier designs on the _valentine engine + _wedding kit: palace-door, garden, floral, lotus
Source: client repo origin/main. Registry `app/(templates)/_valentine/days/<slug>.ts`, limits `_wedding/types.ts` WEDDING_TIER_LIMITS. All four have the same limits as Royal.
- Tier: "wedding tier, same limits as Royal". All four are Hindu/North-Indian-style weddings. The page text is English plus Hindi (Devanagari) only. No Tamil, Telugu, Kannada, Malayalam, Marathi, Gujarati, Bengali or Punjabi script anywhere in these four.
- Language: the guest page has an EN / हिं toggle at the top-left. It switches every built-in heading and button to Hindi. The creator picks which language it opens in ("Opens in": English or हिन्दी). The creator types the invitation twice: an English letter (20–1500 chars) and a separate Hindi invitation (up to 700 chars). The AI can write the Hindi one. Names, venues, notes, story and FAQs are whatever the creator types. They are NOT translated.
- AI writer: YES. At the top of the studio there is a "Describe your wedding" box. The AI fills names, families, functions with dress codes, the English and Hindi invitation, story, contacts, good-to-know and the closing line. It also has rewrite chips ("Make it formal / warm", "Add Hindi", "Mention our families", "Keep it short"). Everything stays editable.
- Couple fields: bride (recipientName) and groom (senderName). Name order is "Bride first" or "Groom first". Bride's family and groom's family (120 chars each), each with a short note such as a city (100). "With the blessings of" line (160). Bride's family photo and groom's family photo. Muhurat line (60). Wedding hashtag (40). Closing line (endLine).
- Functions: 1 to 8. Each has a name, date, start time, end time, venue, address, Google Maps link, dress code, dress-colour swatch and a note (200). Quick-add presets: Roka, Tilak (Palace Door has Engagement instead of Tilak), Haldi, Mehendi, Sangeet, Baraat, Wedding (Pheras), Cocktail, Reception. Each function card shows an illustrated couple, chosen by matching the function's name: haldi, mehendi, sangeet, reception/cocktail, roka/tilak/engagement, baraat/wedding. Any other name gets a rotating illustration. The illustrations are North-Indian style (red lehenga for the pheras).
- Photos: ONE pool of up to 40. That pool also feeds story chapters, family cards and the portrait where there is one. The gallery is a masonry layout: tiles can be resized and reordered, with a focal point and captions. Our story: up to 8 chapters (when, title, text, one photo). "Good to know": up to 6 lines. "Getting there" text (500). Family contacts: up to 4 (name, relation, phone). Guests get a Call button and a WhatsApp button for each.
- Shagun: optional UPI ID and name. The guest page shows it with a upi:// pay link. Livestream: an optional link, with a "Watch live" button that opens from 30 minutes before the main function. Pre-wedding film: a YouTube link only, embedded on the page.
- Music: three modes: Off, "Soft melody" (a built-in synth tune), or a YouTube song. The YouTube song is either one of 12 suggestions (filmi wedding songs, shehnai, and English songs like Perfect and A Thousand Years) or any YouTube link pasted in, with a start time. It plays as audio only and starts on the guest's first tap. NO MP3 upload. NO own-track mode.
- Voice recording: NO (neither creator nor guest). Video upload: NO (YouTube film link only).
- Countdown: YES, a flip/split-flap countdown to the main function's date and time.
- Password: YES, optional. Guests must type it to open the invitation.
- Themes: light themes only: blush, champagne, powder. Each design gives them its own names (below). No dark or maroon themes, even though some registries list those labels.
- RSVP: YES, per function, no login. The guest gives: name; Yes, No or Maybe; number of guests (1 up to a cap the creator sets, 1–10, default 4); which functions they will attend; meal choice (Vegetarian / Non-veg / Jain, can be switched off); and a note. A guest can change their RSVP later from the same device. Optional "reply by" date. Each reply is emailed to the couple (bunched into a digest when many arrive at once). Replies also appear in the studio's "Guest replies & blessings" dashboard. The dashboard has totals ("guests coming" headcount), per-function headcounts, search and filter, and CSV export. RSVP replies do NOT come by WhatsApp. The RSVP form does not ask for a phone number.
- Blessings wall: YES, can be switched off. Guests post a line and it shows up straight away. The couple can Hide or Show each blessing from the dashboard. This is moderation after posting, not approval before posting.
- Personal links: YES, `?to=Name`. The opening greets "Dear <Name>" and fills that name into the RSVP. The name is cut to 40 characters. These links are made one at a time in the studio. There is NO guest-list database and no per-guest tracking of who opened the invitation.
- Shri Ganesh invocation ("॥ श्री गणेशाय नमः ॥") on the opening is on by default and can be switched off.
- The couple can keep editing after publishing (editAfterPublish).
- No print-ready PDF in any of the four. No add-to-calendar button on any of the four live guest pages (see notes). No WhatsApp RSVP.

## Shared rules: faith wedding engine (app/(templates)/_faith) — Tamil, Telugu, Kannada, Malayalam, Marathi, Muslim, Sikh, Christian

Source: client repo origin/main. Engine files: `_faith/Experience.tsx` (guest page), `_faith/studio/FaithStudio.tsx` (create form), `_faith/model.ts` + `_faith/day.ts` (fields, limits), `_faith/faiths/<id>.ts` (one profile per template), `_valentine/days/<slug>.ts` (title, songs, demo).

- Tier: every code header says "wedding tier, same limits as Royal". All eight templates have the same fields and the same limits. Only the art, palette, second language, invocation, default verse, preset functions, songs and sample text change.
- Limits: functions/events max 8 (min 1). Photos: one shared pool of max 40. Story chapters max 8. "Good to know" notes max 6. Contact persons max 4. Guests per RSVP 1–10 (default 4). Bride's and groom's names max 30 characters each. The English invitation text is 20–1500 characters. The second-language invitation is max 700 characters.
- Guest experience (same order on every template; a section is hidden when it is empty):
  1. A wax-sealed envelope on handmade paper. With `?to=Name` it says "Dear <Name>,". Tapping "Break the seal" cracks the seal, opens the flap, slides the card out (about 4.5 s, with falling petals) and starts the music.
  2. Hero: the invocation, the greeting line, "Dear <guest>," (if ?to=), the blessing line, the couple's names, "invite you to…", the date, time and venue of the main function.
  3. Invitation card: the invocation and greeting (if switched on), the couple's names, the English invitation and the second-language invitation side by side (when the creator typed one), the scripture verse, "Your presence is our blessing". There is a couple portrait if the creator chose one.
  4. Families: two place cards (bride's side, groom's side) with family names, notes, optional photos and a "With the blessings of…" line.
  5. Date card plus a flip countdown to the main function.
  6. Our story: a photo album timeline with up to 8 chapters.
  7. Functions: one stationery card per function, with an illustration and icon matched to the function's name, date, time, venue, dress code with a colour swatch, a note and a Directions button. On phones the cards are a swipeable row.
  8. Venue card for the main function: address, Directions, a "show map" button that loads an embedded Google Map only when tapped, and a "Getting there" note.
  9. Pre-wedding film: an embedded YouTube video.
  10. Photo gallery (masonry).
  11. "For our guests": the "Good to know" notes, contact persons (tap-to-call and WhatsApp buttons), shagun by UPI (a upi://pay link plus a copyable UPI ID, off unless the creator adds an ID), and a "Watch live" livestream link. That link opens from 30 minutes before the main function until 2 hours after it ends.
  12. RSVP: per function. The guest picks Yes / No / Not sure and sets party size. They tick which functions they will attend, can give a meal preference (veg / non-veg / Jain, can be switched off) and add a note. There is a "Kindly reply by" date. A ?to= name is pre-filled.
  13. Blessings wall (Muslim: "Duas" wall). It can be switched off.
  14. Finale: the hero scene again, a wax seal pressed in with the faith's symbol word, the closing line, the names and the hashtag.
- Language toggle: every template except Christian has a two-button pill at the top-left: EN / <native script>. When the guest switches, ALL the fixed headings and labels change to the native script. That includes section names, "Break the seal", the RSVP and blessings questions, the countdown units, the month and weekday names in dates, and "Directions". These are hand-written translation strings in the code. They are not live machine translation. Creator-typed text is NOT translated and stays exactly as typed in BOTH modes: names, function titles, venues, dress codes, notes, story, contacts. The English invitation stays visible in both modes. The second-language invitation is a separate optional box the creator types themself. The creator can tick "Open the invitation in <language> (guests can switch)" so the page opens in the native script first.
- AI writer: "Write it for me / Describe your wedding". It fills names, families, functions with dress codes, the invitation, story and a contact. Chips include "Add <language>". The code comment says it writes the second-language invitation too. The AI output itself is generated on the server and is not visible in this repo, so do not promise a perfect native-script translation.
- Invocation: on by default. The creator can turn it off with one switch. Default scripture verse: the creator can replace it with their own verse and reference. A custom verse shows only as typed, with no native-script version.
- Music: Off / the built-in soft melody / any YouTube link (with a start time) or one of the template's suggested songs. YouTube plays as sound only. There is NO MP3 upload.
- Themes: 3 light palettes only: Blush Pink, Champagne (default), Powder Blue. The dark themes are not offered. On top of these sits each faith's own art and palette.
- Per-guest links: YES. After publishing, the studio's "Guests & sharing" step makes a personal link for each family (`?to=Name`). It has "Copy link" and "Send on WhatsApp" buttons. A shared/forwarded link drops ?to=. There is no uploaded guest list and no bulk link generation: links are made one name at a time.
- RSVP delivery: each reply is saved. The owner is emailed (as a digest during bursts). The studio has a "Guest replies & blessings" dashboard: total tiles, headcount per function, a searchable list, CSV export, and hide/show moderation of blessings. Guests can change their own reply from the same device.
- Password: YES (optional, set in "More details"). Edit after publishing: YES.
- NOT in code: guest voice notes or creator voice recording, video upload (YouTube embed only), MP3 upload, a downloadable PDF/PNG/print-ready card, add-to-calendar (.ics) on these pages (the kit has ics helpers but the faith engine does not use them), WhatsApp RSVP. The only download is the owner's RSVP CSV.

## Shared rules: Christian wedding pair: /christian-wedding + /christian-wedding-2
- Both are standalone templates, NOT on the _valentine day engine. They borrow the _wedding kit (RSVPBlock, RsvpDashboard, Countdown, masonry gallery, .ics) and the _valentine MusicPicker / DayMusic player.
- Both save into the same server collection (christian_wedding_pages). /christian-wedding-2 adds its own extra fields on top. Both editions post blessings to the same wall endpoint (/christian-wedding-pages/share/:id/blessings).
- Publishing on both goes through the site's shared publish gate (sign-in). Never write anything about price.
- RSVP (shared _wedding RSVPBlock): guests need no login. When there is more than one function, RSVP is per function. The creator sets a "reply by" date, a max of 1–10 guests per reply, and an optional veg/non-veg meal question. Each reply is stored on the server and the couple is emailed (a digest when many replies arrive at once). A guest can change their reply later from the same device. After publishing, the editor shows a guest list (RsvpDashboard) with total and per-function headcount tiles, search and filter, CSV export, and hide/show for blessings.
- Blessings wall: a guest types a name and message and/or adds a voice note. The voice note is recorded in the browser or picked as an audio file (max 8 MB). It appears on the wall straight away. The client code has no approval step before a blessing goes up. The couple can only hide a blessing afterwards, from the dashboard.
- Music: there is no MP3 upload for creators. They choose Off, a soft built-in melody, a curated YouTube list, or paste any YouTube link (with a start time). YouTube plays as sound only. If a video won't embed, the player falls back to the melody.
- Personal guest links: after publishing, the creator types a guest name and gets a ?to=Name link (Copy or WhatsApp). The guest is greeted as "Dear <Name>" and their name is pre-filled in the RSVP. Names are trimmed to 40 characters. The editor does not upload or store a guest list. Links are made one at a time.
- Second language: the creator can pick Malayalam, Tamil or Hindi. They then type (or the AI drafts) ONE extra invitation paragraph and an optional verse in that script. The rest of the page (headings, buttons, RSVP) stays English. There is no language toggle for guests.
- Bible verse: the creator picks from 8 preset verses or edits the text and reference. Verses are chosen, not AI-generated.
- AI writer: "Let AI write it" asks about 8 wedding questions: names, date/time, church, functions, families, how they met, tone + second language, and a contact person. It fills the form and shows a review screen. The creator can skip it with "I'll fill it myself". There is NO "upload a photo of your printed card" scan in the current code. data/guide-registry.ts still says there is one, but that text is out of date.
- Guest extras: livestream button (opens 30 min before the ceremony, hides 3 h after). Up to 4 contacts, each with Call and WhatsApp buttons. "Good to know" notes, a "getting there / stay" text, a YouTube film, and an optional UPI gift (shagun) button. The UPI payment goes straight to the couple's UPI ID. The site never handles the money.
- Downloads: a 1080×1350 PNG invite card (names, date, church, QR code to the page), drawn on the guest's phone; .ics calendar files (Save the date / save all dates); a QR code shown on screen. No PDF. Nothing print-ready.
- Password: optional page password. Guests type it once at a gate, and the RSVP then sends it along.
- The guide-registry entry for christian-wedding-2 still says it has the "same content as the rail edition, in one page". That is out of date: on main it is a different design (garden windows, cherry blossom).

## Shared rules: /shaadi-card and /reception: own editors + the shared `_wedding` kit
- Each has its own editor hook and step form (8 steps), not the `_valentine` registry. Both use the `_wedding` kit for RSVP (`RSVPBlock`), the owner's guest list (`RsvpDashboard`), the masonry photo album and calendar (.ics) files.
- RSVP (in the `RSVPBlock` code): guests need no login. They choose yes / maybe / no, a guest count (the creator sets the cap, 1–10) and which functions they will attend (shown when there is more than one function). The creator can also ask for a meal choice (veg / non-veg / Jain). Guests can add an optional phone number and a note. Each reply is stored on the server and the couple gets an email (a digest when many replies come at once). The same device can "Change my response". In the editor, after publishing, the couple gets a dashboard: totals, headcount per function, a searchable list, CSV export, and a blessings tab with hide/show **when the server turns that tab on**. Replies do not come by WhatsApp. RSVP does give a headcount.
- Per-guest links: YES. After publishing, the editor's "personal link" box adds `?to=<Name>` (up to 40 characters) to the link. The opening screen greets that guest by name ("Dear Sharma family") and fills their name into the RSVP form. There is NO uploaded guest list and no bulk sending. The couple makes links one at a time and copies each one or sends it on WhatsApp.
- Language: an EN / हिं toggle on the page switches every built-in heading and button between English and Hindi (Devanagari). The invitation text is typed by the creator: one English box plus an optional Hindi box. Any other wording (names, venues, notes) shows exactly as the creator typed it. The creator picks which language the page opens in. NO Tamil, Telugu, Bengali, Marathi or other scripts or translations.
- AI writer: YES. "Let AI write it" asks a few questions, one per screen (names, date, venue, functions, families, how you met, tone and language, who to call). It then fills the form, and every field can be checked and edited before use. It can also "read my printed card": it fills the form from a photo of a printed card. The answers carry over to the next wedding template in the same browser tab.
- Extras in both: shagun by UPI (off until the creator adds a UPI id; guests see a "Pay by UPI" button, and the site never handles the money). Up to 4 contacts, each with Call and WhatsApp buttons. Travel notes, and "good to know" notes (up to 6). A livestream link: "Watch live" switches on 30 minutes before the main function. A YouTube film the guest taps to play. A wedding hashtag. A closing line.
- Sharing (guest side): a WhatsApp button, the phone's own share sheet, copy link, a QR code, "Save the date" (.ics calendar file), and a downloadable **1080×1350 PNG invitation card** made on the phone. NO PDF. No print-ready file.
- Music starts only on the guest's first tap, and there is always a mute button. Songs are YouTube audio or the template's own MP3 track. Creators CANNOT upload an MP3.
- Publishing needs the creator to sign in and passes the site's publish gate. Say nothing about price.

---

## /wedding-invitation — Wedding Invitation — Elegant Invite with RSVP
- Tier: Classic (the entry wedding tier; code calls it "Classic · the Gulabi Jharokha"). Audience: Indian couples, mainly Hindu/North Indian styling (Rajasthani jharokha, lake palace, optional Shri Ganesh). English or Hindi (EN/हिंदी toggle). Social title: "💌 You're invited: a wedding invitation, sealed with love".
- Recipient experience:
  1. A carved Rajasthani jharokha window at pink dawn, showing the couple's names and the date ("Dear <name>" if the link has `?to=`). If Shri Ganesh is on, the window shows the Ganesh line; if off, it shows "॥ शुभ विवाह ॥".
  2. Tap: a santoor sound, the latticed shutters swing open in 3D, rose light and petals pour in, the names float up and the music starts.
  3. Rose-garden hero: the names in rose-gold script, a date strip, an RSVP button, and a floral gazebo with the illustrated couple (or the couple's portrait photo).
  4. The invitation on ivory paper: English and Hindi side by side (Hindi page shows the Hindi text alone), with optional Shri Ganesh.
  5. Both families, plus a "with the blessings of" line.
  6. The date with a flip countdown.
  7. Our story (up to 3 chapters, each with an optional photo).
  8. Functions: one card per function with an illustrated couple dressed for it, time, venue, dress code with a colour swatch, note and a "Directions" (Google Maps) button. Swipe carousel on phones.
  9. The main venue card with a tap-to-load map.
  10. Pre-wedding film (if added), then the photo gallery.
  11. For our guests: good to know (up to 3), getting there, who to call (up to 3, call/WhatsApp), livestream, shagun.
  12. RSVP per function (if RSVP is on), then the blessings wall (if on).
  13. Finale: the jharokha closes at dusk, with a replay.
- Creator can add/customise: bride and groom names, whose name comes first, the big day (date), muhurat/start time, a muhurat line, hashtag, bride's family and groom's family names with a note each, "with the blessings of", the couple's portrait (picked from the photos), up to 5 functions (name, date, start/end time, venue, address, Google Maps link, dress code, dress colour, note), photos, English invitation, Hindi invitation, Shri Ganesh on/off, which language it opens in, story chapters, good-to-know items, getting there, contacts, UPI ID + name, livestream link, pre-wedding film link, music, RSVP on/off, reply-by date, guests per reply, meal question on/off, blessings wall on/off, closing line, password, personal links.
  - Letter: YES (English invitation up to 900 characters, plus a Hindi invitation up to 700)
  - Music/song: YES (built-in melody, or YouTube: 12 suggestions incl. Mehndi Laga Ke Rakhna, Din Shagna Da, Kesariya, a shehnai, Canon in D, Perfect; or paste any YouTube link; MP3 upload NO)
  - Voice recording: NO
  - Video: YES (pre-wedding film as a YouTube link)
  - Photos: YES (max 12, shared by the portrait, story chapters and gallery)
  - Countdown/date: YES (flip countdown)
  - Password/lock: YES
  - Themes/colours: NO (one fixed Gulabi palette: blush, rose gold, ivory)
  - RSVP: YES (can be turned off; per function when there is more than one function; replies by email + dashboard + CSV)
  - Multiple functions/events: YES (max 5; quick-add presets: Roka, Engagement, Haldi, Mehendi, Sangeet, Baraat, Wedding (Pheras), Cocktail, Reception, each with a default dress code and colour)
  - Map/venue link: YES (Google Maps link per function; venue card with an embedded map)
  - Download/PNG/PDF: NO
- Notes: The config description says "a wax-seal envelope opens"; the code opens a **jharokha window**, not an envelope. Blessings wall, meal question and Shri Ganesh are OFF by default (the demo turns them on). Personal links: the studio's "Send personal invites" box takes a list of guest names (one per line) and gives each a WhatsApp/copy link; that list is not saved. No guest-list upload, no Add-to-calendar, no theme picker, no print file.

---

## /wedding-invitation-premium — Wedding Invitation ✦ Premium — Every Function, One Link
- Tier: Premium (middle wedding tier; code: "Wedding Invitation ✦ Premium — The Lake Terrace"). Audience: Indian couples; the blessing ornament can be Ganesha, Lotus, Rings or None, and the default wedding note turns neutral (no pheras) when Ganesha is not chosen, so it can suit non-Hindu couples too. English, with an optional Hindi version (EN/हिंदी toggle can be switched off for an English-only page). Social title: "💍 A wedding website with every function, the story and an RSVP".
- Recipient experience:
  1. Tall gold French doors with etched glass over a watercolour lake ("Dear <name>" with `?to=`; Shri Ganesh line when the Ganesha motif is chosen).
  2. Tap: a glass chime, a light sweep, the doors swing in, sunlight spills through and the music starts.
  3. Terrace hero: flamingos, the couple's names in rose script, the cover photo between a pink gazebo and a peacock.
  4. The invitation in English + Hindi under a cherry-blossom branch.
  5. Families and "with the blessings of".
  6. The date and a flip countdown under hanging lanterns.
  7. Our story (up to 5 moments with photos).
  8. Functions: cards with an illustrated couple per function, time, venue, dress code, note, Directions.
  9. The main venue by the fountain (with "getting there" note).
  10. Livestream (if added), pre-wedding film (if added), photo gallery.
  11. Good to know (up to 3) + family contacts (up to 4).
  12. RSVP per function (always shown), blessings wall (if on), shagun (if a UPI ID is added).
  13. Finale: the terrace at evening.
- Creator can add/customise: bride and groom names, whose name comes first, blessing ornament (Ganesha / Lotus / Rings / None), Hindi version on/off, opening language, wedding date and time, city, hashtag, bride's family and groom's family with a note each, "with the blessings of", muhurat, up to 5 functions (at least 1; name, date, start/end, venue, address, Google Maps link, dress code, dress colour, note), up to 5 story moments, up to 3 good-to-know notes, cover photo (drag/zoom crop) + gallery, English and Hindi invitation, getting there, pre-wedding film, up to 4 contacts, UPI ID + name, livestream link, music, reply-by date, guests per reply, meal question, blessings wall on/off, closing line, password, personal link.
  - Letter: YES (English invitation + Hindi invitation up to 700)
  - Music/song: YES (built-in melody or YouTube: 12 suggestions, default Din Shagna Da, or paste any YouTube link; MP3 upload NO)
  - Voice recording: NO
  - Video: YES (pre-wedding film, YouTube link)
  - Photos: YES (max 20; photo 1 is the cover, story moments point into the same pool)
  - Countdown/date: YES (flip)
  - Password/lock: YES
  - Themes/colours: NO (one fixed Lake Terrace palette: powder blue, ivory, champagne gold)
  - RSVP: YES (always on, per function; email + dashboard + CSV)
  - Multiple functions/events: YES (max 5; quick-add: Roka, Haldi, Mehendi, Sangeet, Baraat, Wedding, Cocktail, Reception; presets fill time, dress code, colour and a note; Engagement and Ceremony/Nikah/Church/Anand Karaj/Court presets also match by name)
  - Map/venue link: YES
  - Download/PNG/PDF: NO
- Notes: `studio/GuestsPanel.tsx` is **NOT a guest list or per-guest link tool**. It is only a floating "RSVPs · N coming" pill that opens the same RsvpDashboard, and **no template turns it on** (no day config sets `ownerPanel`), so guests never see it and couples use the dashboard in the studio/profile instead. Personal links here are one name at a time (type a family name → copy or "Send on WhatsApp"); they only appear after publishing. No guest-list upload, no per-guest tracking. Blessings wall is ON by default. No Add-to-calendar, no theme picker, no print file.

---

## /royal-wedding-invitation — Royal Wedding Invitation ✦ — The Palace Experience
- Tier: Royal, "the flagship wedding tier" (highest of the three). Audience: Indian couples wanting a palace/Mughal-Rajput look; Shri Ganesh opening on by default (can be turned off). English or Hindi (EN/हिंदी toggle). Social title: "👑 The palace gates are open: a royal wedding invitation".
- Recipient experience:
  1. An ivory sandstone gateway closed by two jaali screens under a brass toran, with an elephant on each side ("Dear <name>" with `?to=`).
  2. Tap: a brass bell, the toran sways, the screens slide apart, the elephants walk in and bow, petals fall, the shehnai starts, and the camera walks through the gate.
  3. The courtyard: pink chhatris, a peacock, gold lanterns, the couple.
  4. The invitation in English + Hindi on silk paper.
  5. The families in a pietra-dura border (each side can have a family photo), plus "with the blessings of".
  6. The farmaan (royal decree) with the date, a seal, and the flip countdown.
  7. Our story (up to 8 chapters).
  8. Functions: a centred carousel of palace-arch cards, each with an illustrated couple, date, time, venue, dress code, note and Directions.
  9. The palace venue, pre-wedding film (if added), gallery.
  10. For our guests: good to know (up to 6), getting there, who to call (up to 4, call/WhatsApp), livestream, shagun.
  11. RSVP per function (always shown), blessings wall (if on).
  12. Finale: the gateway closes on "Shubh Vivah".
- Creator can add/customise: bride and groom names, name order, opening language, English and Hindi invitation, bride's and groom's family names + notes, "with the blessings of", bride's family photo, groom's family photo, couple's portrait, muhurat, hashtag, up to 8 functions (at least 1; name, date, start/end, venue, address, Google Maps link, dress code, dress colour, note), up to 8 story chapters, up to 6 good-to-know items, getting there, up to 4 contacts, UPI ID + name, livestream link, pre-wedding film, reply-by date, guests per reply, meal question, blessings wall, Shri Ganesh on/off, music, closing line, password, personal links.
  - Letter: YES (English + Hindi invitation)
  - Music/song: YES (built-in melody or YouTube: 12 suggestions incl. a shehnai, Din Shagna Da, Kudmayi, Kesariya, A Thousand Years; or paste any YouTube link; MP3 upload NO)
  - Voice recording: NO
  - Video: YES (pre-wedding film, YouTube link)
  - Photos: YES (max 40, one pool shared by portrait, family photos, story and gallery)
  - Countdown/date: YES (flip, inside the farmaan)
  - Password/lock: YES
  - Themes/colours: NO (one fixed sandstone palette: ivory, antique gold, soft maroon)
  - RSVP: YES (always on, per function; email + dashboard + CSV)
  - Multiple functions/events: YES (max 8; quick-add: Roka, Engagement, Haldi, Mehendi, Sangeet, Baraat, Wedding (Pheras), Cocktail, Reception, with dress-code colours)
  - Map/venue link: YES
  - Download/PNG/PDF: NO
- Notes: Meal question, blessings wall and Shri Ganesh are ON by default. The description's "dress-code colours" are a colour swatch per function. The kit's "Save all dates" calendar option is NOT on the Royal guest page (no .ics button at all). Personal links: a list of names (one per line) → WhatsApp/copy link each, not saved. No guest-list upload, no theme picker, no print file.

---

## /palace-door-wedding-invitation — Palace Door Wedding Invitation ✦ — Doors That Open to Your Shaadi
(SEO title: "Palace Door Wedding Invitation — Doors Open to Every Function, with RSVP")
- Tier: wedding tier (Royal limits). Audience: Rajasthani/North-Indian Hindu shaadi (haveli, mandap, havan kund, pheras); English + Hindi toggle.
- Recipient experience:
  1. A closed, carved haveli door with the couple's monogram in a gold round frame, "Dear <name>" if the link has ?to=, and Shri Ganesh on the door. One tap: a knock, the two doors swing inward in 3D, light floods in, jhumkas sway, petals fall, the music starts.
  2. An ivory courtyard with a floral arch and lanterns. The couple sits in a gold frame: their portrait photo, or the illustrated couple in wedding red if no portrait is picked.
  3. The invitation: the English letter and the Hindi invitation.
  4. The families, with the "with the blessings of" line.
  5. The auspicious day on an unrolling scroll with a havan kund, the muhurat, and a split-flap countdown.
  6. Our story along a mauli thread.
  7. Every function as a card with its own illustrated couple, in a swipe carousel on phones.
  8. The venue card with an embedded map. Then the film, the gallery, and "for our guests" (good to know, getting there, who to call, livestream, shagun).
  9. RSVP, then the blessings wall.
  10. The door closes on "Shubh Vivah". A share bar follows: WhatsApp, copy link, download the invite card, and "Send a personal invite".
- Creator can add/customise: all the shared fields, plus an optional couple portrait (couplePhoto). Studio steps: The couple, Functions, Photos, Invitation, Our story, Guest info, Look & music, RSVP & send. Personal links: the creator pastes the published link plus a multi-line guest name list. Each name gets its own ?to= link with WhatsApp and Copy buttons.
  - Letter: YES (English 1500 + Hindi 700)
  - Music/song: YES (12 suggestions, default "Saajanji Ghar Aaye"; any YouTube link; soft melody; MP3 upload NO)
  - Voice recording: NO
  - Video: YES (YouTube pre-wedding film link only)
  - Photos: YES (max 40, shared pool)
  - Countdown/date: YES (flip countdown)
  - Password/lock: YES (optional)
  - Themes/colours: YES (Rose Haveli, Sandstone & Gold [default], Lake Palace Blue)
  - RSVP: YES (per function; email + dashboard with headcount and CSV)
  - Multiple functions/events: YES (max 8; presets Roka, Engagement, Haldi, Mehendi, Sangeet, Baraat, Wedding (Pheras), Cocktail, Reception)
  - Map/venue link: YES (Google Maps link per function; embedded map on the main venue)
  - Download/PNG/PDF: YES. Guests can download a 1080×1350 PNG invite card, drawn on their phone. It shows the names, date, time, venue, a list of functions with dates, and the link. It has NO QR code. On phones it opens the share sheet instead. No PDF.
- Notes: This is the ONLY one of these four whose guest page has a share bar and a downloadable card. Guests themselves can also make a personal ?to= link and send it on WhatsApp from the end of the page. The SEO copy claims an "add-to-calendar button" per function. There is NO calendar button in the code.

---
## /garden-wedding-invitation — Mughal Garden Wedding Invitation ✦ — Gazebos, Peacocks & Every Function
(SEO title: "Mughal Garden Wedding Invitation — Pastel Watercolour E-Invite with RSVP")
- Tier: wedding tier (Royal limits). Audience: North-Indian Hindu wedding in a pastel watercolour Mughal-garden look (gazebos, chhatris, peacock, lotus fountains). Note: "Mughal" here is a garden art style, not a Muslim nikah template. English + Hindi toggle.
- Recipient experience:
  1. The garden gate (peony trees, clouds, lanterns), with "Dear <name>" when the link has ?to=. Tapping a lotus seal opens it and starts the music.
  2. A parallax watercolour garden: clouds part over a pink gazebo, the illustrated couple appears in it, a peacock struts along the hedge, lanterns sway, petals drift, and the names appear in the sky.
  3. The invitation (English + Hindi) under a gold lattice crown.
  4. The two families between flowering trees, with their photos if added.
  5. The date beside a playing fountain, with a split-flap countdown.
  6. The story along a growing vine.
  7. The functions as garden cards with the couple dressed for each one. The main function card has "Watch live" if a livestream is set.
  8. The venue pavilion card with directions and getting there. Then the film, the album (masonry), and garden notes (good to know, family contacts, shagun).
  9. RSVP beside an arched garden window, then blessings.
  10. Finale: the garden again, the couple in the pavilion, the closing line and hashtag, and a quiet goodbye.
- Creator can add/customise: all the shared fields. There is NO couple-portrait field: the hero is always the illustrated couple. The studio has a single-name personal link box ("e.g. Sharma family") with Copy and "Send on WhatsApp".
  - Letter: YES (English 1500 + Hindi 700)
  - Music/song: YES (12 suggestions, default "Din Shagna Da"; any YouTube link; soft melody; MP3 upload NO)
  - Voice recording: NO
  - Video: YES (YouTube film link only)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES (optional)
  - Themes/colours: YES (Blush Pink [default], Champagne, Powder Blue)
  - RSVP: YES (per function; email + dashboard)
  - Multiple functions/events: YES (max 8; presets Roka, Tilak, Haldi, Mehendi, Sangeet, Baraat, Wedding (Pheras), Cocktail, Reception)
  - Map/venue link: YES
  - Download/PNG/PDF: NO on the live page. The code has a share bar, a 1080×1350 PNG card with QR, a QR dialog and .ics calendar files, but they are NEVER rendered: the ShareBar component is not used anywhere on the guest page.
- Notes: Do not promise "save the date to calendar", "download the card" or "QR code". All three exist in unused code only. The SEO copy claims a "calendar button" per function: not on the page. Guests share by forwarding the link themselves.

---
## /floral-wedding-invitation — Pampas & Peony Wedding Invitation ✦ — Boho Floral, Every Function
(SEO title: "Pampas & Peony Floral Wedding Invitation — Boho E-Invite with RSVP")
- Tier: wedding tier (Royal limits). Audience: boho/pastel North-Indian Hindu wedding (haldi, mehendi, sangeet, pheras) in a handmade-paper stationery look. English + Hindi toggle.
- Recipient experience:
  1. A wax-sealed envelope addressed "Dear <name>" (via ?to=). One tap cracks the seal, lifts the flap, unfolds the card and starts the music.
  2. Hero: the illustrated couple on a swing under a floral drape, pampas grass swaying, and gold line-art drawing itself beside their names.
  3. The invitation card: Shri Ganesh, the couple's portrait under a drape if added, and the English + Hindi text.
  4. The families' place cards, then a save-the-date card with a flip countdown.
  5. Our story, pressed in an album.
  6. The functions as illustrated stationery cards (couple dressed per function), swipeable on phones.
  7. The venue as a garden folly with directions and getting there. Then the film, the album (masonry), and "for our guests" (notes, who to call, shagun, livestream).
  8. RSVP, then blessings.
  9. The last page, sealed in wax, with the closing line and hashtag.
- Creator can add/customise: all the shared fields, plus an optional couple portrait. The studio has a single-name personal link box with Copy and "Send on WhatsApp".
  - Letter: YES (English 1500 + Hindi 700)
  - Music/song: YES (12 suggestions, default "Din Shagna Da"; any YouTube link; soft melody; MP3 upload NO)
  - Voice recording: NO
  - Video: YES (YouTube film link only)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES (optional)
  - Themes/colours: YES (Blush Pink, Champagne [default], Powder Blue)
  - RSVP: YES (per function; email + dashboard)
  - Multiple functions/events: YES (max 8; same presets as Garden)
  - Map/venue link: YES
  - Download/PNG/PDF: NO on the live page. The card code (PNG with QR) and a QR dialog exist, but the ShareBar component is never rendered.
- Notes: The template's own description says "a downloadable card", and a code comment says "share / card download / QR". Neither is on the live page. Its final-page wish "Every date on your calendar" is also not backed by any calendar code. "Resize photos" means masonry tile sizes, not image editing.

---
## /lotus-wedding-invitation — Lotus Temple Wedding Invitation ✦ — Lotus Pond, Gopuram & Brass Lamps
(SEO title: "Lotus Temple Wedding Invitation — South Indian E-Invite with Muhurtham & RSVP")
- Tier: wedding tier (Royal limits). Audience: themed as a South Indian temple wedding (gopuram, brass lamps, lotus pond, muhurtham, thaali in the demo), but the page text is English + Hindi ONLY. No Tamil, Telugu, Kannada or Malayalam script. The toggle is EN / हिं.
- Recipient experience:
  1. A still temple pond with "Shri Ganeshay Namah" and "Dear <name>" (via ?to=). One tap: the brass lamps light one by one, the lotus unfolds, the music starts.
  2. The courtyard hero: marigold garland, gold string lights, a sage arch badge with the date, and the illustrated couple before the gopuram.
  3. The invitation (English + Hindi) under joined hands.
  4. The two families (with photos if added), then the date badge and a flip countdown under brass lamps.
  5. Our story on a growing lotus stem.
  6. The functions as ivory date-plate cards with the couple dressed per function.
  7. The venue with the gopuram, then a separate livestream section, film, gallery, good to know and family contacts.
  8. RSVP, then blessings, then shagun.
  9. The lotus blooms again on "Shubh Vivah", with the closing line and hashtag.
- Creator can add/customise: all the shared fields. There is NO couple-portrait field. The studio's "Guests & more" step has a single-name personal link box with "Send on WhatsApp".
  - Letter: YES (English 1500 + Hindi 700)
  - Music/song: YES (12 suggestions, default Wedding Shehnai by Ustad Bismillah Khan; any YouTube link; soft melody; MP3 upload NO)
  - Voice recording: NO
  - Video: YES (YouTube film link only)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES (optional)
  - Themes/colours: YES (Lotus Pink, Temple Ivory [default], Pond Blue)
  - RSVP: YES (per function; email + dashboard)
  - Multiple functions/events: YES (max 8; same presets as Garden, all North-Indian names. There is no "Muhurtham" preset: the demo just types "Muhurtham (Wedding)" as a custom function name.)
  - Map/venue link: YES
  - Download/PNG/PDF: NO (no card code, no share bar, no QR)
- Notes: Do not call it a Tamil- or Telugu-language invitation. The functions' illustrated couples are the same North-Indian-style art. A function named "Muhurtham" does not match any illustration rule, so it gets a rotating picture. The guest page has no share button of its own. The final-page wish "A card for every function" means the on-page function cards, not downloads. The SEO copy claims an "add-to-calendar button": not in the code.

---

## /tamil-wedding-invitation — Tamil Kalyanam Wedding Invitation 🪔 — Tamil Wedding, Every Function
- Tier: wedding tier (same limits as Royal). Audience: Tamil Hindu families (Tamil Nadu and the diaspora). English + Tamil (தமிழ், Tamil script). SEO title: "Tamil Wedding Invitation — Kalyanam Invitation Card Online in Tamil with RSVP". The studio and the page call it "Tamil Kalyanam".
- Recipient experience:
  1. Wax-sealed envelope. Tapping "Break the seal" (Tamil: முத்திரையைத் திறவுங்கள்) opens it.
  2. Illustrated hero: the couple in wedding silks under a faint gold gopuram, a marigold toran and brass lamps. Behind the card: William Hodges's aquatint of the Great Pagoda at Tanjore. The Shri Ganesha image in gold, then "Sri Ganeshaya Namaha · Subha Muhurtham" (Tamil: ஸ்ரீ கணேசாய நமஹ · சுப முகூர்த்தம்), then "With the blessings of Lord Ganesha and our elders".
  3. Invitation card ("Thirumana Azhaippithazh" / திருமண அழைப்பிதழ்) with the English invitation and the optional Tamil text. Thirukkural 45 appears in Tamil script WITH its English rendering, in both modes.
  4. Families → date and countdown → story → functions → venue → film → gallery → guests → RSVP → blessings → finale sealed with "உ" (pillaiyar suzhi).
- Creator can add/customise: everything in SHARED NOTES. Tamil box labelled "தமிழில் (optional)". Quick-add functions: Nichayathartham, Panda Kaal Muhurtham, Sumangali Prarthanai, Naandi & Vratham, Mappillai Azhaippu, Reception, Kashi Yatra, Maalai Maatral & Oonjal, Muhurtham, Nalangu. Each comes with a dress-code suggestion. The main function is detected from names like Muhurtham / Thali / Kalyanam / Thirumanam, but NOT Panda Kaal Muhurtham.
  - Letter: YES (English invitation plus an optional Tamil invitation typed by the creator)
  - Music/song: YES. Suggestions: Mangala Vadyam (Nadaswaram & Thavil), Ketti Melam nadaswaram, Kalyaana Maalai, Nenjukkul Peidhidum, Munbe Vaa, Malargal Kaettaen, Ennodu Nee Irundhaal, Mental Manadhil. Any YouTube link also works. MP3 upload NO.
  - Voice recording: NO
  - Video: YES (YouTube pre-wedding film embed only)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES
  - Themes/colours: YES (Blush Pink, Champagne, Powder Blue, over temple-maroon and gold art)
  - RSVP: YES (per function; email plus owner dashboard/CSV)
  - Multiple functions/events: YES (max 8; the 10 presets above, or any name)
  - Map/venue link: YES (Google Maps link per function, plus an embedded map on tap)
  - Download/PNG/PDF: NO (owner RSVP CSV only)
- Notes: The invocation is a Ganesha IMAGE, not text. The studio switch is labelled "Pillaiyar suzhi (உ) and the Ganesha line"; the உ itself is the finale's wax-seal word. Tamil headings appear only after toggling to த (or if the creator sets the page to open in Tamil). Function names stay as typed, usually romanised English.

---

## /telugu-wedding-invitation — Telugu Pelli Wedding Invitation 🌺 — Telugu Wedding, Every Function
- Tier: wedding tier. Audience: Telugu Hindu families (Andhra Pradesh and Telangana). English + Telugu (తెలుగు, Telugu script). SEO title: "Telugu Wedding Invitation — Pelli Invitation Card Online in Telugu with RSVP". Name in the studio: "Telugu Pelli".
- Recipient experience:
  1. Envelope, then "Break the seal" (ముద్ర తెరవండి).
  2. Illustrated hero: the couple under a faint pink arch with a toran and lamps, over a Golconda Kalamkari (c. 1640). The Shri Ganesha image, then "Srirastu · Subhamastu · Avighnamastu" (శ్రీరస్తు · శుభమస్తు · అవిఘ్నమస్తు), then "By the grace of Sri Venkateswara and the blessings of our elders".
  3. Invitation card titled "The Shubhalekha" (శుభలేఖ). Verse: the Mangalya Dharana mantra "మాంగల్యం తంతునానేన…" in Telugu script, with its English meaning.
  4. Same sections as SHARED NOTES. The finale seal is "శ్రీ".
- Creator can add/customise: as SHARED NOTES. Telugu box labelled "తెలుగులో (optional)". Quick-add functions: Nischitartham, Pellikuthuru & Pellikoduku, Mehendi & Sangeet, Snathakam & Kasi Yatra, Edurukolu, Kalyanam, Appagintalu, Reception, Satyanarayana Vratham. The main function is detected from Kalyanam / Subha Muhurtham / Jeelakarra / Vivah, not Pellikuthuru.
  - Letter: YES (English plus optional Telugu typed by the creator)
  - Music/song: YES. Suggestions: Srirastu Subhamastu, Mangala Vadyam, Seetha Kalyana Vaibhogame, Kalyana Vaibhogame, Kalyanam Vaibhogam, Vachindamma, Inkem Inkem Inkem Kaavaale, Samajavaragamana. Any YouTube link also works. MP3 upload NO.
  - Voice recording: NO
  - Video: YES (YouTube embed)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES
  - Themes/colours: YES (Blush Pink, Champagne, Powder Blue, over kumkum-red and turmeric-gold art)
  - RSVP: YES (per function; email plus dashboard/CSV)
  - Multiple functions/events: YES (max 8; the 9 presets above)
  - Map/venue link: YES
  - Download/PNG/PDF: NO
- Notes: The marketing description names "Jeelakarra Bellam muhurtham and the Talambralu", but neither is a quick-add preset. Creators type them as the Kalyanam or as a custom function. The studio switch is labelled "Sri and Srirastu Subhamastu on the invitation".

---

## /kannada-wedding-invitation — Kannada Maduve Wedding Invitation 🌸 — Kannada Wedding, Every Function
- Tier: wedding tier. Audience: Kannada Hindu families (Karnataka). English + Kannada (ಕನ್ನಡ, Kannada script). SEO title: "Kannada Wedding Invitation — Maduve Invitation Card Online in Kannada with RSVP".
- Recipient experience:
  1. Envelope, then "Break the seal" (ಮುದ್ರೆ ತೆರೆಯಿರಿ).
  2. Illustrated hero: the couple with the Mysore Palace faint behind them, a toran and lamps, over the Colebrooke view of Seringapatam across the Kaveri (1805). The Shri Ganesha image, then "Shri Ganeshaya Namah · Shubhamastu" (ಶ್ರೀ ಗಣೇಶಾಯ ನಮಃ · ಶುಭಮಸ್ತು), then "With the grace of our kuladevata and the blessings of our elders".
  3. Invitation card (ಆಮಂತ್ರಣ ಪತ್ರಿಕೆ in Kannada mode). Verse: the Mangalya Dharane mantra in Kannada script, with its English meaning.
  4. Same sections. The finale seal is "ಶ್ರೀ".
- Creator can add/customise: as SHARED NOTES. Kannada box labelled "ಕನ್ನಡದಲ್ಲಿ (optional)". Quick-add functions: Nishchitartha, Chappara Pooje, Arishina Shastra, Devara Samaradhane & Naandi, Madarangi, Varapooje & Aarathakshate, Kashi Yatre, Dhare Muhurtha, Okuli, Griha Pravesha. Main function: Dhare / Muhurtha / Maduve.
  - Letter: YES (English plus optional Kannada)
  - Music/song: YES. Suggestions: Thaali Kattuva Shubha Vele, Mangala Vadyam, Kannoonjal, Madarangi, Ninnindale, Anisuthide, Ondu Malebillu, Belageddu. Any YouTube link also works. MP3 upload NO.
  - Voice recording: NO
  - Video: YES (YouTube embed)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES
  - Themes/colours: YES (Blush Pink, Champagne, Powder Blue, over Mysore-silk magenta and gold art)
  - RSVP: YES (per function; email plus dashboard/CSV)
  - Multiple functions/events: YES (max 8; the 10 presets above)
  - Map/venue link: YES
  - Download/PNG/PDF: NO
- Notes: The studio switch is labelled "Shri Ganesha and the kalasha on the invitation", but the image drawn is the Ganesha artwork. In English mode the invitation heading is just "The invitation".

---

## /malayalam-wedding-invitation — Kerala Kalyanam Wedding Invitation 🪷 — Malayalam Wedding, Every Function
- Tier: wedding tier. Audience: Kerala HINDU families (the description says "Kerala Hindu wedding"; Guruvayurappan wording). English + Malayalam (മലയാളം, Malayalam script). SEO title: "Kerala Wedding Invitation — Malayalam Kalyanam Invitation Card Online with RSVP".
- Recipient experience:
  1. Envelope, then "Break the seal" (മുദ്ര തുറക്കൂ).
  2. Illustrated hero: the couple under a gold arch with a toran and lamps, over Marianne North's Beypore estuary, Malabar (c. 1878). The invocation is a NILAVILAKKU (brass lamp) image, NOT Ganesha. Then "Shubha Muhurtham · Sree Guruvayurappan Thuna" (ശുഭമുഹൂർത്തം · ശ്രീ ഗുരുവായൂരപ്പൻ തുണ), then "With the blessings of Sree Guruvayurappan", then "invite you to their Thalikettu".
  3. Invitation card (ക്ഷണക്കത്ത് in Malayalam mode). Verse: the Mangalya Dharana mantra in Malayalam script, with English.
  4. Same sections. The finale seal is "ശ്രീ".
- Creator can add/customise: as SHARED NOTES. Malayalam box labelled "മലയാളത്തിൽ (optional)". Quick-add functions: Vivaha Nischayam, Mehendi (Mylanchi), Haldi, Ayaniyoonu, Dakshina & Varavelpu, Thalikettu, Kalyana Sadya, Grihapravesham, Reception. Main function: Thali / Muhurtham / Vivaham.
  - Letter: YES (English plus optional Malayalam)
  - Music/song: YES. Suggestions: Maangalyam, Mangala Vadyam, Pottu Thotta Pournami, Kalyaanakacheri, Melle Melle Mukhapadam, Darshana, Thiruvaavaniraavu, Panchavadyam. Any YouTube link also works. MP3 upload NO.
  - Voice recording: NO
  - Video: YES (YouTube embed)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES
  - Themes/colours: YES (Blush Pink, Champagne, Powder Blue, over kasavu ivory and gold art)
  - RSVP: YES (per function; email plus dashboard/CSV)
  - Multiple functions/events: YES (max 8; the 9 presets above)
  - Map/venue link: YES
  - Download/PNG/PDF: NO
- Notes: This template is not for Kerala Christian or Muslim weddings; those go to /christian-wedding-invitation and /muslim-wedding-invitation. The studio switch is labelled "Sree and the Guruvayurappan blessing on the invitation".

---

## /marathi-wedding-invitation — Shubh Vivah Marathi Wedding Invitation 🦚 — Marathi Wedding, Every Function
- Tier: wedding tier. Audience: Marathi Hindu families (Maharashtra). English + Marathi in DEVANAGARI script (मराठी). SEO title: "Marathi Wedding Invitation — Shubh Vivah Lagna Patrika Online in Marathi with RSVP". Name in the studio: "Shubh Vivah".
- Recipient experience:
  1. Envelope, then "Break the seal" (मोहोर उघडा).
  2. Illustrated hero: the couple under a green arch with a toran and lamps, over Raja Ravi Varma's Maharashtrian lady on a Paithani-magenta ground. The Shri Ganesha image, then "Shri Ganeshaya Namah · Shubhamangal Saavdhaan" (॥ श्री गणेशाय नमः ॥ शुभमंगल सावधान), then "By the grace of Shri Ganesha and the blessings of our elders".
  3. Invitation card (निमंत्रण पत्रिका in Marathi mode). The sign-off in Marathi mode is "आपली उपस्थिती प्रार्थनीय". Verse: the full Mangalashtak Ashtavinayak vandana ("स्वस्ति श्री गणनायकं…") ending "॥ शुभमंगल सावधान ॥", in Devanagari WITH a long English rendering.
  4. Same sections. The finale seal is "श्री".
- Creator can add/customise: as SHARED NOTES. Marathi box labelled "मराठीत (optional)". Quick-add functions: Sakhar Puda, Kelvan, Halad, Mehendi, Seemant Pujan & Sangeet, Gaurihar Puja, Shubh Vivah, Varat & Paathavani, Grihapravesh & Laxmi Pujan, Reception. Main function: Shubh Vivah / Vivah / Lagna / Mangalashtak.
  - Letter: YES (English plus optional Marathi)
  - Music/song: YES. Suggestions: Navrai Majhi, Mangalashtaka (Shankar Mahadevan), Navri Ni Navryachi Swaari, Sar Sukhachi Shravani, Saaj Sonyacha, Halad Lagali, Lagnalu, Zingaat. Any YouTube link also works. MP3 upload NO.
  - Voice recording: NO
  - Video: YES (YouTube embed)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES
  - Themes/colours: YES (Blush Pink, Champagne, Powder Blue, over Paithani magenta and gold art)
  - RSVP: YES (per function; email plus dashboard/CSV)
  - Multiple functions/events: YES (max 8; the 10 presets above)
  - Map/venue link: YES
  - Download/PNG/PDF: NO ("lagna patrika" here is an online page, not a printable patrika)
- Notes: It sits on the "South" art set (same toran, lamps and couple illustration) even though it is Marathi. There is no Hindi option; the second language is Marathi only. The studio switch is labelled "Shri Ganeshaya Namah on the invitation".

---

## /muslim-wedding-invitation — Nikah Wedding Invitation ☪ — Muslim Wedding, Every Function
- Tier: wedding tier. Audience: Muslim families across India. English + URDU (Nastaliq, right-to-left; toggle label "اُردو"). There is no Arabic-language mode and no Hindi mode. SEO title: "Nikah Invitation — Muslim Wedding Card Online in English & Urdu with RSVP". Name in the studio: "Nikah".
- Recipient experience:
  1. Envelope with lanterns, crescents and stars hanging above. "Break the seal" (مہر توڑیں).
  2. Hero: a sage-and-gold Mughal arch (jaali, gold vines, two lanterns whose flames glow). The BISMILLAH in gold calligraphy (an image), the names, and the couple seated either side of a floral partition at its foot. There is NO greeting line under the Bismillah. Then "With the blessings of Allah" (Urdu: اللہ تعالیٰ کے فضل و کرم سے), then "request the honour of your presence at their Nikah".
  3. Invitation card (دعوت نامہ in Urdu mode). Verse: Qur'an, Surah Ar-Rum 30:21, shown as an URDU TRANSLATION (not the Arabic text). In English mode the Urdu line AND the English line both show. In Urdu mode only the Urdu line shows. The sign-off is "Your presence and duas will be our honour".
  4. Same sections, but the blessings wall is a "Duas" wall: "Your dua", "Send dua", "JazakAllah — your dua is on the wall." The finale seal is "نکاح".
- Creator can add/customise: as SHARED NOTES. Urdu box labelled "اردو میں (optional)", typed right-to-left. Quick-add functions: Mangni, Manjha & Ubtan, Mehndi, Dholki, Nikah, Rukhsati, Walima. Main function: Nikah. Function icons also match Baraat, Milad, Quran Khatam, Qawwali and Mayun if the creator types them.
  - Letter: YES (English plus optional Urdu)
  - Music/song: YES. Suggestions: Kun Faya Kun, Tajdar-e-Haram, Kabira (Encore), Ranjha, Kesariya, Canon in D, A Thousand Years, Perfect. Any YouTube link also works. The studio note suggests switching music off for the Nikah. MP3 upload NO.
  - Voice recording: NO
  - Video: YES (YouTube embed)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES
  - Themes/colours: YES (Blush Pink, Champagne, Powder Blue, over ivory, sage and gold art)
  - RSVP: YES (per function; email plus dashboard/CSV)
  - Multiple functions/events: YES (max 8; the 7 presets above)
  - Map/venue link: YES
  - Download/PNG/PDF: NO
- Notes: Do not claim Arabic Qur'an text, Arabic-language mode or Islamic-date (Hijri) display; none is in the code. The music is optional and can be turned off. The Bismillah can be switched off ("The Bismillah on the invitation").

---

## /sikh-wedding-invitation — Anand Karaj Wedding Invitation ☬ — Sikh Wedding, Every Function
- Tier: wedding tier. Audience: Sikh families (Punjab and the diaspora). English + PUNJABI in GURMUKHI script (toggle "ਪੰ"). SEO title: "Sikh Wedding Invitation — Anand Karaj Invitation Card Online with RSVP". Name in the studio: "Anand Karaj".
- Recipient experience:
  1. Envelope (the Golden Temple at the foot). "Break the seal" (ਮੋਹਰ ਤੋੜੋ).
  2. Hero: Harmandir Sahib across the Sarovar (Edwin Lord Weeks painting) with an ivory card under an ogee arch edged with a phulkari band. IK ONKAR "ੴ" is rendered as a real Gurmukhi text glyph in gold foil, then the Fateh "Waheguru Ji Ka Khalsa · Waheguru Ji Ki Fateh" (ਵਾਹਿਗੁਰੂ ਜੀ ਕਾ ਖ਼ਾਲਸਾ · ਵਾਹਿਗੁਰੂ ਜੀ ਕੀ ਫ਼ਤਹਿ), then "With the blessings of Waheguru", then "invite you to their Anand Karaj".
  3. Invitation card (ਸੱਦਾ ਪੱਤਰ in Punjabi mode). Verse: Gurbani, Sri Guru Granth Sahib Ji Ang 788, "ਏਕ ਜੋਤਿ ਦੁਇ ਮੂਰਤੀ ਧਨ ਪਿਰੁ ਕਹੀਐ ਸੋਇ ॥". It always shows in Gurmukhi with the English meaning, in both modes.
  4. Same sections. The finale seal is "ੴ".
- Creator can add/customise: as SHARED NOTES. Punjabi box labelled "ਪੰਜਾਬੀ ਵਿੱਚ (optional)". Quick-add functions: Roka & Kurmai, Sri Akhand Path Sahib, Maiyan, Mehndi, Jaggo, Chooda & Kalire, Anand Karaj, Doli, Reception. Main function: Anand Karaj / Laavan.
  - Letter: YES (English plus optional Punjabi)
  - Music/song: YES. Suggestions: Din Shagna Da, Ranjha, Kudmayi, Kabira (Encore), Gallan Goodiyaan, Kesariya, Canon in D, Perfect. Any YouTube link (e.g. a Laavan kirtan) also works. MP3 upload NO.
  - Voice recording: NO
  - Video: YES (YouTube embed)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES
  - Themes/colours: YES (Blush Pink, Champagne, Powder Blue, over ivory, gold and phulkari-red art)
  - RSVP: YES (per function; email plus dashboard/CSV)
  - Multiple functions/events: YES (max 8; the 9 presets above)
  - Map/venue link: YES
  - Download/PNG/PDF: NO
- Notes: The studio switch is "Ik Onkar and the Fateh on the invitation". The Akhand Path preset's dress code is "Modest, heads covered", and the Anand Karaj preset's is "Traditional; heads covered".

---

## /christian-wedding-invitation — Holy Matrimony Wedding Invitation ✝ — Christian Church Wedding
- Tier: wedding tier. Audience: Christian church weddings in India (the demo is set in Fort Kochi; the Roce preset suits Kerala and Mangalorean Catholics). ENGLISH ONLY: no language toggle and no second-language box. SEO title: "Christian Wedding Invitation — Church Wedding & Holy Matrimony Invite Online with RSVP".
- Recipient experience:
  1. Envelope (white lilies at the foot). "Break the seal".
  2. Hero: Monet's "Church at Varengeville" at sunset, full screen. An ivory card under a pointed Gothic arch crowned with white lilies, edged with sage quatrefoils and pearls. A gold CROSS with rays (drawn as an SVG), no greeting line. Then "By the grace of God", then "request the honour of your presence at their Holy Matrimony".
  3. Invitation card with a Bible verse (default Mark 10:9, "Therefore what God has joined together, let no one separate."). The sign-off is "Your presence is the greatest gift".
  4. Same sections. Doves in the RSVP window. The finale seal is "✝".
- Creator can add/customise: as SHARED NOTES, minus the second language. Quick-add functions: Engagement, Roce, Bridal Shower, Rehearsal Dinner, Holy Matrimony, Reception. Main function: Holy Matrimony / Nuptial Mass / Church / Wedding. The AI chip "Add a Bible verse" replaces "Add <language>".
  - Letter: YES (English only)
  - Music/song: YES. Suggestions: Canon in D, A Thousand Years, Can't Help Falling in Love, All of Me, Perfect, Thinking Out Loud. Any YouTube link (a hymn or your choir) also works. MP3 upload NO.
  - Voice recording: NO
  - Video: YES (YouTube embed)
  - Photos: YES (max 40)
  - Countdown/date: YES
  - Password/lock: YES
  - Themes/colours: YES (Blush Pink, Champagne, Powder Blue, over ivory, sage and gold art)
  - RSVP: YES (per event; email plus dashboard/CSV)
  - Multiple functions/events: YES (max 8; the 6 presets above)
  - Map/venue link: YES
  - Download/PNG/PDF: NO
- Notes: Do not claim Malayalam, Konkani, Tamil or Hindi text; it is English only. The cross can be switched off ("The cross on the invitation"). The creator can replace the verse with any verse and reference they type.

---

## /christian-wedding — Christian Wedding Invitation ✦ — Church Doors That Open
- Tier: a standard template in the main grid. It is not in the premium or ✦ ultra-premium sets in data/template-registry.ts. The guide registry calls it "Christian Wedding". Audience: Christian (church) weddings. The demo is a Kerala Catholic wedding (St. Mary's, Ernakulam). The page is in English. One optional extra paragraph and verse can be added in Malayalam, Tamil or Hindi script, typed by the creator or drafted by the AI.
- What page.tsx renders on origin/main: the NEW `chapel/` set (ChapelExperience, ChapelEditor, AiSheet, via hooks/useChapelEditor). The published link (app/[id]/ChristianWeddingViewer.tsx) also renders chapel/ChapelExperience. The older `components/` folder and `hooks/useChristianWeddingEditor.ts` are leftovers. Only PublishingOverlay is still imported from there. Do NOT describe the old version's 5-tab rail, bottom nav or card scan.
- Recipient experience:
  1. Chapel doors screen: a limestone church portal with a stained-glass rose window, oak doors and a floral arch. It shows "Dear <Name>" if the link has ?to=, plus the couple's names. The guest taps it.
  2. A bell rings, the doors swing open inward in 3D, light floods out, doves fly, petals fall, the camera walks down the aisle, and music starts. (Reduced-motion setting: a simple fade.)
  3. Hero: the couple under a floral drape, the date, a flip countdown (shows "Just married" afterwards), and Save the date (.ics) + Share.
  4. The Bible verse under a small rose window.
  5. The invitation text, plus the optional second-language paragraph, with both families' parents and grandparents and a "with the blessings of" line.
  6. Bride and groom: photo, short description, tags.
  7. Order of service (up to 10 items).
  8. Our story (up to 6 chapters, each with a photo).
  9. Every function: date, time, venue, map, dress code with colour swatch, note, add to calendar.
  10. The church card (venue with map).
  11. Wedding film (YouTube; it loads only when tapped).
  12. Gallery (masonry, up to 40 photos).
  13. For our guests: good to know, getting there, who to call, livestream, UPI gift.
  14. RSVP, per function.
  15. Blessings wall (written and/or voice notes).
  16. Finale "What God has joined together" with WhatsApp, Share, Copy link, Save invite card (PNG), Show QR, Save all dates.
  A section menu sits in a top corner. A music button is on the page.
- Creator can add/customise: 8 editor steps that can be done in any order. Couple: bride and groom names, wedding day and time, church name and address, both families (parents and grandparents), "with the blessings of", couple photo with crop. Ceremony: up to 8 functions (quick picks: Betrothal, Bridal Shower, Rehearsal Dinner, Holy Matrimony, Nuptial Mass, Reception, Thanksgiving Brunch, or custom), each with name, date, time, venue, address, Google Maps link, dress code + colour swatch, note, icon; functions can be duplicated or reordered. Order of service: up to 10 rows, with presets (Processional … Recessional). Photos: up to 40, with size (normal/wide/tall/large), focus point, zoom, caption, reorder; compressed on the phone. Invitation: text, Bible verse (8 presets or custom), second language. Story: up to 6 chapters with photo. Guest info: up to 4 contacts, up to 6 "good to know" notes, getting there, livestream URL, UPI ID + name. Look & music: theme + song. RSVP & send: RSVP on/off, reply-by, max guests, meal question, YouTube film, hashtag, closing line, password, personal links, guest list.
  - Letter: YES (an invitation paragraph, not a separate love letter. There is also an optional second-language paragraph.)
  - Music/song: YES. The default track is the hymn "Be Thou My Vision". The creator can also pick Off, the soft melody, a curated YouTube list of 10 (Canon in D, A Thousand Years, Ave Maria, Can't Help Falling in Love, Perfect, All of Me, 10,000 Reasons, Make You Feel My Love, Thinking Out Loud, Hallelujah), or any YouTube link. MP3 upload: NO.
  - Voice recording: YES, by GUESTS on the blessings wall (record in the browser or pick an audio file of max 8 MB). The creator cannot record a voice message.
  - Video: YES (YouTube film link plus a livestream link; no video upload)
  - Photos: YES (gallery max 40, plus couple photo, bride and groom photos, and up to 6 story photos)
  - Countdown/date: YES (flip countdown to the main ceremony)
  - Password/lock: YES (optional, max 40 characters)
  - Themes/colours: YES (Ivory & Gold, Dusty Rose, Sage Garden; all light, no dark mode)
  - RSVP: YES (per function when there are 2 or more; email to the couple plus the in-editor guest list with headcounts and CSV)
  - Multiple functions/events: YES (max 8; presets: Betrothal, Bridal Shower, Rehearsal Dinner, Holy Matrimony, Nuptial Mass, Reception, Thanksgiving Brunch)
  - Map/venue link: YES (a Google Maps link per function, and a church venue card)
  - Download/PNG/PDF: YES (1080×1350 PNG invite card with QR; .ics calendar files). No PDF.
- Notes: Phone numbers are normalised to Indian +91 for Call/WhatsApp, though numbers from abroad with a + code also work. The ?to= greeting is removed from links the guest shares onward. The AI writes the text, but the date, time, church, parents and contact phone are always taken from what the creator typed. config.description's mention of "voice notes" means guest voice notes on the blessings wall.

---

## /christian-wedding-2 — Christian Wedding — Scroll Edition
- Tier: in data/template-registry.ts it is a "webpage" template (webpageConfigs), not premium or ✦. Internally it reuses the Christian Wedding editor. Audience: Christian (church) weddings. The demo is a Kerala church wedding. English page with an optional extra paragraph and verse in Hindi, Malayalam or Tamil script.
- Recipient experience:
  1. Opening: a blush wall with a white casement window and two stained-glass (Tiffany) sashes over a cherry-blossom garden. Shows "Dear <Name>" if ?to= is set, plus the couple's names. The button says "Opening your invitation…" until the art has loaded. The guest taps it.
  2. Wind chimes and birdsong play, the sashes swing outward, light rays and sakura petals appear, the camera pushes through the window, and music starts.
  3. Garden terrace hero: ivy, columns, lanterns, the couple framed under blossom, the date, save-the-date + WhatsApp.
  4. Bible verse.
  5. Invitation, plus the optional second language.
  6. The couple (bride and groom portraits, descriptions, tags), then the families.
  7. Flip countdown over a lake scene.
  8. Our story (up to 8 chapters).
  9. Order of service (up to 12).
  10. Every function: map, dress code, calendar (Google Calendar or .ics).
  11. The church, then the livestream button, then the film.
  12. Gallery (up to 40).
  13. Good to know + people to call.
  14. RSVP per function.
  15. Blessings wall (voice notes).
  16. Shagun (UPI), share bar (WhatsApp, Share, Copy, Download card, QR), closing seal.
  It is one continuous scroll.
- Creator can add/customise: 8 steps in any order (Couple, Celebrations, Photos, Words, Story, Guest info, Look & music, RSVP & send). Couple: bride and groom first names, whose name comes first, main date + start time, church, couple hero photo, bride and groom portraits (crop), descriptions, tags. Celebrations: up to 8 (quick add: Betrothal, Bridal Shower, Rehearsal Dinner, Holy Matrimony, Nuptial Mass, Reception, Farewell Brunch, or custom), each with name, date, start and END time, venue, address, Google Maps link, dress code + swatch/custom colour, note (400 characters). Photos: gallery up to 40. Words: invitation (1500 characters), verse (8 presets or custom text + reference), second language (invitation + verse), parents, grandparents, "with the blessings of", closing line, hashtag. Story: up to 8 chapters with photo. Order of service: up to 12 (5 presets). Guest info: contacts (up to 4), notes (up to 6), getting there & where to stay (1000 characters), livestream link, pre-wedding film (YouTube), UPI ID + account name. Look & music: palette + song, and "Watch the windows open" replay. RSVP & send: RSVP toggle, reply-by, max guests 1–10, meal preference, password, personal link maker, "Who's coming" dashboard.
  - Letter: YES (invitation text, not a separate letter)
  - Music/song: YES. Canon in D plays by default. The curated list has 7 (Canon in D, A Thousand Years, Perfect, Can't Help Falling in Love, All of Me, Hallelujah, Marry You), plus any YouTube link, the soft melody, or Off. There is no built-in hymn MP3 here (unlike /christian-wedding). MP3 upload: NO.
  - Voice recording: YES, by GUESTS on the blessings wall (mic recording or audio file upload). The creator does not record.
  - Video: YES (pre-wedding film YouTube link plus livestream link; no upload)
  - Photos: YES (gallery max 40, plus couple, bride and groom portraits, and story photos up to 8)
  - Countdown/date: YES (flip countdown)
  - Password/lock: YES (optional, max 60 characters)
  - Themes/colours: YES (Cherry Blossom, Sage Garden, Ivory & Gold; light only)
  - RSVP: YES (per celebration; email to the couple plus the in-editor "Who's coming" list with CSV)
  - Multiple functions/events: YES (max 8; presets: Betrothal, Bridal Shower, Rehearsal Dinner, Holy Matrimony, Nuptial Mass, Reception, Farewell Brunch)
  - Map/venue link: YES (a Google Maps link per celebration; without one, directions search the venue name)
  - Download/PNG/PDF: YES (1080×1350 PNG invite card; .ics / Google Calendar). No PDF.
- Notes: Unlike /christian-wedding, every share link here KEEPS the guest's ?to= name, so a forwarded copy greets the same family. The AI fill is fact-checked against what the creator typed: venue names, jobs, story chapters and dates the creator never mentioned are dropped and left blank for review. Drafts are saved in the session, and on the server for signed-in creators. Despite the old guide text, it is not "the same as the rail edition": it is a different design (garden windows, cherry blossom), though it shares the database collection and the blessings wall.

---

## /wedding-shaadi — Royal Indian Wedding
- Tier: an older, simple template in the main grid (the code groups it with the entry-level wedding templates and cross-links to the richer wedding sites). Audience: Hindu / North Indian weddings (demo: Priya & Rahul, Jaipur; Haldi, Mehendi, Sangeet, Baraat, Wedding, Reception). The UI is English. Fixed Hindi (Devanagari) labels appear next to events (हल्दी, मेहंदी, संगीत, बारात, विवाह, स्वागत) and roles (दुल्हन/दूल्हा). There is one creator-typed "Sanskrit / Hindi Blessing" line (default "ॐ शुभ विवाह"). There is no language toggle and no other languages.
- Recipient experience (published link = app/[id]/WeddingViewer.tsx):
  1. Password gate, if a password was set.
  2. Tabbed page with Home, Us, Events, Gallery, Blessings, plus a "Create" tab that promotes making your own. Guests can switch between dark (gold royal) and light themes; their choice is saved on their device.
  3. Home: names, date, venue, blessing line, live days/hours/minutes/seconds countdown.
  4. Us: bride and groom photo, description, tags; both families' parents and grandparents.
  5. Events: cards for the enabled functions (date, time, venue, Hindi label), with an "Add to Calendar" button.
  6. Gallery: up to 6 photos, the first shown large.
  7. Blessings: guests post a name + message to the server wall.
  8. "Share Invitation" copies the link.
  IMPORTANT: the "Play & Enter" welcome gate and the background song (WeddingWelcomeOverlay + WeddingBackgroundMusic, one fixed MP3) exist ONLY on the /wedding-shaadi template page (demo/preview). WeddingViewer imports neither, so the published guest link has NO music and NO welcome gate.
- Creator can add/customise: Edit Invitation offers three routes. (a) "Upload Shaadi Card": up to 3 photos of a printed card; the AI reads names, venue, dates, families and events. (b) Describe your wedding in text for the AI (bride/groom names, optional photos). (c) Manual steps. Fields: bride and groom names, wedding date & time, venue/city, Sanskrit/Hindi blessing line, bride and groom descriptions + photos, bride's and groom's parents (grandparents in data), events, gallery photos, optional password (asked in a separate "Protect your invitation?" sheet).
  - Letter: NO (only a short blessing line and descriptions)
  - Music/song: NO for creators. There is one fixed built-in MP3, played only on the template/demo page, not on the guest link. No song choice, no YouTube, no MP3 upload.
  - Voice recording: NO
  - Video: NO
  - Photos: YES (gallery max 6, plus bride and groom photos)
  - Countdown/date: YES (live countdown on Home)
  - Password/lock: YES (optional)
  - Themes/colours: YES, but only a dark/light switch that GUESTS control. The creator has no palette choice.
  - RSVP: NO (no RSVP form, no headcount, no guest dashboard)
  - Multiple functions/events: YES. The 6 fixed presets are Haldi, Mehendi, Sangeet, Baraat, Wedding, Reception. Each can be turned off/on and given a date, time and venue (free text such as "13 Mar", "6 PM"). Names cannot be changed and custom events cannot be added. Max 6.
  - Map/venue link: NO for guests. The editor has a "check on Google Maps" link for the creator only. No map link field and no map button on the guest page.
  - Download/PNG/PDF: NO (no invite card download, no PDF). Only "Add to Calendar" on events.
- Notes: Do not claim RSVP, music on the shared link, YouTube songs, voice notes, a map button, per-guest ?to= links or a WhatsApp button for this template. None of these are in its code. On the template/demo page, the blessings form only adds the wish locally. On the published link, blessings are saved to the server (/wedding-pages/share/:id/blessings). The client shows no moderation. The guide registry's line "a theme the guest controls" is correct. Its line "a Play & Enter gate … with music" is true only for the template page, not the guest link.

---

## /shaadi-card — Animated Shaadi Card
- Tier: entry-level wedding template (the code cross-links from it to the richer wedding websites). Audience: Indian (North-Indian, Hindu-leaning) weddings. It uses marigold and haldi art, Hindu function presets, an optional "॥ श्री गणेशाय नमः ॥" opening line and a "Shubh Vivah" seal. Languages: English + Hindi toggle (see shared notes).
- Recipient experience:
  1. A painted khidki (window) under a marigold toran, with "Dear <name>" if the link has `?to=`. On tap the shutters fold open, garlands swing in and petals fall. The tap also starts the music.
  2. Hero: the couple in a haldi mandap, either painted art or the couple's own photo. It has "Save the date" and Share buttons, and a "Watch live" button if a livestream link was set.
  3. The invitation (English, and Hindi if written) under two brass lamps, with the blessing line.
  4. Both families: parents, plus grandparents if added, and "with the blessings of".
  5. The couple: bride and groom cards, each with a photo and a short line.
  6. Save the date with a split-flap countdown, plus the muhurat if given.
  7. Our story (up to 4 chapters).
  8. Functions: one card each with its own illustrated couple, timings, venue/address, map button, dress code with a colour swatch, and calendar buttons.
  9. The main venue with travel notes. The YouTube film. The photo album (masonry).
  10. Good to know, who to call, shagun (UPI).
  11. RSVP, per function when there is more than one (this section can be switched off).
  12. Blessings wall: guests can write a blessing or record a voice note.
  13. Finale: the "Shubh Vivah" seal and closing line. Share bar: WhatsApp, Share, Copy link, PNG invite card, QR. A "Replay opening" button.
- Creator can add/customise: bride and groom names and whose name comes first; wedding date, time and muhurat; city; bride's and groom's parents and grandparents; "with the blessings of" elders; a line about each partner (up to 240 characters); bride photo, groom photo and an optional couple photo for the mandap (all can be cropped); functions (name, date, start/end time, venue, address, Google Maps link, dress code + colour swatch, a note); photo album; English invitation (up to 1,500 characters) and Hindi invitation (up to 800); blessing line; closing line; hashtag; Shri Ganesh line on/off; opening language; story chapters (when, title, text, photo); YouTube film; contacts; travel notes; good-to-know notes; livestream link; UPI id + account name; palette; music; RSVP on/off, reply-by date, max guests per reply (1–10), meal question; password; personal links.
  - Letter: YES (the invitation text, English + optional Hindi; no sealed letter)
  - Music/song: YES (the card's own track "Ratein", a soft built-in melody, 10 one-tap songs (shehnai default, Bollywood wedding songs, "Perfect"), any YouTube link with a start time, or off. MP3 upload NO)
  - Voice recording: YES (guests record voice notes on the blessings wall; the creator cannot record)
  - Video: YES (a YouTube film link, tap to play; and a livestream link)
  - Photos: YES (album max 16, plus bride, groom and couple portraits and up to 4 story photos)
  - Countdown/date: YES (split-flap countdown to the main ceremony)
  - Password/lock: YES (optional page password)
  - Themes/colours: YES (Marigold, Haldi, Rani, Mehendi; all light palettes)
  - RSVP: YES (per function; email to the couple + dashboard with CSV)
  - Multiple functions/events: YES (max 8; quick chips Roka, Haldi, Mehendi, Sangeet, Baraat, Wedding, Reception, Cocktail, Tilak, Vidaai. Typing Sagai/Engagement, Pheras and some other names also gets the matching art, Hindi name, icon and dress code)
  - Map/venue link: YES (a Google Maps link per function, checked when saved; without one, guests get directions to the venue/address)
  - Download/PNG/PDF: YES (guests can download a 1080×1350 PNG invite card with a QR code and "श्री गणेशाय नमः"; .ics calendar files. NO PDF)
- Notes: The blessings wall is this template's own. A guest's blessing shows on the wall at once, with no approval step in the guest-side code. Pages saved before the rebuild still play "Ratein". A forwarded link drops the sender's own `?to=` name. The PNG card always has the Ganesh line, so it is Hindu in style. Not suited to Muslim, Christian or Sikh weddings without the creator rewriting the text, and even then the presets and art stay Hindu.

---

## /reception — Luxury Reception Night
- Tier: no tier label in the code. Audience: Indian couples hosting a reception, cocktail or after-party. The ballroom / Western-glam style is not tied to any religion. Languages: English + Hindi toggle (see shared notes).
- Recipient experience:
  1. White-and-gold ballroom doors in a champagne foyer, with the guest's name from `?to=` and the couple's names. On tap a glass chime plays, the doors swing open, the chandelier flickers on, champagne sparkles rise and the music starts.
  2. Ballroom hero: string lights, the names, and the couple under the chandelier.
  3. The invitation in English + Hindi.
  4. Bride and groom cards ("Daughter of… / Son of…").
  5. The date with a flip countdown.
  6. Our story.
  7. The evening: each part shows its time, venue, dress code, map and calendar button.
  8. The venue with a **tap-to-load embedded Google map**. Live stream, film, gallery.
  9. Good to know + who to call.
  10. RSVP per part of the evening. It is always shown; there is no off switch.
  11. Blessings wall (text only).
  12. Shagun (UPI), share bar (WhatsApp, Share, Copy, PNG invitation card, QR), and "See you on the dance floor".
- Creator can add/customise: bride and groom first and full names; a line about each; bride and groom portraits (can be cropped); bride's and groom's parents; "with the blessings of"; parts of the evening (name, date, start/end time, venue, address, Google Maps link, dress code + colour, a note); cover photo; gallery; line under the names; English invitation (up to 1,200 characters) and Hindi invitation (up to 700); opening language; closing line; hashtag; story chapters with photos; contacts; good-to-know notes (heading + text); travel notes; live stream link; YouTube film; UPI shagun; theme; music; reply-by date; max guests per RSVP (1–10); meal question; password; personal links.
  - Letter: YES (the invitation text only)
  - Music/song: YES (the template's own "Reception Waltz" instrumental, 9 curated songs (Perfect, A Thousand Years, Kesariya, Ranjha, Canon in D…), any YouTube link with a start time, or off. MP3 upload NO)
  - Voice recording: NO (the blessings wall takes text only)
  - Video: YES (a YouTube film, tap to play; and a live stream link)
  - Photos: YES (gallery max 24, plus a cover photo, 2 portraits and up to 4 story photos)
  - Countdown/date: YES (flip countdown)
  - Password/lock: YES (optional page password)
  - Themes/colours: YES (Champagne, Blush Ballroom, Pearl & Gold; light only)
  - RSVP: YES (per part of the evening; email to the couple + dashboard with CSV; always on)
  - Multiple functions/events: YES (max 4; suggestions Wedding Reception, Cocktails, Dinner & Toasts, After-party, Sangeet Night, Ring Ceremony, Brunch)
  - Map/venue link: YES (a Google Maps link per part, plus an embedded map that loads on tap)
  - Download/PNG/PDF: YES (guests can download a 1080×1350 PNG invitation card; .ics calendar file; QR code. NO PDF)
- Notes: It holds at most 4 events. The editor itself sends people who want Haldi, Mehendi or Sangeet to the Royal or Palace Door invitations. Do not pitch it as a full multi-day wedding card. Unlike shaadi-card, links shared from this page **keep** the guest's `?to=` name, so a forwarded copy greets the same family. RSVP cannot be switched off. There are no religious elements and no Ganesh line.

---

## /court-marriage — Court Marriage Certificate
- Tier: no tier label in the code. Its category is `gf` (the love / partner gifts group), not the wedding invitations group, even though `type` is "wedding". Publishing passes the site's publish gate. Audience: a couple, as a playful keepsake one partner sends the other. It suits court or registered marriages, anniversaries, or a "we're official" joke. The page text is English. The certificate also says "विवाह प्रमाण पत्र" once as a Hindi subtitle. There is no language toggle. Theme "Mogra & Marigold" gives an Indian look.
- **What it is: NOT a wedding invitation.** It is a funny keepsake certificate from the "Office of the Registrar of Hearts, Republic of Us". It has **no legal validity**, and the page itself says "Not valid for legal, tax, or visa purposes. Valid for everything that matters." It cannot be used to register a marriage or as proof of marriage. It has no guest features: no RSVP, no events, no venue.
- Recipient experience:
  1. A token counter: "now serving" the certificate number, the two parties, and a portrait taped to the file.
  2. A live "court log" plays: ID check, objections read out and stamped OVERRULED, the witnesses' signatures drawing in, and the registrar's stamp.
  3. A full-screen story: the REGISTERED reveal.
  4. The recipient taps each objection card to bang the gavel and overrule it.
  5. The recipient signs the register on a pad, or taps to sign with a heart. This only plays on the screen. It is not saved or sent.
  6. "Exhibit A": the photos flip by, each with a little letter. The chosen GIFs appear as reactions.
  7. The sealed vows letter, which opens after the recipient answers the creator's question (for example "do you take X as your forever person?" → "I do").
  8. The certificate, with a button to save it as a PNG.
- Creator can add/customise: the two parties (name, age, city); certificate number; registered-on date; "known each other" days; number of objections (0–99); status (Registered or Awaiting witnesses); register entries (label + value rows, up to 6, e.g. "Fights survived: 27"); up to 3 witness names; photos with a caption and a note each; up to 3 GIFs from the site's library; a sealed letter (up to 1,500 characters) with a lock question and answer; theme; password. An AI "StoryStarter" can fill the certificate from a short story the creator writes, or the creator can fill it in by hand.
  - Letter: YES (the sealed vows letter, opened by answering a question)
  - Music/song: NO (not seen in code)
  - Voice recording: NO
  - Video: NO (GIFs only)
  - Photos: YES (max 10 in the code; the editor text says "Up to 8". The first photo becomes the certificate portrait)
  - Countdown/date: NO countdown (only the registered-on date printed on the certificate)
  - Password/lock: YES (optional page password, plus the question that unlocks the letter)
  - Themes/colours: YES (Midnight Registry, Rose Stamp, Mogra & Marigold, Vegas Chapel)
  - RSVP: NO
  - Multiple functions/events: NO
  - Map/venue link: NO
  - Download/PNG/PDF: YES (a 1080×1440 PNG of the certificate. NO PDF)
- Notes: The witness signatures are **not real**. The creator types a witness name and a pre-drawn squiggle appears. Witnesses cannot sign through a link. An empty slot shows as an unsigned line, and "Awaiting witnesses" is only a label the creator picks. The registrar signature and the REGISTERED stamp are decoration. The recipient's signature is not stored. Never describe it as a legal document, an e-certificate, an invitation for court-marriage guests, or a template for Special Marriage Act paperwork.
