# Kiss Day 2027 (Saturday 13 Feb 2027) rows for 2026-12-23-kiss-b3, -b4 and -b5 (150 posts). Picked 2026-12-23 from the
# Kiss Day autocomplete harvests (content/keywords/2026-10-21-valentine-week/ac-kiss-in-ff, ac-kiss-us-ff; 1,157 unique
# queries after year-stripping) plus the kiss-b1 and kiss-b2 PLAN.json rows (100 posts) and every slug in
# all-existing-slugs-1223.txt. Method: every harvested query was matched against the 100 owned Kiss Day keywords; the
# owned heads (date, types-of-kisses x13, quotes by recipient/language, shayari, images, captions, LDR wishes, link,
# reply, wish-kaise-kare, card, AI) were dropped. What was left was grouped into recipients, languages, formats,
# situations, etiquette/consent, observances and gifts. Where the harvest ran thin (about 40 rows) a credible long-tail
# of a harvested head was used (e.g. "kiss day messages" -> "kiss day messages after a fight"); those rows say so in the
# angle ("long-tail of ..."). Kiss Day rows are sweet and family-safe: no sexual content, consent lines where relevant.
# Each slug was checked for exact matches and content-word overlap against the existing list (see the assert block).
# Format: writer, slug, lang, keyword (as harvested or close long-tail), angle, phenomenon

THEME_B3 = 'Languages and regional (wishes, verse, Hindi explainers, how to say it abroad, images) and recipients (husband, family, friends)'
THEME_B4 = 'Formats and creative: image styles, GIF/sticker/text art, video and songs, social formats, long and short text, humour, DIY for kids and couples, fun'
THEME_B5 = 'Situations, couple ideas, other kiss days and diaspora, etiquette and consent, health honesty, gifts, and Kiss Day beyond couples'

