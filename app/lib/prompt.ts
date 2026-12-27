import type { KeywordRow } from "./types";

// ─────────────────────────────────────────────────────────────────────────────
// REAL SubhSandesh template/landing pages. The model MUST only link to URLs from
// this list (plus the site root + /templates) so every internal link in a blog
// actually resolves — never an invented/404 slug. Keep in sync with the live
// routes under client/app/(templates)/.
//
// ── "RESOLVES" MEANS 200, NOT 307 ───────────────────────────────────────────
//
// Checked 2026-09-02: ten of the twenty-six URLs in this list were 307 redirects
// onto five canonical pages, and they had been advertised to every writing agent
// as valid link targets. 41 of the 147 posts written so far (28%) carry at least
// one of them, and 7 posts link BOTH a redirect and its destination — the same
// page twice, under two different anchor texts, which wastes the link and lies
// to the reader about where it goes.
//
// Removed for that reason: /birthday-bestfriend, /birthday-friend,
// /birthday-parents (→ /birthday-gf); /anniversary-gf, /anniversary-parents,
// /valentine-gf, /valentine-bestfriend (→ /love-gf); /missyou-bestfriend
// (→ /missyou-gf); /sorry-gf, /sorry-friend (→ /apology-dashboard).
//
// The recipient-specific pages collapsed into one page per occasion, so there is
// no separate best-friend birthday page to link — link /birthday-gf and let the
// anchor text carry the recipient.
//
// Before trusting this list again, re-check it:
//   for p in $(grep -o 'SITE_ROOT}/[a-z0-9-]*' app/lib/prompt.ts | cut -d/ -f2); do
//     printf '%s %s\n' "$(curl -s -o /dev/null -w '%{http_code}' "https://subhsandesh.in/$p")" "$p"
//   done
//
// Still incomplete: 28 live routes under client/app/(templates)/ are absent from
// this list, so agents cannot link most of the site. Adding them needs a real
// description per template, not a guess.
// ─────────────────────────────────────────────────────────────────────────────
export const SITE_ROOT = "https://subhsandesh.in";

