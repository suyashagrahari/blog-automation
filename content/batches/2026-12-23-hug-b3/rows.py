# Hug Day 2027 (Fri 12 Feb 2027) rows for 2026-12-23-hug-b3, -b4 and -b5 (150 posts). Picked 2026-12-23 from the Hug
# autocomplete harvests (content/keywords/2026-10-21-valentine-week/ac-hug-in, ac-hug-us-ff; 1,918 unique suggestions).
# Every suggestion whose content words were a subset of an existing Hug slug's words was dropped first (1,515 left), then
# candidates were checked against the 100 Hug b1/b2 PLAN rows, the live virtual-hug posts and all-existing-slugs-1223.txt.
# Each row is one narrow sub-intent no existing slug serves; `angle` names the nearest existing slug it must differ from.
# Keywords are copied as harvested except where marked (LT) = credible long-tail of a harvested query.
# 2026-12-23 revision (orchestrator): 11 rows replaced — 8 world-language virtual-hug-meaning rows (thin translated
# duplicates), virtual-hug-meaning-odia, and two character-copyright rows (bubu-dudu, anime) — with India/diaspora Hug Day intents.
# Format: writer, slug, lang, keyword, angle, phenomenon

THEME_B3 = 'Languages and recipients: wishes, shayari, images and meaning pages in Indian and world languages, regional partner terms, family, Hindi situations, diaspora and inclusive rows'
THEME_B4 = 'Hugs themselves and how they are shown: types of hugs (signals, friends, charts), virtual hugs (GIF, emoji, stickers, text, devices, history, situations), Hug Day image/video/status formats and humour'
THEME_B5 = 'How-to and etiquette, situations (office, married couples), gifts, DIY and creative, support messages, kids/pets and other hug days, fun, cute virtual-hug characters, partner messages, Indian-language meaning and quotes'

