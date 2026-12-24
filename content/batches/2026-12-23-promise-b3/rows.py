# Promise Day 2027 (Thursday 11 Feb 2027) rows for 2026-12-23-promise-b3, -b4 and -b5 (150 posts). Picked 2026-12-23
# from the Promise autocomplete harvests (content/keywords/2026-10-21-valentine-week/ac-promise-in-ff and -us-ff,
# 1,450 unique suggestions). Method: every suggestion whose content words were a subset of an existing Promise slug was
# dropped (1,084 left); the rest were read against all 102 existing Promise slugs (promise-b1, promise-b2, propose-b5,
# LIVE) and the b1/b2 PLAN.json angles, so a row is kept only when no existing post serves its sub-intent (e.g. b1
# promise-day-wishes-love already owns crush / first Promise Day, b2 promise-day-messages-love owns long distance,
# b2 promise-day-quotes-kannada / -telugu are already split by recipient, b1 promise-day-images-whatsapp owns sticker
# packs). Date-only queries (kab hai, which day, is it today) are owned by promise-day-2027 / -date and are not used.
# Every slug was checked against scratchpad/all-existing-slugs-1223.txt (3,716 slugs) by the assert script at the end.
# Format: writer, slug, lang, keyword (as harvested, or a close long-tail of one), angle, phenomenon

THEME_B3 = 'Languages and regional: wishes, quotes, shayari, status, images and explainers in languages and scripts with no Promise Day page yet'
THEME_B4 = 'Recipients and relationship situations: family, in-laws, friends, sad/ex, relationship promises, letters and vows, kids and school, gifts'
THEME_B5 = 'Formats and creative: video, AI and links, text styles, art and craft, cards and notes, photos, wallpapers, social platforms, humour'