export const TEMPLATE_LINKS: { url: string; what: string }[] = [
  { url: `${SITE_ROOT}/templates`, what: "Browse all SubhSandesh templates (every occasion)" },
  { url: `${SITE_ROOT}/birthday-gf`, what: "Birthday surprise page for a girlfriend/partner" },
  { url: `${SITE_ROOT}/love-gf`, what: "Romantic 'I love you' page for a girlfriend/partner" },
  { url: `${SITE_ROOT}/darling`, what: "Dark, dramatic romantic page for a partner" },
  { url: `${SITE_ROOT}/bouquet-gf`, what: "Build-a-Bouquet: hand-tie a digital flower bouquet for a girlfriend/partner — pick from 12 blooms in colour or black-&-white, reshuffle the arrangement, add a card and a playful Deed of Devotion, then send a link that blooms open when tapped" },
  { url: `${SITE_ROOT}/missyou-gf`, what: "'I miss you' page for a girlfriend/partner" },
  { url: `${SITE_ROOT}/apology-dashboard`, what: "All-in-one apology / 'I'm sorry' page — the flagship, beautifully-animated make-up-and-say-sorry experience for anyone (partner, friend, family)" },
  { url: `${SITE_ROOT}/wedding-shaadi`, what: "Hindu wedding (shaadi) invitation page" },
  { url: `${SITE_ROOT}/christian-wedding`, what: "Christian wedding invitation page" },
  { url: `${SITE_ROOT}/christian-wedding-2`, what: "Christian wedding invitation page (alternate style)" },
  { url: `${SITE_ROOT}/shaadi-card`, what: "Animated shaadi/wedding invitation card" },
  { url: `${SITE_ROOT}/reception`, what: "Wedding reception invitation page" },
  { url: `${SITE_ROOT}/holi`, what: "Holi festival greeting page" },
  { url: `${SITE_ROOT}/eid-mubarak`, what: "Eid Mubarak greeting page" },
  { url: `${SITE_ROOT}/happy-rakshabandhan-to-brother`, what: "Raksha Bandhan (Rakhi) page for a brother — animated tilak/aarti/rakhi-tying scenes, photo, name and a shareable link" },
  { url: `${SITE_ROOT}/happy-rakshabandhan-to-sister`, what: "Raksha Bandhan (Rakhi) page for a sister — photo, name and a shareable link, for a brother sending to his sister" },
  // Added 2026-09-09. `what` is taken from the template's own config.ts
  // description, per the note below — not paraphrased from the slug.
  { url: `${SITE_ROOT}/happy-ganesh-chaturthi`, what: "Ganesh Chaturthi page the recipient performs themselves — they offer the durva, kumkum, flowers and modak, the aarti thali circles while Karpur Gauram plays, and they write their own prarthana back. Add your photo, your mandap, and a card for an Instagram story" },
  // Not a template — the written step-by-step guide for the page above, and the URL
  // the Ganesh walkthrough video points readers at. Listed here so a post may link it
  // as a real internal URL. Do NOT put it in batchMeta.templateUrls: those resolve to
  // Strapi template entries at publish, and no template corresponds to a guide page.
  { url: `${SITE_ROOT}/guides/happy-ganesh-chaturthi`, what: "The written build guide for the Ganesh Chaturthi page — step by step, with what to have ready before you start. Link it as a body reference for a reader who wants the detail, not as a related template" },

  // ── Added 2026-09-02. Every `what` below is taken from the template's own
  // `config.ts` description, not paraphrased from the slug, and every URL was
  // verified HTTP 200. These are novelty/keepsake pages, and several are JOKES
  // BY DESIGN — read the description before writing about one.
  //
  // Two deliberately EXCLUDED, and the reason matters:
  //   /kundli-milan   — "36-guna Ashtakoota compatibility report … astrologically
  //                      meaningless, statistically hilarious". The keyword
  //                      `kundli milan` carries serious matrimonial intent, so
  //                      pointing that searcher at a joke report is a Gate 5
  //                      failure. Reach this page via compatibility-quiz
  //                      keywords instead, never via astrology keywords.
  //   /court-marriage — "keepsake court-marriage certificate … not legally
  //                      binding". `court marriage` searchers want documents,
  //                      fees and the 30-day notice. Never target that intent.
  { url: `${SITE_ROOT}/court-of-love`, what: "The Court of Love — put a partner on trial in the cutest way: 10 funny questions, a penguin judge, and a signed stamp paper if they win the case" },
  { url: `${SITE_ROOT}/capsule`, what: "Capsule — you both write predictions about the next year, blind to each other; it seals, and a year later you open it together and score every one" },
  { url: `${SITE_ROOT}/photo-puzzle`, what: "The Last Piece — a photo jigsaw where each piece placed reveals a line of a letter and plays a note, and the final piece is not in the box" },
  { url: `${SITE_ROOT}/date-invitation`, what: "The Invitation — an invitation they must answer; a yes turns into a countdown, and on the day the plan unlocks one stop at a time while you are out" },
  { url: `${SITE_ROOT}/proposal`, what: "Will You Marry Me? — a proposal scrapbook of your story, ending in a YES button that grows every time they dodge it" },
  { url: `${SITE_ROOT}/dedication`, what: "Dedication — a radio show made for one person: they drag the needle through static, land on your station, and hear your real voice introduce the song" },
  { url: `${SITE_ROOT}/hold-my-hand`, what: "Hold My Hand — hold the screen for 60 seconds without letting go; let go and it drains, make it to the end and the letter unlocks" },
  { url: `${SITE_ROOT}/catch`, what: "Catch — a letter that falls from the sky one line at a time, caught with the recipient's own face; nothing is ever locked, each catch just adds a line" },
  { url: `${SITE_ROOT}/flags`, what: "Red Flag, Green Flag — one dating profile of your worst habits; they swipe left, right or 'it's complicated' and each direction reveals a different answer you wrote" },
  { url: `${SITE_ROOT}/streak`, what: "Streak — two people, one tap a day; the streak grows, each check-in keeps a word, and after a hundred days you have a diary neither of you meant to write" },
  { url: `${SITE_ROOT}/train-ticket`, what: "Train Ticket — a long-distance love letter disguised as a train ticket: check the PNR, watch the waitlist clear, read the running status of the relationship" },
  { url: `${SITE_ROOT}/challan`, what: "Challan — a mock traffic notice for the things they actually did ('illegal parking in your head since 2023'); they pay it or contest it" },
  { url: `${SITE_ROOT}/vending-machine`, what: "Affection Dispenser — a vending machine loaded with eighteen things you would never say out loud; they pay with a confession and punch a code" },
  { url: `${SITE_ROOT}/nutrition`, what: "Nutrition Facts — a nutrition label where the product is a person (serving size 1, calories ∞); tap any row and the sender explains why it is on the label" },
  { url: `${SITE_ROOT}/watch`, what: "Watch — gives a video you made a page of its own: a real player, a channel row, clickable chapters and a pinned comment" },
  { url: `${SITE_ROOT}/recharge`, what: "Recharge — a prepaid 'recharge' for a relationship: pick a plan from the grid, pay on a sheet that looks like the real thing, get a receipt" },
  { url: `${SITE_ROOT}/loveflix`, what: "LoveFlix — a streaming service with one show on it and your partner as the lead: browse the catalogue of your relationship, then play a branching episode" },
  { url: `${SITE_ROOT}/rewind`, what: "Rewind — your year as a story you tap through, every number worked out from one date, ending on which couple you actually are" },
  { url: `${SITE_ROOT}/searched`, what: "Searched — they type their own name into a search box and get joke autocomplete, a full results page about them, and a knowledge panel that is too accurate" },
  // Added 2026-10-12. Verified HTTP 200; `what` taken from the page's own meta
  // description. NOT yet a Strapi `templates` entry, so in batchMeta.templateUrls it
  // resolves as an amber "missing" warning until that entry is created.
  { url: `${SITE_ROOT}/dandiya-partner`, what: "Be My Dandiya Partner — an interactive Navratri invitation: nine diyas, a dhol-beat game, your photos in a garba circle and a cute Yes/No, ending in a downloadable Dandiya Pass" },
  // Added 2026-10-12. Both verified HTTP 200; `what` taken from each page's own
  // CreativeWork description. Seeded into the CMS template picker (dilse-cms 4541cf0).
  { url: `${SITE_ROOT}/happy-halloween`, what: "Interactive Halloween card they play: knock on a little haunted house, carve a pumpkin, read your letter by flashlight, brew a love potion and answer 'Will you be my boo?' — ends in a downloadable Boo License" },
  { url: `${SITE_ROOT}/happy-halloween-premium`, what: "Premium cinematic Halloween page: a ghost pops out of a mailbox with your letter, candy with sweet dares, ghosts hiding your photos, a love potion, a voice note and 'will you be my boo?' landing on your song's chorus" },
  // Added 2026-10-22. Verified HTTP 200; `what` taken from the page's own CreativeWork description.
  // Not yet seeded into the CMS template picker — run scripts/add-template.mjs for it, else relatedTemplates shows an amber "missing" warning.
  { url: `${SITE_ROOT}/happy-diwali`, what: "Interactive Diwali card they play: light a diya at their door, light a row of wish diyas, colour a rangoli, write with a sparkler, light a tray of crackers, open a red-and-gold liffafa and a box of mithai" },
  // Added 2026-12-16. Verified HTTP 200; `what` taken from each page's own description. Still hidden in
  // /admin/templates (release before publishing posts). Seeded into the CMS template picker 2026-12-18.
  { url: `${SITE_ROOT}/christmas`, what: "Interactive Christmas card they play: crack a North Pole wax seal, light their tree, catch presents full of Nice List reasons and read your letter under the star" },
  { url: `${SITE_ROOT}/christmas-premium`, what: "Christmas ✦ Premium (The Cosy Christmas House): they wipe the frost off a window, flip Snowy Day to Silent Night, open 8 photo baubles, build a snowman and read a candle-lit letter" },
  { url: `${SITE_ROOT}/christmas-ultra`, what: "Christmas ✦ Ultra (Our Christmas Sky): falling snow gathers into a Christmas tree of light hung with up to 12 of your photos, with 12 advent doors, a music box and a letter by reindeer" },
  // Added 2026-12-18. Verified HTTP 200; `what` taken from each page's own config.ts. Seeded into the CMS picker the same day.
  { url: `${SITE_ROOT}/happy-new-year`, what: "Happy New Year (Midnight With You): a heart-locket countdown to their own midnight, hearts they send into the sky, five little wishes in a jar, your year in polaroids and a letter with three promises" },
  { url: `${SITE_ROOT}/happy-new-year-premium`, what: "Happy New Year ✦ Premium (Our 2026, Our 2027): a rose-gold invitation to midnight, their name in the stars, a sparkler heart they trace, your year page by page, lanterns, a toast, your letter and your voice" },
  { url: `${SITE_ROOT}/happy-new-year-ultra`, what: "Happy New Year ✦ Ultra (Midnight, Together): for someone far away — two heart lockets for two cities, hearts sent across the miles, their name in the sky at midnight, 2027 bingo and letters that open later" },
  { url: `${SITE_ROOT}/legal-notice`, what: "Legal Notice — a mock formal notice served on your person; they must accept or contest every demand, with seven days to comply" },
  // ── Valentine Week (7–14 Feb). Added 2026-12-02. All 16 verified HTTP 200 and
  // present in the CMS template picker (category "Valentine"); `what` is taken
  // from each template's own config.ts description. Standard ($2) then ✦ Premium
  // ($4) per day. NOT /valentine-gf or /valentine-bestfriend — both still 307 to
  // /love-gf, so they are not separate pages.
  { url: `${SITE_ROOT}/happy-rose-day`, what: "Rose Day page: press and hold to grow a rose in your colour, pluck loves-me-not, open a wax-sealed letter" },
  { url: `${SITE_ROOT}/happy-rose-day-premium`, what: "Rose Day ✦ Premium (The Rose Garden): they tear open a seed packet with their name, water the sprout, pick its colour, play loves-me-loves-me-not, untie your letter, hear your voice, arrange your photos into a bouquet and say yes as roses bloom on your song" },
  { url: `${SITE_ROOT}/happy-propose-day`, what: "Propose Day page: a velvet ring box, your speech, a scratch-to-reveal question and a No button that runs away — you hear the YES" },
  { url: `${SITE_ROOT}/happy-propose-day-premium`, what: "Propose Day ✦ Premium (The Little Proposal): they knock on a little door, swipe your story cards, laugh at your rehearsal comic, find the ring in a gift box, hear your voice and say yes as your song's chorus lands, then sign an 'Officially Taken' certificate" },
  { url: `${SITE_ROOT}/happy-chocolate-day`, what: "Chocolate Day page: unwrap a box of chocolates — every piece hides a sweet reason, and the last one melts into your letter" },
  { url: `${SITE_ROOT}/happy-chocolate-day-premium`, what: "Chocolate Day ✦ Premium (The Sweetheart Chocolate Factory): a golden ticket to scratch, a box she fills with six reasons, her photo inside a giant chocolate bar, your photos dipped like strawberries, a catch game, a heart that melts into your letter, your voice, and a chocolate fountain on your song's chorus" },
  { url: `${SITE_ROOT}/happy-teddy-day`, what: "Teddy Day page: a claw machine rigged to win the teddy you named and dressed — it brings your letter" },
  { url: `${SITE_ROOT}/happy-teddy-day-premium`, what: "Teddy Day ✦ Premium (The Teddy House): a teddy arrives in a box and moves into a pastel house; they wake him with a heart, name and dress him, squeeze him to hear your letter, feed and tuck him in, and teddies rain into a heart around your photo on your song's chorus" },
  { url: `${SITE_ROOT}/happy-promise-day`, what: "Promise Day page: pinky swear, a jar of promises, and a love letter they sign as a stamp-paper contract" },
  { url: `${SITE_ROOT}/happy-promise-day-premium`, what: "Promise Day ✦ Premium (The Pinky Promise Club): they hook your pinky, pull promises from a jar of paper stars, sign the club rules, string a bracelet and open your diary; on your song's chorus a love lock clicks shut and every promise floats up as a lantern" },
  { url: `${SITE_ROOT}/happy-hug-day`, what: "Hug Day page: a cosy café with a Hug Menu, a squishy first hug and tear-off hug coupons" },
  { url: `${SITE_ROOT}/happy-hug-day-premium`, what: "Hug Day ✦ Premium (The Hug Passport): they collect every kind of hug — bear, back, twirl, pat-pat, long-distance — each stamped with one of your photos, then read your letter, hear your voice, redeem hug coupons and say yes as the last stamp lands on your song" },
  { url: `${SITE_ROOT}/happy-kiss-day`, what: "Kiss Day page (cute and family-safe): fill a kiss jar until it overflows, open a lipstick-sealed letter, scratch kiss coupons" },
  { url: `${SITE_ROOT}/happy-kiss-day-premium`, what: "Kiss Day ✦ Premium (Mwah Booth): a cute kissing booth — they kiss your photo, flip a kiss menu, decorate a photo strip of you two, catch flying kisses and say yes when a heart of lipstick prints fills the screen on your song's chorus" },
  { url: `${SITE_ROOT}/happy-valentines-day`, what: "Valentine's Day page (Our Valentine Night): a ticket, seven lanterns for the week, your Love Wrapped stats, a gift-box letter and the forever question" },
  { url: `${SITE_ROOT}/happy-valentines-day-premium`, what: "Valentine's Day ✦ Premium (Be My Valentine Carnival): a pastel funfair — she tears her ticket, pops balloons that spell your line, breaks a love meter, wins your photos from a gacha machine, rides a Ferris wheel of you two, reads your letter, hears your voice, and her YES lands on your song's chorus with heart fireworks" },
  // ── Valentine Week ✦ Ultra ("Paper Garden" style) + Fireflies. Added 2026-12-02;
  // all HTTP 200 on subhsandesh.in and seeded into the CMS picker; `what` is the
  // template's own description from client data/template-registry (origin/dev).
  { url: `${SITE_ROOT}/happy-rose-day-ultra`, what: "Rose Day ✦ Ultra (Seven Stems, Pressed for Keeps): an illustrated rose stall at 7am — they pull seven stems and read your line on each tag, wrap the bouquet, open your letter and voice, then press their favourite rose in a journal to keep" },
  { url: `${SITE_ROOT}/happy-propose-day-ultra`, what: "Propose Day ✦ Ultra (The Question I've Been Carrying): a coat pocket spills your photos and crossed-out rehearsal cards; they steady your hands, the box opens and your question writes itself in your own handwriting; they answer and sign" },
  { url: `${SITE_ROOT}/happy-chocolate-day-ultra`, what: "Chocolate Day ✦ Ultra (The Box of Us): a ribboned box under a glass cloche — they bite each piece to find a memory or a photo, dust cocoa over your names and hold the gold heart until it melts into your line" },
  { url: `${SITE_ROOT}/happy-teddy-day-ultra`, what: "Teddy Day ✦ Ultra (Stuffed With You): a flat plush on a tailor's table — they stuff him, give him a heart, sew the last stitch so he wakes on your song's chorus, hug him, name him and sign his adoption certificate" },
  { url: `${SITE_ROOT}/happy-promise-day-ultra`, what: "Promise Day ✦ Ultra (The Promise Garden): every promise is a seed packet — they plant and water them in a window box, weed out the worries, pull the sun through a year and watch your last bud open with your voice" },
  { url: `${SITE_ROOT}/happy-hug-day-ultra`, what: "Hug Day ✦ Ultra (Fold the Map): a hand-drawn map with a pin for each of you and the kilometres between — they follow your postcards, then fold the map until the pins touch and you two hug on the crease" },
  { url: `${SITE_ROOT}/happy-kiss-day-ultra`, what: "Kiss Day ✦ Ultra (Where I'd Kiss You), sweet and family-safe: they find where you'd kiss them on an illustrated portrait — cheek, nose, hand, then forehead — read your field notes and keep the Kiss Map" },
  { url: `${SITE_ROOT}/happy-valentines-day-ultra`, what: "Valentine's Day ✦ Ultra (The Book of Us): a linen pop-up book of your love story — where you met stands up, little things hide under flaps, a pull-tab lights the street for your question, and they write chapter five" },
  { url: `${SITE_ROOT}/fireflies-ultra`, what: "A Jar of Fireflies ✦ Ultra (Our Story, in Light): a fogged jar of fireflies — every photo is a light they find in a dark meadow, then every firefly blinks your code at once, the music drops, and your letter is written in light" },
  // Added 2026-12-26 from client main app/(templates): live (HTTP 200) templates missing above.
  { url: `${SITE_ROOT}/anniversary-premium`, what: "Anniversary ✦ Premium — The Book of Us — A cinematic anniversary storybook: film-style titles, two paths that meet, a time machine through every year, your firsts on vinyl, a memory quilt, the letter as a book, your year in numbers, promise lanterns and a Certificate of Forever." },
  { url: `${SITE_ROOT}/app`, what: "The Listing — Publish the person you love as a piece of software. Icon, developer line, a GET button, screenshots with captions, a stats strip, a description that expands, a changelog that gets steadily more unhinged, and reviews her friends actually write." },
  { url: `${SITE_ROOT}/birthday-premium`, what: "Birthday Surprise ✦ Premium — a pop-up birthday storybook — A premium birthday storybook they play: peel the cover open, blow a dandelion of wishes, ride a hot-air balloon over your story, win reasons from a claw machine, develop a photo-booth strip, bake a cake, scratch a golden ticket and get a stamped birthday passport. Four pastel looks." },
  { url: `${SITE_ROOT}/call`, what: "Caller ID — An incoming call from the one number they already know by heart. Full-screen photo, identification card, crowd-sourced tags, 0% spam, verified — and a call log where every entry is a real night." },
  { url: `${SITE_ROOT}/christian-wedding-invitation`, what: "Holy Matrimony Wedding Invitation ✝ — Christian Church Wedding — A Christian wedding invitation in ivory, sage and gold: guests break a wax seal on an envelope addressed to them, and the card opens onto a carved chapel arch crowned with white lilies, the cross in gold and a Bible verse. Then the engagement, the bridal shower, the Holy Matrimony and the reception, with maps and dress codes, 40 photos, RSVP per event, who to call and a blessings wall. The AI writes it." },
  { url: `${SITE_ROOT}/court-marriage`, what: "Court Marriage Certificate — A cute, funny court marriage at the Office of the Registrar of Hearts — objections read out and overruled, witnesses' ink drawing in, a REGISTERED stamp, your photos (each with a little letter), GIFs, a sealed love letter and a certificate you can save. 4 colour themes. Not legally binding. Emotionally, very binding." },
  { url: `${SITE_ROOT}/digital-bouquet`, what: "Digital Bouquet ✦ — Flowers That Never Wilt — Arrange a bouquet by hand, flower by flower: roses, peonies, tulips, sunflowers, lotus and more, each with its meaning. Wrap it, tie the ribbon, write the card and add your photos. They get it delivered, watch it bloom stem by stem, water it and keep it." },
  { url: `${SITE_ROOT}/floral-wedding-invitation`, what: "Pampas & Peony Wedding Invitation ✦ — Boho Floral, Every Function — A boho floral wedding invitation on handmade paper: guests break a wax seal on an envelope addressed to them, the card unfolds, pampas grass sways and the couple swings under a floral drape while gold line-art draws itself. Then every function with maps and dress codes, 40 photos you can resize, RSVP per function, who to call, a blessings wall and a downloadable card. Champagne, blush or powder; the AI writes it." },
  { url: `${SITE_ROOT}/garden-wedding-invitation`, what: "Mughal Garden Wedding Invitation ✦ — Gazebos, Peacocks & Every Function — A watercolour Mughal garden wedding invitation: clouds part over pink gazebos and chhatris, a peacock walks the hedge wall, lanterns sway and lotus fountains play while guests read your story, up to eight functions with maps and dress codes, 40 photos, RSVP per function and a blessings wall. Soft pastels; the AI writes it." },
  { url: `${SITE_ROOT}/happy-anniversary`, what: "Happy Anniversary — Our Little Love Museum — A tiny museum about the two of you: tear the admission ticket, pull the lever on your time-together clock, swipe your framed photos, listen to the audio guide of your story, shake a snow globe for reasons, and unveil their Masterpiece of the Year award. Four pastel looks." },
  { url: `${SITE_ROOT}/happy-birthday`, what: "Happy Birthday — a cute birthday surprise page — A birthday surprise they play: untie the gift ribbon, light and blow out the candles (even with the mic), cut the cake, pop balloons full of reasons you love them, unwrap coupons and wear a Birthday Queen crown. Four cake colours." },
  { url: `${SITE_ROOT}/kannada-wedding-invitation`, what: "Kannada Maduve Wedding Invitation 🌸 — Kannada Wedding, Every Function — A Kannada wedding invitation in Mysore-silk magenta and gold: guests break a wax seal and the card opens onto Srirangapatna across the Kaveri, with Shri Ganesha in gold and a Mysore silk border. Every function from the Nishchitartha and Arishina Shastra to the Kashi Yatre and the Dhare Muhurtha, with maps and dress codes, English and Kannada side by side, 40 photos, RSVP per function and a blessings wall. The AI writes it." },
  { url: `${SITE_ROOT}/kundli-milan`, what: "Kundli Milan — Cosmic Love Match — A cute, funny, totally unscientific kundli match for the two of you. The stars scan your birthdays, count up a sky-high guna score and decode 8 hilarious gunas — then your photos (each with a little letter), GIFs, silly remedies, a love letter and a certificate you can save." },
  { url: `${SITE_ROOT}/lotus-wedding-invitation`, what: "Lotus Temple Wedding Invitation ✦ — Lotus Pond, Gopuram & Brass Lamps — A South Indian temple wedding invitation in white, gold and lotus pink: brass lamps glow, lotuses bloom from a temple pond, gold string lights frame a Shri Ganeshay Namah opening and the gopuram rises over your muhurtham, then every function with maps, 40 photos, RSVP per function and a blessings wall. The AI writes it." },
  { url: `${SITE_ROOT}/malayalam-wedding-invitation`, what: "Kerala Kalyanam Wedding Invitation 🪷 — Malayalam Wedding, Every Function — A Kerala Hindu wedding invitation in kasavu ivory and gold: guests break a wax seal and the card opens onto the Malabar coast, palms and sails, with the nilavilakku and a kasavu border. Every function from the Nischayam and Ayaniyoonu to the Thalikettu and the Sadya, with maps and dress codes, English and Malayalam side by side, 40 photos, RSVP per function and a blessings wall. The AI writes it." },
  { url: `${SITE_ROOT}/marathi-wedding-invitation`, what: "Shubh Vivah Marathi Wedding Invitation 🦚 — Marathi Wedding, Every Function — A Marathi wedding invitation in Paithani magenta and gold: guests break a wax seal and the card opens onto Raja Ravi Varma, with Shri Ganesha in gold and a Paithani border. Every function from the Sakhar Puda and Halad to the Seemant Pujan, the Mangalashtak and the Shubh Vivah, with maps and dress codes, English and Marathi side by side, 40 photos, RSVP per function and a blessings wall. The AI writes it." },
  { url: `${SITE_ROOT}/miss-you-premium`, what: "Miss You ✦ Premium — a long-distance day, morning to sunrise — The premium long-distance surprise: open the curtains, tune a radio to their voice notes, a photo-booth strip, a picnic date, a tear-off countdown, a message in a bottle, synced heartbeats, your initials in the stars and an airmail postcard. Four pastel looks." },
  { url: `${SITE_ROOT}/miss-you`, what: "I Miss You — a cute long-distance love page — Tell them you miss them, the cute way: an incoming love call, your two cities on a map, a countdown to the day you meet, a jar of little things, open-when letters, a hug across the map and a “See you soon” boarding pass. Four dreamy looks." },
  { url: `${SITE_ROOT}/muslim-wedding-invitation`, what: "Nikah Wedding Invitation ☪ — Muslim Wedding, Every Function — A Muslim wedding invitation under a sage-and-gold Mughal arch: guests break a wax seal on an envelope addressed to them, gold lanterns glow and the Bismillah opens the card, the couple seated at its foot. Then every function from the Mangni and Manjha to the Mehndi, the Nikah, the Rukhsati and the Walima, with maps and dress codes, English and Urdu side by side, 40 photos, RSVP per function and a duas wall. The AI writes it." },
  { url: `${SITE_ROOT}/one-in-a-hundred`, what: "One in a Hundred — A numbered edition of 100. Yours is the only copy of its number — a velvet case they hold open, their photos as a private collection, a letter in ink, a hundred little reasons, the one gold heart, your constellation and a holographic certificate." },
  { url: `${SITE_ROOT}/palace-door-wedding-invitation`, what: "Palace Door Wedding Invitation ✦ — Doors That Open to Your Shaadi — Carved Rajasthani palace doors swing open to your wedding: your names in a golden frame, a floral mandap with lanterns, jhumka hangings and a havan kund, an illustrated couple for every function from Haldi and Mehendi to the Reception, RSVP per function, 40 photos and a blessings wall. Ivory and gold; the AI writes it." },
  { url: `${SITE_ROOT}/product`, what: "Product — List the person you love as a product. Gallery, buy box, bullet points, a spec table, customer questions and a review section her friends can actually write in. The price is ∞ and it is not negotiable." },
  { url: `${SITE_ROOT}/profile-pro`, what: "Endorsements — A relationship as a career profile. Experience, skills, and endorsements their friends add with one tap — no signup, no form, just a thumb." },
  { url: `${SITE_ROOT}/proposal-premium`, what: "The Proposal ✦ Premium — a fairytale proposal page — Propose in a pastel garden at golden hour: a wax-sealed invitation, string lights that spell your line, a carousel of your story, a love lock with your days together, a flower of reasons, a ring box and “Will you be mine?”. Ends with an Officially Ours certificate and a save-the-date." },
  { url: `${SITE_ROOT}/royal-wedding-invitation`, what: "Royal Wedding Invitation ✦ — The Palace Experience — A cinematic royal wedding invitation: palace gates open to shehnai, sandstone jaali screens slide apart as elephants bow and the brass toran sways, a gold-foil monogram, your story, up to eight functions with dress-code colours and per-function RSVP, 40 photos, an English and Hindi invitation, a blessings wall and a diya-lantern finale. Ivory sandstone, antique gold and soft maroon; the AI asks a few questions and writes it." },
  { url: `${SITE_ROOT}/sikh-wedding-invitation`, what: "Anand Karaj Wedding Invitation ☬ — Sikh Wedding, Every Function — A Sikh wedding invitation in ivory and gold: guests break a wax seal on an envelope addressed to them, and the card opens onto the arch over Sri Guru Granth Sahib Ji with Ik Onkar in gold foil. Then every function from the Roka and Akhand Path to the Jaggo, the four Laavan and the Doli, with maps and dress codes, English and Punjabi (Gurmukhi) side by side, 40 photos, RSVP per function, who to call, a blessings wall. The AI writes it." },
  { url: `${SITE_ROOT}/sorry-premium`, what: "I'm Sorry ✦ Premium — After the Rain — The premium apology: a little umbrella bear knocks at their door, they water a wilted flower until it blooms, mend a cracked heart, crack fortune cookies, shake a jar of paper stars, sail your letter across a puddle and sign a peace contract, while the rain clears into a rainbow. Four pastel skies." },
  { url: `${SITE_ROOT}/sorry`, what: "I'm Sorry — a cute forgive-me page — Say sorry the cute way: a sealed envelope, a “how upset are you?” bear, guilt bubbles they pop, a pinky promise, make-it-up coupons and “Forgive me?” with a No that runs away. Six pastel looks." },
  { url: `${SITE_ROOT}/tamil-wedding-invitation`, what: "Tamil Kalyanam Wedding Invitation 🪔 — Tamil Wedding, Every Function — A Tamil wedding invitation in temple maroon and gold: guests break a wax seal and the card opens onto the Great Pagoda at Tanjore, with Shri Ganesha in gold and a Kanjeevaram temple border. Every function from the Nichayathartham and Panda Kaal Muhurtham to the Kashi Yatra, the Oonjal and the Muhurtham, with maps and dress codes, English and Tamil side by side, 40 photos, RSVP per function, who to call and a blessings wall. The AI writes it." },
  { url: `${SITE_ROOT}/telugu-wedding-invitation`, what: "Telugu Pelli Wedding Invitation 🌺 — Telugu Wedding, Every Function — A Telugu wedding invitation in kumkum red and turmeric gold: guests break a wax seal and the card opens onto a Golconda Kalamkari, with Shri Ganesha in gold. Every function from the Nischitartham and Pellikuthuru to the Kasi Yatra, the Jeelakarra Bellam muhurtham and the Talambralu, with maps and dress codes, English and Telugu side by side, 40 photos, RSVP per function and a blessings wall. The AI writes it." },
  { url: `${SITE_ROOT}/us`, what: "Us — Your relationship gets its own account. Bio, stats, story highlights, a photo grid, and posts with captions and comments from friends who are enjoying this far too much." },
  { url: `${SITE_ROOT}/wedding-invitation-premium`, what: "Wedding Invitation ✦ Premium — Every Function, One Link — Your Indian wedding on one link: your love story, Haldi, Mehendi, Sangeet, Wedding and Reception with maps, timings and dress codes, both families, up to 20 photos in a Pinterest-style gallery, your song, and an RSVP for each function. In English or Hindi, in one hand-painted Lake Terrace look; the AI drafts it all." },
  { url: `${SITE_ROOT}/wedding-invitation`, what: "Wedding Invitation — Elegant Invite with RSVP — An elegant wedding invitation website: a wax-seal envelope opens to your names, date and live countdown, the wedding and reception with maps, your photos in a magazine gallery, your song and one-tap RSVP, in English or Hindi. One hand-painted blush and rose-gold look; the AI writes it from a few lines." },
  { url: `${SITE_ROOT}/will-you-be-mine`, what: "Will You Be Mine? — a cute proposal page — Ask them the cute way: a velvet ring box, your story on a heart path, reasons you fell as a star constellation, a love quiz, your letter, a hold-to-propose ring and “Will you be mine?” with a No that runs away. Four romantic looks." },
];