B3 = [  # languages, regional, recipients
 # A: wishes in languages with no Hug Day wishes page yet
 ('A','hug-day-wishes-kannada','kn','hug day wishes kannada','Kannada Hug Day wishes by recipient (partner, friend, family), Kannada script + transliteration + gloss; distinct from b1 hug-day-quotes-kannada (wishes = greetings to send, not quotes).','Kannada terms of endearment'),
 ('A','hug-day-wishes-bangla','bn','hug day wishes bangla','Bangla Hug Day wishes for friends, family and spouse (not girlfriend); distinct from b2 hug-day-wishes-girlfriend-bengali and b1 hug-day-quotes-bengali.','Bengali kinship terms and affection'),
 ('A','hug-day-wishes-malayalam','ml','hug day wishes malayalam','Malayalam Hug Day wishes by recipient; distinct from b2 hug-day-quotes-malayalam (wishes, not quotes).','Malayalam romantic address'),
 ('A','hug-day-wishes-tamil','ta','hug day wishes in tamil','Tamil Hug Day wishes by relationship stage; distinct from b1 hug-day-quotes-tamil.','Tamil terms of endearment'),
 ('A','hug-day-wishes-telugu','te','hug day wishes in telugu','Telugu Hug Day wishes by recipient; distinct from b2 hug-day-quotes-telugu.','Telugu romantic address'),
 # B: shayari / verse in regional languages
 ('B','hug-day-shayari-punjabi','pa','hug day shayari punjabi','Punjabi (Gurmukhi + Roman + gloss) Hug Day shayari/boliyan-style lines; distinct from b2 hug-day-quotes-punjabi (verse form).','Punjabi folk love poetry'),
 ('B','hug-day-shayari-urdu','ur','hug day shayari in urdu','Urdu Hug Day shayari (Nastaliq + Roman + gloss), "gale lagna" imagery in ghazal tradition; no Urdu Hug Day page exists.','embrace imagery in Urdu ghazal'),
 ('B','hug-day-shayari-odia','or','happy hug day odia shayari','Odia Hug Day shayari-style lines (verify every word); distinct from b2 hug-day-quotes-odia.','Odia romantic poetry'),
 ('B','hug-day-shayari-bengali','bn','hug day shayari bengali','Bengali Hug Day kobita/shayari lines; distinct from b1 hug-day-quotes-bengali and b2 hug-day-caption-bengali.','Bengali love poetry'),
 ('B','hug-day-shayari-gujarati','gu','hug day shayari gujarati','Gujarati Hug Day shayari/muktak; distinct from b2 hug-day-quotes-gujarati (verse form).','Gujarati poetry'),
 # C: images in regional languages + Gujarati wishes
 ('C','hug-day-images-telugu','te','hug day images telugu','Telugu-text Hug Day images: make your own (fonts, sizes, licences) with lines; distinct from b1 hug-day-images and hug-day-wishes-telugu sibling.','Indic-script typography in social images'),
 ('C','hug-day-images-tamil','ta','hug day images tamil','Tamil-text Hug Day images to make and share; distinct from b2 hug-day-images-hindi and hug-day-wishes-tamil sibling.','Tamil script typography'),
 ('C','hug-day-images-marathi','mr','hug day images in marathi','Marathi-text Hug Day images; distinct from b1 hug-day-captions-marathi and hug-day-quotes-marathi (image format, not text list).','Marathi visual greeting culture'),
 ('C','hug-day-images-bengali','bn','hug day images bengali','Bengali-text Hug Day images; distinct from hug-day-wishes-bangla and hug-day-shayari-bengali siblings.','Bengali visual greeting culture'),
 ('C','hug-day-wishes-gujarati','gu','hug day wishes in gujarati','Gujarati Hug Day wishes by recipient; distinct from b2 hug-day-quotes-gujarati and hug-day-shayari-gujarati sibling.','Gujarati terms of endearment'),
 # D: saying / explaining Happy Hug Day in other languages
 ('D','happy-hug-day-in-spanish','es','happy hug day in spanish','How to say Happy Hug Day in Spanish (abrazo vocabulary, pronunciation, short lines); distinct from b2 virtual-hug-tagalog/-malay (Hug Day greeting, not virtual hug).','Spanish greeting and embrace customs'),
 ('D','happy-hug-day-auf-deutsch','de','happy hug day auf deutsch','Happy Hug Day auf Deutsch: Umarmung vocabulary, short lines, how German speakers greet with hugs; distinct from happy-hug-day-in-spanish sibling.','German greeting norms'),
 ('D','happy-hug-day-meaning-urdu','ur','happy hug day meaning in urdu','What Happy Hug Day means, explained in Urdu, with how to reply; distinct from b1 hug-day-meaning (English history) and hug-day-shayari-urdu sibling.','festival explanation in Urdu'),
 ('D','happy-hug-day-meaning-tamil','ta','happy hug day tamil meaning','Happy Hug Day meaning explained in Tamil (word for hug, register); distinct from hug-day-wishes-tamil sibling.','Tamil vocabulary of touch'),
 ('D','happy-hug-day-meaning-hindi','hi','happy hug day ka matlab kya hota hai','Happy Hug Day ka matlab, explained in Hindi (jhappi, gale milna), how to wish and reply; distinct from b1 hug-day-meaning (English, history) and b1 happy-hug-day-reply.','embrace vocabulary in Hindi'),
 # E: partner-specific regional rows
 ('E','hug-day-wishes-girlfriend-marathi','mr','hug day wishes for girlfriend in marathi','Marathi Hug Day wishes for a girlfriend; distinct from b1 hug-day-wishes-marathi (general) and b2 hug-day-wishes-wife-marathi.','romantic address in Marathi'),
 ('E','hug-day-wishes-boyfriend-marathi','mr','hug day wishes for boyfriend in marathi','Marathi Hug Day wishes for a boyfriend; distinct from hug-day-wishes-girlfriend-marathi sibling and b2 hug-day-quotes-husband-marathi.','romantic address in Marathi'),
 ('E','hug-day-quotes-wife-gujarati','gu','hug day quotes for wife in gujarati','Gujarati Hug Day quotes for a wife; distinct from b2 hug-day-quotes-gujarati (general) and b1 hug-day-quotes-wife (English).','spousal affection in Gujarati'),
 ('E','hug-day-wishes-wife-bengali','bn','hug day wishes for wife in bengali','Bengali Hug Day wishes for a wife; distinct from b2 hug-day-wishes-girlfriend-bengali and hug-day-wishes-bangla sibling.','spousal affection in Bengali'),
 ('E','hug-day-wishes-husband-kannada','kn','hug day wishes for husband in kannada','Kannada Hug Day wishes for a husband; distinct from hug-day-wishes-kannada sibling and b2 husband rows (English/Hindi/Marathi).','spousal affection in Kannada'),
 # F: family recipients
 ('F','hug-day-wishes-sister','en','hug day wishes for sister','Hug Day wishes for a sister (elder/younger, from brother or sister), English + Hindi; no sibling Hug Day page exists.','sibling relationships'),
 ('F','hug-day-wishes-brother','en','happy hug day brother','Hug Day wishes for a brother, playful and sincere; distinct from hug-day-wishes-sister sibling.','brotherly affection and masculinity norms'),
 ('F','hug-day-quotes-mother','en','hug day quotes for mother','Hug Day quotes for your mother, plus how to give her a hug if your family is not huggy; distinct from b2 hug-day-quotes-daughter (parent to child).','adult child-mother affection'),
 ('F','hug-day-wishes-papa','hi','happy hug day papa','Hug Day wishes for a father in Hindi + English, for families where fathers rarely hug; distinct from hug-day-quotes-mother sibling.','father-child physical affection'),
 ('F','hug-day-quotes-parents','en','hug day quotes for parents','Hug Day quotes for both parents from adult children living away (hostel, job, abroad); distinct from hug-day-quotes-mother and hug-day-wishes-papa siblings.','adult children living away from parents'),
 # G: Hindi-language situations
 ('G','happy-hug-day-jaan','hi','happy hug day jaan','Gender-neutral Hug Day lines built on pet names (jaan, janu, meri jaan) in Hindi/Hinglish; distinct from b2 hug-day-wishes-girlfriend-hindi (recipient, not pet name).','pet names in romantic relationships'),
 ('G','hug-day-radha-krishna-images','hi','happy hug day radha krishna','Radha-Krishna Hug Day images and lines, with respect for devotional sensitivities; distinct from b2 hug-day-images-love.','Radha-Krishna imagery in popular devotion'),
 ('G','hug-day-comedy-shayari','hi','hug day comedy shayari','Funny Hindi Hug Day shayari, clean, no body-shaming; distinct from b2 hug-day-quotes-funny (English quotes).','humour in Hindi verse'),
 ('G','hug-day-par-kya-gift-dena-chahiye','hi','hug day par kya gift dena chahiye','Hug Day gift guide written in Hindi with ₹ ranges; distinct from b1 hug-day-ideas (activities) and B5 gift rows (English, by recipient).','gift-giving in Indian couples'),
 ('G','hug-day-wish-kaise-kare','hi','hug day wish kaise kare','Hug Day kaise wish karein, step by step in Hindi (in person, call, text, link) with consent line; distinct from b1 happy-hug-day-reply (reply, not initiate).','greeting rituals'),
 # H: virtual hug meaning in Indian languages
 ('H','virtual-hug-meaning-hindi','hi','virtual hug kya hota hai','Virtual hug kya hota hai, in Hindi: what it signals, how Hindi speakers write it, how to respond; distinct from b1 virtual-hug-meaning (English).','computer-mediated affection'),
 ('H','virtual-hug-meaning-kannada','kn','virtual hug meaning in kannada','Virtual hug meaning in Kannada with natural Kannada phrasing; distinct from virtual-hug-meaning-hindi sibling.','computer-mediated affection'),
 ('H','virtual-hug-meaning-urdu','ur','virtual hug meaning in urdu from a girl','Virtual hug meaning in Urdu and what it can (and cannot) mean when a girl sends it — read context, do not over-read; distinct from b1 virtual-hug-meaning.','interpreting ambiguous digital signals'),
 ('H','virtual-hug-meaning-tamil','ta','virtual hug meaning in tamil','Virtual hug meaning in Tamil with Tamil replies; distinct from happy-hug-day-meaning-tamil sibling (virtual hug, not Hug Day).','computer-mediated affection'),
 ('H','virtual-hug-meaning-malayalam','ml','virtual hug meaning in malayalam','Virtual hug meaning in Malayalam with replies; distinct from hug-day-wishes-malayalam sibling.','computer-mediated affection'),
 # I: friends, hostel, English wishes (+ Spanish greeting row)
 ('I','virtual-hug-in-spanish','es','virtual hug in spanish','Virtual hug in Spanish (abrazo virtual, abrazo a la distancia) and que significa; distinct from happy-hug-day-in-spanish sibling.','virtual affection in Spanish-speaking cultures'),
 ('I','hug-day-wishes-friends','en','hug day wishes to friends','Hug Day wishes for a friend group (college, office, society friends) with a platonic-hug consent line; distinct from b1 hug-day-wishes-best-friend (one best friend).','platonic touch in friend groups'),
 ('I','hug-day-messages-long-distance-friend','en','hug day message for friend','(LT: for a friend far away) Hug Day messages for a friend in another city or abroad; distinct from b1 hug-day-messages-best-friend and the LDR rows (couples).','friendship maintenance at a distance'),
 ('I','hug-day-in-hostel','en','hug day in hostel','(LT of hug day ideas) Hug Day for students in hostels and PGs away from family: friends, roommates, calling home, consent; distinct from b1 hug-day-ideas (couples).','homesickness in students'),
 ('I','hug-day-wishes-english','en','hug day wishes in english','English Hug Day wishes for English-medium and NRI families (all recipients, short to long); distinct from b1 hug-day-quotes-english (quotes) and b1 hug-day-wishes (recipient-led head page).','greeting language choice in multilingual families'),
 # J: diaspora, inclusive and English gaps
 ('J','happy-hug-day-usa','en','happy hug day in usa','Hug Day for Indian-diaspora couples in the US: timing a wish across time zones to India, workplace touch norms; distinct from b1 hug-day-2027 (date) and national-hugging-day-vs-hug-day (B5).','touch norms across cultures'),
 ('J','hug-day-wishes-same-sex-couples','en','happy hug day gay','Inclusive Hug Day wishes for same-sex couples, family-safe, safety note on public affection where it is not accepted; no inclusive Hug Day page exists.','same-sex couples and public displays of affection'),
 ('J','hug-day-quotes-hinglish','hi','hug day quotes in hindi english','Hinglish Hug Day quotes in Roman script for chat; distinct from b1 hug-day-quotes-hindi (Devanagari) and hug-day-quotes-english.','Hinglish code-mixing in digital communication'),
 ('J','hug-day-thoughts-english','en','hug day thoughts in english','Reflective Hug Day thoughts (short paragraphs on closeness, consent, comfort) for diary, card or school board; distinct from b1 hug-day-quotes-english (one-liners).','meaning of affectionate touch'),
 ('J','hug-day-images-wife','en','hug day images for wife','Hug Day images for a wife: make your own from your photos; distinct from b2 hug-day-images-husband and b1 hug-day-quotes-wife.','photo sharing in marriage'),
]