B3 = [  # languages and regional
 # A: wishes in languages with no Promise Day wishes page yet
 ('A','promise-day-wishes-gujarati','gu','promise day wishes in gujarati','Gujarati Promise Day wishes (script + Roman + gloss) by recipient — partner, family, friends; no Gujarati Promise Day page exists. Distinct from b1 promise-day-wishes (English, by moment) and the C/J Gujarati siblings (shayari, images).','Gujarati terms of endearment'),
 ('A','promise-day-wishes-tamil','ta','promise day wishes in tamil','Tamil Promise Day wishes (script + Roman + gloss) by recipient; the Tamil word for a promise (sathiyam/vaakku) checked in a dictionary. Nearest: b1 promise-day-wishes; distinct from I Tamil siblings (husband quotes, meaning).','Tamil romantic address'),
 ('A','promise-day-wishes-malayalam','ml','promise day wishes malayalam','Malayalam Promise Day wishes by recipient (script + Roman + gloss), sincere register; distinct from B promise-day-quotes-malayalam-funny (humour) and J images-malayalam.','Malayalam terms of endearment'),
 ('A','promise-day-wishes-odia','or','promise day wishes odia','Odia Promise Day wishes by recipient, every word verified; greetings to send, distinct from B quotes-odia (reflective lines) and C shayari-odia (verse).','Odia romantic expression'),
 ('A','promise-day-wishes-nepali','ne','promise day wishes in nepali text','Nepali (Devanagari) Promise Day wishes typed as text, by recipient, with Nepal usage notes; no Nepali Promise Day page exists. Distinct from C shayari-nepali, H status-nepali and wishes-husband-nepali.','Nepali terms of endearment'),
 # B: quotes in languages with no Promise Day quotes page yet
 ('B','promise-day-quotes-odia','or','promise day quotes in odia','Odia quotes ABOUT keeping promises (trust, patience, constancy), not greetings; distinct from A wishes-odia and C shayari-odia. No Odia Promise Day page exists.','Odia proverbs on trust'),
 ('B','promise-day-quotes-punjabi','pa','promise day quotes punjabi','Punjabi (Gurmukhi + Roman + gloss) Promise Day quotes; the words vaada / bachan / ikrar explained; distinct from I promise-day-shayari-punjabi (verse).','Punjabi expressions of commitment'),
 ('B','promise-day-quotes-assamese','as','promise day quotes assamese','Assamese Promise Day quotes (script + Roman + gloss, verify every word) by recipient; no Assamese Promise Day page exists. Distinct from H promise-day-wishes-assamese (greetings).','Assamese romantic expression'),
 ('B','promise-day-quotes-malayalam-funny','ml','promise day quotes malayalam funny','Funny Malayalam Promise Day quotes — teasing promises (food, phone, sleep) in a Kerala-humour register; distinct from A wishes-malayalam (sincere) and J images-malayalam.','humour in Malayalam social media'),
 ('B','promise-day-quotes-gujarati-love','gu','promise day quotes in gujarati for love','Gujarati Promise Day quotes for a lover/partner only (new, steady, married); distinct from A wishes-gujarati (all recipients) and E quotes-wife-gujarati (wife).','romantic commitment'),
 # C: shayari in regional languages
 ('C','promise-day-shayari-urdu','ur','promise day urdu shayari','Urdu Promise Day shayari in Nastaliq + Roman + gloss: vaada/ahd/qasam in the ghazal tradition, original shers; public-domain classical lines only if fetched (searchers ask for rekhta). Distinct from b1 promise-day-shayari (Hindi-Urdu sher, Devanagari) and H wishes-urdu.','the vaada (promise) motif in Urdu ghazal'),
 ('C','promise-day-shayari-gujarati','gu','promise day shayari gujarati text','Gujarati Promise Day shayari/muktak as copyable Gujarati text; distinct from A wishes-gujarati and B quotes-gujarati-love (verse form, not prose).','Gujarati muktak poetry'),
 ('C','promise-day-shayari-odia','or','promise day odia shayari','Odia Promise Day shayari-style couplets; distinct from A wishes-odia and B quotes-odia (verse form).','Odia romantic poetry'),
 ('C','promise-day-shayari-nepali','ne','promise day shayari in nepali','Nepali Promise Day muktak/shayari (Devanagari + Roman + gloss); distinct from A wishes-nepali and H status-nepali.','Nepali muktak'),
 ('C','promise-day-shayari-marathi','mr','promise day shayari marathi text','Marathi Promise Day charolya/shayari as copyable text; distinct from b1 promise-day-quotes-marathi, b2 wishes-marathi and captions-love-marathi (verse, not quotes/captions).','Marathi charoli verse'),
 # D: Bengali / Bangla
 ('D','promise-day-caption-bangla-boyfriend','bn','promise day caption bangla for boyfriend','Bangla Promise Day captions written TO a boyfriend (posts that tag him); distinct from b2 promise-day-captions-love-bengali (general love captions).','couple display on social media'),
 ('D','promise-day-sad-shayari-bengali','bn','promise day sad shayari in bengali','Sad / broken-promise Bengali shayari, gentle not bitter, for people hurt in Valentine Week; distinct from b2 quotes-bengali (Tagore PD) and wishes-bengali (family).','coping with broken promises'),
 ('D','promise-day-quotes-bengali-husband','bn','promise day quotes bengali for husband','Bengali Promise Day quotes for a husband (script + Roman + gloss), married register; distinct from b2 promise-day-quotes-husband (English) and quotes-bengali (literary).','spousal appreciation in Bengali'),
 ('D','promise-day-wishes-wife-bengali','bn','promise day wishes for wife in bengali','Bengali Promise Day wishes for a wife (bou/stri), by years married; distinct from b2 promise-day-wishes-wife (English) and wishes-bengali (family and friends).','spousal affection in Bengali'),
 ('D','promise-day-bengali-meaning','bn','promise day bengali meaning','Promise Day explained in Bengali: what the day is, the Bengali words for a promise (protisruti/kotha deoa), how Bengalis mark it; distinct from b1 promise-day-meaning (English).','festival explanation in Bengali'),
 # E: regional spouse / partner address
 ('E','promise-day-wishes-aho-marathi','mr','happy promise day aho in marathi','Marathi wishes for a husband addressed as "aho" — what the address means, respectful-romantic lines, ukhane-style twists; distinct from b2 wishes-marathi (everyone) and promise-day-wishes-husband (English).','Marathi spousal address forms'),
 ('E','promise-day-quotes-bayko-marathi','mr','promise day quotes marathi bayko','Marathi Promise Day quotes for a wife (bayko), married-life promises; distinct from E aho sibling and b1 promise-day-quotes-marathi (general).','spousal appreciation in Marathi'),
 ('E','promise-day-wishes-girlfriend-marathi','mr','promise day wishes for girlfriend in marathi','Marathi Promise Day wishes for a girlfriend (not wife), dating-stage register; distinct from b2 wishes-marathi (all recipients) and b2 captions-love-marathi.','Marathi romantic register'),
 ('E','promise-day-thoughts-kannada','kn','promise day thoughts in kannada','Kannada reflective thoughts on what a promise means (maatu kodu, vachana — check the Vachana-literature link only if sourced); not recipient lines, so distinct from b2 quotes-kannada and wishes-kannada-text.','promise-keeping in Kannada culture'),
 ('E','promise-day-quotes-wife-gujarati','gu','promise day quotes for wife in gujarati','Gujarati Promise Day quotes for a wife; distinct from A wishes-gujarati (all) and B quotes-gujarati-love (lover/partner general).','spousal appreciation in Gujarati'),
 # F: Hindi shayari by recipient
 ('F','promise-day-shayari-wife-hindi','hi','promise day shayari for wife in hindi','Hindi shayari for a wife (Devanagari + Roman + gloss), married-life promises; b1 promise-day-shayari is sorted by mood, b1 shayari-hindi by verse form — this is the wife sub-intent.','marital commitment'),
 ('F','promise-day-shayari-husband-hindi','hi','promise day shayari for husband in hindi','Hindi shayari for a husband; distinct from b2 promise-day-quotes-husband (English prose) and F wife sibling.','marital commitment'),
 ('F','promise-day-dosti-shayari-hindi','hi','promise day dosti shayari in hindi','Dosti (friendship) shayari for Promise Day in Hindi; distinct from b1 quotes-best-friend (English) and b2 captions-friends.','friendship loyalty'),
 ('F','promise-day-shayari-gf-ke-liye','hi','promise day shayari gf ke liye','Hindi shayari for a girlfriend, dating register (not married); distinct from b1 quotes-girlfriend (English, by stage) and F wife sibling.','romantic commitment in dating'),
 ('F','promise-day-shayari-boyfriend','hi','promise day shayari for boyfriend','Hindi/Hinglish shayari for a boyfriend from a girlfriend\'s voice; distinct from b1 quotes-boyfriend (English, playful) and F gf sibling.','romantic commitment in dating'),
 # G: Hindi explainers and formats
 ('G','promise-day-ka-matlab-hindi','hi','happy promise day ka matlab kya hota hai','Promise Day ka matlab, explained in Hindi: what the day is, vachan/vaada/qasam differences, how people mark it, date in one line; distinct from b1 promise-day-meaning (English).','festival explanation in Hindi'),
 ('G','promise-day-wish-kaise-kare','hi','promise day wish kaise kare','Promise Day wish kaise karein: step by step in Hindi (in person, call, text, link), with lines for each; distinct from b1 happy-promise-day-reply (replying, not initiating).','greeting rituals'),
 ('G','promise-day-sad-shayari-hindi','hi','promise day sad shayari in hindi text','Sad Hindi shayari for broken promises or a lonely Promise Day, dignified not bitter, with a care note; distinct from D sad-shayari-bengali and b2 quotes-myself (self-respect quotes, English).','coping with broken promises'),
 ('G','promise-day-shayari-2-line-hindi','hi','promise day shayari 2 line in hindi','Two-line Hindi shayari sized for status and SMS (character counts); b1 promise-day-shayari explains the sher form — this is the short-format, copy-ready sub-intent.','brevity in digital messaging'),
 ('G','promise-day-radha-krishna-images','hi','promise day radha krishna images','Radha-Krishna Promise Day images and lines: devotional framing of love and promise, respectful use of sacred imagery, licence of images; no existing post covers devotional framing.','Radha-Krishna devotion in popular culture'),
 # H: Urdu, Nepali, Assamese
 ('H','promise-day-wishes-urdu','ur','promise day wishes in urdu','Urdu Promise Day wishes (Nastaliq + Roman + gloss) for Pakistan and Urdu speakers, by recipient; distinct from C shayari-urdu (verse) and H meaning-urdu.','Urdu terms of endearment'),
 ('H','promise-day-meaning-urdu','ur','happy promise day meaning in urdu','Promise Day explained in Urdu: what the day is, vaada/ahd/qasam, how it is seen in Pakistan (sourced) — not wishes; distinct from H wishes-urdu and b1 promise-day-meaning.','festival explanation in Urdu'),
 ('H','promise-day-status-nepali','ne','promise day nepali status','Nepali Promise Day status lines (short, counted) for Facebook/TikTok/WhatsApp; distinct from A wishes-nepali and C shayari-nepali.','Nepali social media expression'),
 ('H','promise-day-wishes-husband-nepali','ne','promise day wishes for husband in nepali','Nepali Promise Day wishes for a husband (shrimanji/shriman register checked); distinct from A wishes-nepali (all recipients).','spousal address in Nepali'),
 ('H','promise-day-wishes-assamese','as','promise day wishes assamese','Assamese Promise Day wishes (greetings to send) by recipient; distinct from B quotes-assamese.','Assamese terms of endearment'),
 # I: remaining single-language gaps
 ('I','promise-day-quotes-husband-tamil','ta','promise day quotes for husband in tamil','Tamil Promise Day quotes for a husband; distinct from A wishes-tamil (all recipients) and b2 quotes-husband (English).','spousal appreciation in Tamil'),
 ('I','promise-day-tamil-meaning','ta','promise day tamil meaning','Promise Day explained in Tamil: what the day is, Tamil words for a promise, how Tamil Nadu youth mark it (sourced) — explainer, not wishes; distinct from A wishes-tamil.','festival explanation in Tamil'),
 ('I','promise-day-images-telugu','te','promise day images in telugu','Telugu text on Promise Day images: fonts that render Telugu conjuncts, sizes, licence-safe backgrounds, 10 original Telugu lines; distinct from b2 quotes-telugu (text only).','Indic script rendering in design'),
 ('I','promise-day-shayari-punjabi','pa','promise day shayari in punjabi','Punjabi Promise Day shayari/boliyan-style lines (Gurmukhi + Roman + gloss); distinct from B quotes-punjabi (prose quotes).','Punjabi folk love poetry'),
 ('I','promise-day-wishes-girlfriend-hindi','hi','promise day wishes for girlfriend in hindi','Hindi Promise Day wishes for a girlfriend (Devanagari + Roman); b1 wishes-hindi is for everyone BEYOND a partner and b1 wishes-girlfriend is English — this is the Hindi girlfriend sub-intent.','romantic register in Hindi'),
 # J: regional-script images + Indonesian
 ('J','promise-day-images-gujarati','gu','promise day images gujarati','Gujarati-script Promise Day images: fonts, sizes, licence-safe backgrounds, original Gujarati lines laid out; distinct from b1 promise-day-images (licence/sizes, English) and C shayari-gujarati.','Indic script rendering in design'),
 ('J','promise-day-images-malayalam','ml','promise day images malayalam','Malayalam-script Promise Day images (chillu and conjunct rendering, fonts); distinct from A wishes-malayalam and B funny quotes.','Indic script rendering in design'),
 ('J','promise-day-images-bengali','bn','promise day images in bengali','Bengali-script Promise Day images (fonts that render juktakkhor, sizes); distinct from D Bengali text siblings and b2 captions-love-bengali.','Indic script rendering in design'),
 ('J','promise-day-images-tamil','ta','promise day images tamil','Tamil-script Promise Day images (fonts, sizes, licence); distinct from A wishes-tamil and I tamil-meaning.','Indic script rendering in design'),
 ('J','promise-day-artinya','id','happy promise day artinya','Apa artinya Happy Promise Day — Indonesian explainer: what Valentine Week and Promise Day are, how Indonesian users meet it on social media, how to reply; distinct from b1 promise-day-meaning (English).','spread of Indian internet festivals in Southeast Asia'),
]

