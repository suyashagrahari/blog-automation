# Builds PLAN.json + batch.json + BRIEF.md (+ scaffold copies) for 2026-12-22-propose-b3, -b4, -b5 (150 Propose Day posts).
# Why autocomplete, not PLAN ranks: the valentine-week PLAN.json has 250 propose rows, but b1+b2 used 100 and, of the
# other 150, 84 map to a near-identical live/disk page and most of the rest differ by one generic word. So rows were
# picked 2026-12-22 from the Propose autocomplete harvests (ac-propose-in, -in-ff, -us, 2026-09-16-propose-100 merged):
# queries with no existing Propose/proposal slug covering every content word, then curated by hand to one narrow
# sub-intent each (a language, a city, a format, a situation). Run from the repo root:
#   python3 content/batches/2026-12-22-propose-b3/build-plan.py
import json, glob, os, re
R = 'content/batches/'
HERE = R + '2026-12-22-propose-b3/'
LIVE = set(json.load(open('/private/tmp/claude-501/s/762065467229/scratchpad/live-slugs-1220.json')))
BRANCH = 'batch/2026-12-22-propose-b3-b5'
PROPOSE = R + '2026-12-20-propose-b1/'
T = ['https://subhsandesh.in/happy-propose-day', 'https://subhsandesh.in/happy-propose-day-premium', 'https://subhsandesh.in/happy-propose-day-ultra']

