# Teddy Day 2027 (10 Feb 2027) rows for teddy-b4 and teddy-b5 (100 posts), picked 2026-12-22.
# Source: Teddy autocomplete harvests (ac-teddy-in, ac-teddy-in-ff, ac-teddy-us) plus valentine-week PLAN.json
# teddy-B3..B5 ranks. Each row is a query with no existing Teddy slug (live or drafted) covering its content words,
# curated by hand to one narrow sub-intent. Most PLAN teddy-B4/B5 rows were skipped: they differ from a live page by
# one generic word (wishes/quotes/msg, "special", "2027", "in english").
# writer, slug, lang, keyword (as harvested), angle, phenomenon

THEME_B4 = 'Make it, celebrate it, format it: handmade and DIY teddy gifts, crafts and drawing, kids and school, home celebration, photos, keepsake care for adults, and digital/written formats'
THEME_B5 = 'Who it is for and what it means: teddy meanings and history, meaning by language, family and new recipients, situations of the heart, other occasions, and language-plus-recipient gaps'

B4 = [  # make it, celebrate it, format it
 # A: handmade textile teddies
 ('A','teddy-bear-sewing-pattern-diy-gift','en','teddy bear free sewing pattern','Sew a teddy as a Teddy Day gift: free pattern sources (licence check), fabric, safety eyes vs embroidered, time budget; distinct from live teddy-bear-gift-ideas (buying).','handmade gifts and perceived effort'),
 ('A','teddy-bear-crochet-pattern-gift','en','teddy bear free crochet pattern','Crochet a teddy (amigurumi) for 10 Feb: beginner pattern route, yarn and hook, hours needed; distinct from the sewing row (different craft).','amigurumi and craft as leisure'),
 ('A','teddy-bear-knitting-pattern-gift','en','teddy bear free knitting pattern','Knit a teddy: flat vs in-the-round patterns, yarn weight, finishing; distinct from crochet and sewing rows.','knitting and wellbeing'),
 ('A','handmade-jointed-teddy-bear-gift','en','handmade jointed teddy bear gift','What a jointed (disc-and-cotter-pin) teddy is, why collectors value it, making vs commissioning one; distinct from live teddy-bear-gift-big-size.','handmade object valuation (IKEA effect)'),
 ('A','teddy-bear-repair-restore-gift','en','teddy bear repair','Restore an old childhood teddy as a Teddy Day gift: seams, restuffing, washing, when to go to a teddy hospital; distinct from all new-gift pages.','nostalgia and childhood possessions'),
 # B: paper and art DIY
 ('B','teddy-day-card-ideas-diy','en','teddy day card ideas','Make a Teddy Day card: pop-up, fold-out, felt-teddy designs, materials; distinct from live teddy-day-card-messages (the words, not the card).','handwritten cards and relationship maintenance'),
 ('B','teddy-day-craft-ideas','en','teddy day craft ideas','Teddy Day crafts for couples and friends (paper teddies, jar of notes, felt keychain); distinct from the preschool crafts row (adult makers).','DIY gifting and creativity'),
 ('B','teddy-bear-scrapbook-ideas','en','teddy bear scrapbook ideas','A teddy-themed scrapbook of your relationship: layout, prompts, photo choice; distinct from live teddy-day-gift-photo.','autobiographical memory and shared reminiscence'),
 ('B','teddy-bear-canvas-painting-ideas','en','teddy bear painting ideas on canvas','Paint a teddy canvas as a gift: easy compositions, acrylic basics, couple-silhouette ideas.','art-making and positive affect'),
 ('B','teddy-bear-bookmark-diy','en','teddy bear bookmark ideas','Teddy bookmarks as a small Teddy Day gift for a reader: felt, paper corner and ribbon designs.','small gifts and gift size effects'),
 # C: drawing, lettering, posters
 ('C','teddy-day-easy-drawing','en','teddy day easy drawing','Step-by-step easy Teddy Day drawing (circles method) to put on a card or story; distinct from live teddy-day-images (draw, not download).','drawing and emotional expression'),
 ('C','teddy-day-calligraphy','en','happy teddy day calligraphy','Hand-letter "Happy Teddy Day": brush-pen basics, layouts, practice sheet; distinct from the font-style row (hand vs digital).','handwriting and perceived sincerity'),
 ('C','teddy-day-font-styles','en','happy teddy day font style','Fonts for Teddy Day text (licences, readability on phones, Devanagari pairing); distinct from live teddy-day-wishes-name.','typography and emotional perception'),
 ('C','teddy-day-poster-design','en','happy teddy day poster','Design a Teddy Day poster (school, office, shop window): hierarchy, sizes, free tools.','visual communication and attention'),
 ('C','teddy-day-board-decoration','en','teddy day board decoration','Notice-board decoration for Teddy Day in school/college/office: themes, inclusive wording, materials.','classroom displays and belonging'),
 # D: kids and school
 ('D','teddy-day-celebration-in-school','en','teddy day celebration in school','Running Teddy Day in school (bring-your-teddy, stories, kindness angle, not romance); distinct from live teddy-bear-gift-kids.','transitional objects in early childhood'),
 ('D','teddy-bear-picnic-preschool','en','teddy bear picnic ideas for preschool','Teddy bear picnic for preschool: plan, songs, snacks with allergy rules, ages 3-5.','play-based learning'),
 ('D','teddy-bear-crafts-preschoolers','en','teddy bear craft ideas for preschoolers','Preschool teddy crafts (paper-plate bear, handprint bear), fine-motor goals; distinct from the adult craft row.','fine motor development and crafts'),
 ('D','teddy-bear-coloring-pages-printable','en','teddy bear free printable coloring pages','Printable teddy colouring pages: what to look for, licences, making your own outline.','colouring and child attention'),
 ('D','teddy-bear-quotes-for-kids','en','teddy bear quotes for kids','Gentle teddy quotes for children (lunchbox notes, cards); distinct from live teddy-bear-quotes-inspirational (adult).','parent-child affectionate communication'),
 # E: celebration at home
 ('E','teddy-day-celebration-ideas','en','teddy day celebration ideas','Ways to celebrate 10 Feb at home or out, by budget and distance; distinct from live teddy-day-ideas-him / -boyfriend (gift ideas).','couple rituals and relationship satisfaction'),
 ('E','teddy-day-decoration-ideas','en','teddy day decoration ideas','Teddy Day room decor (balloons, fairy lights, teddy trail), setup times, renter-safe fixes.','environmental cues and romance'),
 ('E','teddy-bear-picnic-date-adults','en','teddy bear picnic ideas adults','A teddy bear picnic as a grown-up date: menu, games, playlist; distinct from the preschool picnic row.','play in adult relationships'),
 ('E','teddy-bear-game-ideas-party','en','teddy bear game ideas','Teddy-themed games for couples, friends and parties (hunt, guess the name, trivia).','shared novel activities in couples'),
 ('E','teddy-bear-cake-ideas-easy','en','teddy bear cake ideas easy','Easy teddy cakes and bakes for Teddy Day (no special tin), eggless option.','food sharing and bonding'),
 # F: photos and images
 ('F','teddy-day-photo-poses','en','teddy day photo pose','Photo poses with a teddy (solo, couple, long-distance split), phone settings, consent to post; distinct from live teddy-day-gift-photo.','self-presentation on social media'),
 ('F','teddy-day-ai-photo-prompts','en','teddy day photo prompt','AI image prompts for Teddy Day pictures, plus privacy of uploading faces and labelling AI images.','AI-generated imagery and authenticity'),
 ('F','teddy-day-couple-images','en','teddy day couple images','Couple Teddy Day images: shoot your own vs illustrated, captions; distinct from live teddy-day-images-love.','couple visibility on social media'),
 ('F','teddy-day-cartoon-images','en','teddy day cartoon images','Cartoon/illustrated Teddy Day images: make your own, avoid copyrighted characters, licences.','illustrated affection imagery'),
 ('F','teddy-day-good-night-images','en','teddy day good night images','Good-night Teddy Day images and lines; distinct from live teddy-day-images-good-morning (night send).','bedtime communication in couples'),
 # G: gift builds and tech teddies
 ('G','teddy-bear-bouquet-diy','en','teddy bear bouquet ideas','Build a mini-teddy bouquet (wrap, wire, flower pairing); distinct from live teddy-bear-gift-hamper / -basket.','flowers and positive emotion'),
 ('G','teddy-bear-rose-gift-box','en','teddy bear rose gift box','Foam "rose bears" in gift boxes: what they are made of, care, make vs buy; Rose Day to Teddy Day link; distinct from live teddy-bear-gift-box.','floral gifts and symbolism'),
 ('G','teddy-bear-voice-recording-gift','en','teddy bear with voice recording','Teddies that play your recorded voice: module types, what to record, battery and child safety.','voice and felt closeness'),
 ('G','teddy-bear-heartbeat-gift','en','teddy bear with heartbeat','Heartbeat teddies (recorded heartbeat, often from ultrasounds or loved ones), long-distance and grief uses.','heartbeat sounds and comfort'),
 ('G','teddy-bear-gift-with-name','en','teddy bear gifts with name','Name-embroidered teddies: placement, fonts, turnaround, DIY iron-on; distinct from live teddy-day-wishes-name (message, not product).','personalised gifts and recipient appreciation'),
 # H: teddies for adults, keeping and caring
 ('H','teddy-bear-gifts-for-adults','en','teddy bear gifts for adults','Is a teddy an OK gift for a grown-up? When it lands and when it does not; distinct from live teddy-bear-gift-ideas.','transitional objects in adults'),
 ('H','teddy-bear-for-sleeping-adults','en','teddy bear for sleeping','Adults sleeping with a teddy: what the research says on comfort and sleep, picking a sleep-safe plush.','comfort objects and sleep'),
 ('H','teddy-bear-display-ideas-adults','en','teddy bear display ideas for adults','Displaying gifted teddies in an adult room (shelves, shadow boxes) without clutter.','sentimental possessions and identity'),
 ('H','teddy-bear-storage-ideas-diy','en','teddy bear storage ideas diy','DIY storage for teddy collections (hammocks, bean-bag storage, dust care); distinct from the display row (stored, not shown).','attachment to possessions'),
 ('H','teddy-bear-name-ideas','en','teddy bear names','Naming the teddy you gift or get: couple in-jokes, Hindi/regional names, boy/girl/neutral lists.','anthropomorphism and naming'),
 # I: digital formats
 ('I','teddy-day-gif','en','happy teddy day gif','Teddy Day GIFs: make your own, file size for WhatsApp, where licences matter; distinct from live teddy-day-images (animated).','animated GIFs in messaging'),
 ('I','teddy-day-stickers','en','happy teddy day sticker','WhatsApp/Instagram Teddy Day stickers: make a pack from your own photos, how to add.','stickers and emotional expression online'),
 ('I','teddy-day-whatsapp-status-video','en','happy teddy day whatsapp status video','Make a 30-second Teddy Day status video: length limits, music rights, privacy settings.','status updates and relationship visibility'),
 ('I','teddy-day-dp','en','happy teddy day dp','Teddy Day profile pictures (crop sizes, couple vs solo DP, how long to keep it).','profile pictures and relationship signalling'),
 ('I','teddy-day-instagram-story-ideas','en','teddy day story ideas','Instagram story ideas for Teddy Day (polls, countdown, close-friends), distinct from live teddy-day-captions.','Instagram stories and self-presentation'),
 # J: written and audio formats
 ('J','teddy-day-poem','en','teddy day poem','Original Teddy Day poems (short, rhyming, free verse) and how to write your own.','poetry and emotional disclosure'),
 ('J','teddy-day-love-letter','en','happy teddy day letter','Write a Teddy Day love letter: structure, length, handwritten vs typed; distinct from live teddy-day-messages-love.','expressive writing and relationships'),
 ('J','teddy-day-paragraph','en','happy teddy day paragraph','Long Teddy Day paragraphs for her/him/friend, plus a fill-in framework; distinct from live teddy-day-quotes-short.','self-disclosure and intimacy'),
 ('J','teddy-day-songs','en','happy teddy day song','Teddy Day songs and a playlist (Hindi/English), how to share legally.','music and romantic bonding'),
 ('J','teddy-day-hashtags','en','happy teddy day hashtag','Teddy Day hashtags that people actually use, how many to add, private vs public posts.','hashtag use on social media'),
]

