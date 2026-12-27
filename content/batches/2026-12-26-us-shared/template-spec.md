# SubhSandesh template feature spec (source: client origin/main, read 2026-12-26)

Purpose: so blog writers describe templates exactly as built. If a feature is not listed here, do not claim it. "not seen in code" means the code shows no such feature. No pricing appears in this file on purpose.

## Shared rules for the "one-screen story" templates

Applies to /happy-birthday, /birthday-premium, /digital-bouquet, /sorry, /sorry-premium, /miss-you, /miss-you-premium, /happy-anniversary, /anniversary-premium. They all run on one shared engine (`_valentine`) with one form.

- **How it plays:** one scene per screen. The recipient taps to move on. Small icons in the top-left corner track progress, and tapping an earlier one goes back.
- **The form:** names · the template's own fields · letter · photos (frame, reorder, caption) · stickers · music · finishing touches. There is a "✨ Write it for me with AI" helper, and every field it fills can be edited.
- **Music:** off, a built-in melody, the template's own song (the default, and it plays first), or any YouTube link, which plays as audio only. The form suggests songs to tap. **Creator cannot upload an MP3.**
- **Photos:** up to 6 on every template here except /anniversary-premium, which allows 10. Scenes with photos are skipped when there are none.
- **Stickers:** each scene has a cute sticker by default. The creator can hide it or swap it for their own GIF link.
- **Voice recording: NO** on all nine. The engine's voice-note recorder, timed unlock and sealed P.S. only exist on the Valentine-week, Halloween, Christmas and New Year premium/ultra pages. Those features are **not** on these "✦ Premium" pages.
- **Video: NO** on all nine.
- **Password: NO.** The only exception is /anniversary-premium's optional "our date" passcode.
- **The finale:** confetti and a downloadable keepsake card (PNG). The recipient's answer or reply reaches the creator through the page card, and by email on some templates. A "make one for your own person" button closes the page.
- **Tone picker:** most of these have a "who is it for" or "feel" picker. It changes the default question and the wording, nothing else.

---

---

## /birthday-gf: Happy Birthday My Love
- **Tier:** normal. **Audience:** written for a romantic partner (title "Happy Birthday My Love", category gf). The quiz and game copy inside is neutral ("the birthday person"), and the demo sender is "Your Friend", so a friend could use it. The headline is still romantic.
- **Recipient experience (tab-based, 5 tabs: Home · Gallery · Songs · Games · Surprise)**, after a welcome overlay:
  1. Home: names, birthday wish and personal message, a cover photo and 2 polaroid photos.
  2. Gallery: the creator's photos with captions.
  3. Songs: a playlist player.
  4. Games: (a) a multiple-choice quiz about the birthday person. Answers are saved to the page. (b) Truth or Dare from the creator's custom cards plus built-in ones. The recipient types an answer and can attach a **recorded voice clip (mic)**, an uploaded audio file or a photo. Responses are saved to the page.
  5. Surprise: a **scratch card** (finger or mouse) that reveals "Happy Birthday {name}", the creator's surprise photo, the personal message and an audio player for the creator's audio file.