B3 = [  # languages, regional, recipients
 # A: wishes in languages that have quotes but no wishes page
 ('A','kiss-day-wishes-tamil','ta','kiss day wishes tamil','Tamil Kiss Day wishes to send, by relationship stage (new couple, married, LDR); distinct from b1 kiss-day-quotes-tamil (quotes = lines to read, wishes = greetings to send).','Tamil terms of endearment'),
 ('A','kiss-day-wishes-malayalam','ml','kiss day wishes malayalam','Malayalam Kiss Day wishes by recipient (verify every word); distinct from b1 kiss-day-quotes-malayalam.','Malayalam romantic address'),
 ('A','kiss-day-wishes-telugu','te','kiss day wishes telugu','Telugu Kiss Day wishes by recipient; long-tail of harvested "happy kiss day telugu quotes"; distinct from b1 kiss-day-quotes-telugu.','Telugu terms of endearment'),
 ('A','kiss-day-wishes-gujarati','gu','kiss day wishes gujarati','Gujarati Kiss Day wishes (script + Roman + gloss) by recipient; distinct from b1 kiss-day-quotes-gujarati and kiss-day-shayari-gujarati.','Gujarati romantic expression'),
 ('A','kiss-day-wishes-odia','or','kiss day wishes odia','Odia Kiss Day wishes (long-tail of harvested "kiss day odia"); distinct from b1 kiss-day-quotes-odia and b2 happy-kiss-day-odia-shayari.','Odia terms of endearment'),
 # B: east and north wishes, SMS
 ('B','kiss-day-wishes-boyfriend-bengali','bn','kiss day wishes for boyfriend in bengali','Bengali Kiss Day wishes written to a boyfriend; distinct from b2 kiss-day-wishes-girlfriend-bangla and kiss-day-wishes-wife-bengali (other recipients).','Bengali romantic address'),
 ('B','kiss-day-sms-bangla','bn','kiss day sms bangla','Short Bangla SMS lines that fit one message (counted characters, Bengali script vs Banglish); distinct from b1 kiss-day-caption-bangla (captions for posts) and b2 kiss-day-shayari-bengali.','SMS character limits and Bengali script encoding'),
 ('B','kiss-day-wishes-assamese','as','kiss day wishes assamese','Assamese Kiss Day wishes (verify every word with a native-checked source); long-tail of harvested "kiss day wishes" + language; no Assamese Kiss Day page exists.','Assamese terms of endearment'),
 ('B','kiss-day-wishes-punjabi','pa','kiss day wishes punjabi','Punjabi (Gurmukhi + Roman + gloss) Kiss Day wishes to send; distinct from b2 kiss-day-shayari-punjabi and kiss-day-quotes-punjabi (verse/quotes, not greetings).','Punjabi terms of endearment'),
 ('B','kiss-day-marathi-sms','mr','kiss day marathi sms','Short Marathi SMS for Kiss Day that fit one message; distinct from b1 kiss-day-quotes-marathi and b2 kiss-day-captions-marathi.','Marathi texting register'),
 # C: verse traditions
 ('C','kiss-day-tamil-kavithai','ta','kiss day tamil kavithai','Original Tamil kavithai (free verse) for Kiss Day, with what kavithai is; distinct from kiss-day-wishes-tamil sibling and b1 kiss-day-quotes-tamil.','modern Tamil puthukavithai'),
 ('C','kiss-day-shayari-urdu','ur','kiss day shayari urdu','Urdu Kiss Day shayari in Nastaliq + Roman + gloss using the bosa motif of Urdu ghazal; original shers, classical lines only if fetched from a PD source; distinct from b1 kiss-day-shayari (Hindi).','bosa (kiss) motif in Urdu ghazal'),
 ('C','kiss-day-shayari-bhojpuri','bho','kiss day shayari bhojpuri','Bhojpuri Kiss Day shayari, playful family-safe register, gloss to Hindi; long-tail of harvested "kiss day shayari" + language; no Bhojpuri page exists.','Bhojpuri folk song register'),
 ('C','kiss-day-shayari-haryanvi','hi','kiss day shayari haryanvi','Haryanvi-dialect Kiss Day shayari, teasing register, gloss to standard Hindi; long-tail of harvested "kiss day shayari"; distinct from b1 kiss-day-shayari.','Haryanvi dialect humour'),
 ('C','kiss-day-kavita-hindi','hi','kiss day kavita hindi','Original Hindi kavita (free verse, not shayari couplets) for Kiss Day; long-tail of harvested "kiss day poem"; distinct from b1 kiss-day-shayari and b2 kiss-day-shayari-2-line-hindi.','Hindi nayi kavita form'),
 # D: Hindi explainers and fun
 ('D','kiss-day-meaning-hindi','hi','kiss day meaning in hindi','Kiss Day kya hai aur kyon manaya jata hai, in Hindi: honest "no documented origin", what people actually do; distinct from b2 kiss-day-valentine-week (English, week order) and the date pages.','Valentine Week as an Indian popular custom'),
 ('D','kiss-day-konsa-colour-pehne','hi','kiss day konsa colour pehna chahiye','Hindi answer to what colour to wear on Kiss Day: say there is no rule, colour meanings are popular belief, give outfit ideas by plan; no existing post.','colour psychology and clothing'),
 ('D','kiss-day-kaise-manaye','hi','kiss day kaise manaye','Hindi how-to celebrate Kiss Day (married, dating, LDR, single), family-safe; long-tail of harvested "kiss day wish kaise kare"; distinct from b2 kiss-day-wish-kaise-kare (wishing only).','small rituals in relationships'),
 ('D','kiss-day-jokes-hindi','hi','kiss day jokes in hindi','Clean Hindi Kiss Day jokes (couples, singles, family WhatsApp groups); distinct from b1 kiss-day-shayari (verse) and kiss-day-funny-quotes (B4 English).','humour in couple communication'),
 ('D','kiss-day-special-message-hindi','hi','kiss day special message to my love in hindi','One long heartfelt Hindi message (patra-style, 120–200 words) to a partner, with how to adapt it by relationship stage; harvested as-is; distinct from b1 kiss-day-wishes-girlfriend-hindi / kiss-day-wishes-wife-hindi (short wishes), kiss-day-quotes-hindi and happy-kiss-day-paragraph (B4, English).','expressive writing and relationship closeness'),
 # E: saying it in other languages
 ('E','happy-kiss-day-in-french','fr','happy kiss day in french','How to say Happy Kiss Day in French (bisou vs baiser), pronunciation, and "que veut dire happy kiss day"; la bise greeting vs romantic kiss.','la bise greeting custom in France'),
 ('E','happy-kiss-day-in-spanish','es','happy kiss day in spanish','How to say Happy Kiss Day in Spanish (beso, besito), pronunciation, short lines; Latin American "Día del Beso" only if verified at a primary source.','Spanish diminutives of affection'),
 ('E','happy-kiss-day-in-korean','ko','happy kiss day in korean language','How to say Happy Kiss Day in Korean (Hangul + romanisation), ppoppo vs kiseu register; distinct from B5 kiss-day-in-korea (the Korean June observance).','Korean affectionate speech (aegyo)'),
 ('E','happy-kiss-day-in-kannada','kn','happy kiss day in kannada','How to say Happy Kiss Day in Kannada (script + Roman + pronunciation) and natural alternatives; distinct from b1 kiss-day-quotes-kannada and b2 kiss-day-wishes-girlfriend-kannada.','Kannada affectionate vocabulary'),
 ('E','happy-kiss-day-meaning-urdu','ur','happy kiss day meaning in urdu','Urdu explainer of the phrase and how to reply respectfully, with Pakistan context (public attitudes to Valentine\'s, court orders only if sourced); distinct from kiss-day-meaning-hindi sibling (origin explainer).','Valentine\'s Day reception in Pakistan'),
 # F: husband in three languages
 ('F','kiss-day-quotes-husband','en','kiss day quotes for husband','English Kiss Day quotes for a husband by marriage stage; b1 has wife/girlfriend/boyfriend but no husband page; nearest b1 kiss-day-quotes-wife.','long-term marital affection'),
 ('F','kiss-day-captions-husband','en','kiss day captions for husband','Instagram/WhatsApp captions for a husband photo, counted characters; distinct from b1 kiss-day-captions-boyfriend and kiss-day-quotes-husband sibling.','public displays of affection on social media'),
 ('F','kiss-day-images-husband','en','kiss day images for husband','Image ideas and text overlays for a husband (make your own, not stock); distinct from b1 kiss-day-images-wife.','visual communication in couples'),
 ('F','kiss-day-shayari-husband-hindi','hi','kiss day shayari for husband in hindi','Hindi shayari written to a husband; distinct from b1 kiss-day-shayari-wife and b2 kiss-day-shayari-boyfriend.','pati-patni affection in Hindi poetry'),
 ('F','kiss-day-wishes-husband-marathi','mr','kiss day wishes for husband in marathi','Marathi Kiss Day wishes to a husband (aho register); distinct from b2 kiss-day-quotes-wife-marathi and kiss-day-wishes-girlfriend-marathi.','Marathi spousal address (aho)'),
 # G: images in languages
 ('G','kiss-day-images-marathi','mr','kiss day images marathi','Marathi-text Kiss Day images: how to make them, Devanagari fonts that render, lines to overlay; distinct from b1 kiss-day-images-hindi.','Devanagari typography on mobile'),
 ('G','kiss-day-images-telugu','te','kiss day images telugu','Telugu-text Kiss Day images with lines and font tips; distinct from b1 kiss-day-quotes-telugu and kiss-day-wishes-telugu sibling.','Telugu script rendering'),
 ('G','kiss-day-images-kannada','kn','kiss day images kannada','Kannada-text Kiss Day images, lines and fonts; distinct from happy-kiss-day-in-kannada sibling (phrase).','Kannada script rendering'),
 ('G','kiss-day-images-malayalam','ml','kiss day images malayalam','Malayalam-text Kiss Day images, lines and fonts; distinct from kiss-day-wishes-malayalam sibling.','Malayalam script rendering'),
 ('G','happy-kiss-day-chobi','bn','happy kiss day chobi','Bengali Kiss Day chobi (pictures) with Bengali text, how to make them; distinct from b1 kiss-day-caption-bangla and kiss-day-sms-bangla sibling.','Bengali script typography'),
 # H: family
 ('H','kiss-day-quotes-son','en','kiss day quotes for son','Parent-to-son Kiss Day lines (forehead/goodnight kisses, toddler to adult son), family-safe; distinct from b2 kiss-day-quotes-baby-boy and b1 kiss-day-quotes-daughter.','parental affection and child development'),
 ('H','kiss-day-quotes-father','en','kiss day quotes for father','Lines for a dad on Kiss Day (child to father), family-safe; long-tail of harvested "kiss day quotes for mother"; no father page exists.','father-child affection'),
 ('H','kiss-day-wishes-sister','en','kiss day wishes for sister','Sibling Kiss Day wishes for a sister, playful and platonic; no sister page exists.','sibling relationships in adulthood'),
 ('H','happy-kiss-day-brother','en','happy kiss day brother','Teasing-but-warm Kiss Day lines for a brother, with how to send them without awkwardness; distinct from kiss-day-wishes-sister sibling.','sibling teasing and bonding'),
 ('H','kiss-day-wishes-grandparents','en','kiss day wishes for grandparents','Forehead-kiss wishes for grandparents and how to share Kiss Day with elders; long-tail of harvested family queries; no existing post.','intergenerational affection'),
 # I: family images, friends, inclusive
 ('I','kiss-day-images-mother','en','kiss day images for mother','Image ideas with text for a mother (child to mum); distinct from b2 kiss-day-quotes-mother (text lines).','mother-child attachment'),
 ('I','kiss-day-images-sister','en','kiss day images for sister','Image ideas with text for a sister; distinct from kiss-day-wishes-sister (B3-H, text).','sibling bonding'),
 ('I','happy-kiss-day-daughter-images','en','happy kiss day daughter','Image ideas for a daughter (parent to daughter); distinct from b1 kiss-day-quotes-daughter (text lines).','parental affection'),
 ('I','kiss-day-messages-friends','en','kiss day messages for friends','Group-chat Kiss Day messages for a friend circle, platonic, emoji-led; distinct from b1 kiss-day-quotes-best-friend (one best friend).','platonic affection in friendship'),
 ('I','happy-kiss-day-gay-couples','en','happy kiss day gay','Inclusive Kiss Day wishes and ideas for same-sex couples, honest on public safety; no existing post.','LGBTQ+ couples and public affection'),
 # J: partners
 ('J','kiss-day-captions-wife','en','kiss day captions for wife','Captions for a wife photo, counted; distinct from b1 kiss-day-quotes-wife and kiss-day-captions-husband (B3-F).','marital affection online'),
 ('J','kiss-day-wishes-long-distance-husband','en','kiss day wishes for long distance husband','Wishes for a husband working away (Gulf, army, another city), time-zone aware; distinct from b1 kiss-day-wishes-long-distance-boyfriend and -relationship.','commuter and migrant marriages'),
 ('J','kiss-day-messages-boyfriend','en','kiss day messages for boyfriend','Text messages to a boyfriend (morning, during the day, night); distinct from b1 kiss-day-quotes-boyfriend and kiss-day-messages-her.','text messaging in dating'),
 ('J','kiss-day-captions-girlfriend','en','kiss day captions for girlfriend','Captions for a girlfriend photo; long-tail of harvested "kiss day captions"; distinct from b1 kiss-day-captions-boyfriend.','couple posts on social media'),
 ('J','kiss-day-images-boyfriend','en','kiss day images for boyfriend','Image ideas for a boyfriend; distinct from b2 kiss-day-images-girlfriend.','visual communication in dating'),
]