B4 = [  # recipients and situations
 # A: family
 ('A','promise-day-wishes-sister','en','promise day wishes for sister','Promise Day wishes for a sister (elder/younger, from brother or sister), Hindi + English; no sibling Promise Day page exists.','sibling relationships'),
 ('A','promise-day-wishes-brother','en','happy promise day brother','Promise Day wishes for a brother (bhai), playful + sincere; distinct from A sister sibling.','sibling relationships'),
 ('A','promise-day-quotes-parents','en','promise day quotes for parents','Promise Day quotes for mom and dad — an adult child\'s promises (call more, health check-ups, patience); b1 wishes-hindi covers family only as one audience in Hindi.','adult child-parent relationships'),
 ('A','promise-day-quotes-daughter-from-mother','en','promise day quotes for daughter from mother','A mother\'s Promise Day promises to her daughter, by age (toddler, teen, grown-up), family-safe; no parent-to-child page exists.','mother-daughter relationships'),
 ('A','promise-day-quotes-husband-and-son','en','promise day quotes for husband and son','A wife and mother\'s Promise Day lines for the two men in her family, together and separately; distinct from b2 quotes-husband (husband only).','family systems and roles'),
 # B: in-laws, friends, couples
 ('B','promise-day-wishes-bhabhi','hi','happy promise day bhabhi ji','Respectful Promise Day wishes for a bhabhi, Hindi + English, tone boundaries; no in-law Promise Day page exists.','in-law relationships in Indian families'),
 ('B','promise-day-wishes-jiju','hi','happy promise day jiju','Promise Day wishes for a jiju, playful-respectful register; distinct from B bhabhi sibling.','in-law relationships in Indian families'),
 ('B','promise-day-for-best-friend-boy','en','promise day for best friend boy','Promise Day for a male best friend — wishes and plans that stay clearly platonic, from a girl or a guy; b2 wishes-best-friend-girl covers the girl side.','cross-sex and male friendships'),
 ('B','promise-day-quotes-special-person','en','promise day quotes for special person','Promise Day quotes for a "special person" whose label is unclear (situationship, talking stage) — promises that fit without over-claiming; distinct from b1 wishes-love (crush/new).','ambiguous relationships'),
 ('B','promise-day-wishes-partner','en','promise day wishes for partner','Gender-neutral Promise Day wishes for a partner (married or not, any couple); b1 promises-make-partner is a LIST of promises, not wishes to send.','long-term partner appreciation'),
 # C: sad, ex, one-sided, emotional
 ('C','promise-day-emotional-quotes-boyfriend','en','promise day emotional quotes for boyfriend','Emotional, tear-level Promise Day quotes for a boyfriend; b1 quotes-boyfriend is playful/low-pressure — this is the opposite tone.','emotional expressiveness in couples'),
 ('C','promise-day-quotes-one-sided-love','en','promise day quotes for one sided love','Promise Day quotes for one-sided love, dignified not obsessive, with a respect-their-no line; distinct from b1 wishes-love (mutual but unspoken).','unrequited love'),
 ('C','promise-day-quotes-ex-girlfriend','en','promise day quotes for ex girlfriend','What to do with Promise Day after a break-up: whether to message an ex, closure lines that make no promises, self-promises; distinct from b2 quotes-myself.','post-breakup contact'),
 ('C','promise-day-sad-caption','en','promise day sad caption','Sad Promise Day captions (English), counted and sized for stories; distinct from B3 G sad-shayari-hindi (verse, Hindi).','loneliness on romantic holidays'),
 ('C','promise-day-negative-quotes','en','promise day negative quotes','Quotes on broken and empty promises — realistic, not bitter — and what they teach; distinct from b1 promise-day-best-quotes (verified famous lines).','broken promises and trust repair'),
 # D: relationship promises — psychology
 ('D','boyfriend-promises-to-change-but-doesnt','en','my boyfriend promises to change but doesn\'t','When a boyfriend keeps promising to change and doesn\'t: patterns, what research says about behaviour change, when to leave; abuse-helpline line. No existing post covers this.','broken promises in relationships'),
 ('D','promises-boyfriend-should-make','en','promises your boyfriend should make','Promises a boyfriend should make to YOU — reasonable expectations vs red flags; b1 promises-make-boyfriend is promises you make TO him.','relationship expectations'),
 ('D','promises-to-ask-your-girlfriend','en','promises to ask your girlfriend','How to ASK a partner for a promise without pressure — wording, timing, what not to ask; distinct from b1 promises-make-girlfriend (giving).','requests and negotiation in couples'),
 ('D','how-to-promise-your-boyfriend-over-text','en','how to promise your boyfriend over text','Making a promise over text that reads as real — specificity, timing, follow-through, voice note vs text; distinct from b2 messages-boyfriend (replies).','computer-mediated communication in couples'),
 ('D','promises-to-keep-to-your-girlfriend','en','promises to keep to your girlfriend','KEEPING promises: why people break them, implementation intentions, reminders, how to own a broken one; distinct from b1 promises-make-girlfriend (making them).','implementation intentions'),
 # E: letters, vows, poems
 ('E','promise-letter-to-my-girlfriend','en','promise letter to my girlfriend','Promise letter to a girlfriend — 3 full sample letters by stage plus a fill-in frame; b1 promises-boyfriend-letters covers the boyfriend side (structure and expressive writing).','expressive writing'),
 ('E','promise-ring-letter-to-girlfriend','en','promise ring letter to girlfriend copy and paste','The note that goes WITH a promise ring: what a promise ring means vs engagement, short card lines to copy; distinct from propose-b5 how-to-propose-with-promise-ring (the proposal).','promise rings and commitment signals'),
 ('E','promise-day-vows','en','promise day vows','Promise Day vows for unmarried couples — how they differ from wedding vows, 3 vow templates, read-aloud tips; distinct from E letter sibling.','commitment rituals'),
 ('E','promise-to-my-girlfriend-poem','en','promise to my girlfriend poem','Original rhyming and free-verse promise poems for a girlfriend + how to write your own; distinct from b2 romantic-quotes (lines, not poems).','love poetry'),
 ('E','promise-to-gf-never-leave','en','promise to gf never leave','Should you promise "I will never leave you"? Absolute promises vs keepable ones, better wording, reassurance for anxious partners; distinct from b1 promise-day-what-promise (general tests).','attachment anxiety and reassurance'),
 # F: kids and school (family-safe)
 ('F','promise-day-drawing-for-kids','en','promise day drawing for kids','Easy Promise Day drawings for children (pinky hands, hearts, promise jar), steps for ages 4–10; family-safe, friendship framing.','children\'s art and fine motor skills'),
 ('F','promise-day-nursery-activities','en','promise day nursery','Promise Day in nursery/pre-school: "kindness promise" circle time, craft and song ideas framed as friendship, not romance.','early-childhood prosocial behaviour'),
 ('F','promise-day-quotes-for-kids','en','promise day quotes for kids','Simple promise lines kids can make to parents, friends, teachers, pets; family-safe; distinct from F nursery sibling (activities).','children\'s promise-keeping'),
 ('F','promise-day-make-sentence','en','promise day make sentence','Make sentences with "promise" — noun vs verb, examples for school English, Promise Day themed; family-safe.','English grammar learning'),
 ('F','promise-day-thought','en','promise day thought','A Promise Day "thought for the day" for school assembly or a class board: 20 short thoughts on keeping your word, with meanings.','moral education in schools'),
 # G: gifts
 ('G','promise-day-gift-under-150','en','promise day gift under 150','Promise Day gifts under ₹150 (EST) for anyone — paired with a promise that does the work; b2 gift-boys is ₹100–1,000 for teen boys only.','gift-giving and perceived thoughtfulness'),
 ('G','promise-day-gift-blinkit','en','promise day gift blinkit','Last-minute Promise Day gifts from quick-commerce apps: what such apps realistically stock, delivery limits, pairing a promise; no store recommendation; distinct from b1 gifts-online (courier cut-offs).','last-minute gift purchase behaviour'),
 ('G','promise-day-kya-gift-dena-chahiye','hi','promise day me kya gift dena chahiye','Hindi guide: Promise Day par kya gift dena chahiye — by relationship and budget (EST); distinct from b1 promise-day-gift-ideas (English, by time left).','gift-giving norms in India'),
 ('G','promise-ring-to-my-boyfriend','en','promise ring to my boyfriend','Giving a promise ring TO a boyfriend: men\'s ring styles, sizing secretly, what it signals; distinct from b1 gift-boyfriend and propose-b5 promise-ring proposal.','promise rings and commitment signals'),
 ('G','promise-for-future-girlfriend-gift','en','promise for future to girlfriend gift','Gifts that stand for a FUTURE plan (trip fund, class for two, a plant to grow) and how to frame the promise; distinct from b1 gifts-her (by what promise it stands for, present-tense).','future orientation in couples'),
 # H: celebration and Hindi how-to
 ('H','how-promise-day-is-celebrated','en','how promise day is celebrated','How people actually mark Promise Day (couples, friends, campuses, online), what is custom vs marketing; distinct from b1 promise-day-meaning (what it means, no origin).','commercialisation of Valentine Week in India'),
 ('H','how-to-wish-promise-day-to-girlfriend','en','how to wish promise day to girlfriend','How to wish a girlfriend — in person, at midnight, by voice note, apart — delivery and timing, not just lines; distinct from b1 wishes-girlfriend (lines by her situation).','greeting rituals'),
 ('H','happy-promise-day-kanha-ji','hi','happy promise day kanha ji','Promise Day to Kanha ji: devotional promises (sankalp) for Krishna devotees, respectful lines; distinct from B3 G radha-krishna (images of the couple).','sankalpa vows in Hindu devotion'),
 ('H','promise-day-par-kya-promise-kare-gf','hi','promise day par kya promise kare gf se','Hindi decision guide: Promise Day par girlfriend se kya promise karein — keepable promises, kya na kahein; distinct from b2 7-promises-girlfriend-hindi (seven fixed promises) and b1 what-promise (English).','keepable versus grand promises'),
 ('H','happy-promise-day-ka-reply-kya-de','hi','happy promise day ka reply kya de','Hindi guide to replying "Happy Promise Day" by sender (partner, crush, dost, colleague); b1 happy-promise-day-reply is English.','reciprocity in greetings'),
 # I: couple promises
 ('I','promise-to-my-new-girlfriend','en','promise to my new girlfriend','Promises that fit the first weeks of dating — small, specific, no forever-promises; b2 wishes-boyfriend covers new relationships from the other side.','early relationship formation'),
 ('I','how-to-promise-your-girlfriend-marriage','en','how to promise your girlfriend marriage','Promising marriage responsibly: what to discuss first (families, timelines, money), saying it without a proposal; distinct from propose-b5 promise-ring proposal.','marriage intentions in couples'),
 ('I','romantic-promises-to-your-girlfriend','en','romantic promises to your girlfriend','Romantic (not practical) promises — rituals, dates, love-language promises; b1 promises-make-girlfriend is grouped by practical area.','romantic rituals in couples'),
 ('I','promises-to-do-with-your-boyfriend','en','promises to do with your boyfriend','JOINT couple promises — shared goals, bucket list, money/fitness pacts made together; distinct from one-way promise lists.','shared goals in couples'),
 ('I','promise-day-quotes-husband-and-wife','en','promise day quotes for husband and wife','Couple quotes for married pairs to post or say together (both voices); distinct from b2 quotes-husband and quotes-wife (one-way).','marital partnership'),
 # J: friends and group situations
 ('J','promise-day-quotes-for-friends','en','promise day quotes to friends','Promise Day quotes for a whole friend group (not one best friend); b2 messages-friends is long messages, captions-friends is post captions — this is short quotes.','group friendship'),
 ('J','promise-day-wishes-dost','hi','happy promise day dost','Hindi/Hinglish Promise Day wishes for a dost (yaar register); distinct from B3 F dosti-shayari (verse) and b1 quotes-best-friend (English).','friendship in Hindi register'),
 ('J','promise-day-wishes-bestu','en','happy promise day bestu','Promise Day wishes for a "bestu"/bestie with inside-joke frameworks to personalise; b2 quotes-bestie is fixed lines — this is fill-in frameworks.','in-group language in friendships'),
 ('J','promise-day-quotes-best-friend-girl','en','promise day quotes for girl best friend','Short quotes for a girl best friend from a girl (girl-gang register); b2 wishes-best-friend-girl is wishes incl. from a guy.','female friendships'),
 ('J','promise-day-shayari-friend-english','en','promise day shayari in english for friend','English-language shayari-style couplets for a friend; b2 promise-day-shayari-english is for love, not friends.','friendship loyalty'),
]