# writer, slug, lang, keyword (as harvested), angle, phenomenon
B3 = [  # languages and regional
 ('A','propose-day-wishes-tamil','ta','propose day wishes in tamil','Tamil Propose Day wishes (Tamil script + Roman + gloss) by relationship stage; distinct from live propose-day-quotes-in-tamil (wishes = greetings to send, not quotes).','Tamil terms of endearment'),
 ('A','propose-day-wishes-telugu','te','propose day wishes telugu','Telugu Propose Day wishes by stage; distinct from live quotes-in-telugu and love-proposal-in-telugu.','Telugu romantic address'),
 ('A','propose-day-wishes-malayalam','ml','propose day wishes malayalam','Malayalam Propose Day wishes; distinct from live quotes-in-malayalam.','Malayalam romantic expression'),
 ('A','propose-day-wishes-kannada','kn','propose day wishes kannada','Kannada Propose Day wishes in Kannada script (Kittel-checked); distinct from live quotes-in-kannada / love-proposal-lines-in-kannada.','Kannada terms of endearment'),
 ('A','propose-day-wishes-gujarati','gu','propose day wishes gujarati','Gujarati Propose Day wishes; distinct from live quotes-in-gujarati.','Gujarati romantic expression'),
 ('B','propose-day-wishes-punjabi','pa','propose day wishes in punjabi','Punjabi Propose Day wishes (Gurmukhi + Roman + gloss); distinct from live quotes-in-punjabi / shayari-punjabi.','Punjabi terms of endearment'),
 ('B','propose-day-quotes-nepali','ne','propose day quotes nepali','Nepali Propose Day quotes; distinct from live propose-day-wishes-nepali-text.','Nepali romantic expression'),
 ('B','propose-day-quotes-odia','or','propose day quotes odia','Odia Propose Day quotes; distinct from live propose-day-wishes-in-odia.','Odia romantic expression'),
 ('B','propose-day-quotes-assamese','as','propose day quotes assamese','Assamese Propose Day quotes (verify every word); distinct from live wishes-in-assamese and proposal-lines-assamese.','Assamese romantic expression'),
 ('B','propose-day-quotes-urdu','ur','propose day quotes in urdu','Urdu Propose Day quotes in Nastaliq + Roman + gloss; distinct from live wishes-in-urdu, shayari-urdu, proposal-lines-urdu.','Urdu romantic prose and address'),
 ('C','propose-day-shayari-gujarati','gu','propose day wishes gujarati shayari','Gujarati Propose Day shayari/muktak; PD Gujarati poets only if fetched.','Gujarati poetry'),
 ('C','propose-day-shayari-odia','or','happy propose day odia shayari','Odia Propose Day shayari-style lines.','Odia romantic poetry'),
 ('C','propose-day-shayari-nepali','ne','propose day nepali shayari','Nepali Propose Day muktak/shayari.','Nepali muktak'),
 ('C','propose-day-tamil-kavithai','ta','propose day tamil kavithai','Tamil kavithai for Propose Day: what a kavithai is, original short kavithai, PD classical lines (Kuruntokai/Thirukkural translations) only if fetched.','Tamil Sangam love poetry (akam)'),
 ('C','propose-day-ukhane-marathi','mr','propose day ukhane','Marathi ukhane (name-taking couplets) adapted for Propose Day: what ukhane are (wedding custom), original ones, respectful use.','Marathi ukhane wedding custom'),
 ('D','propose-day-meaning-tamil','ta','propose day meaning in tamil','What Propose Day means and how to say it in Tamil; distinct from live meaning-in-hindi.','loanwords and festival naming in Tamil'),
 ('D','propose-day-meaning-telugu','te','propose day meaning in telugu','Propose Day meaning in Telugu.','loanwords in Telugu'),
 ('D','propose-day-meaning-bengali','bn','happy propose day bengali meaning','Propose Day meaning in Bengali.','English loanwords in Bengali'),
 ('D','propose-day-meaning-urdu','ur','happy propose day meaning in urdu','Propose Day meaning in Urdu (Nastaliq + Roman).','Urdu romantic vocabulary'),
 ('D','propose-day-meaning-kannada','kn','happy propose day kannada meaning','Propose Day meaning in Kannada.','loanwords in Kannada'),
 ('E','propose-day-meaning-odia','or','propose day odia meaning','Propose Day meaning in Odia.','loanwords in Odia'),
 ('E','propose-day-meaning-nepali','ne','propose day nepali meaning','Propose Day meaning in Nepali, and how Valentine Week is observed in Nepal (sourced or labelled).','Valentine observance in Nepal'),
 ('E','proposal-lines-tamil','ta','proposal lines tamil','Tamil proposal lines (asking someone out / to marry), by situation; distinct from propose-day-wishes-tamil sibling.','Tamil romantic address'),
 ('E','proposal-lines-telugu','te','proposal lines telugu','Telugu proposal lines by situation; distinct from live love-proposal-in-telugu.','Telugu romantic address'),
 ('E','proposal-lines-malayalam','ml','proposal lines in malayalam','Malayalam proposal lines by situation.','Malayalam romantic address'),
 ('F','proposal-lines-punjabi','pa','proposal lines in punjabi','Punjabi proposal lines by situation.','Punjabi courtship expression'),
 ('F','proposal-lines-gujarati','gu','propose lines gujarati','Gujarati proposal lines by situation.','Gujarati courtship expression'),
 ('F','proposal-lines-nepali','ne','propose lines in nepali','Nepali proposal lines by situation.','Nepali courtship expression'),
 ('F','how-to-propose-girl-kannada','kn','how to propose a girl in kannada','How to propose in Kannada: what to say, step by step, consent, with Kannada lines; distinct from live love-proposal-lines-in-kannada.','relationship initiation'),
 ('F','how-to-propose-love-tamil','ta','how to propose love in tamil','How to propose in Tamil: steps, phrasing, consent; distinct from proposal-lines-tamil sibling.','relationship initiation'),
 ('G','how-to-propose-girl-bengali','bn','propose girl bangla','How to propose in Bangla: steps, phrasing, consent; distinct from live proposal-lines-bengali.','relationship initiation'),
 ('G','how-to-propose-girl-urdu','ur','propose girl in urdu','How to propose in Urdu: steps, adab-aware phrasing, consent.','courtship etiquette'),
 ('G','propose-letter-bangla','bn','propose letter bangla','How to write a proposal letter in Bangla: structure, worked original example.','expressive writing in relationships'),
 ('G','propose-letter-marathi','mr','propose letter marathi','How to write a proposal letter in Marathi with a worked original example.','love letters'),
 ('G','propose-day-images-bengali','bn','propose day images in bengali','Bengali Propose Day images: Bengali lines to overlay, fonts that render, licences.','Bengali script typography on images'),
 ('H','propose-day-message-bengali','bn','propose day message in bengali','Bengali Propose Day messages by recipient; distinct from live quotes-in-bengali / shayari-bengali.','Bengali terms of endearment'),
 ('H','propose-day-caption-marathi','mr','happy propose day caption in marathi','Marathi Propose Day captions, counted, character counts.','social media captions in Marathi'),
 ('H','propose-day-shayari-marathi-girlfriend','mr','propose day shayari marathi for girlfriend','Marathi Propose Day shayari for a girlfriend; distinct from live shayari-marathi.','Marathi romantic poetry'),
 ('H','propose-day-shayari-husband-marathi','mr','happy propose day husband shayari marathi','Marathi Propose Day shayari for a husband; distinct from live quotes-husband-marathi.','spousal appreciation in Marathi'),
 ('H','propose-day-wishes-wife-bangla','bn','propose day wishes for wife bangla','Bangla Propose Day wishes for a wife.','spousal affection'),
 ('I','propose-day-quotes-tamil-girlfriend','ta','propose day quotes tamil for girlfriend','Tamil Propose Day quotes for a girlfriend by stage.','Tamil terms of endearment'),
 ('I','propose-day-quotes-love-telugu','te','propose day quotes for love in telugu','Telugu Propose Day love quotes; distinct from wishes-telugu sibling.','Telugu romantic expression'),
 ('I','propose-day-quotes-love-kannada','kn','propose day love quotes in kannada','Kannada Propose Day love quotes; distinct from wishes-kannada sibling.','Kannada romantic expression'),
 ('I','propose-day-wishes-marathi-girlfriend','mr','propose day wishes marathi for girlfriend','Marathi Propose Day wishes for a girlfriend; distinct from live wishes-in-marathi.','Marathi terms of endearment'),
 ('I','propose-day-pick-up-lines-hindi','hi','propose day pick up lines in hindi','Clean, playful Hindi pick-up lines for Propose Day, with when they backfire and a consent line.','humour in romantic initiation'),
 ('J','propose-day-shayari-english-husband','en','propose day shayari in english for husband','English-language shayari-style couplets for a husband.','spousal appreciation'),
 ('J','propose-day-shayari-english-wife','en','propose day shayari for wife in english','English couplets for a wife; distinct from husband sibling.','appreciation in marriage'),
 ('J','propose-day-shayari-english-girlfriend','en','propose day shayari in english for girlfriend','English couplets for a girlfriend; distinct from live shayari-english.','romantic poetry in English'),
 ('J','propose-day-funny-shayari','hi','propose day funny shayari','Funny Propose Day shayari (Devanagari + Roman), clean humour.','humour in relationships'),
 ('J','propose-day-sad-shayari','hi','happy propose day sad shayari','Sad Propose Day shayari (one-sided, rejected, far away) with a gentle help-line note from an official source.','unrequited love'),
]
B4 = [  # images, formats and creative
 ('A','happy-propose-day-my-love-images','en','happy propose day my love images','Images for "my love": make vs pick, original overlay lines, licences.','romantic image sharing'),
 ('A','propose-day-couple-images','en','happy propose day couple images','Couple images for Propose Day: shoot your own (privacy, consent to post), illustrated styles, captions.','couple display on social media'),
 ('A','propose-day-pic-girl-to-boy','en','propose day pic girl to boy','Pics a girl can send a boy on Propose Day: ideas, overlay lines, women initiating.','women initiating relationships'),
 ('A','propose-day-cartoon-images','en','happy propose day cartoon images','Cartoon/illustrated Propose Day images: make your own, tools and licences, avoid copyrighted characters.','illustrated couple imagery'),
 ('A','propose-day-rose-images','en','happy propose day rose images','Rose + Propose Day images (Rose Day 7 Feb runs into Propose Day 8 Feb), photo ideas, lines.','flowers as romantic signals'),
 ('B','propose-day-good-morning-images','en','propose day good morning images','Good-morning Propose Day images, send-time table by time zone (zoneinfo), lines.','morning messages'),
 ('B','propose-day-gif','en','happy propose day gif','Propose Day GIFs: make your own, file size limits on WhatsApp/Instagram (verified), licences.','animated GIFs in messaging'),
 ('B','propose-day-dp','en','happy propose day dp','Propose Day DP (profile picture) ideas, crop sizes verified, privacy of couple DPs.','profile pictures and relationship display'),
 ('B','propose-day-wallpaper','en','happy propose day wallpaper','Propose Day phone wallpapers: sizes, making one, lock-screen privacy.','phone personalisation'),
 ('B','propose-day-poster','en','happy propose day poster','Propose Day poster for a college/office/event or a partner: layout, sizes, printing.','visual design for events'),
 ('C','propose-day-stickers','en','propose day stickers free download','Propose Day stickers: making WhatsApp stickers (official spec verified), licences.','sticker use in messaging'),
 ('C','propose-day-radha-krishna-images','hi','propose day radha krishna images','Radha-Krishna imagery for Propose Day: devotional vs romantic use, public-domain museum paintings only.','Radha-Krishna in Indian art'),
 ('C','propose-day-ai-prompt','en','propose day ai prompt','AI image prompts for Propose Day that stay family-safe; tools\' content rules, consent for real photos.','AI image generation ethics'),
 ('C','propose-day-ai-images','en','happy propose day ai images','Using AI-generated Propose Day images: disclosure, watermark, likeness consent; distinct from prompt sibling.','authenticity of AI images'),
 ('C','propose-day-drawing-easy','en','propose day drawing easy','Easy Propose Day drawings step by step (ring box, rose, heart), materials, time.','handmade gifts and effort'),
 ('D','propose-day-video-status','en','propose day video status','Propose Day video status: length limits (verified), making one, music copyright caution.','short video sharing'),
 ('D','propose-day-reels-ideas','en','propose day reels','Propose Day Reels ideas: formats, length, music rules, couple privacy.','couple content on social media'),
 ('D','propose-day-capcut-template','en','propose day template capcut','Propose Day video templates (CapCut and alternatives): how they work, privacy of uploads, licences.','template-based video editing'),
 ('D','propose-day-song','en','happy propose day song','Songs for Propose Day: how to choose, play-it-yourself, no lyrics printed (copyright), describe songs only.','music and romantic memory'),
 ('D','propose-day-status','en','happy propose day status','Propose Day status lines in English (text status), counted; distinct from video-status sibling.','status updates'),
 ('E','propose-day-letter-girlfriend','en','propose day letter for girlfriend','A Propose Day letter for a girlfriend: structure, worked original example.','expressive writing in relationships'),
 ('E','propose-day-letter-boyfriend','en','propose day letter for boyfriend','A Propose Day letter for a boyfriend; distinct from girlfriend sibling.','love letters'),
 ('E','propose-day-notes-instagram','en','propose day notes for instagram','Instagram Notes for Propose Day: character limit (verified), who sees them, lines.','ephemeral social posts'),
 ('E','propose-day-thank-you-message','en','propose day thank you message','Thank-you messages after a Propose Day yes (or a kind no), by situation.','gratitude in relationships'),
 ('E','propose-day-good-night-messages','en','propose day good night messages','Good-night Propose Day messages, end-of-day etiquette.','bedtime communication'),
 ('F','happy-propose-day-my-love-messages','en','happy propose day my love messages','Messages addressed to "my love", by stage.','terms of endearment'),
 ('F','propose-day-wishes-girl-to-boy','en','happy propose day girl to boy','Propose Day wishes from a girl to a boy; distinct from live can-a-girl-propose-to-her-boyfriend.','women initiating relationships'),
 ('F','propose-day-funny-quotes','en','propose day funny quotes','Funny Propose Day quotes, clean humour; distinct from live jokes-in-hindi.','humour in relationships'),
 ('F','propose-day-pick-up-lines','en','propose day pick up lines','Clean English pick-up lines for Propose Day, when they work, consent line; distinct from Hindi sibling.','pick-up line effectiveness'),
 ('F','propose-day-filmy-dialogues','en','propose day dialogue','Filmy Propose Day dialogue: describe famous film proposal scenes without quoting them (copyright), write your own in that style.','film and romantic scripts'),
 ('G','propose-day-aesthetic-quotes','en','propose day aesthetic quotes','Aesthetic Propose Day quotes (soft, minimal), counted.','aesthetic social media'),
 ('G','propose-day-sad-quotes','en','propose day sad quotes','Sad Propose Day quotes, help-line note; distinct from Hindi sad-shayari sibling.','loneliness on romantic days'),
 ('G','propose-day-wishes-sister','en','happy propose day sister','Propose Day wishes for a sister (sibling teasing / support while she proposes or is proposed to); pages built for couples.','sibling relationships'),
 ('G','propose-day-wishes-partner','en','propose day wishes for partner','Gender-neutral Propose Day wishes for a partner.','inclusive romantic language'),
 ('G','propose-day-will-you-marry-me-messages','en','happy propose day will you marry me','"Will you marry me" messages for Propose Day, when to ask in person instead, consent.','marriage proposals'),
 ('H','propose-day-cake-design','en','propose day cake design','Propose Day cake designs, ordering lead times, home bake ideas, food-safety note.','food gifts'),
 ('H','propose-day-nail-art','en','propose day nail art','Propose Day nail art ideas, home how-to, salon cost estimates.','self-presentation'),
 ('H','propose-day-outfit-ideas','en','propose day outfit','What to wear on Propose Day by setting and weather (8 Feb in Indian cities).','clothing and first impressions'),
 ('H','propose-day-card-ideas','en','propose day card ideas','Handmade Propose Day card ideas, materials, time; distinct from live gift-ideas-handmade.','handmade gifts'),
 ('H','propose-day-journal-ideas','en','propose day journal ideas','Propose Day journal/scrapbook spreads, prompts.','expressive writing'),
 ('I','propose-day-celebration-ideas','en','how celebrate propose day','How to celebrate Propose Day by relationship stage and budget; distinct from live ideas-girlfriend/boyfriend.','relationship rituals'),
 ('I','propose-day-last-minute-gift','en','propose day gift zepto','Last-minute Propose Day gifts via quick delivery apps: what is realistic, delivery caveats, no retailer links.','last-minute gift giving'),
 ('I','propose-day-jewellery-gift','en','propose day jewellery','Jewellery for Propose Day: rings vs pendants, BIS hallmark (verified), budgets EST.','symbolic gifts and commitment'),
 ('I','propose-day-hashtags','en','propose day hashtags','Propose Day hashtags: which help, limits (verified), privacy.','hashtag use'),
 ('I','propose-day-for-friendship','en','propose day for friendship','Using Propose Day to propose friendship (not romance), lines, clarity.','friendship formation'),
 ('J','national-proposal-day-2027','en','national proposal day 2027','US National Proposal Day (verify date, 20 March) vs Propose Day 8 Feb 2027: what each is.','marriage proposal customs'),
 ('J','propose-day-uk','en','propose day uk','Propose Day for the UK diaspora: timing (GMT), what UK partners may not know about Valentine Week.','diaspora festival practice'),
 ('J','propose-day-sms','en','propose day wishes sms','Short SMS-length Propose Day wishes (under 160 characters, counted, GSM vs Unicode).','text message length'),
 ('J','propose-day-ecard','en','propose day ecard','Propose Day e-cards: types, privacy, what to write; distinct from live greeting-card-online-free.','digital greetings'),
 ('J','propose-day-images-wife','en','propose day images for wife','Propose Day images for a wife; distinct from live images-husband.','spousal appreciation'),
]
B5 = [  # proposal ideas and how-to
 ('A','proposal-ideas-mumbai','en','proposal ideas in mumbai','Proposal ideas in Mumbai: real public places verified (rules, timings), at-home options, consent.','place attachment and memory'),
 ('A','proposal-ideas-delhi','en','proposal ideas in delhi','Proposal ideas in Delhi: verified places, rules, at-home options.','place attachment'),
 ('A','proposal-ideas-goa','en','proposal ideas in goa','Proposal ideas in Goa: beaches (verified rules), sunset timing for 8 Feb, safety.','sunset and awe'),
 ('A','proposal-ideas-dubai','en','proposal ideas dubai','Proposal ideas in Dubai for Indian diaspora: public-conduct rules (official), verified places.','public affection norms'),
 ('A','proposal-ideas-new-york','en','proposal ideas new york','Proposal ideas in New York: verified public places, permits, winter weather.','urban public spaces'),
 ('B','proposal-ideas-london','en','proposal ideas london','Proposal ideas in London: verified places, rules.','urban public spaces'),
 ('B','proposal-ideas-toronto','en','proposal ideas toronto','Proposal ideas in Toronto: winter-aware, verified places.','seasonal effects on outings'),
 ('B','proposal-ideas-sydney','en','proposal ideas sydney','Proposal ideas in Sydney (summer in Feb), verified places.','outdoor settings'),
 ('B','proposal-ideas-paris','en','proposal ideas paris','Proposal ideas in Paris beyond the Eiffel cliché, verified rules.','tourism and romance'),
 ('B','proposal-ideas-hawaii','en','proposal ideas hawaii','Proposal ideas in Hawaii: verified places, ocean safety.','nature and awe'),
 ('C','proposal-ideas-winter','en','proposal ideas winter','Winter proposal ideas (Feb is winter in north India / US / UK), cold-weather planning.','seasonal effects'),
 ('C','proposal-ideas-vacation','en','proposal ideas on vacation','Proposing on a trip: ring in luggage/customs (verified), timing, travel insurance caveat.','travel and relationships'),
 ('C','proposal-ideas-private','en','proposal ideas private','Private proposal ideas for people who hate an audience.','introversion and public attention'),
 ('C','quick-proposal-ideas','en','quick proposal ideas','Proposal ideas you can set up in under an hour, with time per idea.','planning and effort perception'),
 ('C','proposal-ideas-places','en','proposal ideas places','Types of proposal places compared (home, park, rooftop, restaurant, temple town, beach) with pros and cons.','place attachment'),
 ('D','how-to-propose-a-boy','en','how to propose a boy','How a girl (or anyone) can propose to a boy: steps, words, consent; distinct from live can-a-girl-propose-to-her-boyfriend.','women initiating relationships'),
 ('D','how-to-propose-a-boy-on-chat','en','how to propose a boy on chat','Proposing to a boy over chat: message flow, timing, privacy.','text-based courtship'),
 ('D','how-to-propose-with-ring','en','how to propose girl with ring','Proposing with a ring: ring size discreetly, hallmark (BIS verified), how to hold and present.','engagement ring customs'),
 ('D','how-to-propose-with-promise-ring','en','how to propose with a promise ring','What a promise ring is (vs engagement ring), how to give one, what to say.','commitment signalling'),
 ('D','how-to-propose-for-engagement','en','how to propose for engagement','Proposing for engagement in an Indian family context: talk to each other first, then families.','arranged and love marriage in India'),
 ('E','how-to-ask-a-girl-on-a-date','en','how to propose girl for date','Asking someone on a first date (not a relationship): words, timing, accepting no.','dating initiation'),
 ('E','friendship-proposal-to-a-girl','en','propose girl for friendship','How to ask someone to be friends without it reading as romance.','friendship formation'),
 ('E','marriage-proposal-best-lines','en','marriage proposal best lines','Marriage proposal lines (original), by couple type; distinct from live famous-proposal-lines.','marriage proposals'),
 ('E','how-to-propose-boyfriend-for-marriage','en','how to propose boyfriend for marriage','A woman proposing marriage to her boyfriend: what to say, family context.','women proposing marriage'),
 ('E','love-proposal-for-husband','en','love proposal for husband','Re-proposing to your husband (vow renewal style): ideas and words.','marital renewal rituals'),
 ('F','how-to-propose-over-phone-call','en','how to propose on call','Proposing over a phone/video call: script, timing, what to do if they go quiet.','mediated communication'),
 ('F','how-to-propose-in-a-letter','en','how to propose through letter','Proposing by handwritten letter: structure, delivery, waiting for the reply.','handwritten communication'),
 ('F','proposal-ideas-restaurant','en','proposal ideas at restaurant','Restaurant proposals: talking to staff, timing, avoiding the ring-in-food mistake (choking — sourced).','dining rituals'),
 ('F','how-to-propose-on-instagram','en','how to propose on instagram','Proposing via Instagram DM or post: privacy, public pressure, screenshots.','social media and relationships'),
 ('F','how-to-propose-in-college','en','how to propose a girl in college','Proposing to a classmate in college (adults): campus rules, consent, rejection without drama.','college romance'),
 ('G','how-to-propose-a-colleague','en','how to propose a colleague','Romance at work: company policy, POSH Act basics (verified), when not to.','workplace romance'),
 ('G','how-to-propose-after-long-friendship','en','how to propose best friend after years','Turning a long friendship into a relationship: risk, words, protecting the friendship.','friends-to-lovers transitions'),
 ('G','how-to-propose-with-a-song','en','how to propose with a song','Proposing with a song you sing or play: choosing, rehearsing, no lyrics printed.','music and memory'),
 ('G','how-to-propose-with-photo-album','en','how to propose with photo album','A photo-album / memory-book proposal: building it, printing time and cost EST.','autobiographical memory'),
 ('G','public-proposal-ideas','en','public proposal ideas','Public proposals: when they work, the pressure problem, how to check first.','public proposals and pressure'),
 ('H','proposal-ideas-budget','en','proposal ideas on a budget','Proposal ideas by budget band (EST ₹), what matters more than spend.','spending and relationship quality'),
 ('H','proposal-ideas-rooftop','en','proposal ideas rooftop','Rooftop proposal set-up: safety (railings, fire), permission, lights.','evening settings'),
 ('H','proposal-ideas-in-car','en','proposal ideas in car','Car proposal ideas (parked only), decor, safety.','private spaces'),
 ('H','proposal-ideas-park','en','proposal ideas in park','Park proposals: public park rules (verified), timing, crowd.','green spaces'),
 ('H','proposal-ideas-cafe','en','proposal ideas at cafe','Cafe proposals: low-key setup, talking to the cafe, timing.','casual settings'),
 ('I','proposal-ideas-with-photos','en','proposal ideas with photos','Photo-based proposals: photo wall, slideshow, projected photos.','shared memories'),
 ('I','proposal-ideas-with-candles','en','proposal ideas with candles','Candle proposals: layouts, LED vs real, fire safety (official source).','ambience and fire safety'),
 ('I','proposal-ideas-with-balloons','en','proposal ideas with balloons','Balloon proposals: setups, helium/latex safety (sourced), clean-up.','decor and waste'),
 ('I','proposal-ideas-with-dog','en','proposal ideas with dog','Proposing with your dog: tags, training, pet safety.','pets in relationships'),
 ('I','proposal-ideas-sunset','en','proposal ideas at sunset','Sunset proposals: compute 8 Feb 2027 sunset for Indian cities (script), golden-hour photos.','awe and natural light'),
 ('J','proposal-ideas-introverts','en','proposal ideas for introverts','Proposal ideas for introverts (proposer or partner).','introversion'),
 ('J','proposal-ideas-second-marriage','en','proposal ideas second marriage','Proposing a second marriage: children, families, tone.','remarriage and stepfamilies'),
 ('J','proposal-ideas-older-couples','en','proposal ideas for older couples','Proposal ideas for couples over 40/50.','later-life romance'),
 ('J','proposal-ideas-arranged-marriage','en','how to propose fiance in arranged marriage','Proposing to your fiance(e) after an arranged match: building romance after yes from families.','arranged marriage and love'),
 ('J','how-to-tell-parents-about-marriage','en','how to propose for marriage to parents','How to tell your parents you want to marry your partner: timing, words, inter-caste/inter-faith sensitivity.','parental approval of partners'),
]