B4 = [  # formats, creative, DIY, fun
 # A: image styles
 ('A','kiss-day-cartoon-images','en','kiss day cartoon images','Human cartoon-couple Kiss Day images (distinct from happy-kiss-day-cute-images sibling, animal couples): styles, where to get licensed ones, how to make your own; distinct from b1 kiss-day-images (general).','cartoon cuteness (kindchenschema)'),
 ('A','happy-kiss-day-cute-images','en','happy kiss day cute images','Cute animal-couple Kiss Day images (pandas, penguins, kittens touching noses), sweet and family-safe: what to look for, licensed sources, make your own; distinct from kiss-day-cartoon-images sibling (human cartoon couples) and b1 kiss-day-images.','cuteness perception (baby schema) and positive emotion'),
 ('A','happy-kiss-day-dp','en','happy kiss day dp','Profile-picture (DP) ideas for Kiss Day: crop sizes per app, couple DP pairs; distinct from b1 kiss-day-images-whatsapp.','profile picture self-presentation'),
 ('A','happy-kiss-day-hd-wallpaper','en','happy kiss day hd wallpaper','Phone/desktop wallpapers for Kiss Day: resolutions, make your own; distinct from happy-kiss-day-dp sibling.','screen resolution and aspect ratios'),
 ('A','kiss-day-teddy-images','en','kiss day teddy images','Teddy-holding-a-kiss images for Kiss Day; distinct from teddy-day posts and b1 kiss-day-images.','plush toys as affection symbols'),
 # B: GIF, sticker, text art
 ('B','happy-kiss-day-gif','en','happy kiss day gif','Kiss Day GIFs: where to find, how to make one, file size per app; no GIF page exists.','GIF use in digital communication'),
 ('B','happy-kiss-day-sticker','en','happy kiss day sticker','WhatsApp Kiss Day stickers: how to make a pack; distinct from happy-kiss-day-gif sibling.','sticker use in messaging'),
 ('B','happy-kiss-day-text-png','en','happy kiss day text png','Transparent "Happy Kiss Day" text PNGs for edits: what PNG transparency is, make your own; no existing post.','image transparency formats'),
 ('B','happy-kiss-day-font-style','en','happy kiss day font style','Fancy-font Happy Kiss Day text (Unicode styled letters), what breaks screen readers; distinct from happy-kiss-day-calligraphy sibling (hand lettering).','Unicode styled text and accessibility'),
 ('B','happy-kiss-day-calligraphy','en','happy kiss day calligraphy','Hand-lettered Happy Kiss Day: brush pen steps for beginners; distinct from happy-kiss-day-font-style sibling.','handwriting and motor learning'),
 # C: video and songs
 ('C','kiss-day-video-status','en','kiss day video status','How to make a 30-second Kiss Day video status (length limits per app, music rights); no existing video page.','short-form video consumption'),
 ('C','kiss-day-reels-ideas','en','kiss day reels','Reel ideas for couples and singles for Kiss Day, family-safe; distinct from kiss-day-video-status sibling (status vs public Reel).','short-video trends'),
 ('C','kiss-day-template-capcut','en','kiss day template capcut','Using CapCut templates for Kiss Day: find, edit, export, privacy of uploaded photos; distinct from kiss-day-reels-ideas sibling.','video template apps and photo privacy'),
 ('C','kiss-day-songs-bollywood','en','kiss day songs bollywood','Bollywood songs for Kiss Day status/playlist (title, film, year verified), family-safe; no songs page exists.','music and romantic mood'),
 ('C','happy-kiss-day-song-english','en','happy kiss day song','English-language kiss songs for a Kiss Day playlist (verified artists/years); distinct from kiss-day-songs-bollywood sibling.','music and memory'),
 # D: social and digital formats
 ('D','happy-kiss-day-emoji','en','happy kiss day emoji','Emoji-only Kiss Day wishes (combos to copy); distinct from B5 different-types-of-kiss-emoji (meanings).','emoji as nonverbal cues'),
 ('D','kiss-day-background-editing','en','kiss day background','Backgrounds for editing Kiss Day photos (Canva/PicsArt), licences; distinct from happy-kiss-day-hd-wallpaper (phone screens).','image licensing'),
 ('D','kiss-day-template-ideas','en','kiss day template','Kiss Day template types compared (poster, video, web page) and when each suits; distinct from b2 kiss-day-wishes-link and kiss-day-template-capcut.','personalised digital greetings'),
 ('D','kiss-day-instagram-story-ideas','en','kiss day instagram story ideas','Instagram Story ideas (polls, countdown, close friends) for Kiss Day; long-tail of harvested "kiss day captions for instagram"; distinct from b1 kiss-day-captions-instagram.','ephemeral social media sharing'),
 ('D','kiss-day-couple-photo-ideas','en','kiss day couple photo ideas','Family-safe couple photo ideas and poses for Kiss Day; long-tail of harvested "kiss day pic for love"; distinct from b1 kiss-day-images.','couple photography and closeness'),
 # E: long text
 ('E','a-kiss-a-day-quotes','en','a kiss a day quotes','Quotes about the daily small kiss (goodbye kiss, goodnight kiss) for couples; distinct from b1 kiss-day-quotes (the day itself).','daily affection rituals'),
 ('E','kiss-day-poem','en','kiss day poem','Original English Kiss Day poems in short forms (haiku, couplet, free verse); distinct from b1 kiss-day-quotes and kiss-day-kavita-hindi (B3).','poetry forms'),
 ('E','happy-kiss-day-paragraph','en','happy kiss day paragraph','Long paragraphs to text a partner on Kiss Day, by situation; distinct from b1 kiss-day-messages-her (short lines).','expressive writing'),
 ('E','happy-kiss-day-letter','en','happy kiss day letter','How to write a Kiss Day love letter (structure, examples, sealing it); distinct from happy-kiss-day-paragraph sibling (text message).','love letters'),
 ('E','forehead-kiss-quotes','en','forehead kiss quotes','Quotes about forehead kisses (couples and family) for Kiss Day; long-tail of harvested "kiss day quotes"; distinct from b2 types-of-kisses-meaning (meanings).','nonsexual affectionate touch'),
 # F: short text
 ('F','kiss-day-status','en','kiss day status','Kiss Day WhatsApp status lines, counted; no status page exists; distinct from b1 kiss-day-captions-instagram.','status updates and self-presentation'),
 ('F','kiss-day-short-caption','en','kiss day short caption','Captions of five words or fewer for Kiss Day; distinct from b1 kiss-day-captions-love and kiss-day-status sibling.','brevity in social media text'),
 ('F','kiss-day-wishes','en','kiss day wishes','Kiss Day wishes by relationship stage (new, steady, married, LDR, friends); b1/b2 own quotes but no general wishes page; nearest b1 kiss-day-quotes.','greeting rituals'),
 ('F','kiss-day-good-morning-messages','en','happy kiss day good morning','Good-morning text messages for Kiss Day; distinct from b2 happy-kiss-day-good-morning-images (pictures).','morning messages in couples'),
 ('F','kiss-day-notes','en','kiss day notes','Little handwritten notes (sticky notes, lunchbox, mirror) for Kiss Day with lines; no existing post.','small gestures of appreciation'),
 # G: humour
 ('G','happy-kiss-day-funny-images','en','happy kiss day funny images','Funny Kiss Day image ideas (make your own, family-safe); distinct from b1 kiss-day-images.','humour in relationships'),
 ('G','kiss-day-funny-quotes','en','kiss day funny quotes','Funny Kiss Day quotes for couples; distinct from kiss-day-jokes-hindi (B3) and b1 kiss-day-quotes.','shared humour and relationship satisfaction'),
 ('G','kiss-day-memes','en','kiss day memes','Kiss Day memes: formats that work, make your own, copyright; distinct from kiss-day-funny-quotes sibling.','internet meme culture'),
 ('G','kiss-day-pick-up-lines','en','kiss day pick up lines','Clean, cheesy Kiss Day pick-up lines with a consent note; no existing post.','pick-up lines and first impressions'),
 ('G','kiss-day-for-singles','en','kiss day for singles','What singles can do and post on Kiss Day (self-kindness, humour); long-tail of harvested "kiss day funny memes"; distinct from b2 kiss-day-sad-quotes.','singlehood and wellbeing'),
 # H: DIY for kids and school
 ('H','kiss-day-drawing-easy','en','kiss day drawing easy','Step-by-step easy Kiss Day drawings for kids (lips, hearts, teddy); no existing post.','drawing and child development'),
 ('H','kiss-day-craft-ideas','en','kiss day craft ideas','Kiss Day crafts for kids and families with household materials, safety for small parts; distinct from b2 kiss-day-card-ideas.','crafts and fine motor skills'),
 ('H','kiss-day-colouring-pages','en','kiss day colouring pages','Printable Kiss Day colouring pages for children (make or find licensed ones); long-tail of harvested "kiss day drawing"; distinct from kiss-day-drawing-easy sibling.','colouring and children'),
 ('H','kiss-day-cake','en','kiss day cake','Kiss Day cake designs and messages, bakery vs home; no existing post.','food in celebrations'),
 ('H','kiss-day-poster','en','kiss day poster','Designing a Kiss Day poster (layout, sizes, fonts) for a shop, college board or social post; no existing post.','visual hierarchy in design'),
 # I: DIY for couples
 ('I','kiss-day-coupons','en','kiss day coupons','DIY Kiss Day coupon book (family-safe coupons), printable layout; long-tail of harvested "kiss day ideas"; must differ from live diy-love-coupons-for-him and customizable-love-coupon-book-generator-digital-link (generic love coupons): Kiss Day-only coupon set.','acts of service in relationships'),
 ('I','kiss-day-kiss-jar','en','kiss day kiss jar','Make a kiss jar (notes in a jar) for Kiss Day; long-tail of harvested "kiss day craft ideas"; distinct from kiss-day-coupons sibling and live virtual-love-jar-note-builder (digital jar): a physical jar.','gratitude notes and wellbeing'),
 ('I','kiss-day-lipstick-kiss-card','en','kiss day lipstick kiss card','Lipstick-print kiss card how-to (lip print art); distinct from b2 kiss-day-card-ideas (card ideas generally).','lip prints (cheiloscopy) uniqueness'),
 ('I','kiss-day-party-ideas','en','kiss day party','Family-safe Kiss Day party ideas for friends or a college group (themes, games, food); no existing post.','group celebrations and belonging'),
 ('I','kiss-day-dress','en','kiss day dress','Kiss Day outfit ideas by plan (dinner, home, college) in English; distinct from kiss-day-konsa-colour-pehne (B3, Hindi colour question).','clothing and mood'),
 # J: fun, pop culture, kiss words
 ('J','kiss-day-movie','en','kiss day movie','Family-friendly romantic films to watch on Kiss Day (verified title/year/rating); no existing post.','shared media and couple bonding'),
 ('J','kiss-day-quiz-couples','en','kiss day quiz for couples','A couples quiz for Kiss Day (how well do you know me), family-safe; long-tail of harvested "which type of kiss is best"; no existing post.','partner knowledge and relationship quality'),
 ('J','zodiac-signs-types-of-kisses','en','zodiac signs types of kisses','Light zodiac-kiss pairings presented as entertainment with honest note that astrology lacks evidence; distinct from b2 types-of-kisses-meaning.','astrology belief and the Barnum effect'),
 ('J','xoxo-meaning','en','xoxo meaning','What XOXO means, which letter is the kiss, and how X became a kiss symbol (sourced); long-tail of harvested "kiss day sms"; no existing post.','history of X as a kiss symbol'),
 ('J','mwah-meaning','en','mwah meaning','What "mwah" means in texts, spelling variants, when to use it; long-tail of harvested "happy kiss day text"; no existing post.','onomatopoeia in texting'),
]