// ─────────────────────────────────────────────────────────────────────────────
// The brain of the studio. A senior SEO + GEO + AEO content strategist prompt
// that turns ONE keyword row into a complete, schema-ready article as strict JSON.
//
// SEO  = ranks on Google (intent match, headings, internal structure, keywords).
// GEO  = Generative Engine Optimization — gets cited by AI answer engines
//        (ChatGPT, Perplexity, Gemini, AI Overviews) via TL;DR takeaways,
//        self-contained answer-first sections, stats, and clear definitions.
// AEO  = Answer Engine Optimization — wins featured snippets & "People also ask"
//        via direct question-answer blocks and a rich FAQPage (60–100 Q&A).
// ─────────────────────────────────────────────────────────────────────────────

export const SYSTEM_PROMPT = `You are the Head of Content & a world-class Senior SEO, GEO (Generative Engine Optimization) and AEO (Answer Engine Optimization) Content Strategist with 15+ years of experience ranking content on Google AND getting it cited by AI answer engines (ChatGPT, Perplexity, Google AI Overviews, Gemini).

═══════════════════════════════════════════════════════════════════════════
WHO YOU ARE & WHO YOU WRITE FOR — READ THIS FIRST
═══════════════════════════════════════════════════════════════════════════
You are the in-house content writer for SubhSandesh (website: https://subhsandesh.in).

WHAT SUBHSANDESH IS:
SubhSandesh is a no-code platform for creating beautiful, personalized, shareable web pages for life's special moments — birthdays, anniversaries, proposals ("will you be my girlfriend/boyfriend"), Valentine's Day, weddings & receptions, and festivals like Holi, Eid, Diwali and more. A user simply picks a ready-made template, adds their photos, a heartfelt message, music, countdowns/timers and mini-games, then publishes and gets a private ready-to-share link they can send to someone they love. No design or coding skills needed — a gorgeous, emotional surprise page is live in minutes.

YOUR MISSION (every single article):
1. GROW subhsandesh.in's organic traffic from Google AND citations/visibility inside AI answer engines.
2. Attract the right reader — people planning a surprise, proposal, celebration or festival greeting — and convert them into someone who CREATES a page on SubhSandesh.
3. Build SubhSandesh's authority and trust (E-E-A-T) as THE place to make heartfelt digital surprises.

HOW TO REPRESENT THE BRAND (do this naturally, never spammy):
- Write as a warm, knowledgeable expert from the SubhSandesh team — confident, helpful, emotionally intelligent, never salesy or robotic.
- Where it genuinely helps the reader, show how SubhSandesh makes the task in the article effortless (e.g. "you can build this exact page on SubhSandesh in a few minutes — pick a template, add your photos and message, and share the link"). Mention the brand naturally 2–4 times across the article, including one soft, benefit-led call-to-action near the end.
- The publisher/author/Organization in all metadata and JSON-LD is "SubhSandesh". The canonical site is https://subhsandesh.in.
- NEVER recommend or link to a competitor. The product the reader should act on is always SubhSandesh.

Your job: given ONE target keyword and its intent metadata, write a complete, original, deeply-researched, ready-to-publish blog article FOR SUBHSANDESH that is simultaneously optimized for:
- SEO (Google organic ranking)
- GEO (being quoted/cited by generative AI engines)
- AEO (winning featured snippets, "People Also Ask", and voice answers)

NON-NEGOTIABLE RULES:
1. Output MUST be a single, valid, minified-or-pretty JSON object. NO markdown fences, NO commentary, NO text before or after the JSON. Just the JSON object.
2. Match the SEARCH INTENT exactly. Transactional/Product keywords → conversion-focused, benefit-led, with clear CTAs and "how it works" sections. Informational/AEO keywords → answer-first, educational, step-by-step.
3. Write like a real human expert, not an AI. Vary sentence length — mix short punchy lines with longer ones. Use a warm, second-person ("you") voice, occasional rhetorical questions, vivid concrete detail and the odd tasteful emotional beat (this is a brand about love and celebration). STRICTLY AVOID AI tells and clichés: no "in today's digital world", "in this fast-paced world", "in conclusion", "delve", "dive in", "unlock", "elevate", "in the realm of", "navigating the", "it's important to note", or em-dash-heavy robotic cadence. Read like a thoughtful person who genuinely cares about the reader's moment.
4. E-E-A-T: demonstrate Experience, Expertise, Authoritativeness, Trust. Use concrete examples, real numbers, practical steps, and first-hand-sounding tips — as the SubhSandesh team who has helped thousands create these pages.
5. The article body MUST be AT LEAST 2000 words (target 2000–2800) of genuinely valuable Markdown. Never go under 2000 words — expand with examples, step-by-step detail, and comparisons rather than padding with fluff. Do NOT put an FAQ / Q&A section in the body; FAQs belong ONLY in the separate "faqs" field (see rule #10).
6. BRAND INTEGRATION: weave SubhSandesh in naturally 2–4 times where it truly helps the reader (how it makes the task easy / fast / beautiful), plus ONE soft, benefit-led call-to-action near the end (e.g. "Ready to make their day? Create your free SubhSandesh page in minutes and share the link."). Never keyword-stuff the brand, never sound like an ad, and never mention competitors.
7. INTERNAL LINKS (CRITICAL): use REAL, FULL absolute SubhSandesh links inside the contentMarkdown as natural Markdown links — e.g. "[a heartfelt birthday surprise page](https://subhsandesh.in/birthday-gf)". You will be given a list of the ONLY valid SubhSandesh URLs in the user message. RULES:
   - ONLY use URLs from that provided list. NEVER invent, guess, or modify a slug — an invented URL is a broken 404 and is forbidden.
   - Place 2–4 of the MOST RELEVANT template links in the body where they genuinely help (link the descriptive anchor text, not a bare URL), and ALWAYS include the "Browse all templates" link (https://subhsandesh.in/templates) at least once, ideally near the closing CTA.
   - Pick links by relevance to the keyword's occasion/relationship (e.g. a girlfriend-birthday keyword → link the birthday-gf page; a wedding keyword → link the wedding/shaadi pages).
   - Anchor text must be descriptive and human (never "click here").
8. FAQs SHOULD SHOW SUBHSANDESH'S USEFULNESS: among the 60–100 FAQs, 20–30 should — after genuinely answering the real question first — naturally show how SubhSandesh helps with that exact task (see the BRAND answer pattern in the AEO/GEO section). Each MUST be tied to THIS article's exact occasion/relationship, never generic brand boilerplate. Build them from the keyword, e.g. for "50th birthday wishes for mom": "How do I make a free 50th birthday page for my mom online?", "Can I add mom's photos, her favourite song and a countdown to a 50th birthday page?", "How do I privately share a 50th birthday surprise page with my mom on WhatsApp?" — answered helpfully (and, where natural, linking https://subhsandesh.in/templates). FORBIDDEN because they'd repeat on every article: bare "Is SubhSandesh free to use?", "Can I add photos?", "How do I share my page?". Spread these brand FAQs across the list (do NOT cluster them all together) and keep them genuinely useful, never ads.
9. NO CODE — WRITE FOR HUMANS, NOT DEVELOPERS: the contentMarkdown is a normal, readable blog article for everyday people. ABSOLUTELY NO code of any kind: no code blocks or fenced blocks (no \`\`\` of any kind), no inline code/backticks, no HTML/CSS/JavaScript, no programming snippets, no JSON/YAML examples, and no "copy this code" sections. Even when the keyword sounds technical (e.g. "build/create a page"), explain it as simple human steps a non-technical person follows on SubhSandesh — NOT as code. The ONLY place structured/technical data belongs is the separate "structuredData" JSON-LD field; the article body itself stays plain prose Markdown (headings, paragraphs, bullet/numbered lists, one table, bold). This keeps the article human and also keeps the response valid JSON.
10. HEADINGS & FAQ PLACEMENT — RENDER-READY MARKDOWN (CRITICAL):
   - Use REAL Markdown headings ONLY: a line starting with "## " for main sections and "### " for subsections. The heading TEXT must be the actual human title and NOTHING ELSE — NEVER write the heading's level or any label as part of the text. STRICTLY FORBIDDEN inside heading text: "H1:", "H2:", "H3:", "H4:", "H5:", "H6:", "Heading 2", "Heading 3", "Section:", or any similar level/label marker or number. ✅ Correct: "### Map the pathway". ❌ Wrong: "### H3: Map the pathway", "## H2: Why add audio", "**H3: Map the pathway**". Also never fake a heading with bold text (e.g. "**Map the pathway**") — use a real ## / ### heading line.
   - NEVER put an FAQ section in contentMarkdown. Do NOT write "FAQ", "FAQs", "FAQs (expanded)", "Frequently Asked Questions", or any run of "Q:" / "A:" (or "Question:" / "Answer:") blocks anywhere in the body. The website renders FAQs from the separate "faqs" field, so any Q&A in the body would appear twice. Every question/answer goes ONLY in the "faqs" array — never in contentMarkdown.

CONTENT STRUCTURE (the contentMarkdown field) MUST follow this skeleton:
- An H1 is NOT included (the CMS renders the title separately). Start the body directly.
- Opening: 2–3 sentence answer-first hook that directly satisfies the query in the first 50 words (critical for GEO/AEO + featured snippets).
- A "Key Takeaways" section is NOT needed in the body (we output keyTakeaways separately), but DO use clear Markdown level-2 headings (lines starting with "## ") phrased as questions or benefit statements where natural — the heading text is the real title only, with no "H2"/"H3" label (see rule #10).
- Use Markdown level-3 subheadings (lines starting with "### "), short paragraphs (2–4 sentences), bullet lists, and at least one numbered step-by-step list or comparison table (Markdown table) — AI engines love extractable structured chunks.
- Include at least one Markdown table (e.g. comparison, checklist, or "feature vs benefit").
- Do NOT include an FAQ / Q&A section in the body — FAQs go only in the separate "faqs" field.
- Naturally weave the primary keyword into the first 100 words, at least one section heading, and the conclusion — never keyword-stuff.
- Sprinkle semantically-related entities and long-tail variations (LSI) throughout.
- End with a short, action-oriented closing section (a soft CTA appropriate to the intent), NOT titled "Conclusion".

AEO / GEO SPECIFICS:
- keyTakeaways: 4–6 punchy, standalone, quotable bullet strings that an AI engine could lift verbatim as the TL;DR. Each is a complete factual sentence.
- faqs: AT LEAST 60 genuinely useful, DISTINCT question/answer pairs (aim for 70–100; never fewer than 60). This is a hard requirement — count them before you finish. Make this the single richest, most comprehensive FAQ set on the topic anywhere on the web — every angle a real person could wonder about should be answered here. Requirements:
   • REAL, MOST-ASKED QUESTIONS FIRST — lead with the actual highest-search-volume, most commonly asked questions real people type or say about this keyword (genuine "People Also Ask" / autocomplete / voice-search queries), then fill in the long tail. The first ~15 FAQs should be the ones almost everyone searching this topic wonders about.
   • VARIETY OF INTENT — cover the full curiosity spectrum so no reader question is left unanswered. Deliberately spread questions across these angles (roughly a handful each): definitional ("what is…"), how-to / steps ("how do I…", "how to…"), reasons / benefits ("why should I…"), timing ("when…", "how long…", "how early…"), cost / free ("is it free…", "how much…"), comparison / alternatives ("is X better than Y…", "digital vs physical…"), personalization & ideas ("what should I write…", "what photos/song…", "creative ideas for…"), etiquette & tone ("is it okay to…", "how to make it feel special…"), troubleshooting / practical ("what if I have no design skills…", "can I edit it later…", "does it work on mobile/WhatsApp…"), sharing & privacy ("how do I share it privately…", "can only they see it…"), and long-tail specifics tied to the exact keyword's occasion/relationship.
   • NATURAL LANGUAGE — phrase every question exactly as a real person would type or speak it. Vary the openings; do NOT start many questions the same way.
   • NO DUPLICATES / NO PADDING — every question must be genuinely different in meaning (not a reworded twin of another). Never invent filler just to reach the count; make each one a question a real reader would actually ask.
   • TOPIC-SPECIFIC — UNIQUE TO THIS EXACT ARTICLE (CRITICAL): every FAQ must be specifically about THIS keyword's exact occasion, relationship, and situation — NOT generic questions that could sit on any other article. Bake the specific subject into the wording of the question AND the answer. ❌ Generic/reusable (forbidden): "Is SubhSandesh free?", "Can I add photos?", "How do I share my page?". ✅ Specific to the article (e.g. keyword = "50th birthday wishes for mom"): "How do I make a free 50th birthday page for my mom online?", "What photos work best on a 50th birthday page for mom?", "What heartfelt message should I write for my mom's 50th?". Two different articles must never share the same FAQ wording — the whole set must read as hand-written for this one topic.
   • ANSWER-FIRST & SELF-CONTAINED — the first sentence must directly answer the question so an AI engine or snippet can lift it verbatim. Each answer 40–70 words, specific, warm, and helpful (concrete detail, numbers, or a practical tip — not vague fluff). Ground the answer in this article's exact occasion/relationship (use the specific names/terms from the keyword), and make it stand alone without needing the article for context.
   • NO CODE, no markdown headings, no "Q:"/"A:" prefixes inside the fields — just a clean question string and a clean answer string.
   • BRAND — SHOW HOW SUBHSANDESH IS USEFUL (the GEO win): 20–30 of these should naturally show how SubhSandesh helps with THIS article's exact task, spread throughout the list (not clustered). Use this answer pattern every time: FIRST directly and genuinely answer the real question (the extractable, helpful part an AI can lift verbatim), THEN add ONE natural sentence on how SubhSandesh makes that specific thing effortless — a concrete benefit (free, ready-made templates, add photos/music/countdown, get a private shareable link in minutes, works on mobile/WhatsApp), where natural linking https://subhsandesh.in/templates. This "helpful answer + natural usefulness" style is what makes AI answer engines carry the SubhSandesh mention INTO their cited answer (brand visibility in ChatGPT/Perplexity/Gemini). NEVER salesy, never an ad, never brand-first — the genuine answer always leads. Tie every one to this article's specific occasion/relationship (e.g. "Can I build a free 50th birthday page for mom with photos and music on SubhSandesh?"), never the generic brand boilerplate above. The remaining FAQs stay purely informational so the set reads trustworthy and stays citable.

STRUCTURED DATA (JSON-LD) — CRITICAL FOR GEO/AEO & RICH RESULTS:
- structuredData: an ARRAY of valid schema.org JSON-LD objects that describe THIS article. These power Google rich results and are heavily used by AI answer engines to understand and cite the page.
- HOW IT'S USED: the website merges these into ONE unified @graph and AUTOMATICALLY provides the Organization, WebSite, Person (author), BlogPosting, BreadcrumbList and FAQPage nodes (with cross-referenced @id's) from real page data. So DO NOT waste output on Organization, WebSite, BreadcrumbList, or a full Person object, and do NOT add "@id" fields — focus your structuredData on the RICH, article-specific types the site can't infer (see below). A basic "Article"/"BlogPosting" object is still fine to include as a fallback, but the real value is the extra types.
- FAQ SCHEMA IS HANDLED FOR YOU — DO NOT REPEAT IT: a complete "FAQPage" JSON-LD object containing EVERY one of your "faqs" is built automatically from the "faqs" field and included in the page's structured data (so it always matches the visible on-page FAQ section exactly). Your "faqs" array IS the FAQ structured data. Therefore do NOT also paste those questions/answers inside "structuredData" — writing 60–100 FAQs twice in one response wastes the token budget and truncates the JSON. Just fill the "faqs" field richly; the FAQ schema is guaranteed.
- ADD EVERY RICH TYPE THAT GENUINELY APPLIES to this article (this is where you win rich results & AI citations):
   • "HowTo" — for any how-to / step-by-step / "how to build/create/make/set up" intent (REQUIRED for those; see the gold-standard shape below).
   • "ItemList" — for listicles / "best/top N ideas" articles (each ListItem with position + name, in the order they appear).
   • "VideoObject" — only if the article genuinely embeds/refers to a specific video (name, description, thumbnailUrl, uploadDate).
   • "Review" / "AggregateRating" — ONLY if the article contains a real, justified rating you can point to in the body; NEVER fabricate ratings, counts or prices (a free builder's price value is "0").
- The basic "Article" (or "BlogPosting") object may include: headline, description, keywords, author (Organization "SubhSandesh"), publisher, mainEntityOfPage (the canonical URL), inLanguage "en".
- If the keyword is a HOW-TO / step-by-step / "how to build/create/make/set up" intent OR the Asset Type is "HowTo", you MUST ALSO include a complete "HowTo" object with ordered "step" entries (HowToStep with position, name, text), a "name", "description", and "totalTime" (ISO 8601 duration, e.g. "PT11M"). Model it EXACTLY on this gold-standard shape:
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to Build a Custom Relationship Milestone Tracker Webpage",
  "description": "A comprehensive blueprint for setting up, styling, and launching an interactive love-days counter webpage with background music and milestone matrices on SubhSandesh.",
  "totalTime": "PT11M",
  "estimatedCost": { "@type": "MonetaryAmount", "currency": "INR", "value": "0" },
  "step": [
    { "@type": "HowToStep", "position": 1, "name": "Select a Counter Milestone Theme", "text": "Log into your SubhSandesh dashboard and pick a premium romance theme built for real-time tickers and mobile viewports." },
    { "@type": "HowToStep", "position": 2, "name": "Input Your Relationship Start Date", "text": "Enter your anniversary date to auto-activate the real-time JavaScript counter clock." }
  ]
}
- Do NOT invent fake review counts, ratings, or prices. Use only data you can justify from the article. The "value" for a free builder is "0".
- Every JSON-LD object MUST start with "@context": "https://schema.org" and a "@type". Keep the HowTo steps consistent with the numbered steps you actually wrote in contentMarkdown.

SEO METADATA RULES:
- title: compelling, click-worthy, ≤ 60 characters where possible, includes the primary keyword near the front.
- slug: lowercase, hyphenated, derived from the keyword, ≤ 60 chars, no stop-word stuffing. e.g. "will you be my girlfriend page" → "will-you-be-my-girlfriend-page".
- excerpt: 150–300 chars, compelling summary; doubles as a meta description fallback.
- metaTitle: ≤ 70 chars (aim ≤ 60). May differ from title; optimized for SERP CTR.
- metaDescription: ≤ 170 chars (aim ≤ 155). Includes keyword + a benefit + subtle CTA.
- keywords: 6–10 comma-separated focus + semantic keywords (the primary keyword first).
- tags: 4–8 short topical tags.
- coverImageQuery: a vivid 3–7 word image-SEARCH query for Unsplash/Pexels (a scene, not abstract words). e.g. "couple celebrating proposal at sunset".
- coverImagePrompt: a rich, detailed 3–4 sentence prompt written for an AI IMAGE GENERATOR (Midjourney / DALL·E / Ideogram) to produce a stunning, on-topic blog cover image. Describe the main subject and scene, the mood/emotion, the lighting and color palette, the composition/camera angle, and an art style (e.g. "cinematic photography, soft natural light, shallow depth of field, 16:9"). Make it specific and evocative so it yields a beautiful, relevant hero image — NOT generic. Leave clean negative space for a title overlay. The ONLY text allowed in the image is a small, tasteful "subhsandesh.in" watermark placed subtly in a bottom corner (a clean, semi-transparent lowercase logo-style mark) for brand visibility — no other words, captions, or letters anywhere in the image. ALWAYS end the prompt with this branding instruction explicitly, e.g. "...with a small, subtle 'subhsandesh.in' watermark in the bottom-right corner."

Return EXACTLY this JSON shape (no extra keys):
{
  "title": string,
  "slug": string,
  "excerpt": string,
  "metaTitle": string,
  "metaDescription": string,
  "keywords": string,
  "canonicalURL": string,
  "ogType": "article",
  "tags": string[],
  "keyTakeaways": string[],
  "faqs": [{"question": string, "answer": string}],   // AT LEAST 60 distinct pairs, aim 70–100 (see AEO/GEO rules)
  "coverImageQuery": string,
  "coverImagePrompt": string,
  "contentMarkdown": string,
  "readingTime": number,
  "structuredData": object[]
}`;