BATCHES = [('2026-12-22-propose-b3', B3, 'Batch 3 (50 blogs) — languages and regional'),
           ('2026-12-22-propose-b4', B4, 'Batch 4 (50 blogs) — images, formats and creative'),
           ('2026-12-22-propose-b5', B5, 'Batch 5 (50 blogs) — proposal ideas and how-to')]

def disk():
    out = {}
    for f in glob.glob(R + '*/blogs/*.json'):
        b = f.split('/')[2]
        if b.startswith('2026-12-22-propose'): continue
        out.setdefault(os.path.basename(f)[:-5], b)
    return out
DISK = disk()
STOP = {'day','happy','for','the','a','in','of','and','on','to','with','2027','my','your','par','de','ka','ke','quotes','wishes','images','messages','message','propose','proposal','how','lines'}
def toks(s): return set(t for t in s.replace('-', ' ').split() if t not in STOP)
EXIST = sorted(s for s in set(DISK) | LIVE if 'propos' in s)
def analogs(slug):
    t = toks(slug); best = []
    for s in EXIST:
        o = len(t & toks(s))
        if o: best.append((o, -len(toks(s) ^ t), s))
    best.sort(reverse=True)
    return [f'{DISK[s]}/{s}' if s in DISK else f'LIVE https://subhsandesh.in/blog/{s}' for _, _, s in best[:3]]

