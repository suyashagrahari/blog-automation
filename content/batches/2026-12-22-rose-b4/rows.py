# Rose Day 2027 (7 Feb 2027) rows for 2026-12-22-rose-b4 and -b5 (100 posts). Picked 2026-12-22 from the Rose
# autocomplete harvests (content/keywords/2026-10-21-valentine-week/ac-rose-in, -us, -gb) plus PLAN.json rose-B1..B5.
# Every candidate's content words were checked against the 164 existing Rose slugs (live + rose-b1/b2/b3 + other batches)
# and against all-slugs.txt; each row is one narrow sub-intent no existing slug serves.
# Format: writer, slug, lang, keyword (as harvested), angle, phenomenon

THEME_B4 = 'Languages, regional and international observance, and recipients (family, in-laws, crush, teacher)'
THEME_B5 = 'How-to and etiquette, formats and creative (cards, text styles, AI, social), DIY and school, gifts, fun'

B4 = [  # languages, regional, international, recipients
 # A: wishes in languages with no Rose Day wishes page yet
 ('A','rose-day-wishes-urdu','ur','rose day wishes in urdu','Urdu Rose Day wishes in Nastaliq + Roman + gloss, by relationship stage; distinct from rose-day-poetry-urdu sibling (wishes = greetings to send, not poetry).','Urdu terms of endearment'),
 ('A','rose-day-wishes-odia','or','rose day wishes odia','Odia Rose Day wishes by recipient (verify every word); distinct from rose-day-shayari-odia sibling.','Odia romantic expression'),
 ('A','rose-day-wishes-malayalam','ml','rose day wishes malayalam','Malayalam Rose Day wishes by recipient; distinct from rose-b3 rose-day-quotes-malayalam (wishes = greetings, not quotes).','Malayalam terms of endearment'),
 ('A','rose-day-wishes-telugu','te','rose day wishes in telugu','Telugu Rose Day wishes by recipient; distinct from rose-b2 rose-day-quotes-in-telugu.','Telugu romantic address'),
 ('A','rose-day-wishes-girlfriend-punjabi','pa','rose day wishes for girlfriend in punjabi','Punjabi (Gurmukhi + Roman + gloss) Rose Day wishes for a girlfriend; no Punjabi Rose Day page exists.','Punjabi terms of endearment'),
 # B: poetry / shayari in regional languages
 ('B','rose-day-poetry-urdu','ur','happy rose day poetry in urdu','Urdu Rose Day poetry: gulab in Urdu ghazal imagery, original shers, PD classical lines only if fetched; distinct from rose-day-wishes-urdu sibling.','rose and nightingale (gul-o-bulbul) motif in Urdu poetry'),
 ('B','rose-day-shayari-odia','or','happy rose day shayari odia','Odia Rose Day shayari-style lines; distinct from rose-day-wishes-odia sibling.','Odia romantic poetry'),
 ('B','rose-day-shayari-punjabi','pa','rose day shayari punjabi','Punjabi Rose Day shayari/boliyan-style lines; distinct from rose-day-wishes-girlfriend-punjabi sibling.','Punjabi folk love poetry'),
 ('B','rose-day-shayari-gujarati','gu','rose day shayari gujarati','Gujarati Rose Day shayari/muktak; distinct from rose-b3 rose-day-quotes-gujarati (shayari = verse form).','Gujarati poetry'),
 ('B','rose-day-shayari-nepali','ne','rose day shayari nepali','Nepali Rose Day muktak/shayari; distinct from rose-b1 rose-day-quotes-in-nepali.','Nepali muktak'),
 # C: more shayari + Marathi custom
 ('C','rose-day-shayari-assamese','as','rose day assamese shayari','Assamese Rose Day shayari-style lines (verify every word); distinct from rose-b3 rose-day-quotes-assamese.','Assamese romantic poetry'),
 ('C','rose-day-shayari-bengali','bn','rose day shayari bengali','Bengali Rose Day shayari/kobita lines; distinct from rose-b1 rose-day-quotes-in-bengali and rose-b3 captions-love-bengali.','Bengali love poetry'),
 ('C','rose-day-shayari-marathi','mr','rose day shayari marathi','Marathi Rose Day shayari/charolya; distinct from rose-b1 rose-day-quotes-in-marathi.','Marathi charoli verse'),
 ('C','rose-day-shayari-haryanvi','hi','rose day haryanvi shayari','Haryanvi-dialect Rose Day shayari, playful register, gloss to standard Hindi.','Haryanvi dialect humour and register'),
 ('C','rose-day-ukhane-marathi','mr','rose day ukhane in marathi','Marathi ukhane (name-taking couplets) adapted for Rose Day: what ukhane are, original ones, respectful use; distinct from live propose-day-ukhane-marathi (different day, rose imagery).','Marathi ukhane wedding custom'),
 # D: status lines in languages
 ('D','rose-day-status-tamil','ta','rose day status tamil','Tamil Rose Day WhatsApp status lines, counted, with character counts; distinct from rose-b3 rose-day-quotes-tamil and rose-b1 rose-day-whatsapp-status (English).','Tamil social media expression'),
 ('D','rose-day-status-telugu','te','rose day status telugu','Telugu Rose Day status lines; distinct from rose-day-wishes-telugu sibling and rose-b2 quotes-in-telugu.','Telugu social media expression'),
 ('D','rose-day-status-malayalam','ml','rose day status malayalam','Malayalam Rose Day status lines; distinct from rose-day-wishes-malayalam sibling.','Malayalam social media expression'),
 ('D','rose-day-status-punjabi','pa','rose day status punjabi','Punjabi Rose Day status lines; distinct from rose-day-shayari-punjabi sibling (status = short single lines).','Punjabi social media expression'),
 ('D','rose-day-status-marathi','mr','rose day status in marathi','Marathi Rose Day status lines; distinct from rose-day-shayari-marathi sibling and rose-b1 quotes-in-marathi.','Marathi social media expression'),
 # E: saying Happy Rose Day in other languages + meaning
 ('E','happy-rose-day-in-french','fr','happy rose day in french','How to say Happy Rose Day in French (Joyeuse journée de la rose), pronunciation, short lines; distinct from live happy-valentines-day-in-french.','French romantic expressions'),
 ('E','happy-rose-day-in-spanish','es','happy rose day in spanish','How to say Happy Rose Day in Spanish, pronunciation, short lines; note Sant Jordi rose custom (Catalonia, 23 April) only if sourced.','Sant Jordi rose-giving custom'),
 ('E','happy-rose-day-in-japanese','ja','happy rose day in japanese','How to say Happy Rose Day in Japanese (kana + romaji + gloss), pronunciation, flower symbolism (hanakotoba) only if sourced.','Japanese hanakotoba flower language'),
 ('E','happy-rose-day-in-sanskrit','sa','happy rose day in sanskrit','How to say Happy Rose Day in Sanskrit (Devanagari + IAST + gloss), word for rose (pāṭala/gulāba) checked in a dictionary.','Sanskrit flower vocabulary'),
 ('E','rose-day-meaning-in-hindi','hi','what is rose day in hindi','Rose Day kya hai, explained in Hindi: date, what people do, how to wish; distinct from rose-b3 happy-rose-day-all-of-you-meaning-hindi (phrase meaning) and rose-b1 rose-day-history.','festival explanation in Hindi'),
 # F: regional recipients and tones
 ('F','rose-day-wishes-bayko-marathi','mr','happy rose day bayko wishes in marathi','Marathi Rose Day wishes for a wife (bayko), by marriage stage; distinct from rose-b2 rose-day-wishes-for-wife (English) and rose-b3 captions-wife.','spousal affection in Marathi'),
 ('F','rose-day-caption-bangla-funny','bn','rose day caption bangla funny','Funny Bangla Rose Day captions, counted; distinct from rose-b3 rose-day-captions-love-bengali (romantic tone).','humour in Bengali social media'),
 ('F','rose-day-sad-caption-bangla','bn','rose day sad caption bangla','Sad/single Bangla Rose Day captions, gentle not bitter; distinct from rose-b3 rose-day-status-sad (Hindi/English).','loneliness on romantic holidays'),
 ('F','rose-day-quotes-wife-telugu','te','rose day quotes for wife in telugu','Telugu Rose Day quotes for a wife; distinct from rose-day-wishes-telugu sibling (recipient-specific).','spousal appreciation in Telugu'),
 ('F','rose-day-quotes-wife-tamil','ta','rose day quotes for wife tamil','Tamil Rose Day quotes for a wife; distinct from rose-b3 rose-day-quotes-tamil (general) and rose-day-wishes-boyfriend-tamil.','spousal appreciation in Tamil'),
 # G: family recipients
 ('G','rose-day-wishes-sister','en','rose day wishes sister','Rose Day wishes for a sister (elder/younger, from brother/sister), Hindi + English; no sibling Rose Day page exists.','sibling relationships'),
 ('G','rose-day-wishes-brother','en','happy rose day brother','Rose Day wishes for a brother (bhai), playful + sincere; distinct from rose-day-wishes-sister sibling.','sibling relationships'),
 ('G','rose-day-wishes-mother','en','rose day for mother','Rose Day for your mother: wishes, which rose to give, small gestures; distinct from rose-b3 rose-color-meaning-mom (colour meanings only).','adult child-parent affection'),
 ('G','rose-day-wishes-papa','hi','happy rose day papa wishes','Rose Day wishes for a father (papa), Hindi + English; distinct from rose-b2 rose-day-wishes-in-hindi-for-family (general family).','father-child relationships'),
 ('G','rose-day-wishes-bhabhi','hi','happy rose day bhabhi wishes','Respectful Rose Day wishes for a bhabhi (brother\'s wife), Hindi + English, tone boundaries.','in-law relationships in Indian families'),
 # H: in-laws, teacher, crush, partner
 ('H','rose-day-wishes-jiju','hi','happy rose day jiju wishes','Rose Day wishes for a jiju (sister\'s husband), playful-respectful register; distinct from rose-day-wishes-bhabhi sibling.','in-law relationships in Indian families'),
 ('H','rose-day-quotes-teacher','en','rose day quotes for teacher','Rose Day quotes for a teacher (gratitude, yellow/peach roses), appropriate boundaries; no teacher Rose Day page exists.','student-teacher gratitude'),
 ('H','rose-day-quotes-crush','en','rose day quotes for crush','Rose Day quotes for a crush, low-pressure, consent-aware; distinct from rose-b3 proposal-quotes (crush = before any proposal).','romantic interest signalling'),
 ('H','rose-day-shayari-one-sided-love','hi','rose day shayari for one sided love','Rose Day shayari for one-sided love, dignified not obsessive; distinct from rose-b3 rose-day-status-sad.','unrequited love'),
 ('H','rose-day-wishes-life-partner','en','rose day wishes for life partner','Gender-neutral Rose Day wishes for a life partner (married or not); distinct from rose-b2 wishes-for-husband/-wife.','long-term partner appreciation'),
 # I: Hindi-language formats
 ('I','rose-day-kaise-wish-kare','hi','rose day kaise wish kare in hindi','Rose Day kaise wish karein: step by step in Hindi (in person, call, text, link), with lines; distinct from rose-b1 how-to-reply-to-happy-rose-day (reply, not initiate).','greeting rituals'),
 ('I','rose-day-shayari-dosti','hi','rose day shayari dosti','Rose Day dosti shayari for friends (Hindi + Roman); distinct from rose-b1 rose-day-messages-for-best-friend (prose messages, English).','friendship expression in Hindi'),
 ('I','rose-day-funny-shayari-hindi','hi','rose day comedy shayari in hindi','Funny Rose Day shayari in Hindi, clean humour; distinct from rose-b1 rose-day-shayari (romantic).','humour in romantic relationships'),
 ('I','rose-day-jokes-hindi','hi','rose day jokes in hindi','Clean Rose Day jokes in Hindi (prose jokes, not shayari); distinct from rose-day-funny-shayari-hindi sibling.','humour in relationships'),
 ('I','rose-day-motivational-quotes-hindi','hi','rose day motivational quotes in hindi','Motivational Rose Day quotes in Hindi (rose and thorns as resilience metaphor), for anyone; distinct from rose-b3 emotional-quotes-hindi.','resilience metaphors'),
 # J: international observance
 ('J','rose-day-nepal','ne','rose day nepal','How Rose Day / Valentine Week is observed in Nepal, date, Nepali lines (sourced or labelled); distinct from rose-b1 rose-day-quotes-in-nepali.','Valentine observance in Nepal'),
 ('J','rose-day-korea','en','what is rose day in korea','Korean Rose Day (14 May, 14th-of-month couple days) vs Indian Rose Day (7 Feb), sourced; distinct from rose-b1 rose-day-history.','Korean monthly couple days'),
 ('J','rose-day-uk','en','is rose day celebrated in uk','Is Rose Day celebrated in the UK? Diaspora observance, UK flower-giving norms, how to send one from abroad.','diaspora festival observance'),
 ('J','national-rose-day','en','what is national rose day','US National Rose Day (12 June) explained vs Rose Day on 7 Feb; distinct from rose-b2 which-day-is-rose-day (Indian date only).','national observance days'),
 ('J','rose-day-uae','en','rose day uae','Rose Day in the UAE: expat observance, local etiquette, sending roses/links home to India.','expatriate celebrations'),
]