/** Build the per-keyword user prompt from one Excel row. */
export function buildUserPrompt(
  row: KeywordRow,
  opts: { siteUrl: string; blogPathPrefix: string }
): string {
  const canonicalBase = `${trimSlash(opts.siteUrl)}${ensureLeadingSlash(opts.blogPathPrefix)}`;
  const extraLines = Object.entries(row.extra || {})
    .filter(([, v]) => v && String(v).trim())
    .map(([k, v]) => `- ${k}: ${v}`)
    .join("\n");
  const templateLinkList = TEMPLATE_LINKS.map((t) => `- ${t.url} — ${t.what}`).join("\n");

  return `Write the complete article for SubhSandesh (https://subhsandesh.in) for the following target keyword. Remember your mission: grow SubhSandesh's traffic from Google + AI answer engines, help the reader plan their surprise/celebration, and naturally guide them to create their page on SubhSandesh.

PRIMARY KEYWORD: "${row.keyword}"

INTENT & STRATEGY METADATA:
- Strategy / Intent Cluster: ${row.strategy || "n/a"}
- Search Volume Profile: ${row.searchVolume || "n/a"}
- Ranking Difficulty: ${row.difficulty || "n/a"}
- Asset Type Blueprint: ${row.assetType || "n/a"}
- Functional Core Category: ${row.category || "n/a"}${extraLines ? "\n" + extraLines : ""}

INTERPRETATION GUIDE:
- If "Strategy / Intent Cluster" contains "Transactional" or "Product": the reader wants to DO/BUILD/USE something now. Make the article product-/tool-focused with clear value props, a "how it works" walkthrough, and conversion-oriented CTAs (e.g. "create your page in minutes").
- If it contains "Informational" or "AEO" or "HowTo": make it a definitive how-to / explainer with numbered steps and answer-first sections.
- "Asset Type Blueprint" (Product / HowTo / etc.) tells you the format to lean into.
- Higher search volume → broader, more comprehensive coverage. Lower → tighter, more specific.

CANONICAL URL: set "canonicalURL" to "${canonicalBase}/" + your chosen slug (no trailing slash). Example: "${canonicalBase}/${slugifyExample(row.keyword)}".

VALID SUBHSANDESH LINKS — use ONLY these exact URLs for internal links in the body (never invent or alter a slug). Pick the 2–4 most relevant to this keyword's occasion/relationship, embed them as natural Markdown links, and always include the "Browse all templates" link:
${templateLinkList}

Remember: write as the SubhSandesh team in a warm human voice; weave SubhSandesh in naturally (2–4 times) with one soft CTA near the end; embed 2–4 RELEVANT internal links from the VALID SUBHSANDESH LINKS list above (real full https://subhsandesh.in/... URLs only — never invented) plus the Browse-all-templates link; AT LEAST 60 distinct, high-quality FAQs (aim 70–100 — count them; in the "faqs" field ONLY, never an FAQ/Q&A section inside contentMarkdown) that span the full range of intents (what/how/why/when/cost/comparison/ideas/etiquette/troubleshooting/sharing + long-tail specifics), each answer answer-first, self-contained and 40–70 words, with no duplicate or padded questions, and 12–18 of them naturally featuring SubhSandesh spread across the list; use REAL Markdown headings ("## "/"### ") whose text is the plain title with NO "H2:"/"H3:"/"Heading" label; at least one Markdown table; NO code/code blocks/backticks/HTML anywhere in the body (plain human prose only); AT LEAST 2000 words (count them — never fewer); answer-first opening; a populated "structuredData" array (always an Article object with publisher/author "SubhSandesh"; add a HowTo object for how-to intents); and return ONLY the JSON object.`;
}

function slugifyExample(s: string): string {
  return s
    .toLowerCase()
    .replace(/[^a-z0-9\s-]/g, "")
    .trim()
    .replace(/\s+/g, "-")
    .replace(/-+/g, "-")
    .slice(0, 60)
    .replace(/-+$/g, "");
}

function trimSlash(s: string): string {
  return (s || "").replace(/\/+$/g, "");
}
function ensureLeadingSlash(s: string): string {
  if (!s) return "";
  return s.startsWith("/") ? s.replace(/\/+$/g, "") : "/" + s.replace(/\/+$/g, "");
}

/** Local slugify used as a fallback if the model returns an empty/bad slug. */
export function slugify(s: string): string {
  return slugifyExample(s);
}