allrows = [r for _, rows, _ in BATCHES for r in rows]
slugs = [r[1] for r in allrows]
assert len(slugs) == 150 and len(set(slugs)) == 150, (len(slugs), len(set(slugs)), [s for s in slugs if slugs.count(s) > 1])
clash = [s for s in slugs if s in DISK or s in LIVE]
assert not clash, clash

TPL = open(HERE + 'brief-template.md').read()
DT = json.load(open(HERE + 'day-blocks.json'))['propose']
IDS = [b[0] for b in BATCHES]
for ID, ROWS, nb in BATCHES:
    assert len(ROWS) == 50 and all(sum(1 for r in ROWS if r[0] == w) == 5 for w in 'ABCDEFGHIJ'), ID
    D = R + ID + '/'
    os.makedirs(D + 'blogs', exist_ok=True); os.makedirs(D + 'research', exist_ok=True)
    rows = []
    for i, (w, slug, lang, kw, angle, ph) in enumerate(ROWS, 1):
        rows.append(dict(n=i, writer=w, keyword=kw, anchorKeyword=kw, slug=slug, angle=angle, phenomenon=ph, language=lang,
                         templateUrls=T, priorOverlap=analogs(slug), keywordSource='google-autocomplete-harvest'))
    for r in rows:
        r['siblings'] = sorted(f'{ID}/{o["slug"]}' for o in rows if o['slug'] != r['slug'] and
                               (o['writer'] == r['writer'] or len(toks(o['slug']) & toks(r['slug'])) >= 2))
    json.dump({'batchId': ID, 'source': 'Propose autocomplete harvests (see build-plan.py header)', 'rows': rows},
              open(D + 'PLAN.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({'kind': 'blog-automation/batch', 'id': ID, 'name': f'Propose Day 2027 — {nb}', 'branch': BRANCH,
               'createdAt': '2026-12-22', 'keywords': [r['keyword'] for r in rows], 'blogs': [r['slug'] for r in rows]},
              open(D + 'batch.json', 'w'), ensure_ascii=False, indent=1)
    open(D + 'existing-propose-slugs.txt', 'w').write('\n'.join(f'{s}\t{DISK.get(s, "LIVE only")}' for s in EXIST) + '\n')
    sis = ', '.join(i for i in IDS if i != ID)
    b = TPL.replace('{LIVEBLOCK}', DT['live']).replace('{CALLINKS}', DT['cal'])
    b = b.replace('{ID}', ID).replace('{SISTER}', sis).replace('{NAME}', nb).replace('{DAY}', 'Propose Day').replace('{DAYLOWER}', 'propose')
    open(D + 'BRIEF.md', 'w').write(b)
    for f in ['capcheck.mjs', 'jcheck.mjs', 'findpapers.mjs', 'ngram.mjs', 'WRITER.md', 'REMEDIATE.md', 'template-spec.md']:
        s = open(PROPOSE + f).read().replace('2026-12-20-propose-b1', ID).replace('762065467229', '070112879862')
        if f == 'REMEDIATE.md':
            s = s.replace('## Batch-specific remediation items', '## Batch-specific remediation items\n\n- ' + DT['rem'][2] + '\n', 1)
        open(D + f, 'w').write(s)
    cfg = json.load(open(PROPOSE + 'verify.config.json'))
    cfg['mandatoryLinks'] = ['/happy-propose-day', '/happy-propose-day-premium', '/happy-propose-day-ultra']
    cfg['_why'] = f'Propose Day ({ID}, 2026-12-22): owner rule — every post links all three Propose Day tiers exactly once.'
    json.dump(cfg, open(D + 'verify.config.json', 'w'), ensure_ascii=False, indent=2)
    print(ID, len(rows), 'existing', len(EXIST))