B4 = [  # hugs themselves, virtual hugs, formats
 # A: types of hugs — signals and situations
 ('A','types-of-hugs-guys-give','en','types of hugs guys give and what they mean','Hugs men give and what they may mean, with the limits of reading body language and a consent line; distinct from b2 types-of-hugs (general list).','gender differences in hugging behaviour'),
 ('A','types-of-hugs-from-a-girl','en','types of hugs from a girl','Hugs from a girl and what they may mean, without mind-reading claims; distinct from types-of-hugs-guys-give sibling and b2 types-of-hugs.','nonverbal signals of affection'),
 ('A','types-of-hugs-between-friends','en','types of hugs between friends','Platonic hugs between friends (side hug, group hug, bro hug), how to keep them comfortable; distinct from b2 types-of-hugs (couples-led).','platonic touch in friendships'),
 ('A','types-of-hugs-hand-placement','en','types of hugs and hand placement','What hand and arm placement in a hug signals (shoulders, waist, back pats), research limits; distinct from b2 types-of-hugs.','arm crossing style and hug lateralisation'),
 ('A','back-hug-meaning','en','types of hugs from behind','Back hugs: what they usually signal, when they are welcome, when not (surprise touch); distinct from b2 types-of-hugs-bed.','touch from behind and startle'),
 # B: rankings, charts, preferences
 ('B','types-of-hugs-chart','en','types of hugs chart','A printable illustrated chart of hug types, how to make your own; distinct from b2 types-of-hugs (text list).','visual taxonomy of touch'),
 ('B','types-of-hugs-tier-list','en','types of hugs tier list','A fun tier list of hug types with reasoning and a make-your-own template; distinct from types-of-hugs-chart sibling.','preferences for hug types'),
 ('B','which-type-of-hug-is-best','en','which type of hug is best','Which hug is best — what studies of hug duration/pressure suggest, with honest limits; distinct from b1 hug-day-meaning (science in depth = narrow here).','hug duration and pressure in experiments'),
 ('B','types-of-hugs-in-hindi','hi','types of hug in hindi','Hug types explained in Hindi (jhappi, side hug, bear hug) with Hindi names; distinct from b2 types-of-hugs (English).','embrace vocabulary in Hindi'),
 ('B','bro-hug-types','en','types of bro hugs','Bro hugs (handshake-pull, back-pat) and why men hug this way; distinct from types-of-hugs-between-friends sibling.','male friendship and touch norms'),
 # C: virtual hug — GIF, emoji, text, stickers
 ('C','virtual-hug-gif','en','virtual hug gif','Where to find and how to make a virtual hug GIF for WhatsApp/Instagram, licence notes; distinct from b2 virtual-hug-and-kiss and live send-a-virtual-hug-online.','animated GIFs in messaging'),
 ('C','virtual-hug-emoji','en','virtual hug emoji copy and paste','Hug emoji (🫂 and others) to copy, what each means, platform rendering; distinct from live cute-virtual-hug-text-link-generator.','emoji meaning and ambiguity'),
 ('C','virtual-hug-kaomoji','en','virtual hug kaomoji','Text hugs: kaomoji and ASCII hugs ((っ´▽`)っ, {{}}) to copy; distinct from virtual-hug-emoji sibling.','kaomoji and text emoticons'),
 ('C','virtual-hug-sticker-whatsapp','en','virtual hug whatsapp sticker','Make and add virtual hug stickers on WhatsApp (steps, packs); distinct from virtual-hug-gif sibling.','sticker use in messaging apps'),
 ('C','virtual-hug-text-message','en','virtual hug text message','What to write when sending a virtual hug by text (by situation), no link needed; distinct from live send-a-virtual-hug-online.','supportive text messaging'),
 # D: virtual hug situations
 ('D','virtual-hug-for-sympathy','en','virtual hug for sympathy','Virtual hug messages for grief and condolence, what not to say; distinct from virtual-hug-text-message sibling.','condolence communication'),
 ('D','virtual-hug-for-a-friend','en','virtual hug for a friend','Virtual hugs for a friend (bad day, exam, breakup), GIF/text/voice options; distinct from b1 hug-day-messages-best-friend.','social support between friends'),
 ('D','virtual-hug-quotes-for-him','en','virtual hug quotes for him','Virtual hug quotes for a partner or male friend far away; distinct from b1 hug-day-quotes-boyfriend (Hug Day) and LDR rows.','mediated intimacy in long-distance relationships'),
 ('D','virtual-hug-reply','en','virtual hug reply','How to reply to a virtual hug (by sender: friend, crush, family), with lines; distinct from b1 happy-hug-day-reply (Hug Day greeting).','response norms in messaging'),
 ('D','virtual-hug-good-night','en','virtual hug good night','Good-night virtual hug messages for partners and family; distinct from virtual-hug-quotes-for-him sibling.','bedtime rituals in relationships'),
 # E: virtual hug tech, history, consent
 ('E','virtual-hug-devices','en','virtual hug device','Hug jackets, vests, pillows and bracelets that transmit touch — what exists, what research shows; distinct from b2 virtual-hug-ai.','haptic mediated social touch'),
 ('E','who-created-virtual-hugs','en','who created virtual hugs','History of the text hug ({{}}, (( )), *hugs*) in early online communities, honest about unknown origins; distinct from b1 virtual-hug-meaning.','early computer-mediated communication'),
 ('E','virtual-hug-vs-real-hug','en','virtual hug vs real hug','Does a virtual hug do what a real one does? What studies on mediated vs real touch show; distinct from b1 hug-day-meaning.','mediated versus physical touch'),
 ('E','virtual-hug-with-consent-meaning','en','virtual hugs with consent meaning','The "virtual hug with consent" phrase: where it is used, why consent language spread online; distinct from b1 virtual-hug-meaning.','consent norms in online communication'),
 ('E','virtual-hug-app','en','virtual hug app free','Virtual hug apps compared (features, privacy), honest that a link page can do the same; distinct from b2 virtual-hug-ai and hug-day-wishes-link-generator.','apps for long-distance couples'),
 # F: Hug Day video, GIF, AI formats
 ('F','happy-hug-day-gif','en','happy hug day gif','Happy Hug Day GIFs: where to find, how to make from your own clip; distinct from virtual-hug-gif (B4 C, non-Hug-Day) and b1 hug-day-images.','animated GIFs in messaging'),
 ('F','hug-day-video','en','happy hug day video','Make a Hug Day video from your photos and music (steps, music rights); distinct from hug-day-reels sibling (public reels).','video greetings'),
 ('F','hug-day-reels','en','happy hug day reels','Hug Day reel ideas for Instagram (formats, audio, consent of who appears); distinct from hug-day-video sibling.','short-form video sharing'),
 ('F','hug-day-cartoon-images','en','happy hug day cartoon images','Cartoon Hug Day images to make and share (no copyrighted characters); distinct from b1 hug-day-images.','cartoon imagery in greetings'),
 ('F','hug-day-ai-image-prompts','en','hug day ai images prompt','Prompts to generate Hug Day images with AI, honest limits (hands, faces, consent for real photos); distinct from b2 virtual-hug-ai.','AI image generation'),
 # G: visual formats
 ('G','happy-hug-day-drawing','en','happy hug day drawing easy','Easy Hug Day drawing step by step (for kids and adults); no drawing page exists.','drawing and emotional expression'),
 ('G','hug-day-good-morning-images','en','happy hug day good morning images','Good-morning Hug Day images and lines for 12 Feb morning; distinct from b1 hug-day-images.','morning greeting rituals'),
 ('G','happy-hug-day-dp','en','happy hug day dp','Hug Day profile-picture (DP) ideas and sizes; distinct from b1 hug-day-images.','profile photo self-presentation'),
 ('G','hug-day-wallpaper','en','happy hug day hd wallpaper','Hug Day phone/desktop wallpapers: sizes, make your own; distinct from happy-hug-day-dp sibling.','personalisation of devices'),
 ('G','happy-hug-day-png','en','happy hug day text png','Transparent "Happy Hug Day" text PNGs for photo edits, how to make; distinct from happy-hug-day-dp sibling.','graphic design for social images'),
 # H: status, hashtags, text styles
 ('H','happy-hug-day-whatsapp-status','en','happy hug day whatsapp status','Hug Day WhatsApp status lines and video-status ideas, counted; distinct from b1 hug-day-captions (Instagram captions).','status updates and audience'),
 ('H','happy-hug-day-hashtags','en','happy hug day hashtags','Hug Day hashtags that people actually use and how to choose; distinct from b1 hug-day-captions-instagram.','hashtag use on Instagram'),
 ('H','happy-hug-day-stylish-name','en','happy hug day stylish name','Stylish fonts for "Happy Hug Day" and names (Unicode text, readability, accessibility); distinct from b1 hug-day-wishes-name.','Unicode stylised text and accessibility'),
 ('H','hug-day-status-hindi','hi','happy hug day status','(LT: in Hindi) Hindi Hug Day status lines (Devanagari + Roman), counted, with video-status ideas; distinct from happy-hug-day-whatsapp-status sibling (English) and b2 hug-day-caption-hindi.','status updates in Hindi social media'),
 ('H','happy-hug-day-poster','en','happy hug day poster','Make a Hug Day poster (college/office notice board or print), sizes and wording; distinct from b1 hug-day-images.','poster design'),
 # I: humour and cute animals
 ('I','virtual-hug-memes','en','virtual hug meme','Virtual hug memes, what they mean and when they land; distinct from virtual-hug-gif.','memes as affection'),
 ('I','hug-day-jokes','en','hug day jokes images','Clean Hug Day jokes and joke images; distinct from b2 hug-day-quotes-funny (quotes).','humour in relationships'),
 ('I','hug-day-funny-images','en','hug day images funny','Funny Hug Day images to make and share; distinct from hug-day-jokes sibling (image format).','humour in visual media'),
 ('I','virtual-hug-cat','en','virtual hug cat gif','Cat virtual hug GIFs and memes; distinct from virtual-hug-gif sibling.','cute animal media and wellbeing'),
 ('I','virtual-hug-dog','en','virtual hug dog gif','Dog virtual hug GIFs; distinct from virtual-hug-cat sibling.','cute animal media and wellbeing'),
 # J: virtual hug images, cards, poem, video
 ('J','virtual-hug-card','en','virtual hug card','Virtual hug e-cards: make or send; distinct from live send-a-virtual-hug-online.','e-cards'),
 ('J','virtual-hug-drawing','en','virtual hug drawing easy','How to draw a virtual hug doodle; distinct from happy-hug-day-drawing sibling (Hug Day scene).','doodling'),
 ('J','virtual-hug-images-free','en','virtual hug images free download','Free-to-use virtual hug images (licences explained); distinct from virtual-hug-card sibling.','image licensing'),
 ('J','virtual-hug-poem','en','virtual hug poem','Original virtual hug poems for someone far away; distinct from virtual-hug-quotes-for-him.','poetry of distance'),
 ('J','virtual-hug-video-message','en','virtual hug video message','Record a short virtual hug video message (script, length); distinct from hug-day-video.','video-mediated communication'),
]