B5 = [  # formats and creative
 # A: video and motion
 ('A','promise-day-video-status','en','promise day video status','Make a 30-second Promise Day video status: length limits (verify at WhatsApp help), free tools, music licence; distinct from b1 images-whatsapp (images).','short-form video sharing'),
 ('A','happy-promise-day-gif','en','happy promise day gif','Promise Day GIFs: where licence-safe GIFs come from, making your own from a video, size limits per app; no existing post covers GIFs.','animated GIF communication'),
 ('A','promise-day-capcut-template','en','promise day capcut template','Promise Day CapCut templates: how templates work, finding/using one, privacy of uploads, editing beats; distinct from A video-status (format) and b1 photo-editing.','template-based video editing'),
 ('A','promise-day-vn-code','en','promise day vn code','What "VN code" templates are and how to use one for a Promise Day edit, plus making your own; distinct from A capcut sibling (different app).','template-based video editing'),
 ('A','promise-day-song','en','promise day song','Promise Day songs — a playlist of promise-themed songs (Hindi + English) with titles/artists only, no lyrics pasted, and how to use a song legally in a video.','music and romantic memory'),
 # B: AI and links
 ('B','promise-day-ai-image-prompt','en','promise day ai image prompt','Prompt recipes for Promise Day AI images (style, hands, text), why AI fumbles fingers, disclosure; distinct from B ai-images (ethics/tools).','text-to-image generation'),
 ('B','promise-day-ai-images','en','promise day ai images','Using AI images for Promise Day responsibly: editing a partner\'s photo only with consent, labels, deepfake risks; distinct from B prompt sibling.','consent and synthetic media'),
 ('B','promise-day-link-create','en','promise day link create','How to create a Promise Day link (an interactive page) step by step — what to prepare, privacy, testing before sending; distinct from b1 greeting-card-online (format comparison).','digital greeting practices'),
 ('B','promise-day-surprise-link','en','promise day surprise link','"Promise Day surprise link" safety: how viral surprise-link scams work, checks before clicking/sending, safe alternatives; distinct from B link-create.','phishing and social engineering'),
 ('B','happy-promise-day-template','en','happy promise day template','What a Promise Day template is (card, social post, interactive page), picking one by recipient; distinct from b1 greeting-card-online and B link-create (how-to).','template use in personal messaging'),
 # C: text styles
 ('C','happy-promise-day-font-style','en','happy promise day font style','Fonts for "Happy Promise Day" text: script vs serif, legibility, licences, Unicode "fancy text" accessibility problems; no existing post covers fonts.','typography and legibility'),
 ('C','happy-promise-day-stylish-name','en','happy promise day stylish name','Stylish name text for Promise Day (Unicode styles, decorations) and why screen readers garble it; distinct from b1 wishes-name (name-led lines) and C font sibling.','Unicode text styling and accessibility'),
 ('C','promise-day-emoji-whatsapp','en','promise day emoji whatsapp','Which emoji mean "promise" (🤞🤙🔒💍) and how they read across cultures; b2 quotes-copy-paste only checks emoji rendering.','emoji semantics'),
 ('C','happy-promise-day-calligraphy','en','happy promise day calligraphy','Brush/hand lettering "Happy Promise Day" step by step with cheap pens; distinct from C cursive sibling (handwriting practice).','handwriting and fine motor skill'),
 ('C','happy-promise-day-cursive-writing','en','happy promise day cursive writing','Writing "Happy Promise Day" in cursive by hand — letter joins, practice sheet, for cards; distinct from C calligraphy (brush lettering).','cursive handwriting'),
 # D: craft and art
 ('D','promise-day-doodle','en','promise day doodle','Promise Day doodles for notebooks/cards: 12 simple motifs drawn step by step; distinct from B4 F drawing-for-kids (children).','doodling and creativity'),
 ('D','promise-day-nail-art','en','promise day nail art','Promise Day nail art ideas (pinky, lock, heart), home steps, safety of nail products from an official source.','nail cosmetics safety'),
 ('D','happy-promise-day-poster','en','happy promise day poster','Designing a Promise Day poster (school, cafe, campus event, personal): layout, hierarchy, sizes; distinct from b1 images (licence).','visual hierarchy in design'),
 ('D','promise-day-crochet-ideas','en','promise day crochet ideas','Crochet Promise Day projects (mini heart, pinky charm, bracelet) by skill level and time; no existing post covers crochet.','handmade crafts and wellbeing'),
 ('D','promise-day-craft-ideas','en','promise day craft ideas','Paper and household Promise Day crafts (promise jar, star folding, pop-up card) with time and materials; distinct from D crochet (yarn) and B4 F nursery (pre-school).','DIY crafts and gift value'),
 # E: cards, notes and written formats
 ('E','promise-day-card-ideas','en','promise day card ideas','Handmade Promise Day card ideas — 12 designs with folds and what to write; b1 greeting-card-online is digital formats.','handmade cards'),
 ('E','promise-day-card-template','en','promise day card template','Printable Promise Day card templates: sizes (A4/A5), bleed, fold lines, printing at home; distinct from E card-ideas (designs).','print design basics'),
 ('E','promise-day-agreement-template','en','promise day agreement template','A playful "promise agreement" template for couples — clauses, signatures, why written commitments help, no legal claims; distinct from b1 ideas-boyfriend (contract dinner idea).','commitment devices'),
 ('E','promise-day-note','en','promise day note','Small Promise Day notes — lunchbox, mirror, sticky notes — 30 short lines plus where to hide them; distinct from b1 messages (long-form).','small gestures in relationships'),
 ('E','promise-day-instagram-notes-ideas','en','promise day instagram notes ideas','Instagram Notes for Promise Day: the Notes length limit (verify), audience settings, 30 notes; distinct from b2 captions-instagram (post captions).','social media self-presentation'),
 # F: photos
 ('F','promise-day-photo-pose','en','promise day photo pose','Couple photo poses for Promise Day (pinky, hands, silhouettes) with phone-camera tips and consent before posting; distinct from b1 images (sourcing).','couple photography'),
 ('F','promise-day-hand-images','en','promise day hand images','Photographing pinky-promise hands well: light, framing, skin tone, editing; distinct from F photo-pose (full couple).','hand gestures and meaning'),
 ('F','promise-day-symbol-images','en','promise day symbol images','Promise symbols explained — pinky swear, love locks, knots, infinity — with sourced histories and image ideas; distinct from b1 images.','pinky swear and love-lock customs'),
 ('F','promise-day-good-night-images','en','promise day good night images','Good-night Promise Day images and lines to end the day; b1 wishes covers morning moments — this is the night slot with image layouts.','bedtime rituals in couples'),
 ('F','promise-day-background-images','en','promise day background images','Backgrounds for Promise Day designs: plain vs textured, text contrast, licence-safe sources; distinct from b1 images (finished images).','colour contrast and readability'),
 # G: wallpapers, cartoons, art assets
 ('G','happy-promise-day-wallpaper','en','happy promise day wallpaper','Promise Day phone/desktop wallpapers: resolutions, lock-screen safe areas, matching couple wallpapers; distinct from F background (design backgrounds).','personalisation of devices'),
 ('G','happy-promise-day-cartoon','en','happy promise day cartoon','Cartoon-style Promise Day images and drawing your own couple cartoon, licence of characters; no existing post covers cartoons.','cartoon communication'),
 ('G','promise-day-dialogue','en','promise day dialogue','Famous film promise dialogues (Hindi cinema) — short attributed lines, which films, why vaada scenes work; verify each line.','promises in Hindi cinema'),
 ('G','promise-day-vector','en','promise day vector','Promise Day vectors for designers: SVG/EPS, licences, editing in free tools; distinct from G cartoon.','graphic design licensing'),
 ('G','happy-promise-day-png','en','happy promise day text png','Transparent "Happy Promise Day" text PNGs: what transparency is, making one, overlaying on photos; distinct from C font-style.','image formats'),
 # H: images by recipient / style
 ('H','promise-day-cute-images','en','promise day cute images','Cute (kawaii, chibi, teddy) Promise Day images and how to make them; distinct from b1 images (licence) and G cartoon (cartoon couples).','cuteness perception'),
 ('H','promise-day-couple-images','en','promise day couple images','Couple images for Promise Day using your own photos — layouts, collage, privacy; distinct from F photo-pose (shooting).','couple display on social media'),
 ('H','promise-day-images-for-boyfriend','en','promise day images for boyfriend','Promise Day images for a boyfriend — styles men say they like (sourced if claimed), lines on images; b1 images-friends covers friends.','gender and greeting preferences'),
 ('H','promise-day-images-for-girlfriend','en','promise day images for girlfriend','Promise Day images for a girlfriend — layouts with her photo, original lines; distinct from H boyfriend sibling.','romantic image sharing'),
 ('H','promise-day-real-images','en','promise day real images','Real (not AI, not stock) Promise Day photos — shooting real moments, why authenticity matters; distinct from B ai-images.','authenticity in social media'),
 # I: humour and fun
 ('I','promise-day-pick-up-lines','en','promise day pick up lines','Light, respectful Promise Day pick-up lines with a consent / read-the-room note; no existing post covers pick-up lines.','humour in romantic attraction'),
 ('I','promise-day-funny-memes','en','promise day funny memes','Promise Day meme formats and making your own (licence of templates); distinct from I jokes-hindi (text jokes).','memes and humour'),
 ('I','promise-day-funny-jokes-hindi','hi','promise day funny jokes in hindi','Hindi Promise Day jokes (clean, family-safe); distinct from I memes and B3 B malayalam-funny.','humour in Hindi'),
 ('I','promise-day-comedy-shayari','hi','promise day comedy shayari','Comedy shayari for Promise Day in Hindi — parody sher form; distinct from b1 shayari (sincere) and I jokes-hindi (prose jokes).','parody and humour'),
 ('I','promise-day-funny-quotes','en','promise day funny quotes','Funny English Promise Day quotes about promises people break (diet, gym, reply-fast); distinct from I memes (images) and b2 quotes-bestie (roast lines).','humour in romantic relationships'),
 # J: social platforms
 ('J','promise-day-snap-ideas','en','promise day snap ideas','Snapchat Promise Day ideas — snaps, streak promises, privacy settings (verify at Snapchat help); no existing post covers Snapchat.','ephemeral messaging'),
 ('J','promise-day-insta-story-ideas','en','promise day insta story ideas','Instagram Story ideas for Promise Day — stickers, polls, close friends, story sizes; b2 captions-instagram is captions only.','social media self-presentation'),
 ('J','promise-day-reels','en','promise day reels','Promise Day Reel ideas — hooks, trends, length limits (verify), music licence; distinct from A video-status.','short-form video sharing'),
 ('J','promise-day-pinterest','en','happy promise day pinterest','Using Pinterest for Promise Day ideas — boards, search terms, checking pin sources, saving vs crediting; no existing post covers Pinterest.','visual discovery platforms'),
 ('J','happy-promise-day-post','en','happy promise day post','A full Promise Day feed post: photo choice, caption, hashtags, alt text, when to post; distinct from b2 captions-instagram (caption limits).','social media posting behaviour'),
]

if __name__ == '__main__':
    from collections import Counter
    ex = {l.split('\t')[0].strip() for l in open('/private/tmp/claude-501/s/122292859171/scratchpad/all-existing-slugs-1223.txt') if l.strip()}
    allr = B3 + B4 + B5
    for name, B in (('B3', B3), ('B4', B4), ('B5', B5)):
        assert len(B) == 50, (name, len(B))
        c = Counter(r[0] for r in B)
        assert set(c) == set('ABCDEFGHIJ') and all(v == 5 for v in c.values()), (name, c)
    slugs = [r[1] for r in allr]
    assert len(slugs) == len(set(slugs)) == 150, [s for s, n in Counter(slugs).items() if n > 1]
    clash = [s for s in slugs if s in ex]
    assert not clash, clash
    long_ = [s for s in slugs if len(s) > 60]
    assert not long_, long_
    import re
    bad = [s for s in slugs if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', s)]
    assert not bad, bad
    assert all(len(r) == 6 for r in allr)
    print('OK', len(allr), Counter(r[2] for r in allr))