B5 = [  # how-to, formats, creative, DIY, gifts, fun
 # A: how-to and etiquette
 ('A','how-to-wish-happy-rose-day','en','how do you wish a happy rose day','How to wish Happy Rose Day by relationship and channel (in person, text, call, link); distinct from rose-b1 how-to-reply-to-happy-rose-day (reply) and rose-b1 rose-day-wishes (list).','greeting rituals'),
 ('A','who-gives-rose-on-rose-day','en','who should give rose on rose day','Who gives the rose on Rose Day (anyone; women initiating; friends), norms and consent; no etiquette page exists.','gender norms in gift initiation'),
 ('A','rose-day-without-rose','en','rose day without rose','Celebrating Rose Day without a real rose (budget, allergy, distance, sustainability): alternatives incl. digital roses; distinct from live send-virtual-roses (product page).','sustainable gifting'),
 ('A','happy-rose-day-in-advance','en','happy rose day in advance','Advance Rose Day wishes (6 Feb or earlier), when it is fine, lines; distinct from rose-b1 rose-day-wishes.','anticipation and timing of greetings'),
 ('A','rose-day-next-day-wishes','en','rose day next day wishes','Belated / day-after Rose Day wishes and Propose Day bridge lines; distinct from happy-rose-day-in-advance sibling.','belated greetings and apology'),
 # B: written formats
 ('B','rose-day-greeting-card-handmade','en','rose day greeting card handmade','Make a handmade Rose Day card step by step (materials, folds, paper rose); distinct from rose-b2 rose-day-gift-card (bought/e-gift card).','handmade gift perception'),
 ('B','rose-day-letter-boyfriend','en','rose day letter for boyfriend','Rose Day letter for a boyfriend: structure, worked original example; distinct from rose-b3 rose-day-letter-girlfriend.','expressive writing in relationships'),
 ('B','rose-day-poem-boyfriend','en','rose day poem for boyfriend','Original Rose Day poems for a boyfriend, short and long; distinct from rose-b1 rose-day-quotes-for-boyfriend.','romantic poetry'),
 ('B','rose-day-journal-ideas','en','rose day journal ideas','Rose Day journal / scrapbook page ideas (pressed rose, prompts, layouts); distinct from live propose-day-journal-ideas (different day).','gratitude journaling'),
 ('B','rose-day-instagram-notes','en','rose day notes for instagram','Rose Day Instagram Notes (60-char limit) lines, counted; distinct from rose-b2 captions-for-instagram-story.','short-form social posting'),
 # C: DIY and decoration
 ('C','rose-day-craft-ideas','en','rose day craft ideas','Rose Day craft ideas (paper, crepe, ribbon roses) with steps and time; no craft page exists.','craft and handmade making'),
 ('C','rose-day-drawing-ideas','en','rose day drawing ideas','Easy Rose Day drawing ideas, how to draw a rose in steps; distinct from rose-day-craft-ideas sibling.','drawing as self-expression'),
 ('C','rose-day-decoration-ideas','en','rose day decoration ideas','Rose Day room/table decoration ideas with petals, candles (safety), budget tiers.','home decoration for celebrations'),
 ('C','rose-day-board-decoration','en','rose day board decoration ideas','Rose Day school/office notice-board decoration ideas; distinct from rose-day-decoration-ideas sibling (home).','school display boards'),
 ('C','rose-day-diy-gift','en','rose day diy gift','DIY Rose Day gifts (rose jar, pressed-rose frame, rose-petal letter); distinct from rose-b1 rose-day-gifts-that-last (bought).','handmade gift perception'),
 # D: school, kids, home, look
 ('D','rose-day-celebration-in-school','en','rose day celebration in school','Celebrating Rose Day in school: friendship-colour roses, activities, inclusive rules; no school page exists.','school celebrations and inclusion'),
 ('D','rose-day-activities-for-kids','en','rose day activities for kids','Rose Day activities for kids (craft, colouring, kindness roses); distinct from rose-b3 rose-day-quotes-kids (quotes).','children and kindness activities'),
 ('D','rose-day-celebration-ideas-at-home','en','rose day celebration ideas at home','Rose Day at home for couples/families: low-cost plan; distinct from rose-b2 ideas-for-wife/-husband (recipient-specific).','home-based rituals for couples'),
 ('D','rose-day-outfit-ideas','en','rose day outfit ideas','Rose Day outfit ideas by colour and setting; distinct from live propose-day-outfit-ideas.','colour in clothing and perception'),
 ('D','rose-day-makeup-look','en','rose day makeup look','Rose-tone Rose Day makeup looks (soft pink, rosy cheeks), no product brands.','colour and attractiveness perception'),
 # E: photo and social
 ('E','rose-day-couple-photo-poses','en','rose day couple photo pose','Rose Day couple photo poses with a rose, consent to post; distinct from rose-b3 girlfriend-boyfriend-hand-pic.','couple display on social media'),
 ('E','rose-day-snap-ideas','en','rose day snap ideas','Rose Day Snapchat snap ideas (streak-friendly, filters, text); distinct from rose-b2 captions-for-instagram-story.','ephemeral social messaging'),
 ('E','rose-day-reel-ideas','en','happy rose day reels','Rose Day reel ideas (hooks, shots, audio rules); distinct from live propose-day-reels-ideas.','short-form video sharing'),
 ('E','rose-day-hashtags','en','rose day hashtags','Rose Day hashtags, counted and grouped, how many to use; distinct from live propose-day-hashtags.','hashtag use on social media'),
 ('E','rose-day-profile-picture','en','rose day profile picture','Rose Day DP / profile picture ideas (make your own, privacy); distinct from rose-b1 rose-day-images.','self-presentation online'),
 # F: AI and digital creation
 ('F','rose-day-ai-image-prompts','en','rose day prompt for ai image generator','Rose Day AI image prompts (copyable), consent when using real photos; no AI page exists.','AI image generation use'),
 ('F','rose-day-ai-video','en','happy rose day ai video editing','Make a Rose Day AI video from your own photos, steps, disclosure; distinct from rose-day-ai-image-prompts sibling.','synthetic media disclosure'),
 ('F','rose-day-gif','en','rose day images gif','Rose Day GIFs: make vs pick, file size for WhatsApp, licences; distinct from rose-b1 rose-day-images (static).','animated image messaging'),
 ('F','rose-day-stickers','en','happy rose day sticker','Rose Day WhatsApp stickers: make your own pack, sizes; distinct from live propose-day-stickers.','sticker use in messaging'),
 ('F','rose-day-qr-code','en','rose day wishes qr code','Rose Day QR code surprise: link a wish page to a QR on a card or rose tag; distinct from rose-b2 rose-day-wishes-link.','surprise and gift unwrapping'),
 # G: text styling
 ('G','happy-rose-day-font-style','en','happy rose day font style','Happy Rose Day font styles (Unicode fancy text, copy-paste, readability caveats).','typography and perceived emotion'),
 ('G','happy-rose-day-calligraphy','en','happy rose day calligraphy','Write Happy Rose Day in calligraphy by hand: pens, letterforms, practice sheet; distinct from happy-rose-day-font-style sibling (digital).','handwriting and perceived care'),
 ('G','happy-rose-day-emoji-text','en','happy rose day emoji text','Happy Rose Day emoji text and emoji art (rose, heart combos), rendering across phones.','emoji use in romantic messages'),
 ('G','happy-rose-day-text-png','en','happy rose day text png','Happy Rose Day text PNG (transparent overlays): make your own, licences; distinct from rose-b1 rose-day-images.','graphic design for greetings'),
 ('G','rose-day-wish-animation','en','rose day wish animation','Animated Rose Day wish (blooming rose, typing text) via a link; distinct from rose-day-gif sibling (file).','animated digital greetings'),
 # H: gifts
 ('H','rose-day-gift-under-100','en','rose day gift under 100','Rose Day gifts under Rs 100 (single rose, handmade, digital); distinct from rose-b2 rose-day-gifts-online.','gift price vs appreciation'),
 ('H','rose-day-gift-hamper','en','rose day gift hamper','Build a Rose Day gift hamper (what to include, budget tiers); distinct from rose-b2 gifts-for-her/-him.','gift bundling perception'),
 ('H','rose-day-gift-for-best-friend','en','rose day gift for best friend','Rose Day gifts for a best friend (yellow roses, friendship tokens); distinct from rose-b1 messages-for-best-friend (messages).','friendship gifting'),
 ('H','rose-day-gift-for-fiance','en','rose day gift for fiance','Rose Day gifts for a fiance/fiancee in the engagement period; distinct from rose-b3 rose-day-messages-fiance (messages).','engagement-period relationships'),
 ('H','rose-day-jewellery-gift','en','rose day jewellery','Rose-motif jewellery as a Rose Day gift (pendants, rings), budget, no brands; distinct from rose-b1 gifts-that-last.','symbolic gifts and attachment'),
 # I: music and humour
 ('I','rose-day-songs','en','rose day best song','Rose Day song list (Hindi + English, titles only, no lyrics), for reels and dedications.','music and romantic emotion'),
 ('I','rose-day-memes','en','rose day memes','Clean Rose Day memes and meme formats to make your own; no memes page exists.','humour in relationships'),
 ('I','rose-day-funny-captions','en','rose day caption funny','Funny Rose Day captions, counted; distinct from rose-b3 captions-singles/-myself (self-focused).','humour in social media'),
 ('I','rose-day-attitude-quotes','en','rose day attitude quotes','Attitude Rose Day quotes (self-respect, sass) without insults; distinct from rose-b3 rose-day-status-sad.','self-esteem and self-presentation'),
 ('I','anti-rose-day-quotes','en','anti rose day quotes','Anti-Rose Day quotes for skeptics and singles, light not bitter; distinct from live anti-valentine-week-ideas (activities).','attitudes to commercial holidays'),
 # J: visual formats and moods
 ('J','rose-day-aesthetic-images','en','rose day aesthetic images','Aesthetic Rose Day images (muted tones, film look): make your own, licences; distinct from rose-b1 rose-day-images.','visual aesthetics on social media'),
 ('J','rose-day-wallpaper','en','rose day wallpaper','Rose Day phone/desktop wallpapers: sizes, make your own; distinct from live propose-day-wallpaper.','personalisation of devices'),
 ('J','rose-day-video-maker','en','rose day video maker','Make a Rose Day video with photos and music in minutes (steps, music rights); distinct from rose-day-reel-ideas sibling (ideas).','video greetings'),
 ('J','rose-day-good-morning-images','en','rose day images good morning','Rose Day good-morning images and lines for 7 Feb morning; distinct from rose-b1 rose-day-images.','morning greeting rituals'),
 ('J','rose-day-memories-quotes','en','rose day memories quotes','Nostalgic Rose Day memory quotes (first rose, years together); distinct from rose-b3 rose-day-emotional-quotes.','nostalgia in relationships'),
]