B5 = [  # how-to, situations, gifts, DIY, support, kids/pets, fun, characters, languages
 # A: how-to and etiquette
 ('A','how-to-ask-for-a-hug','en','can i hug you','How to ask "Can I hug you?" and accept a no; lines for crush, friend, colleague; distinct from b2 hug-day-wishes-crush.','consent in touch'),
 ('A','send-virtual-hug-iphone','en','how to send virtual hug on iphone','Send a virtual hug on iPhone (Memoji, stickers, iMessage effects) step by step; distinct from live send-a-virtual-hug-online.','smartphone affection features'),
 ('A','online-hug-kaise-kare','hi','online hug kaise kare','Online hug kaise karein, in Hindi: GIF, sticker, link, voice note; distinct from virtual-hug-meaning-hindi (B3).','computer-mediated affection'),
 ('A','first-hug-day-new-relationship','en','hug day wishes for new relationship','(LT) First Hug Day in a new relationship: pacing, asking, what to send; distinct from b2 hug-day-wishes-crush.','early-stage relationship development'),
 ('A','hug-day-after-a-fight','en','hug day message after fight','(LT) Hug Day after a fight: repair before the hug, apology lines; distinct from b1 hug-day-messages-love.','conflict repair in couples'),
 # B: gifts by recipient
 ('B','hug-day-gift-ideas','en','hug day gift ideas','Physical Hug Day gift ideas by budget (₹/$) with a hug theme; distinct from b1 hug-day-ideas (activities) and hug-day-par-kya-gift-dena-chahiye (Hindi, B3).','gift-giving in couples'),
 ('B','hug-day-gift-for-girlfriend','en','hug day gift for girlfriend','Hug Day gifts for a girlfriend; distinct from hug-day-gift-ideas sibling and existing virtual-hug-day-gift-for-boyfriend.','gift preference and recipient fit'),
 ('B','hug-day-gift-for-wife','en','hug day gift for wife','Hug Day gifts for a wife; distinct from hug-day-gift-for-girlfriend sibling.','gift-giving in marriage'),
 ('B','hug-day-gift-for-husband','en','hug day gift for husband','Hug Day gifts for a husband; distinct from hug-day-gift-for-wife sibling.','gift-giving in marriage'),
 ('B','hug-day-gifts-online','en','hug day gifts online','Ordering Hug Day gifts online in India: delivery cut-offs for Fri 12 Feb, scams, returns; distinct from hug-day-gift-ideas sibling.','online gift shopping'),
 # C: DIY and creative
 ('C','hug-day-card-ideas','en','hug day card ideas','Handmade Hug Day card ideas (pop-up hug arms etc.) and what to write; distinct from b1 hug-day-ideas.','handmade gifts and perceived effort'),
 ('C','hug-day-craft-ideas','en','hug day craft ideas','Hug Day crafts for kids and families (hug-arm card, coupons); distinct from hug-day-card-ideas sibling.','crafts and child development'),
 ('C','happy-hug-day-letter','en','happy hug day letter','Write a Hug Day letter: structure and samples; distinct from b1 hug-day-messages-love.','expressive writing'),
 ('C','happy-hug-day-songs','en','happy hug day song','Songs to dedicate on Hug Day (Hindi/English, embrace themes), no lyric copying; no song page exists.','music and romantic emotion'),
 ('C','hug-in-a-box-diy','en','virtual hug gift box','Make a "hug in a box" care package to post; distinct from live send-a-virtual-hug-online (digital).','care packages and social support'),
 # D: support messages
 ('D','virtual-hug-to-feel-better','en','virtual hug to make you feel better','Virtual hug messages for a bad day or low mood, helpline note; distinct from virtual-hug-for-sympathy (grief).','emotional support messaging'),
 ('D','virtual-hug-thinking-of-you','en','virtual hug thinking of you','Thinking-of-you virtual hugs for someone far away; distinct from virtual-hug-to-feel-better sibling.','maintaining ties at a distance'),
 ('D','virtual-hug-you-got-this','en','virtual hug you got this','Encouraging virtual hug lines before exams, interviews, surgery; distinct from virtual-hug-thinking-of-you sibling.','encouragement and performance anxiety'),
 ('D','virtual-hug-thank-you','en','virtual hug thank you','Saying thank you with a virtual hug, lines by recipient; distinct from virtual-hug-reply (B4).','gratitude expression'),
 ('D','virtual-hug-for-girlfriend','en','virtual hug for girlfriend','Virtual hugs for a girlfriend (not long-distance-specific), by moment of the day; distinct from b1 hug-day-wishes-girlfriend and LDR rows.','daily affection in couples'),
 # E: kids, pets, other hug days
 ('E','hug-day-classroom-activities','en','hug day activities for kids in school','(LT) Hug Day classroom activities for ages 6–12 that teach body autonomy (high-five/hug/wave choice); distinct from b2 hug-day-activities-toddlers.','body autonomy education for children'),
 ('E','hug-your-cat-day','en','happy hug your cat day','Hug Your Cat Day: how to hug a cat it will tolerate (handling research); date only if verified at a primary source; distinct from virtual-hug-cat (B4).','cat handling and stress'),
 ('E','hug-your-dog-day','en','happy hug your dog day','Hug Your Dog Day: do dogs like hugs, reading stress signals; date only if verified; distinct from hug-your-cat-day sibling.','dog stress signals and human hugging'),
 ('E','national-hugging-day-vs-hug-day','en','national hug day 2027','National Hugging Day (US, 21 Jan) vs Valentine-week Hug Day (12 Feb) vs "world/international hug day" searches — verified disambiguation; distinct from b1 hug-day-2027-date.','origins of commemorative days'),
 ('E','virtual-hug-for-kids','en','virtual hug kid','Virtual hugs for children far away (grandparents, travelling parents): video, voice, drawings; distinct from b2 hug-day-quotes-kids.','grandparent-grandchild contact at a distance'),
 # F: fun and social
 ('F','hug-games-for-couples','en','types of hug game','Hug-themed games for couples and friends (family-safe), consent rule built in; no games page exists.','play in relationships'),
 ('F','types-of-hugs-filter','en','types of hugs filter instagram','The "types of hugs" Instagram/TikTok filter: how to find and use it, privacy; distinct from b2 types-of-hugs.','AR filters on social media'),
 ('F','hug-day-sad-quotes','en','hug day sad quotes','Sad Hug Day quotes in English for the lonely or heartbroken, gentle not bitter; distinct from b2 hug-day-shayari-sad (Hindi shayari) and hug-day-missing-quotes.','loneliness on romantic holidays'),
 ('F','hug-day-unique-quotes','en','hug day unique quotes','Original Hug Day quotes you will not find elsewhere, how to write your own; distinct from b1 hug-day-best-quotes.','creativity in personal messages'),
 ('F','hug-day-couple-photo-poses','en','hug day pics of couple','Take your own Hug Day couple photos: hug poses, timer, light; distinct from b2 hug-day-images-love (ready images).','couple photography'),
 # G: gifts II
 ('G','hug-day-gift-blinkit','en','hug day gift blinkit','Last-minute Hug Day gifts via quick-commerce apps (Blinkit etc.): what is realistic, honest limits; distinct from hug-day-gifts-online sibling.','quick commerce and impulse buying'),
 ('G','hug-day-gift-for-men','en','hug day gift for men','Hug Day gifts for men in general (partner, brother, friend); distinct from hug-day-gift-for-husband sibling.','gift preferences by gender'),
 ('G','hug-day-gift-quotes','en','hug day gift quotes','Lines to write on a Hug Day gift tag or card; distinct from hug-day-gift-ideas sibling.','messages accompanying gifts'),
 ('G','hug-day-gift-best-friend','en','hug day gift for best friend','(LT) Hug Day gifts for a best friend; distinct from b1 hug-day-messages-best-friend.','friendship gift exchange'),
 ('G','hug-day-gift-long-distance','en','hug day gift ideas for long distance relationship','(LT) Hug Day gifts to post or send for a long-distance partner; distinct from b1 hug-day-messages-long-distance-relationship (messages).','long-distance relationship maintenance'),
 # H: cute virtual-hug characters, work email, good-night images
 ('H','virtual-hug-bear','en','virtual hug bear','Bear virtual hug GIFs and the bear-hug idea; distinct from teddy-b5 teddy-bear-hug-quotes.','cute characters in messaging'),
 ('H','virtual-hug-penguin','en','virtual hug penguin','Penguin virtual hug GIFs and the real penguin huddle; distinct from virtual-hug-bear sibling.','penguin huddling behaviour'),
 ('H','virtual-hug-bunny','en','virtual hug bunny','Bunny virtual hug GIFs/stickers; distinct from virtual-hug-penguin sibling.','cute aesthetic (kawaii) media'),
 ('H','hug-day-good-night-images','en','hug day good night images','Good-night Hug Day images and lines for the night of 12 Feb; distinct from hug-day-good-morning-images (B4) and virtual-hug-good-night (B4, not Hug Day).','bedtime rituals in relationships'),
 ('H','virtual-hug-email','en','virtual hug email','Sending a virtual hug by email to colleagues or clients, appropriate wording; distinct from virtual-hug-text-message (B4).','workplace emotional expression'),
 # I: office, married couples, partner messages (+ Portuguese row)
 ('I','hug-day-at-office','en','hug day at office','(LT of hug day ideas) Hug Day at work: why hugs are risky at the office, POSH/consent, safe alternatives (wishes, high-five, team card); no workplace page exists.','workplace touch and harassment norms'),
 ('I','hug-day-ideas-married-couples','en','hug day ideas for married couples','(LT of hug day ideas) Hug Day for married couples with kids/jobs on a Friday: small rituals, time, privacy; distinct from b1 hug-day-ideas (general).','affectionate touch in long marriages'),
 ('I','hug-day-messages-husband','en','hug day messages for husband','Hug Day messages for a husband by marriage stage (newly-wed, years in, away for work); distinct from b1 hug-day-quotes-husband and b2 hug-day-captions-husband.','spousal appreciation'),
 ('I','hug-day-messages-girlfriend','en','hug day messages for girlfriend','Hug Day messages for a girlfriend by moment (morning, after meeting, apart today); distinct from b1 hug-day-wishes-girlfriend/-quotes-girlfriend and b1 hug-day-messages-boyfriend.','daily affection in couples'),
 ('I','happy-hug-day-portuguese','pt','o que significa happy hug day','O que significa Happy Hug Day: Portuguese explanation (abraço), Brazil diaspora; distinct from happy-hug-day-in-spanish (B3).','Portuguese/Brazilian embrace customs'),
 # J: more Indian-language meaning and quotes
 ('J','virtual-hug-meaning-marathi','mr','virtual hug meaning in marathi','Virtual hug meaning in Marathi, replies; distinct from B3 Indian-language virtual-hug rows.','computer-mediated affection'),
 ('J','hug-day-quotes-friend-marathi','mr','hug day quotes in marathi for friend','Marathi Hug Day quotes for friends (mitra/maitrin); distinct from b1 hug-day-quotes-marathi (general/partner) and b1 hug-day-quotes-best-friend (English).','friendship in Marathi expression'),
 ('J','virtual-hug-meaning-bengali','bn','virtual hug meaning in bengali','Virtual hug meaning in Bengali, replies; distinct from hug-day-wishes-bangla (B3).','computer-mediated affection'),
 ('J','can-i-hug-you-meaning-hindi','hi','can i hug you hindi meaning','"Can I hug you" meaning in Hindi and how to answer yes or no kindly; distinct from how-to-ask-for-a-hug sibling (asking).','refusal and acceptance of touch'),
 ('J','hug-day-quotes-urdu','ur','hug day quotes in urdu','Urdu Hug Day quotes (prose one-liners, not verse); distinct from hug-day-shayari-urdu (B3).','Urdu terms of endearment'),
]

if __name__ == '__main__':
    import collections
    ex = {l.split('\t')[0].strip() for l in open('/private/tmp/claude-501/s/122292859171/scratchpad/all-existing-slugs-1223.txt')}
    allr = B3 + B4 + B5
    assert len(B3) == len(B4) == len(B5) == 50
    for b in (B3, B4, B5):
        c = collections.Counter(r[0] for r in b)
        assert sorted(c) == list('ABCDEFGHIJ') and set(c.values()) == {5}, c
    slugs = [r[1] for r in allr]
    assert len(set(slugs)) == 150, [s for s, n in collections.Counter(slugs).items() if n > 1]
    assert not (set(slugs) & ex), set(slugs) & ex
    assert all(len(s) <= 60 and s == s.lower() and all(ch.isalnum() or ch == '-' for ch in s) for s in slugs)
    print('OK 150 rows;', collections.Counter(r[2] for r in allr))