- **Creator can add/customise:** this is a 10-step form, with an "AI Magic" option that writes the wish, message and quiz. Steps: names; birthday wish and personal message; cover photo plus 2 home photos (crop/zoom); gallery photos with captions; quiz (up to 10 questions, 4 options each); truth/dare cards (text); surprise photo plus surprise audio; share photo; optional password.
  - Letter: YES (a "birthday wish" and a "personal message", which are text fields, not a separate letter page)
  - Music/song: YES, but **fixed**. 5 preset tracks: Celebration (Kool & The Gang), Best Day of My Life, Dynamite (BTS), Firework, Good Time. The creator cannot pick or upload songs in the current form. The step says "you can add songs from the Songs tab after publishing", but no add UI was seen in the code.
  - Voice: creator **uploads** an audio file (accept audio/*) for the surprise and does not record in the editor. The recipient CAN record a voice answer in Truth or Dare.
  - Video: NO
  - Photos: YES. Gallery up to 8, plus 1 cover, 2 polaroids, 1 surprise photo and 1 share photo.
  - Countdown/date: NO. `birthdayDate` is stored but "rendered nowhere".
  - Password: YES (optional)
  - Themes/colours: NO (one look)
- **Notes:** There is no countdown to the birthday and no cake or candle-blowing interaction. The creator does not choose the music. The voice "message" is an uploaded file, not recorded in-app. There is no video. The gallery tops out at 8, not 10.

---

---

## /happy-birthday — Happy Birthday — a cute birthday surprise page
- **Tier:** normal. **Audience:** a partner, a crush or a best friend ("Whose birthday is it?": My love / My crush / My bestie). The copy is romantic or cute, so it is not written for parents.
- **Recipient experience:**
  1. A wrapped gift with a tag line: they tug the bow until the ribbon falls.
  2. The cake: they light all five candles, make a wish and blow them out. They can hold a button or really blow into the phone mic.
  3. They swipe to cut the cake, and the first slice comes with the creator's line.
  4. They pop balloons. Each balloon holds one thing the creator loves about them.
  5. Photos as polaroids on fairy lights (only if photos were added).
  6. The birthday card (the letter).
  7. They unwrap birthday coupons and claim one.
  8. "Birthday date with me?" The No button runs away.
  9. After Yes they pick when: tonight, this weekend or "you plan it".
  10. A crown certificate (Queen / King / Star) with confetti, as a keepsake PNG. Their reply carries the claimed coupon and the plan.
- **Creator can add/customise:**
  - names
  - cake look (4 cake flavours/colours)
  - tone
  - crown (Queen/King/Star)
  - age topper (optional)
  - gift-tag line
  - line after the candles
  - line with the first slice
  - up to 5 balloon reasons
  - up to 4 coupons (title + small print)
  - question and yes-line
  - whether to ask "when"
  - letter (30–1,500 characters)
  - photos
  - music
  - stickers
- **Feature check:**
  - Letter: YES
  - Music: YES (pick a song or a YouTube link)
  - Voice recording: NO
  - Video: NO
  - Photos: YES (up to 6)
  - Countdown/date: NO (no birthday countdown, no date field)
  - Password/lock: NO
  - Multiple themes: YES (4)
- **Notes:**
  - The mic is only used to detect blowing out the candles. Nothing is recorded.
  - There is no countdown to the birthday, and there are no games or quiz.

---

## /birthday-premium — Birthday Surprise ✦ Premium — a pop-up birthday storybook
- **Tier:** ✦ Premium. **Audience:** written for a partner ("Birthday date with me tonight?", "reasons I love you"). The tone picker is about feel, not relationship: Cute / Emotional / Funny.
- **Recipient experience:**
  1. They lift the storybook cover and a pop-up rises.
  2. They make a wish and blow a dandelion, using the mic or a swipe. Each seed carries one of the creator's wishes.
  3. A hot-air balloon ride over the couple's milestones, with a days-together counter if a date was set.
  4. A claw machine: each capsule they win holds a reason.
  5. A photo-booth strip that develops as they shake it (only with photos).
  6. They bake a cake: stack it, frost it, add sprinkles and the topper.
  7. They scratch a golden ticket that reveals the creator's real gift or plan.
  8. They pull the tab of a pop-up letter.
  9. "Birthday date with me tonight?" Tapping "hmm…" spins a wheel where every slice says yes.
  10. They pick when.
  11. A birthday passport: stamps land and they stamp it APPROVED. It is a keepsake PNG.
- **Creator can add/customise:**
  - 4 pastel looks
  - feel
  - age topper
  - together-since date (optional)
  - cover line
  - up to 5 dandelion wishes
  - up to 5 milestones (when / what / memory)
  - up to 6 claw reasons
  - cake line
  - golden-ticket gift and small print
  - question and yes-line
  - whether to ask "when"
  - letter (≤1,500 characters)
  - photos
  - music
  - stickers
- **Feature check:**
  - Letter: YES
  - Music: YES
  - Voice recording: NO
  - Video: NO
  - Photos: YES (up to 6)
  - Countdown/date: only a days-together count-up. There is no countdown.
  - Password/lock: NO
  - Multiple themes: YES (4)
- **Notes:**
  - It shares none of /happy-birthday's mini-games: no candles, no balloons, no coupons.
  - "Premium" here does **not** add a voice note, a scheduled unlock or a video.
  - The photo limit is the same 6 as /happy-birthday.

---

## /bouquet-gf: Build a Bouquet
- **Tier:** normal. **Audience:** girlfriend or partner. The copy says "for your girlfriend" and uses "she" ("so she knows who it's from"). There are no relationship options.
- **Recipient experience (single scrolling page):**
  1. "You've got flowers 💐 – {sender} sent a bouquet your way." The page shows the closed bouquet. Tapping it opens it, with a petal burst.
  2. The heading changes to "For {name}" and the hand-tied arrangement appears.
  3. A card reads "Dear {name}", then the message, signed "— {sender}".
  4. "What's in your bouquet": each flower's name and meaning (e.g., Rose · Love & passion).
  5. An optional **Deed of Devotion** certificate (playful pledge clauses, "LOVE STAMP", "SEALED"). It can be downloaded as a PNG on the live page.
  6. A footer with a share button (native share or copy link).
- **Creator can add/customise:** 12 blooms (Orchid, Tulip, Dahlia, Anemone, Carnation, Zinnia, Ranunculus, Sunflower, Lily, Daisy, Peony, Rose) with a count for each. The total must be **6–10 stems**. Other options: colour or black-and-white mode; "new arrangement" reshuffle; 3 greenery/wrap styles; recipient name, sender name, card message; Deed on or off with up to 6 clauses; optional password ("leave empty for no lock").
  - Letter: YES (a short card message)
  - Music/song: NO (not seen in code)
  - Voice: NO
  - Video: NO
  - Photos: NO. The creator uploads no photos, and the flowers are illustrations.
  - Countdown/date: NO
  - Password: YES (optional)
  - Themes/colours: colour vs B&W mode and 3 greenery styles. No colour themes beyond that.
- **Notes:** These are digital illustrated flowers, not real delivery. There are no photos, no music and no voice. The Deed downloads as an image (PNG), not a PDF. The 6–10 bloom limit is enforced.

---

---

## /digital-bouquet — Digital Bouquet ✦ — Flowers That Never Wilt
- **Tier:** ✦ Premium. **Audience:** romantic by default. The tone picker offers Romantic / Sweet ("just because") / Playful, so it also works as a non-romantic "just because" bouquet. No friend or parent option is seen in code.
- **Recipient experience:**
  1. A parcel at the door with the courier's note: they tap it and pull the ribbon.
  2. The bouquet blooms stem by stem, exactly as the creator arranged it.
  3. They tap each flower to read its meaning plus the creator's own line.
  4. They water it until it glows.
  5. They pull out photos tucked between the stems.
  6. The card (the letter) in an envelope.
  7. A soft question they answer with a reaction. Every reaction is a happy one, and the creator gets an email.
  8. A keepsake: a florist's card, a story-sized download, a reply box and "make one".
- **Creator can add/customise:**
  - arrange 3–15 stems by hand in a "bouquet studio" (position, tilt, size, layer)
  - 16 flowers: red/pink/white rose, tulip, sunflower, peony, lily, daisy, lavender, carnation, orchid, baby's breath, cherry blossom, lotus, marigold, hydrangea
  - greenery (5 options)
  - wrapping paper (tissue / kraft / newsprint / pearl)
  - ribbon colour and bow
  - up to 3 charms
  - gift tag and courier's note
  - a personal line per flower
  - card handwriting style and text size
  - palette and tone
  - question and reaction line
  - letter
  - photos
  - music
- **Feature check:**
  - Letter: YES (the card)
  - Music: YES
  - Voice recording: NO
  - Video: NO
  - Photos: YES (up to 6)
  - Countdown/date: NO
  - Password/lock: NO
  - Multiple themes: YES (palettes)
- **Notes:**
  - These are not real flowers and nothing is delivered physically.
  - The recipient cannot rearrange the bouquet. They only water it.
  - The question is not yes/no: every reaction is positive.

---

## /sorry — I'm Sorry — a cute forgive-me page
- **Tier:** normal. **Audience:** partner, crush or best friend ("Who are you saying sorry to?": My love / My crush / My bestie). There is no parent or family option.
- **Recipient experience:**
  1. A sealed envelope: they tap the heart seal three times.
  2. "How upset are you?" slider: a bear's face follows their mood, and the creator has a line for each of 5 levels.
  3. "What I did": they scratch it off to reveal it.
  4. They pop guilt bubbles, one reason in each.
  5. Photos as a polaroid strip (only if photos were added).
  6. The letter, which they unfold.
  7. A pinky promise: they hold until the hands meet.
  8. Make-it-up coupons: they claim one.
  9. "Forgive me?" The No button runs away. Optionally, after 3–5 tries it turns into an honest "I need a little time 🤍".
  10. Forgiven: confetti, a hug and a certificate as a keepsake PNG. Their reply includes the claimed coupon.
- **Creator can add/customise:**
  - 6 pastel looks
  - tone
  - envelope line
  - 5 mood lines
  - confession (≤160 characters)
  - 3–5 guilt reasons
  - pinky promise
  - up to 4 coupons
  - question and yes-line
  - answer mode (Only Yes, or Yes / "I need time" after N tries)
  - letter (≤1,500 characters)
  - photos
  - music (default: "A Thousand Years"; English sorry songs suggested)
  - stickers
- **Feature check:**
  - Letter: YES
  - Music: YES
  - Voice recording: NO
  - Video: NO
  - Photos: YES (up to 6)
  - Countdown/date: NO
  - Password/lock: NO
  - Multiple themes: YES (6)
- **Notes:**
  - There is no voice apology on this page. (/apology-dashboard has one.)
  - The order deliberately puts owning the mistake first and asking forgiveness last.
  - The "No" can be made into a real "I need time" answer, so it is not always forced-yes.

---

## /sorry-premium — I'm Sorry ✦ Premium — After the Rain
- **Tier:** ✦ Premium. **Audience:** written for a partner ("days together", "things I love about you"). The tone picker is Cute / Emotional / Funny. No relationship picker is seen.
- **Recipient experience:** the sky starts as a drizzle and clears a little with each scene.
  1. A knock-knock joke at their door, and a bear with an umbrella says the creator's line.
  2. They drag a watering can over a wilted flower until it blooms with "what I did".
  3. They mend a cracked heart with 3 plasters, each showing how it made them feel.
  4. They crack 3 fortune cookies, each holding something the creator learnt.
  5. They shake a jar of paper stars. Each star holds something the creator loves about them, plus the days together.
  6. Photos pegged on a washing line (only if photos were added).
  7. The letter as a paper boat they sail across a puddle.
  8. A peace contract: they tick the creator's promises and sign with a finger.
  9. "Forgive me?" Yes, or "I need a little time" (the default answer mode).
  10. They push the clouds away to bring out a rainbow and petals.
  11. The "Peace Treaty" keepsake.
- **Creator can add/customise:**
  - sky palette
  - tone
  - together-since date (optional)
  - door line
  - confession
  - up to 3 feelings
  - up to 3 lessons
  - up to 6 stars
  - up to 4 promises
  - question and yes-line
  - answer mode
  - letter
  - photos
  - music (default: "Thinking Out Loud")
  - stickers
- **Feature check:**
  - Letter: YES
  - Music: YES
  - Voice recording: NO
  - Video: NO
  - Photos: YES (up to 6)
  - Countdown/date: only a days-together count-up
  - Password/lock: NO
  - Multiple themes: YES
- **Notes:**
  - It shares no mechanic with /sorry: no envelope, slider, scratch, bubbles, coupons, runaway No or certificate.
  - "Premium" does not mean voice, video or more photos.

---

## /apology-dashboard: Apology Dashboard
- **Tier:** normal. **Audience:** romantic partner only. The relationship options are Girlfriend, Boyfriend and Partner.
- **Recipient experience (paged sections; the nav reads Sorry · Meter · Game · Bribes · Forgive).** Page 1 is gated behind the hero button:
  1. Hero: the sender's photo, the headline ("I'm really, really sorry 🥺") and a sub-message.
  2. Anger-o-meter with a mascot (scale from "Fuming" to "Perfect love").
  3. "A tiny secret 🤫" scratch card that reveals the creator's note, up to 4 photos and an optional voice note.
  4. Whack game: hit the targets (the creator's uploaded face photos, or emoji if none). "Every hit takes 10% off the anger meter."
  5. Sweet Bribery Desk: the recipient picks promises and locks them in. A bribery agreement can be downloaded as a PDF.
  6. Sorry letter, with the voice apology player.
  7. Memory Lane timeline (chapters).
  8. Final "Will you forgive me?" The "No" button runs away. Saying yes opens a "Deed of Reconciliation" that the recipient seals by **pressing and holding a thumbprint for 3 seconds**. It is saved to the server and can be downloaded as a PDF.
  - A floating background-music button plays throughout.
- **Creator can add/customise:** names, relationship, headline, sub-message, sorry letter, voice apology, sender photo, whack faces (up to 6), scratch note, scratch photos (up to 4), scratch voice note, bribery promises (emoji + text, editable list), Memory Lane chapters (emoji, title, text), background song, the email that receives the signed deed (required), optional password.
  - Letter: YES
  - Music/song: YES. The creator **picks** from the shared song library (about 34 tracks on the CDN) or a built-in lofi loop. No upload option in this picker.
  - Voice: the creator can **record in-browser or upload** the voice apology (VoiceRecorder has a mic plus an upload fallback). The scratch voice note uses the same recorder. The recipient does not record.
  - Video: NO
  - Photos: YES. 1 sender photo, up to 6 whack faces, up to 4 scratch photos, 1 share photo.
  - Countdown/date: NO
  - Password: YES (optional)
  - Themes/colours: NO
- **Notes:** The "signature" is a press-and-hold thumbprint, not a drawn signature. A SignaturePad file exists, but it is not used, and the sign request sends an empty `signatureImage`. The editor asks for **"Their email: your girlfriend/boyfriend's email, where the signed agreement is sent once they forgive you."** A code comment in types.ts says it is the sender's email, so the two sources contradict each other. Do not claim which person gets the email. The deed artwork shows a "₹100" "Government of Love" stamp, which is an India-styled prop. No video.

---

---

## /miss-you — I Miss You — a cute long-distance love page
- **Tier:** normal. **Audience:** partner, crush or best friend ("Who are you missing?"). It is built for long distance.
- **Recipient experience:**
  1. An incoming "love call": they slide to answer and read the creator's opening line.
  2. A map of the two cities: the route draws, the kilometres count up, and two clocks show if the time zones differ. They fold the map to 0 km.
  3. A live countdown to the day the two meet. They cross off today. If no date is set it says "soon".
  4. A jar of things the creator misses: they tap to pull out glowing notes.
  5. Photos (if any).
  6. "Open when…" envelopes they can open now or later.
  7. A paper plane that unfolds into the letter.
  8. They hold a button to send a hug along the map route.
  9. "Video call tonight?" The No button runs away and can become "Not tonight 🌙".
  10. Yes: confetti and a "See you soon" boarding-pass keepsake. They can reply on WhatsApp.
- **Creator can add/customise:**
  - 4 looks
  - tone
  - call line
  - both cities
  - distance in km (auto for most big cities)
  - meet date (optional)
  - up to 6 "miss" notes
  - up to 4 open-when envelopes
  - hug line
  - question and yes-line
  - answer mode
  - letter
  - photos
  - music
  - stickers
- **Feature check:**
  - Letter: YES
  - Music: YES
  - Voice recording: NO
  - Video: NO. "Video call tonight?" is only a question.
  - Photos: YES (up to 6)
  - Countdown/date: YES (to the meet date)
  - Password/lock: NO
  - Multiple themes: YES (4)
- **Notes:**
  - The "incoming call" is a visual, with no real call or audio of the creator's voice.
  - Nothing is recorded.

---

## /miss-you-premium — Miss You ✦ Premium — a long-distance day, morning to sunrise
- **Tier:** ✦ Premium. **Audience:** partner, crush or best friend (same picker as /miss-you).
- **Recipient experience:** two dots, one per city, creep together across the top and the kilometres count down to 0.
  1. They draw the curtains, and a skywriter writes their name.
  2. They tune a radio to "our frequency": each station shows one of up to 3 "voice notes" **as text**.
  3. A photo-booth strip develops.
  4. A picnic date: they drag items onto a blanket, each with a line.
  5. They tear calendar pages off down to the meet date, then a live countdown starts.
  6. They drag a bottle from the waves and pop the cork to read the letter.
  7. They tap along until two heartbeats sync. The phone vibrates.
  8. They join stars into the couple's initials, and each line lights a "thing I miss".
  9. "Video call tonight?" on a tin-can phone: Yes or "Later".
  10. Sunrise: the dots meet, and an airmail-postcard keepsake.
- **Creator can add/customise:**
  - look and tone
  - opening line
  - cities, distance, km/miles
  - meet date
  - 3 radio "voice notes" (typed)
  - up to 5 picnic lines
  - heartbeat line
  - up to 6 "miss" notes
  - question and yes-line
  - answer mode
  - letter
  - photos
  - music
  - stickers
- **Feature check:**
  - Letter: YES
  - Music: YES
  - Voice recording: **NO** (the "voice notes" are typed text)
  - Video: NO
  - Photos: YES (up to 6)
  - Countdown/date: YES
  - Password/lock: NO
  - Multiple themes: YES
- **Notes:** do NOT write "send a voice note". The radio scene displays text only.

---

## /missyou-gf: Miss You
- **Tier:** normal. **Audience:** romantic partner in a long-distance or apart situation ("for your partner when you're apart"). Fields include a pet name.
- **Recipient experience (single scrolling page with numbered sections):**
  1. Hero: "i miss you." with a chibi long-distance GIF, a **count-up "missing you since"** timer and a **reunion countdown** ("until i see you again"). The countdown is hidden if no date is set.
  2. 01 Letter: break the **wax seal** to read the letter and signature.
  3. 02 Hug button: "press it as many times as you like — i'll know." The count is sent back to the sender.
  4. 03 Scratch card coupon: reveals the creator's secret.
  5. 04 Two small games: "do you miss me too, {pet name}?" with a runaway "No", and a fixed "this or that" Double Reveal (3 built-in pairs, not editable).
  6. 05 "Open When…" notes vault.
  7. 06 Memory Lane: photos with captions.
  8. 07 Love map: the recipient writes their favourite foods, what stresses them, dreams and dates. Answers are saved and the sender sees them.
  - Background song plays if one is set. The sender has a History sheet ("how they held this") showing hugs sent and love-map answers.
- **Creator can add/customise:** names, pet name, cover line, letter, signature, voice note, "missing you since" date, your city and their city, reunion date, km/mi, memory photos (up to 12, nudged to aim for 6+), secret, Open-When notes (up to 6), remember-us quiz cards (up to 5), background song, accent tint (indigo or pink), optional password.
  - Letter: YES (wax-seal letter)
  - Music/song: YES. The creator **picks a preset, uploads an audio file or pastes a URL**.
  - Voice: the editor has a voice-note recorder, **but the recipient page on origin/main never plays `voiceUrl`**. Do not promise a voice note.
  - Video: NO
  - Photos: YES. Memories up to 12, plus a share photo.
  - Countdown/date: YES. Count-up since the goodbye, plus a reunion countdown.
  - Password: YES (optional)
  - Themes/colours: an accent tint option exists in the editor, but `accentTint` is not used by the page.
- **Notes:** Several editor fields are **not rendered** on the recipient page in origin/main: the voice note, both cities (so no two-city clocks and no distance display), km/mi, the flip quiz and the accent tint. Do not write "see both time zones", "shows the miles between you" or "flip quiz" as live features. The hug count and love-map answers go back to the sender. No video.

---

---

## /love-gf: Love You Forever
- **Tier:** normal. **Audience:** romantic partner (category gf, love-letter copy). There are no relationship options.
- **Recipient experience (tab-based: Home · Wish · Photos · Music · Games · Notes)**, after a welcome overlay:
  1. Home/hero: names, personal message, cover photo plus up to 4 polaroid photos, and a **"together since" count-up timer** from the love date.
  2. Wish: the wish message, from the sender.
  3. Photos: a gallery where each photo carries its own love letter.
  4. Music: a playlist player.
  5. Games: a quiz and Truth or Dare. The recipient can answer with text plus a **recorded voice clip** (MediaRecorder) or a photo. A game history is saved.
  6. Notes: **anyone opening the link** can leave a note (optional "From" name, mood, message) with a **voice note or photo**. Notes are loaded from the server and shown on the page.
- **Creator can add/customise:** names, love date, personal message, wish message (with an "AI Magic" option); cover plus up to 4 home photos; up to 10 gallery photos, each with a letter and crop/zoom; quiz questions; truth/dare cards; share photo; optional password.
  - Letter: YES (one letter for each gallery photo, plus the personal and wish messages)
  - Music/song: YES, but **fixed preset** romantic tracks (Perfect, All of Me, A Thousand Years, Thinking Out Loud, Until I Found Her, Lover…). There is no music step in the editor, so the creator cannot choose or upload.
  - Voice: the creator records nothing. The recipient or other visitors CAN record voice (Truth or Dare answers and Notes).
  - Video: NO
  - Photos: YES. Gallery up to 10, plus a cover and up to 4 home photos.
  - Countdown/date: count-up since the love date (not a countdown)
  - Password: YES (optional)
  - Themes/colours: NO
- **Notes:** There is **no spin wheel**. `spinItems` exists in the data type, but no component renders it and the editor has no field for it. The creator cannot change the songs. The voice features belong to the recipient or visitors, not the creator. Note: the config's tab list omits Notes, but the live nav (TABS) includes it.

---

---

## /darling: My Darling
- **Tier:** normal. **Audience:** romantic partner (category gf; "velvet letter from my heart to yours").
- **Recipient experience (tab-based: Home · Wish · Photos · Music · Games · Notes)**, after a welcome overlay. It is the same structure as love-gf with a dark rose/velvet look:
  1. Home: names, personal message, wish, 1 cover photo and a "together" elapsed timer from the love date.
  2. Wish message.
  3. Photos: up to 10, each with a love letter.
  4. Music: a fixed preset playlist (the same 6 romantic songs as love-gf).
  5. Games: a quiz and Truth or Dare. The recipient can answer with a recorded voice clip or a photo. Game history is saved.
  6. Notes: visitors leave notes with an optional name, mood and message, plus a voice note or photo.
- **Creator can add/customise:** names, love date, personal and wish messages (with an AI Magic option), 1 home/cover photo, up to 10 gallery photos with a letter each, quiz, truth/dare cards, share photo, optional password.
  - Letter: YES
  - Music/song: YES, fixed preset. The creator cannot pick or upload.
  - Voice: the creator records nothing. The recipient or visitors can record (games and Notes).
  - Video: NO
  - Photos: YES. Up to 10 gallery photos plus 1 cover.
  - Countdown/date: count-up since the love date
  - Password: YES (optional)
  - Themes/colours: NO (one dark theme)
- **Notes:** **No spin wheel**, for the same reason as love-gf (`spinItems` is unused). There is only 1 home photo, whereas love-gf has up to 4. The songs are not creator-chosen.

---

---

## /capsule: Capsule
- **Tier:** normal. **Audience:** a couple writing **together**. Two named people each write their own predictions ("Hand the phone over for the other half"). The code treats break-ups and solo opening as normal outcomes.
- **Recipient experience (stateful screens, not a one-way gift; nav reads Write · The Seal · The Wait · Verdicts · Share):**
  1. Write: each partner writes 4–8 predictions blind to the other, each with a confidence level (word labels such as "hunch"), and can mark one as a wildcard.
  2. Seal ceremony. For 24 hours after sealing, each side can still amend (capped at the open date). After that, nobody can read the contents, not even the author.
  3. Waiting screen, revisited over the year: a countdown to the open date, prediction counts per person, the stake and the keepsake count. No prediction text is shown.
  4. Opening ceremony (on or after the open date). It needs both people, with a solo fallback after 15 minutes: 3-2-1, the seal cracks, and the "context snapshot" (city written from, a one-line note about life then) appears first.
  5. Judging: one card at a time. Both people vote right or wrong without seeing the other's vote. A split vote is marked "disputed".
  6. Scorecard: who was more wrong owes the stake. Then a share card.
  7. Keepsakes: photos (polaroid, film-strip or pressed-flower frames) and GIFs. Last comes the letter, behind a playful seal with custom "words on the seal" and a break-seal button.
  - Solo and declined paths drop the score, the stake and the share card.
- **Creator can add/customise:** capsule theme (rust, chrome, garden, stardust); both names; open date (today or later; "a year is the sweet spot"); stake (required); predictions; a city and one line about now for each person; up to 10 photos with a memory on the back; GIFs from a picker; a letter of up to 1,500 characters; the seal question and button text.
  - Letter: YES (one shared letter, read last)
  - Music/song: NO. Only synthesized sound effects (thunk, tones).
  - Voice: NO
  - Video: NO (GIFs only)
  - Photos: YES, up to 10
  - Countdown/date: YES. A countdown to the open date, which is locked until then.
  - Password: **no PasswordSetter seen**. The "lock question" is just seal wording and does not act as a password.
  - Themes/colours: YES, 4 capsule themes
- **Notes:** This is not a surprise gift you send. Both partners write, and both open it about a year later. It cannot be opened early by anyone. The "lock question" is not a password. There is no music, no voice and no video. Config preview text shows "sealed until 14 March 2027", which is only a sample date.

---

---

## /rewind: Rewind
- **Tier:** normal. **Audience:** romantic partner (couple archetypes, "your couple aura"). The copy uses Indian references (Bollywood, chai, Maggi placeholders).
- **Recipient experience:** a fake music-streaming app shell called "Lovify". It has a "Your Rewind is here" banner, a playlist of their songs, and Liked Songs (the photos, each with a note as "lyrics"). From there, a **tap-through full-screen story** plays: tap right for next, left for back, hold to pause. The slides, in order: intro, the start date, minutes together, seasons (counts winters, **monsoons, Diwalis, Holis**), top genre, top songs, #1 song, top places, top reasons, moments (photos), jokes (sender-written stats), "top 0.01% of fans", build-up, **couple archetype verdict** (e.g. "THE 3 AM OVERTHINKERS"), outro, then a summary card to share or screenshot. A hidden "bonus track" opens the **letter**. The letter can be gated behind a question whose "Skip" button runs away.
- **Creator can add/customise:** your name and photo, their name and photo, the start date (all stats are computed from it); up to 10 memory photos with notes; top 5 songs (typed as "title — artist"); playlist name; letter (up to 2,000 characters); optional lock question and yes-button text. Under "fine-tune": archetype quiz answers (6 questions), up to 4 genres, up to 5 places, 5 reasons, custom stat jokes, the fan line, the closing line, an optional **audio link (https .mp3)**, and an optional password.
  - Letter: YES (the "bonus track")
  - Music/song: songs are **text only**. Real audio plays only if the creator pastes an https .mp3 link. There is no upload or library. Left empty, the story plays its own small sound effects.
  - Voice: NO
  - Video: NO (an animated story, not video)
  - Photos: YES. Up to 10, plus 2 profile photos.
  - Countdown/date: no countdown. A count-up of stats derived from the start date.
  - Password: YES (optional, separate from the playful lock question)
  - Themes/colours: no picker. The colours come from the archetype.
- **Notes:** It imitates a Spotify-Wrapped-style app called "Lovify". Do not call it Spotify-connected, because no streaming integration was seen. The season stats count Diwalis, Holis and monsoons, which is India-centric, so be careful in US copy. The songs listed are titles, not playable tracks, unless a .mp3 URL is supplied. Every number comes from one date, and nothing is typed in except the jokes.

---

## /photo-puzzle — The Last Piece
- Tier: normal. Audience: romantic partner (the copy and demo are a couple: "I cut us into pieces").
- Recipient experience (linear):
  1. Hello screen: "I turned us into a puzzle". It shows a scrambled preview with the bottom-right piece missing ("I kept it").
  2. A real sliding-tile puzzle, 3×3, 4×4 or 5×5 (the creator picks the size). When it is solved, the last piece flies into the gap and confetti plays.
  3. The memory photos snap together as a jigsaw. Tapping one shows the note behind it.
  4. The letter, gated by the lock question, opens with confetti.
  5. The whole photo, the solve stats, the GIFs and a sign-off line.
- Creator can add/customise: their name and the recipient's name; one puzzle photo (crop/zoom); difficulty (Easy 3×3 / Medium 4×4 / Hard 5×5); the "when the last piece lands" line; the closing sign-off; memory photos with notes; up to 3 GIFs; letter; lock question/answer; theme ("vibe"); password.
  - Letter: YES (up to 1,500 chars, lock-question gate)
  - Music/song: NO. Only synthesized tile-click and chime sound effects, with a mute toggle.
  - Voice recording: NO (not by the creator, not by the recipient)
  - Video: NO
  - Photos: YES. 1 puzzle photo plus up to 10 memory photos.
  - Countdown/date: NO
  - Password/lock: YES (optional page password, plus the letter's lock question)
  - Multiple themes/colours: YES. 4 themes: Cozy Table, Pastel Dream, Midnight Glow, Cherry Blossom.
- Notes: it is a sliding-tile puzzle, not a drag-and-drop jigsaw. Only the memory section uses jigsaw-style pieces, and those are decorative/tappable, not a second puzzle. The creator chooses one difficulty; the recipient cannot change it. Old pages built as jigsaws are mapped onto the sliding sizes.

---

## /searched — Searched
- Tier: normal. Audience: romantic partner (copy: "No, I didn't mean anyone else"; demo couple Meera & Arjun).
- Recipient experience: two screens, like a real search engine (a parody brand with no real marks).
  1. A doodle home page. Their name is the wordmark, and the joke autocomplete appears as they type (up to 6 suggestions, each starting with their name).
  2. A results page with 7 tabs: "About N results", a streaming "AI Overview" with key points, a knowledge panel (facts, "people also search for", reviews), blue-link results that open a fake page, People Also Ask (opening one reveals more), Top Stories, an Images pack, Videos, "Places we've been" map pins, and related searches.
  3. "I'm Feeling Lucky" or the #1 result opens the letter full-screen.
- Creator can add/customise: every text block. That covers autocomplete (≤6), doodle title, "Did you mean", result count and seconds, the AI Overview plus ≤5 points, the knowledge panel (subtitle, description, ≤8 facts, ≤6 "also search for"), ≤5 reviews, ≤8 results, ≤8 PAA, ≤5 stories, ≤4 videos, ≤5 places, ≤8 related searches. It also covers photos, letter, lock question/answer and password.
  - Letter: YES (lock-question gate)
  - Music/song: NO. No audio of any kind in the code.
  - Voice recording: NO
  - Video: NO. The "Videos" pack and its player show a photo slowly zooming, with the note typed as subtitles.
  - Photos: YES (Love Kit list, max 10). They fill the image pack, the panel collage and the video thumbnails.
  - Countdown/date: NO
  - Password/lock: YES (optional password, plus the letter lock question)
  - Multiple themes/colours: NO (one light layout)
- Notes: it is a parody. No real search-engine name or colours are allowed (the code enforces this), so a writer should not say "Google-themed". The voice-search mic is decoration. There is no real search; every result is written by the creator.

---

## /product — Product
- Tier: normal (config title "Product"; the code calls it a "premium redesign", but the title has no Premium/✦). Audience: romantic partner. The copy is written as "her" listed by "him", but no setting enforces gender.
- Recipient experience (a scrolling page, not linear): a fake marketplace listing ("loveकार्ट" wordmark). It has a photo gallery, title, store link, star row, price (a text field, so "∞" works), deal badge, stock and delivery lines, mood "variants" that swap the hero photo, offer cards, "About this item" bullets, a spec table, "Frequently bought together", "From the manufacturer", Q&A, "Customers say" and reviews. Add to Cart flies her photo into the cart. Buy Now → checkout → "Place your order" ends on a success screen that opens the letter. The letter also waits in a corner.
- Creator can add/customise: first and last name; photos (max 8, crop/zoom); title, store name, price and struck-through MRP, deal badge, bought line, stock line, delivery promise; ≤10 bullets, ≤20 specs, ≤4 bundle items, ≤12 Q&A, seeded reviews (≤40 total), ≤6 variants, ≤4 offers, "Customers say" text and tags; the about section; the prompt friends see on the review link; letter plus lock question/answer; password.
- Contributor route `/product/review/[token]`: the creator shares a separate link. Friends need no signup and fill 4 fields: stars, headline (60), review (200) and name (30). Reviews arrive as **pending**, and the recipient sees one only after the creator approves it. The friend link cannot open the gift itself.
  - Letter: YES (lock-question gate)
  - Music/song: NO (no audio in the code)
  - Voice recording: NO
  - Video: NO
  - Photos: YES, max 8 in the gallery (the config's bodyText says "five photos", but the code allows 8)
  - Countdown/date: NO (the delivery line is free text)
  - Password/lock: YES (optional password, plus the letter lock question)
  - Multiple themes/colours: NO
  - Extra: a 9:16 share card image for the creator's status (ShareCard)
- Notes: nothing can actually be bought. The price is free text. Friends' reviews are real but moderated. The copy never names the marketplace, so don't call it "Amazon-style" as a product claim.

---

## /us — Us
- Tier: normal. Audience: romantic partner (the couple's "own account": "Long-term situationship (official)").
- Recipient experience (non-linear, an app you explore): a profile clone of a photo-sharing app ("us." wordmark). It has the avatar with a story ring and note bubble, bio, stats, "Followed by", story highlights (tap to open stories), a photo grid, and posts that open with carousel photos, captions, location, likes and comments, plus double-tap hearts. It also has a DM thread, and a "Following" button that will not let you unfollow. The letter pops from the bottom-right corner with an unread badge and is gated by a question whose "no" button runs away.
- Creator can add/customise: their name and the recipient's name, handle, display name, category line, bio (≤6 lines), link (any https URL, e.g. a playlist), profile photo, note bubble, stats, followed-by handles; posts (max 18, each with up to 4 extra carousel photos, a caption, location and ≤8 comments written by the creator); highlights (≤8, each with ≤8 slides with caption text); the DM messages (alternating lines); letter; lock question plus the yes button label; password.
  - Letter: YES (gated question; the "no" button runs away)
  - Music/song: NO. The bio link can point to an external playlist, but nothing plays on the page.
  - Voice recording: NO
  - Video: NO. The data has an `isVideo` flag, but it only draws a video glyph on a photo.
  - Photos: YES. Up to 18 posts × 5 photos, plus highlight slides and the avatar.
  - Countdown/date: NO
  - Password/lock: YES (optional password, "private account", plus the letter question)
  - Multiple themes/colours: NO
- Notes: the "comments from friends" are written by the creator. There is no contributor link on this template. It is not a real Instagram account (the brand names are banned in the code).

---

## /loveflix — LoveFlix
- Tier: normal (title "LoveFlix", no Premium/✦; the code comments call it "v2 (premium)"). Audience: romantic partner.
- Recipient experience: profiles → intro sting → browse ⇄ details → player → finale → credits → back to browse.
  1. "Who's watching?": the recipient's tile, the sender's tile, and an optional third locked joke profile ("Our future cat").
  2. A logo sting, then the browse screen: a billboard for the show (title, tagline, match %, maturity rating, genres) and rails: episodes, Top 10 reasons (big numerals), inside jokes, "Coming Soon" plans, My List and likes.
  3. The player: each episode is a **photo** with a slow push-in and the creator's lines as subtitles. It has a maturity card, Skip Intro, a scrubber, an autoplay-next countdown and "Are you still watching?".
  4. After the last episode come a finale text, a finale question button, and credits. The letter waits in a corner from the catalogue onward.
- Creator can add/customise: the recipient's and sender's names and profile photos, a third profile, show title, tagline, billboard photo, match %, rating plus content warnings, seasons, year met, ≤4 genres, ≤6 episodes (photo, title, synopsis, subtitles), 10 reasons, ≤8 inside jokes, ≤6 plans, finale text plus question, letter (2,000 chars), lock question/answer, password.
  - Letter: YES (lock-question gate)
  - Music/song: NO song choice or upload. Only synthesized UI sound effects (no audio files), muted until the recipient opts in.
  - Voice recording: NO
  - Video: NO. The "episodes" are photos with subtitles; there is no `<video>` in the player.
  - Photos: YES. Up to 6 episode photos, the billboard photo and 2 profile photos.
  - Countdown/date: only the 6-second "next episode" autoplay countdown inside the player. There is no event or date countdown.
  - Password/lock: YES (optional password, plus the letter lock question)
  - Multiple themes/colours: NO (one dark streaming look)
- Notes: it is not Netflix (the code bans the name and the red). There are no real video clips and no branching "choose your path" in v2; v1 pages had branches, which are now mapped onto episodes.

---

## /watch — Watch
- Tier: normal. Audience: romantic partner ("the video you made her"). The copy assumes a male sender and a female recipient, but no setting enforces it.
- Recipient experience (scrolling watch page): a video player, title, channel row with a subscribe button, like pill, a collapsible description with clickable chapter timestamps that seek, a pinned comment, the comment list, an "Up next" column of memories and a vertical "Moments" shelf. After playback there is an end screen with an up-next countdown. The letter pops in from the bottom-right corner, gated by a question whose "no" button runs away.
- What plays: by default a **photo film**. The creator's photos play in a custom player, one photo per chapter, with caption lines typed over each. If the creator pastes a **YouTube link** under "Use a real video instead", that video plays in an embedded YouTube player.
- Creator can add/customise: their channel name and handle, her name, video title, views, posted date, likes, subscribers; photos (max 10, crop/zoom, a caption per photo); chapters (≤24, title plus caption); description intro and outro; seeded comments (≤60, ≤6 replies each) and a pinned comment; up-next memories (≤12); the prompt shown to friends; letter plus lock question/answer; password ("Visibility" step).
- Contributor route `/watch/comment/[token]`: a separate link for friends, no signup, 2 fields (comment plus name). Comments land **pending** and appear only after the creator approves them. The link cannot read the gift.
  - Letter: YES (gated question)
  - Music/song: NO. The photo film is silent. Sound only comes with a YouTube video the creator links.
  - Voice recording: NO
  - Video: LINK ONLY. A YouTube link is embedded; there is no video file upload (the editor dialog is titled "Upload your video", but it takes photos and a link).
  - Photos: YES, max 10 (at least one photo is required unless a video link is given)
  - Countdown/date: only the up-next autoplay countdown after the film ends
  - Password/lock: YES (optional password, plus the letter question)
  - Multiple themes/colours: NO
  - Extra: a 9:16 share card for status posts
- Notes: don't say "upload your video". The only real video is a pasted YouTube link. The comment section is moderated. The template avoids YouTube branding outside the embedded player.

---

## /dedication — Dedication
- Tier: normal. Audience: romantic partner ("A radio show made for one person"; love-song library; love letter).
- Recipient experience (linear; the code calls it "audio-first"):
  1. Tuning: they drag a dial through live-generated static until they lock onto the station frequency (e.g. "98.3", which could be the date they met). Releasing the dial starts the show.
  2. Playing, segment by segment in the creator's running order: the **creator's recorded voice** (an RJ intro with optional captions and real VU meters); **songs** that play in a visible YouTube player set into the radio's face, each with an on-screen dedication ("This one goes out to…"); and **video clips the creator uploaded**, which play on the radio screen with sound. The creator's photos, each with a small letter, drift across a reel.
  3. Sign-off: the screen dims, a sign-off card appears, and a printable "request slip" can be saved as a PNG. There is also a share button and a "Call back" option (see Notes).
  4. The love letter opens once they tune in. It sits beside the radio on desktop and in an envelope in the corner on phones.
- Creator can add/customise: station name plus frequency; sender and recipient names and cities; up to **8 segments**, each one of: a voice segment (recorded in the in-browser Recording Booth or uploaded as an audio file, max 3 minutes, optional caption); a song (picked from a built-in library of 15 English/Hindi love songs, or any YouTube / YouTube Music link, with optional start/end seconds); or a video clip (uploaded mp4/mov/webm, max 3 clips, about 10 MB each). It also covers photos (max 12, each with a caption and a small letter, crop/zoom), sign-off text, the love letter and a password.
  - Letter: YES. There is no lock-question gate; it unlocks when the station is found.
  - Music/song: YES. The creator picks from the library or pastes a YouTube link; there is no song file upload.
  - Voice recording: YES for the creator (in-browser mic recorder with a countdown and limited retakes, or an audio file upload). The recipient can record a "call back" reply, but delivery is **stubbed in the code**: it is not sent anywhere.
  - Video: YES. Up to 3 uploaded clips (a real file upload), plus the YouTube player for songs.
  - Photos: YES, max 12
  - Countdown/date: the Booth recording countdown is creator-side only. There is no event countdown. The frequency can encode a date as a number.
  - Password/lock: YES (optional password, "leave blank for no lock")
  - Multiple themes/colours: NO (one vintage-radio look)
- Notes: this is the only template in this batch with real voice recording and real video upload. Don't promise the recipient can send a voice reply back, because it isn't delivered. Songs must be YouTube links or picks from the library.

---

## /call — Caller ID
- Tier: normal. Audience: romantic partner. The copy defaults to her calling him ("What she called to say"), but the names are free text.
- Recipient experience:
  1. Incoming call: a full-screen caller photo, name, number, location, verified check, top crowd tag, a pinned "call reason", and a generated ringtone (synthesized tones, no audio file). If they decline, the screen goes dark and the call comes back as "Incoming call (2)"; after the 4th decline it answers itself.
  2. Connected: a call timer and waveform. The creator's message arrives as a live **text** transcript, one line at a time, with memory photos "shared while on call" dropping in between lines. The six call buttons each do something small.
  3. Ended: a caller-ID profile card (tags, a 0% spam meter, "saved as", "who viewed your profile", shared media) and a call log where each entry is a memory. The letter is presented as a "voicemail" (text), gated by the lock question.
- Creator can add/customise: caller name, photo (crop/zoom), number, location, carrier; the recipient's name; "saved as"; call reason; spam score (0–100) and verified flag; ≤12 tags with counts; message lines (≤10); call log (≤20 entries, each missed/incoming/outgoing/rejected with time, day, duration and note); "who viewed" line; memory photos (max 10); friends' prompt; letter plus lock question/answer; password.
- Contributor route `/call/tag/[token]`: friends open a separate link, see the existing tags as chips (tap to vote) or type a new tag, and add their name. Two fields, no signup. Tags land **pending** in the creator's moderation queue and show on the card only after approval.
  - Letter: YES (shown as a text "voicemail", lock-question gate)
  - Music/song: NO (only a synthesized ringtone)
  - Voice recording: NO. The data model has a `voiceUrl` field, but the editor has no recorder or upload and the page never plays it.
  - Video: NO (the "video" call button is a joke button)
  - Photos: YES. 1 caller photo plus up to 10 memory photos.
  - Countdown/date: NO
  - Password/lock: YES (optional password, plus the letter question)
  - Multiple themes/colours: NO
  - Extra: share card
- Notes: no real phone call or voice note is involved. The "message" and the "voicemail" are text. It is a Truecaller-style parody with its own "Sacch" brand; the real name and blues are banned in the code.

---

## /catch — Catch
- Tier: normal. Audience: romantic partner (levels are "talking stage → situationship → hard launch"; "Player 2, forever").
- Recipient experience:
  1. Title screen ("CATCH!" with the creator's ribbon line), then a short countdown and a first-run tutorial.
  2. An arcade game: **their face** (a photo the creator uploads, or a drawn face) is the catcher. They catch falling objects that each carry one line of the letter, plus memory polaroids and hearts, and dodge petty "ick" chat bubbles ("k", "seen 9:41 PM"). There are 3 lives, combos, power-ups and 3 levels. A run lasts 30, 45 or 60 seconds (the creator picks).
  3. Results: the score and high score (stored locally) and the assembled letter. Missed lines can still be tapped to reveal; the game is never a gate. The memory gallery holds all the photos.
  4. The main letter waits in a corner envelope throughout, with its own "LEVEL COMPLETE" reveal and an optional lock question.
- Creator can add/customise: names; face photo (crop/zoom); ribbon tagline; 6–14 letter pieces (emoji, object label, line); 0–6 things to dodge (emoji plus label); memory photos (max 10, caption plus note); closing line; main letter; lock question/answer; game length; password.
  - Letter: YES. It comes in two parts, the line-by-line pieces and a separate main letter (lock-question gate).
  - Music/song: NO song. Only synthesized game sound effects with a mute toggle.
  - Voice recording: NO
  - Video: NO
  - Photos: YES. 1 face photo plus up to 10 memory photos.
  - Countdown/date: only the game's pre-start countdown and its run timer. There is no date countdown.
  - Password/lock: YES (optional password, plus the letter question)
  - Multiple themes/colours: NO
- Notes: missing pieces never locks the letter ("Nothing was ever locked"). The "Save" tab in the config is a gallery label; no export/download code was seen in the template folder.

---

## /hold-my-hand — Hold My Hand
- Tier: normal. Audience: a romantic partner. Config type is `love`, the gallery is "photos of you two" and the copy says "hold my hand?". Nothing in it is written for friends or family.
- Recipient experience:
  1. Cover: "Press and hold. Don't let go." They tap "Start holding".
  2. They press and hold the screen. A progress ring fills while their main photo slowly comes into focus, with a heartbeat pulse and haptics. The heartbeat sound is synthesized and stays off until they turn it on with a toggle.
  3. Timed "hold lines" appear while they hold, and "ghost fragments" (pieces of the letter) surface about every 12 s of progress.
  4. If they let go, progress drains and a "release line" shows (e.g. "come back? 🥺"). They hold again to continue.
  5. In evil mode, 5 s before the end a bait line appears ("okay, you can let go now."). Letting go then drains progress 5× faster for 2 s.
  6. When they finish, the letter opens ("You held on"), followed by the memory cards (photos with notes).
  7. Save tab: a 9:16 result card PNG for stories, showing the photo, hold time, a "grip rating" and the first line of the letter. A skip control also exists.
- Creator can add/customise: their name, your name, main photo (crop/zoom), hold duration (20 s / 30 s / 60 s / 90 s / 2 min presets), mode (kind or evil), hands (1, or 2 = two fingers at once), lines while they hold (each set to a second), lines when they let go, ghost fragments, main letter, gallery of up to 6 photos each with a note (up to 600 chars), optional password.
  - Letter: YES
  - Music/song: NO song. The only sound is a synthesized heartbeat thump.
  - Voice recording: NO (neither creator nor recipient)
  - Video: NO creator video. A built-in decorative holding-hands loop plays in 2-hand mode.
  - Photos: YES, 1 main photo plus up to 6 gallery photos
  - Countdown/date: NO calendar countdown. The hold timer is the only timer.
  - Password/lock: YES, optional page password
  - Themes/colours: NO theme picker
- Notes: The 60 s figure is the default. The creator can pick 20 s to 2 min. "Top 12% of everyone who tried" is fixed final-screen copy, not real stats. On a laptop the recipient holds Space and clicks.

---

---

## /vending-machine — Affection Dispenser
- Tier: normal. Audience: a partner. Config type is `love` and the placeholder reads "ONE THING YOU LOVE ABOUT HIM". The machine-name hints (HUG DISPENSER, REGRET VENDOR CO.) are jokey, but every slot type is romantic.
- Recipient experience:
  1. Sound prompt. The page is muted by default and the machine asks once whether to turn sound on. Sound effects are synthesized (motor, thunk).
  2. A vending machine with 18 slots (A1–C6) and credit at zero.
  3. They earn credit by typing answers to the creator's prompts (up to 100 chars each) in a box below the machine. A notice says answers go only to the sender. After 3 answers a free credit unlocks.
  4. They punch a code on the keypad (row letter, number, ENTER). The coil turns and the item drops into the tray.
  5. The item opens as a coupon showing the slot's full text. The coupon can be downloaded as an image.
  6. Slot A1 is reserved and never vends ("THAT ONE'S MINE."). One slot the creator picks jams on purpose. Shaking the phone (motion permission is requested on a tap) or tapping knocks it loose.
  7. Limited-edition memory cards: photo trading cards that flip to show a note, with a GIF sticker.
  8. A receipt prints the creator's letter.
- Creator can add/customise: machine name, their name, your name, machine style (4 themes: Retro Arcade, Tokyo Night, Pastel Kawaii, Chrome Future), all 18 shelves (kind = compliment / memory / voucher / empty, shelf tag up to 22 chars, coupon text, price, sold out, which one slot jams), credit prompts, display idle messages, up to 3 GIF stickers, up to 10 photo memory cards (caption + note), letter (up to 1500 chars, printed on the receipt), optional password.
  - Letter: YES (on the receipt)
  - Music/song: NO. Synthesized sound effects only.
  - Voice recording: NO
  - Video: NO creator video. GIF stickers can be .webm loops.
  - Photos: YES, up to 10
  - Countdown/date: NO
  - Password/lock: YES, optional
  - Themes/colours: YES, 4 machine styles
- Notes: No real money or payment. The credit is earned by answering prompts, and the display shows "₹0.00". The on-screen copy says the recipient's answers go to the sender, but on origin/main the send is still a `TODO(server)`: answers stay only in the browser session. Do not claim the sender can read the answers.

---

---

## /one-in-a-hundred — One in a Hundred
- Tier: normal. The config title has no ✦, although the config emoji is "✦" and the copy is luxury-styled. Audience: a partner ("Together since", pet name, "Out of a hundred, I'd still choose you").
- Recipient experience (9 sections, in order, on a scrolling page):
  1. Case: a velvet case they press and hold on the latch for about 1.2 s to open (Enter on a keyboard). If the creator set an opening date, the latch is locked, shakes, and shows when it opens. It unlocks by itself at that time.
  2. Provenance plate: their numbered edition out of 100, assigned by the server when the page is published.
  3. Collection: the creator's photos shown as a private gallery.
  4. Letter in ink, plus an optional voice note from the creator. The music ducks while the voice note plays.
  5. A hundred little reasons (a reason bowl). Optional.
  6. Find the One: 100 hearts, one gold, which reveals a secret line. Optional.
  7. Our constellation: dated milestones. Optional.
  8. Holographic certificate, downloadable.
  9. Reply: "There is one of you." "Send a reply" opens WhatsApp with a prefilled message, or copies the text if the creator left no number. "Claim a number for someone" shows a live count of editions left.
  Background music stays muted until the recipient unmutes it.
- Creator can add/customise: for / from names, pet name, occasion line, velvet colour (midnight / oxblood / emerald), together-since date, lid photo, up to 12 photos (captions, crop), sticker photo, cute stickers on/off, the letter (at least 20 chars), sign-off, voice note, reasons (on/off; at least 5 if on), Find the One on/off plus secret line, constellation milestones (on/off; at least 3 dated if on), inscription, WhatsApp number, background music, opening date/time, recipient email for delivery, password (up to 32 chars).
  - Letter: YES
  - Music/song: YES. The creator picks from a built-in song list with preview, uploads an audio file, or pastes a URL. Silent is also allowed.
  - Voice recording: YES, the creator records in the browser (up to 90 s), or uploads an audio file. The recipient does not record.
  - Video: NO
  - Photos: YES, up to 12 plus a lid photo
  - Countdown/date: YES, a date lock ("The case opens on"). The latch shows the opening time. A ticking countdown display was not seen in code.
  - Password/lock: YES, optional password, separate from the date lock
  - Themes/colours: YES, 3 velvet colours
- Notes: "Edition of 100" is a per-design scarcity mechanic with a live counter. Each recipient gets a numbered copy; it is not a physical product. Email delivery is optional: the server emails the link at the opening time, or immediately.

---

---

## /date-invitation — The Invitation
- Tier: normal. Audience: a partner you are taking on a date. Config type is `love`, and the editor copy says "she never sees the next one early", so it assumes a female recipient in places.
- Recipient experience (the page changes with RSVP state and the clock; it is not one linear flow):
  1. Invitation: a card they must answer. Yes, no, or suggest another date. Only the recipient can answer, and the sender is emailed when they say yes.
  2. Declined: a warm ending. Reschedule: waiting on the sender. Expired: they never answered and the date passed (6 h after the start).
  3. Countdown: after a yes and before the start. Shows the meeting point (map), dress code, walking level, weather (Open-Meteo), a short prep list, a live countdown, and a share-plan sheet.
  4. Live, on the day: stops unlock one at a time. Each stop shows its name, address, arrive-by time, map, Directions link (Google Maps) and "why this place". Tapping "we're here" moves on.
  5. After: the route collapses into a timeline with real timestamps. Both people can pin up to 4 shared photos to stops. A 9:16 share card can be downloaded as a PNG.
  Their song plays from a spinning-record player in the corner. It starts muted until the first tap.
- Creator can add/customise: their name, your name, day and start time, total duration, dress code, walking level (minimal / some / a lot), note ("the ask"), meeting point (address, or paste a Google Maps link to fill lat/lng), 1–6 stops (name, address, arrive-by, time at stop, why, note; reorderable), closing line, song, optional password.
  - Letter: PARTIAL. There is a note/ask on the invitation and a closing line, but no long sealed letter.
  - Music/song: YES. The creator picks from a built-in library or pastes a YouTube link. It plays through a YouTube player. No file upload was seen.
  - Voice recording: NO
  - Video: NO. The YouTube player is audio-only as the "record label".
  - Photos: Creator: none in the form. The recipient and sender add up to 4 photos after the date.
  - Countdown/date: YES, a live countdown to the date start after the RSVP is yes
  - Password/lock: YES, optional
  - Themes/colours: NO picker (single night theme)
- Notes: There is no real booking or reservation integration. The stops are whatever the creator types. The weather is a real forecast for the meeting point. RSVP, check-ins and photos sync through a live API. The main file's header comment saying they "do not reach the sender" is out of date.

---

---

## /court-of-love — The Court of Love
- Tier: normal. Audience: a partner (plaintiff vs accused; "Certified Best Partner"). The content language can be English, Hindi or others, with right-to-left support.
- Recipient experience:
  1. Summons: an oath. The "No" button dodges 3 times, then gives up.
  2. Session: gavel bang.
  3. Hearings: one multiple-choice question per card, up to 10 questions with 4 options each.
  4. After each answer, a reaction screen: a GIF "court cam" polaroid plus the creator's handwritten line for a right or wrong answer. There is a short recess before the last question.
  5. Verdict: GUILTY (of being loved) if they score at least 80%. Otherwise a retrial ("You need N to win").
  6. Evidence: the creator's photos as Exhibit A, B, C, each opening to its memory note.
  7. Judgement: the main letter, sealed in wax, read after one last question.
  8. Certificate: a ₹100-style stamp paper to download.
- Creator can add/customise: plaintiff and accused names, headline, oath, questions (topic label, question, 4 options, correct answer or "all correct", right and wrong reaction lines), letter/judgement, photos with notes, GIFs, courtroom theme (Supreme Court, Pink Court, Night Court, Old Parchment), signature name, certificate title, optional password. There is also an AI option, "Tell the Court your story": the creator writes a free-form story in any language and the server drafts the whole case file as editable text.
  - Letter: YES (wax-sealed judgement)
  - Music/song: NO
  - Voice recording: NO
  - Video: NO creator video. Built-in GIFs are .mp4.
  - Photos: YES. The count limit comes from the shared love editor (code max 10).
  - Countdown/date: NO. Only a short "tap to continue" dwell timer.
  - Password/lock: YES, optional
  - Themes/colours: YES, 4 themes
- Notes: Not legal, not real court. The stamp paper is decorative. `lockQuestion` and `lockAnswer` exist in the data, but the recipient view of this template does not use them.

---

---

## /legal-notice — Legal Notice
- Tier: normal. Config `type: "sorry"`, `category: "gf"`. Audience: a partner. Tone: playful, mock-legal grievance from the sender, e.g. "left on read for 6 hours" or "return of hoodie", with a 7-day deadline before it "escalates to your mother". Best fit for teasing after a small fight, a make-up message, or "you owe me" moments. It is not a heartfelt apology from the sender: the sender is the one making demands. The off-the-record letter is where real feelings or an apology can go.
- Recipient experience:
  1. Served: a stamp slams down ("YOU'VE BEEN SERVED") with a GIF. One button opens the notice.
  2. The notice: status stamp plus a countdown to the compliance deadline. A FINAL NOTICE fires on its own after the deadline.
  3. The facts: numbered recitals ("That …"), one card at a time.
  4. The demands: the recipient accepts or contests each one (with grounds) and can mark it complied. Responses are saved to the server on the live page.
  5. Evidence: photo deck as Exhibit A, B, C, each with a note.
  6. Off-the-record letter, opened from a sealed envelope behind a question button (default "…do you accept these terms and conditions? ⚖️" / "I accept, counsel 💖").
  7. Verdict: a certified copy of the notice paper, downloadable as a PNG.
- Creator can add/customise: your name/city, their name/city, advocate name, enrolment no., chamber, ref. no., dated (the deadline is set automatically to dated + 7 days), together-since, up to 10 recitals, up to 8 demands, escalation clause, fine print, photos with notes, up to 3 GIFs, letter, lock question and answer label, theme (Night Court, Case File, Pink Verdict, Love Noir), optional password.
  - Letter: YES
  - Music/song: NO
  - Voice recording: NO
  - Video: NO
  - Photos: YES. The form copy says "Up to 8", but the shared editor's code cap is 10.
  - Countdown/date: YES, a countdown to the 7-day compliance deadline
  - Password/lock: YES, optional password, plus the question gate on the letter (a tap, not a secret answer)
  - Themes/colours: YES, 4 themes
- Notes: It has no legal effect (the fine print says so). Formatting follows Indian legal-notice style, e.g. "27 (twenty-seven)", advocate enrolment numbers and a stamp-paper serial. The sender sees the recipient's accept/contest responses.

---

---

## /happy-anniversary — Happy Anniversary — Our Little Love Museum
- **Tier:** normal. **Audience:** a couple, dating or married ("They are your…": girlfriend / boyfriend / wife / husband / partner). Tone: Cute / Emotional / Funny.
- **Recipient experience:**
  1. A ticket booth: they tear the stub off an admission ticket.
  2. A clock room: they pull a lever and the years, months, days and hours together roll up, with fun stats.
  3. A portrait gallery: they swipe framed photos, each with a museum plaque (the caption).
  4. An audio guide: they tap exhibit numbers to read the relationship milestones **as text**.
  5. A restoration studio: they brush dust off the "first place" painting.
  6. A gift shop: each shake of a snow globe leaves one reason.
  7. A guestbook: the letter writes itself in.
  8. "The next exhibition": a promises poster and an optional date plan. The question has two buttons and both say yes.
  9. They unveil the "Masterpiece of the Year" award, with confetti, as a keepsake.
- **Creator can add/customise:**
  - 4 looks
  - tone and relation
  - together-since date (this also works out which anniversary it is)
  - ticket line
  - fun stat
  - up to 5 milestones
  - first-place title and memory
  - up to 4 reasons
  - up to 3 promises
  - date plan
  - question and yes-line
  - award title
  - letter
  - photos with captions
  - music (default: "Perfect")
- **Feature check:**
  - Letter: YES
  - Music: YES
  - Voice recording: NO
  - Video: NO
  - Photos: YES (up to 6)
  - Countdown/date: a time-together count-up only
  - Password/lock: NO
  - Multiple themes: YES (4)
- **Notes:**
  - The "audio guide" is text. There is no narration.
  - Both answer buttons say yes.

---

## /anniversary-premium — Anniversary ✦ Premium — The Book of Us
- **Tier:** ✦ Premium. **Audience:** girlfriend / boyfriend / wife / husband / partner. It works for dating and married couples.
- **Recipient experience:**
  1. An optional lock: a passcode (DD MM of the anniversary, with an optional hint) or a countdown that keeps the page sealed until midnight of a chosen day.
  2. Film-style opening titles: they pull focus on the names.
  3. They trace two paths to where the couple met.
  4. A time machine: they spin a ring of years, each chapter its own season with a photo.
  5. "Our firsts" as vinyl records they drop on a turntable.
  6. "The little things" hidden under items on a breakfast tray.
  7. A memory quilt: they stitch photo and reason patches.
  8. The letter as a book they page through.
  9. "Us, Wrapped": the couple's year in numbers (song, inside joke, custom stats, plus days, hours and sunrises).
  10. They flick promise lanterns into the sky.
  11. They raise the sun to reveal next year's plans.
  12. They answer the question by dragging their heart into the creator's.
  13. A Certificate of Forever plus an "Our Year in Numbers" story card.
- **Creator can add/customise:**
  - 4 looks
  - who it's for
  - anniversary date
  - met-on date
  - opening line
  - where and how they met
  - up to 6 chapters (with seasons)
  - up to 5 firsts
  - up to 6 little things
  - up to 8 reasons
  - our song (text)
  - most-said thing
  - up to 3 stats
  - up to 5 promises
  - up to 4 plans
  - question, next-date plan and yes-line
  - lock
  - letter (≤2,500 characters)
  - up to 10 photos
  - music
- **Feature check:**
  - Letter: YES
  - Music: YES (background song; "our song" itself is only printed text)
  - Voice recording: NO
  - Video: NO
  - Photos: YES (up to 10)
  - Countdown/date: YES (optional countdown lock, plus a time-together count-up)
  - Password/lock: YES (optional anniversary-date passcode)
  - Multiple themes: YES (4)
- **Notes:**
  - This is the only page in this group with a passcode or countdown lock.
  - The "vinyl records" play text memories, not audio.

---

## /streak — Streak
- Tier: normal. Audience: mostly a partner (config `love`, demo letters are romantic). One editor field is labelled "Friends since" and it shows on a "friendship profile", so a best-friend framing is plausible from the code. The default demo is romantic.
- Recipient experience (a parody camera-chat app styled after Snapchat with tabs, not linear):
  1. Opens on a camera screen. The viewfinder shows the creator's photos, not a live camera ("flip" cycles through them).
  2. Tap capture, add today's word in a caption band, optionally a secret line, then "Send To" the one friend. This is the daily check-in and it is saved to the server.
  3. When both people have checked in that day, a celebration plays and the streak count grows. A missed day pauses the streak and never breaks it. By design there is no countdown to midnight and no loss warnings.
  4. Other tabs: chat list and conversation (saved chat lines), stories and memories built from photos, map (your spot), friendship profile (usernames, zodiac signs, Bitmoji-style avatars), archive grid, a poem built from the daily words, and sealed milestone letters that open at 🔥 30, 100 and 365.
  Both people use the same page. The link's `?k=` token decides which side you are; a plain link is the recipient's side.
- Creator can add/customise: both names, usernames, avatars (presets) and profile photos, zodiac signs, starting streak days (0–999), friends-since date, time zone, map spot, saved chat lines, up to 10 photos (caption + note), main letter with lock question and "Yes" button label, milestone letters (30/100/365), weekly notes, optional password.
  - Letter: YES (main letter plus sealed milestone letters)
  - Music/song: NO
  - Voice recording: NO
  - Video: NO
  - Photos: YES, up to 10 plus 2 profile photos
  - Countdown/date: NO countdown (deliberately). The streak counts days.
  - Password/lock: YES, optional
  - Themes/colours: NO picker
- Notes: Not affiliated with Snapchat and does not connect to it. It is a lookalike. The camera never accesses the phone camera. The streak number can be seeded (e.g. 84) and is not imported from any app.

---

---

## /train-ticket — Train Ticket
- Tier: normal. Audience: a partner, especially long-distance ("the day you actually next meet", "Will you board this train with me? 🚆"). Up to 4 passengers can be named.
- Recipient experience:
  1. PNR status board: they tap "check PNR status" and the status flips WL → RAC → CNF. If the creator set a chart-prepared time, the board shows CHART NOT PREPARED with a countdown, and the server withholds names, seats, letter and photos until then.
  2. Your ticket: an e-reservation-slip style boarding pass with a live countdown to departure (the creator's real meet date).
  3. The journey of us: tap the train station to station along the creator's route of relationship milestones, with an optional "running late by …" delay.
  4. Window-seat memories: photo deck with notes.
  5. Sealed letter behind a question button ("Will you board this train with me?").
  6. Ticket to keep: save the PNG, with fare lines and fine print. Each GIF appears once as a reaction. Click sounds are synthesized.
- Creator can add/customise: PNR, train no./name, from/to station and code, departure and arrival (IST), chart-prepared surprise lock time, class, quota, 1–4 passengers (name, age, coach, seat, berth, status), fare lines, route stations, delay amount and reason, fine print, photos with notes, GIFs, letter, lock question and answer label, theme (Midnight Express, Chai Break, Monsoon Ride, Pink Sleeper), optional password.
  - Letter: YES
  - Music/song: NO
  - Voice recording: NO
  - Video: NO creator video
  - Photos: YES. The form copy says "Up to 8"; the shared editor's code cap is 10.
  - Countdown/date: YES, a departure countdown and an optional chart-time countdown/lock
  - Password/lock: YES, optional password, plus the server-side chart-time lock and the question gate on the letter
  - Themes/colours: YES, 4 themes
- Notes: It is not a real ticket, booking or IRCTC product, even though it uses IRCTC-style terms (PNR, WL/RAC/CNF, Tatkal). The countdown counts to the date the couple meets, not to a real train. Times are entered as IST.