B5 = [  # who it is for and what it means
 # A: meaning and history
 ('A','teddy-bear-name-history','en','how teddy bear got its name','How the teddy bear got its name (1902 cartoon, Morris Michtom, Steiff), dated sources; distinct from live teddy-day-meaning.','history of the teddy bear'),
 ('A','who-invented-teddy-day','en','who invented teddy day','Who started Teddy Day and the Valentine week list: what is documented vs folklore; distinct from live teddy-day-meaning.','invented traditions and commercial holidays'),
 ('A','teddy-bear-gift-meaning','en','teddy bear as a gift meaning','What gifting a teddy signals (comfort, care, "think of me"), by relationship; distinct from live teddy-day-meaning (the day, not the gift).','gift-giving as relationship signalling'),
 ('A','teddy-bear-colour-meaning','en','teddy bear best colour','Teddy colour meanings (red, pink, white, brown, blue) and which to pick; separate folklore from evidence.','colour and emotion associations'),
 ('A','teddy-bear-emoji-meaning','en','teddy bear emoji meaning','What the teddy emoji means in chats, how people read it, when to use it.','emoji interpretation in messaging'),
 # B: meaning by language, how to wish
 ('B','teddy-day-meaning-kannada','kn','happy teddy day meaning in kannada','Teddy Day meaning explained in Kannada with ready lines; distinct from live happy-teddy-day-hindi-meaning and teddy-day-quotes-kannada.','Kannada terms of endearment'),
 ('B','teddy-day-meaning-urdu','ur','happy teddy day meaning in urdu','Teddy Day meaning in Urdu (Nastaliq + Roman), lines; distinct from live teddy-day-shayari-urdu.','Urdu romantic expression'),
 ('B','teddy-day-meaning-nepali','ne','happy teddy day meaning in nepali','Teddy Day meaning in Nepali, how it is marked in Nepal; distinct from live teddy-day-wishes-nepali.','Nepali romantic address'),
 ('B','teddy-day-meaning-bangla','bn','happy teddy day bangla meaning','Teddy Day meaning in Bangla with lines; distinct from live teddy-day-quotes-bengali.','Bengali terms of endearment'),
 ('B','teddy-day-kaise-wish-kare','hi','teddy day kaise wish kare','How to wish Teddy Day (Hindi how-to): by relationship, text vs call vs gift, timing; distinct from live teddy-day-wishes-hindi (lines, not method).','Hindi romantic communication'),
 # C: family and new recipients
 ('C','teddy-day-quotes-son','en','teddy day quotes for son','Teddy Day lines from parents to a son (child, teen, adult); distinct from live teddy-day-quotes-daughter.','parental affection toward sons'),
 ('C','teddy-day-wishes-brother','en','happy teddy day brother','Teddy Day wishes for a brother (playful, sibling banter); distinct from live teddy-day-wishes-sister.','sibling relationships'),
 ('C','teddy-day-wishes-jiju','hi','happy teddy day jiju','Respectful-playful Teddy Day lines for a brother-in-law (jiju), family-safe.','in-law relationships in Indian families'),
 ('C','teddy-bear-gift-mom','en','teddy bear gift for mom','A teddy for your mother on Teddy Day or after: when it works, note to add; distinct from live teddy-bear-gift-kids.','adult child-parent affection'),
 ('C','teddy-bear-gift-teacher','en','teddy bear gift for teacher','Teddy gifts for teachers: school gift rules, value limits, class-pooled gifts.','gifts to teachers and gratitude'),
 # D: situations of the heart
 ('D','teddy-day-quotes-crush','en','teddy day quotes for crush','Low-pressure Teddy Day lines for a crush, reading the reply; distinct from live teddy-day-quotes-love.','romantic initiation and rejection sensitivity'),
 ('D','teddy-day-wishes-ex-girlfriend','en','teddy day wishes for ex girlfriend','Should you wish an ex on Teddy Day? Decision guide plus neutral lines; distinct from live teddy-day-wishes-girlfriend.','post-breakup contact'),
 ('D','teddy-day-single-self-love','en','happy teddy day to me','Teddy Day when single: self-gifting, friends, lines for yourself.','singlehood and wellbeing'),
 ('D','teddy-day-sad-shayari','hi','teddy day sad shayari','Sad Teddy Day shayari (missing someone, one-sided love), Devanagari + Roman; distinct from live teddy-day-emotional-quotes (English, not sad).','heartbreak and coping'),
 ('D','teddy-day-thank-you-message','en','teddy day thank you message','Thanking someone for a Teddy Day gift; distinct from live happy-teddy-day-reply (reply to a wish, not a gift).','gratitude expression in relationships'),
 # E: timing, groups, tone
 ('E','advance-happy-teddy-day','en','advance happy teddy day','Advance Teddy Day wishes for 9 Feb and night-before timing; distinct from live teddy-day-wishes.','anticipation and savouring'),
 ('E','teddy-day-wishes-everyone-group','en','happy teddy day all of you','Teddy Day wishes for groups (family, office, class chats) that do not read romantic; distinct from live teddy-day-wishes-friends.','group chat norms'),
 ('E','teddy-day-wishes-emoji','en','teddy day wishes with emoji','Teddy Day wishes built with emoji, and which emoji read wrong; distinct from the emoji-meaning row (compose, not decode).','emoji use and tone'),
 ('E','teddy-day-radha-krishna-images','en','teddy day radha krishna images','Radha-Krishna Teddy Day images and devotional-romantic lines, respectful use of deity imagery.','religious imagery in romantic expression'),
 ('E','teddy-day-memes','en','happy teddy day memes','Teddy Day memes (single, couple, friends): make your own, avoid copyrighted templates; distinct from live teddy-day-quotes-funny.','humour in relationships'),
 # F: other occasions with a teddy
 ('F','teddy-bear-anniversary-gift','en','teddy bear anniversary gift','A teddy for an anniversary: pairing with a note/date, when it suits; distinct from live teddy-bear-gift-valentines.','anniversary rituals'),
 ('F','teddy-bear-birthday-gift-girlfriend','en','teddy bear gift for girlfriend birthday','Teddy as her birthday gift: size, add-ons, wording; distinct from live teddy-bear-gift-girlfriend (Teddy Day).','birthday gift expectations'),
 ('F','teddy-bear-birthday-wishes','en','teddy bear birthday wishes','Birthday wishes to send with a teddy (any recipient); distinct from live teddy-bear-messages.','birthday greetings'),
 ('F','teddy-bear-hug-quotes','en','teddy bear hug quotes','Teddy + hug quotes bridging Teddy Day (10 Feb) and Hug Day (12 Feb).','affectionate touch and wellbeing'),
 ('F','valentines-day-teddy-bear-images','en','happy valentines day teddy bear images','Valentine\'s Day teddy images (US/global, 14 Feb): make vs pick, captions; distinct from live teddy-day-images.','romantic image sharing'),
 # G: language + recipient gaps (south and Nepali, Bengali husband)
 ('G','teddy-day-wishes-girlfriend-kannada','kn','teddy day wishes for girlfriend in kannada','Kannada Teddy Day wishes for a girlfriend; distinct from live teddy-day-quotes-kannada (no recipient) and -husband-kannada.','Kannada terms of endearment'),
 ('G','teddy-day-wishes-boyfriend-kannada','kn','teddy day wishes for boyfriend in kannada','Kannada Teddy Day wishes for a boyfriend; distinct from the girlfriend-kannada row.','Kannada romantic address'),
 ('G','teddy-day-quotes-girlfriend-telugu','te','teddy day quotes for girlfriend in telugu','Telugu Teddy Day lines for a girlfriend; distinct from live teddy-day-quotes-telugu (no recipient).','Telugu terms of endearment'),
 ('G','teddy-day-wishes-girlfriend-nepali','ne','teddy day wishes for girlfriend in nepali','Nepali Teddy Day wishes for a girlfriend; distinct from live teddy-day-wishes-nepali (general).','Nepali romantic expression'),
 ('G','teddy-day-wishes-husband-bengali','bn','teddy day wishes for husband in bengali','Bengali Teddy Day wishes for a husband; distinct from live teddy-day-wishes-girlfriend-bangla and -quotes-bengali.','Bengali spousal address'),
 # H: language format gaps (Bengali, Gujarati, Marathi)
 ('H','teddy-day-wishes-wife-bengali','bn','teddy day wishes for wife bengali','Bengali Teddy Day wishes for a wife; distinct from the husband-bengali row and live -girlfriend-bangla.','Bengali terms of endearment for spouses'),
 ('H','teddy-day-wishes-wife-gujarati','gu','teddy day wishes for wife in gujarati','Gujarati Teddy Day wishes for a wife; distinct from live teddy-day-quotes-gujarati / -shayari-gujarati.','Gujarati spousal address'),
 ('H','teddy-day-captions-bangla','bn','teddy day captions bangla','Short Bangla Instagram captions for Teddy Day; distinct from live teddy-day-quotes-bengali (caption length, posting).','Bengali social media language'),
 ('H','teddy-day-images-marathi','mr','teddy day images in marathi','Marathi-text Teddy Day images: make your own, Devanagari fonts; distinct from live teddy-day-images-hindi.','Marathi romantic expression'),
 ('H','teddy-day-images-bengali','bn','teddy day images bengali','Bengali-text Teddy Day images, Bengali script fonts; distinct from live teddy-day-images-hindi.','Bengali script in digital media'),
 # I: boyfriend / girlfriend / best-friend format gaps
 ('I','teddy-day-shayari-boyfriend','hi','teddy day shayari for boyfriend','Teddy Day shayari for a boyfriend; distinct from live teddy-day-shayari-girlfriend / -husband.','Hindi-Urdu poetic romance'),
 ('I','teddy-day-captions-girlfriend','en','teddy day caption for girlfriend','Instagram captions for posting your girlfriend on Teddy Day; distinct from live teddy-day-captions-love / -wife.','couple posts on Instagram'),
 ('I','teddy-day-images-boyfriend','en','teddy day images for boyfriend','Teddy Day images to send a boyfriend; distinct from live teddy-day-images-love / -husband.','romantic image sharing'),
 ('I','teddy-day-images-girlfriend','en','teddy day images for girlfriend','Teddy Day images to send a girlfriend; distinct from live teddy-day-images-love / -wife.','romantic image sharing'),
 ('I','teddy-day-images-best-friend','en','teddy day images for best friend','Platonic Teddy Day images for a best friend; distinct from live teddy-day-wishes-best-friend (images, not text).','friendship maintenance'),
 # J: remaining gaps
 ('J','teddy-day-wishes-sali-ji','hi','happy teddy day sali ji','Light, respectful Teddy Day lines for a sister-in-law (sali), family-safe boundaries.','in-law joking relationships'),
 ('J','teddy-day-quotes-baby-boy','en','teddy day quotes for baby boy','Baby\'s first Teddy Day: lines and a safe-plush checklist for infants; distinct from live teddy-bear-gift-kids.','infant comfort objects and safety'),
 ('J','teddy-bear-quotes-cute','en','teddy bear quotes cute','Cute teddy bear quotes for cards and tags; distinct from live teddy-bear-quotes-inspirational (tone).','cuteness perception'),
 ('J','teddy-bear-themed-gifts','en','teddy bear related gifts','Teddy-themed gifts that are not plush (mugs, jewellery, lamps); distinct from live teddy-bear-gift-ideas.','gift novelty and preference'),
 ('J','teddy-bear-gift-price-guide','en','teddy bear gift for girlfriend price','What a teddy costs by size and material, and what you pay for; distinct from live teddy-bear-gift-big-size.','price and perceived gift value'),
]