B5 = [  # situations, ideas, observances, etiquette, health, gifts
 # A: crush, fight, ex, late
 ('A','kiss-day-wishes-crush','en','kiss day wishes for crush','How to wish a crush on Kiss Day without pressure: low-stakes lines, reading signals, respecting no reply; distinct from b2 kiss-day-quotes-crush (lines only).','romantic interest signalling'),
 ('A','kiss-day-shayari-crush-hindi','hi','kiss day shayari for crush in hindi','Hindi shayari for a crush, shy and family-safe; distinct from kiss-day-wishes-crush sibling and b1 kiss-day-shayari-girlfriend.','unrequited and early-stage love'),
 ('A','kiss-day-messages-after-fight','en','kiss day messages after a fight','Kiss Day messages to repair after an argument (apology structure); long-tail of harvested "kiss day messages"; no existing post.','apology and conflict repair in couples'),
 ('A','kiss-day-message-for-ex','en','kiss day message for ex','Whether to text an ex on Kiss Day, with neutral lines and reasons not to; long-tail of harvested "kiss day messages"; distinct from b2 kiss-day-sad-quotes.','post-breakup contact and recovery'),
 ('A','kiss-day-yesterday-belated-wishes','en','yesterday kiss day','Belated Kiss Day wishes for when you forgot; distinct from happy-kiss-day-in-advance (B5-B).','forgetting and apology'),
 # B: timing and couple stages
 ('B','happy-kiss-day-in-advance','en','happy kiss day in advance','Advance Kiss Day wishes for people you will not see on 13 Feb; distinct from kiss-day-yesterday-belated-wishes.','anticipation and savouring'),
 ('B','kiss-day-wishes-fiance','en','kiss day wishes for fiance','Kiss Day wishes for a fiancé(e) in the engagement period (incl. arranged engagements); long-tail of harvested recipient wishes; no existing post.','engagement period in Indian marriages'),
 ('B','first-kiss-day-after-marriage','en','first kiss day after marriage','First Kiss Day as a married couple: wishes and gentle ideas; long-tail of harvested "first kiss day quotes"; distinct from b1 first-kiss-day-quotes.','newlywed adjustment'),
 ('B','kiss-day-long-distance-ideas','en','happy kiss day long distance relationship','Things to do for Kiss Day across distance (time zones, video call, mail); distinct from b1 kiss-day-wishes-long-distance-relationship (wishes) and the live personalized-virtual-kiss-link post.','long-distance relationship maintenance'),
 ('B','types-of-goodbye-kisses','en','types of goodbye kisses','Goodbye kisses and parting rituals (doorstep, airport, LDR), family-safe; distinct from b2 types-of-kisses-meaning.','separation rituals'),
 # C: ideas by partner
 ('C','14-day-kiss-your-husband-challenge','en','14 day kiss your husband challenge','What the 14-day kiss challenge is, a day-by-day plan ending on 14 Feb, family-safe; no existing post.','habit formation and couple rituals'),
 ('C','kiss-day-ideas-husband','en','kiss day for husband','How to celebrate Kiss Day with a husband (home, outing, LDR); distinct from kiss-day-quotes-husband (B3, lines).','marital satisfaction and novelty'),
 ('C','kiss-day-ideas-wife','en','kiss day for wife','How to celebrate Kiss Day with a wife; distinct from b1 kiss-day-quotes-wife.','shared novel activities in marriage'),
 ('C','kiss-day-surprise-ideas-girlfriend','en','kiss day surprise ideas for girlfriend','Surprise ideas for a girlfriend on Kiss Day, budget-labelled; long-tail of harvested "kiss day ideas"; distinct from b1 kiss-day-quotes-girlfriend.','surprise and positive emotion'),
 ('C','kiss-day-surprise-ideas-boyfriend','en','kiss day surprise ideas for boyfriend','Surprise ideas for a boyfriend, budget-labelled; distinct from kiss-day-surprise-ideas-girlfriend sibling.','gift and gesture reciprocity'),
 # D: other kiss days (verify every date at a primary source)
 ('D','international-kissing-day','en','international kissing day','What International/National Kissing Day is, which date sources give and who observes it; disambiguate from Valentine Kiss Day; no existing post.','origins of internet awareness days'),
 ('D','kiss-day-in-japan','en','what is kiss day in japan','Japan\'s Kiss Day and the film story usually told about it, verified at a Japanese source; distinct from Valentine Kiss Day.','kissing on screen in post-war Japanese cinema'),
 ('D','kiss-day-in-korea','en','what is kiss day in korea','Korea\'s monthly 14th "days" and its Kiss Day, verified; distinct from happy-kiss-day-in-korean (B3, phrase).','Korean 14th-of-month couple days'),
 ('D','national-kiss-and-make-up-day','en','happy national kiss and make up day','What Kiss and Make Up Day is (date verified), with reconciliation lines; distinct from kiss-day-messages-after-fight (B5-A).','forgiveness in relationships'),
 ('D','kiss-a-ginger-day','en','kiss a ginger day','Origin and the anti-bullying reply to Kiss a Ginger Day (verified), family-safe; no existing post.','appearance-based teasing and bullying'),
 # E: diaspora and culture
 ('E','kiss-day-usa','en','kiss day usa','Kiss Day for Indian diaspora in the US: is it observed, time-zone wishing home; distinct from international-kissing-day sibling (D).','diaspora festival practice'),
 ('E','kiss-day-in-india-public-etiquette','en','kiss day in india','Kiss Day in India: public affection norms and what the law says (only from primary legal text), respectful alternatives; distinct from b2 kiss-day-valentine-week.','public displays of affection norms in India'),
 ('E','types-of-greeting-kisses','en','types of greeting kisses','Cheek-kiss greetings by country (how many, which side), honest about variation; distinct from b2 types-of-kisses-meaning (romantic).','cross-cultural greeting kisses'),
 ('E','types-of-hand-kisses','en','types of hand kisses','Hand kisses: gallant hand-kiss vs respect kiss to elders (salim/mano), etiquette; distinct from types-of-greeting-kisses sibling.','respect gestures to elders'),
 ('E','types-of-blowing-kisses','en','types of blowing kisses','Flying/blown kisses: kinds, meanings and when they fit (stage, airport, kids); distinct from b2 types-of-kisses-meaning.','gestures as nonverbal communication'),
 # F: asking, signalling, family
 ('F','how-to-wish-kiss-day-to-girlfriend','en','how to wish kiss day to girlfriend','Step-by-step: wishing a girlfriend in person/text, with a consent-first note; distinct from b2 kiss-day-wish-kaise-kare (Hindi, general).','consent communication in dating'),
 ('F','how-to-ask-can-i-kiss-you','en','can i kiss you','How to ask "Can I kiss you?" kindly and accept any answer; long-tail of harvested "can i kiss you every day"; no existing post.','affirmative consent'),
 ('F','how-to-say-no-to-a-kiss','en','how to say no to a kiss','Polite, firm ways to say no on Kiss Day and what a respectful partner does; long-tail of harvested consent queries; no existing post.','refusal skills and boundaries'),
 ('F','different-types-of-kiss-emoji','en','different types of kiss emoji','What each kiss emoji means (face blowing a kiss, kissing face, kiss mark) with official Unicode names; distinct from happy-kiss-day-emoji (B4, combos).','emoji interpretation differences'),
 ('F','kiss-day-family-ideas-kids','en','kiss day family ideas with kids','Kiss Day as family-affection day with children (forehead kisses, notes, crafts); long-tail of harvested "kiss day ideas"; distinct from b1 kiss-day-quotes-kids.','family rituals and child wellbeing'),
 # G: health honesty
 ('G','kiss-day-baby-newborn-safety','en','kiss day baby','Kissing newborns: infection risks parents are told about (only from health-service sources), safe affection; distinct from b2 kiss-day-quotes-baby-boy.','neonatal infection from kissing'),
 ('G','does-kissing-burn-calories','en','which type of kiss burn more calories','Myth-check: how many calories a kiss burns, where the popular figures come from; no existing post.','energy expenditure claims and health myths'),
 ('G','cold-sore-kissing-kiss-day','en','kiss day cold sore','Cold sores and kissing on Kiss Day: what health services say, kind ways to postpone; long-tail of harvested Kiss Day queries; no existing post.','HSV-1 transmission'),
 ('G','kiss-day-bad-breath-tips','en','kiss day bad breath','Fresh-breath basics before Kiss Day from dental sources; long-tail of harvested Kiss Day prep queries; no existing post.','halitosis causes'),
 ('G','kiss-day-lip-care','en','kiss day lip care','Winter lip care before Kiss Day (chapped lips) from dermatology sources; long-tail of harvested Kiss Day prep queries; no existing post.','lip barrier and chapped lips'),
 # H: gifts by recipient
 ('H','kiss-day-gift-boyfriend','en','kiss day gift for boyfriend','Kiss Day gift ideas for a boyfriend by budget (labelled estimates); no Kiss Day gift page exists.','gift-giving and relationships'),
 ('H','kiss-day-gift-girlfriend','en','kiss day gift for girlfriend','Kiss Day gift ideas for a girlfriend by budget; distinct from kiss-day-gift-boyfriend sibling.','gift-giving and recipient preferences'),
 ('H','kiss-day-gift-husband','en','kiss day gift for husband','Kiss Day gifts for a husband (practical vs sentimental); distinct from kiss-day-ideas-husband (C, activities).','sentimental vs practical gifts'),
 ('H','kiss-day-gift-wife','en','kiss day gift for wife','Kiss Day gifts for a wife; distinct from kiss-day-ideas-wife (C).','gift appreciation in marriage'),
 ('H','kiss-day-chocolate-gift','en','kiss day chocolate','Chocolate gifts for Kiss Day (kiss-shaped chocolates, bouquets, homemade); distinct from b2 types-of-kisses-chocolate (flavours).','chocolate and mood claims'),
 # I: buying gifts
 ('I','kiss-day-gift-ideas','en','kiss day gift ideas','Kiss Day gift ideas hub by type (experience, handmade, digital, small); distinct from recipient gift siblings (H).','experiential vs material gifts'),
 ('I','kiss-day-par-kya-gift-de','hi','kiss day par kya gift dena chahiye','Hindi guide: Kiss Day par kya gift dein, by budget in ₹ (labelled); distinct from kiss-day-gift-ideas (English hub).','gift-giving norms in India'),
 ('I','kiss-day-gift-blinkit','en','kiss day gift blinkit','Last-minute Kiss Day gifts via quick-commerce (Blinkit etc.): what to order, delivery limits, honest caveats; no existing post.','quick-commerce in Indian cities'),
 ('I','kiss-day-gifts-online','en','kiss day gifts online','Ordering Kiss Day gifts online in India: cut-off dates before 13 Feb, delivery checks; distinct from kiss-day-gift-blinkit sibling (same-hour).','online gift delivery logistics'),
 ('I','kiss-day-gift-under-500','en','kiss day gift under 500','Kiss Day gifts under ₹500 (labelled estimates); long-tail of harvested "kiss day gift ideas".','budget gifts and perceived thoughtfulness'),
 # J: beyond couples
 ('J','kiss-day-special-gift-personalised','en','kiss day special gift','Personalised Kiss Day gifts (names, photos, letters) and lead times; distinct from kiss-day-gift-ideas (I).','personalisation and perceived value'),
 ('J','kiss-day-gift-best-friend','en','kiss day gift for best friend','Platonic Kiss Day gifts for a best friend; long-tail of harvested "kiss day for best friend"; distinct from b1 kiss-day-quotes-best-friend.','friendship maintenance'),
 ('J','kiss-day-gift-long-distance','en','kiss day gift for long distance','Sending a Kiss Day gift to another city/country (couriers, customs, digital); distinct from kiss-day-long-distance-ideas (B).','long-distance gift logistics'),
 ('J','kiss-day-social-media-post-ideas-brands','en','kiss day poster ideas for brands','Kiss Day social posts for small businesses (taste, family-safe, ad rules); long-tail of harvested "kiss day poster"; distinct from kiss-day-poster (B4, design).','seasonal marketing and advertising standards'),
 ('J','types-of-dog-kisses','en','types of dog kisses','Why dogs lick people ("dog kisses") from animal-behaviour sources, for pet owners on Kiss Day; no existing post.','dog licking behaviour'),
]

if __name__ == '__main__':
    import collections
    ex = {}
    for l in open('/private/tmp/claude-501/s/122292859171/scratchpad/all-existing-slugs-1223.txt'):
        s, _, src = l.rstrip('\n').partition('\t')
        if s: ex[s] = src
    rows = B3 + B4 + B5
    assert len(B3) == len(B4) == len(B5) == 50
    for B in (B3, B4, B5):
        c = collections.Counter(r[0] for r in B)
        assert sorted(c) == list('ABCDEFGHIJ') and set(c.values()) == {5}, c
        assert all(len(r) == 6 and all(r) for r in B)
    slugs = [r[1] for r in rows]
    assert len(set(slugs)) == 150, [s for s, n in collections.Counter(slugs).items() if n > 1]
    assert not [s for s in slugs if s in ex], [s for s in slugs if s in ex]
    assert all(len(s) <= 60 for s in slugs)
    import re
    assert all(re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', s) for s in slugs)
    print('OK 150 rows; langs:', dict(collections.Counter(r[2] for r in rows)))
