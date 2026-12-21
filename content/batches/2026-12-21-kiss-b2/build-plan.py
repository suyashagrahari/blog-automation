# Builds PLAN.json + batch.json + BRIEF.md (+ scaffold copies) for 2026-12-21-kiss-b2, 2026-12-21-rose-b3, 2026-12-21-teddy-b3.
# Rows selected 2026-12-21 from content/keywords/2026-10-21-valentine-week/batches/PLAN.json (kiss/rose/teddy B1..B5):
# new-page rows with no live or on-disk post on the same sub-intent (2,974 live Strapi slugs fetched 2026-12-20 + all
# content/batches/*/blogs). See ORCH-NOTES.md. Run from the repo root: python3 content/batches/2026-12-21-kiss-b2/build-plan.py
import json, glob, os, re, shutil
R = 'content/batches/'
SRC = json.load(open('content/keywords/2026-10-21-valentine-week/batches/PLAN.json'))
LIVE = set(json.load(open('/private/tmp/claude-501/s/762065467229/scratchpad/live-slugs-1220.json')))
BRANCH = 'batch/2026-12-21-kiss-rose-teddy'
PROPOSE = R + '2026-12-20-propose-b1/'

# rank: (writer, slug, lang, angle, phenomenon)
KISS = {
 38:('A','how-many-types-of-kisses','en','Answer the count question honestly: there is no official number; show how lists of 10 / 20 / 30 are built, and give one counted, named, family-safe list grouped by where and why (affection, greeting, parent-child, romantic).','kissing across cultures (prevalence of romantic kissing)'),
 113:('A','types-of-kisses-pictures','en','Illustrated guide: each type described as a picture you could draw or photograph (cheek, forehead, hand, Eskimo/nose, butterfly, air kiss) - non-graphic - with what each picture says; how to make your own picture set.','nonverbal affection and touch signals'),
 197:('A','types-of-kisses-meaning','en','What each kiss is said to mean, separated into what research supports (forehead = care/protection perception etc.) vs popular belief; label every meaning by source.','meaning of affectionate touch'),
 180:('A','types-of-kisses-hindi','hi','Types of kisses named in Hindi (Devanagari + Roman + gloss) - maathe ka chumban, gaal, haath - non-graphic, with Kiss Day family-safe framing.','affection vocabulary in Hindi'),
 213:('A','types-of-kisses-tier-list','en','A playful tier list (S to C) of family-safe kisses for Kiss Day with a stated scoring rule (warmth, effort, how public it is); readers rank their own.','romantic affection preferences'),
 196:('B','types-of-kisses-bible','en','Kisses in the Bible: greeting, betrayal (Judas), reconciliation (Esau/Jacob), the "holy kiss" (Romans 16:16) - quote only a public-domain translation (KJV) fetched, chapter and verse checked.','the kiss as greeting in antiquity'),
 209:('B','types-of-kisses-writing','en','Kisses in writing: x, xx, xo, :*, 😘 vs 💋 - what each signals, where x comes from (sourced or labelled), how many x is too many, by relationship.','emoji and text signals of affection'),
 216:('B','types-of-kisses-wedding','en','Kisses in a wedding: the ceremony kiss and where it is (and is not) part of Indian / Christian / civil weddings, forehead kiss customs, photo moments; norms vary, no invented ritual.','wedding ritual and public affection'),
 230:('B','types-of-kisses-give-boyfriend','en','Family-safe kisses to give a boyfriend on Kiss Day, by situation (goodbye at the station, after a fight, long distance), with consent line.','affectionate touch and relationship satisfaction'),
 227:('B','types-of-kisses-girlfriend','en','Kisses a girlfriend may like, from what she has said not assumed: ask-first framing, a read-the-room table, family-safe.','partner preferences in affection'),
 198:('C','types-of-kisses-lips','en','Non-graphic explainer of lip-kiss types as named online (peck, slow, smile kiss), what makes a first lip kiss comfortable (consent, hygiene, cold-sore caution from NHS/WHO).','romantic kissing and mate assessment'),
 212:('C','types-of-kisses-how-to-do-them','en','How-to for family-safe kisses (forehead, cheek, hand, Eskimo, butterfly) in plain steps, with consent and hygiene notes; nothing graphic.','consent communication in intimacy'),
 208:('C','types-of-kisses-chocolate','en','Types of chocolate kisses: kiss-shaped chocolates (Hershey\'s Kisses flavours as a product fact only, no retailer links), making chocolate kisses at home, pairing Chocolate Day (9 Feb) with Kiss Day (13 Feb).','chocolate as a romantic gift'),
 107:('C','kiss-day-valentine-week','en','Where Kiss Day sits in Valentine Week 2027 (7th day, Sat 13 Feb), why it comes last before 14 Feb, how to pace the week; one line on the date, the rest on planning.','escalation of affection in courtship'),
 195:('C','happy-kiss-day-ka-reply-kya-de','hi','How to reply to "Happy Kiss Day" by who sent it (partner, crush, friend, colleague, family) incl. polite declines; original Hindi + Roman replies.','responding to unwanted romantic messages'),
 117:('D','kiss-day-images-girlfriend','en','Images for a girlfriend: what to make or pick (photo of you two, illustrated, text-on-image), with original lines to overlay and licence checks for stock images.','couple photo sharing on social media'),
 203:('D','happy-kiss-day-good-morning-images','en','Good-morning Kiss Day images: send-time by time zone (Python zoneinfo), morning lines, how to make one.','morning messages and relationship maintenance'),
 220:('D','kiss-day-good-night-images','en','Good-night Kiss Day images and lines (13 Feb night, eve of Valentine\'s Day), last-message-of-the-day etiquette.','bedtime communication in couples'),
 228:('D','happy-kiss-day-radha-krishna-images','hi','Radha-Krishna imagery for Kiss Day: devotional vs romantic use, respectful use of deity images, public-domain paintings (museum open access) only.','Radha-Krishna in Indian art and devotion'),
 200:('D','kiss-day-ai-image-prompt','en','AI image prompts for Kiss Day that stay family-safe; tools\' own content rules (from their help pages), consent for using a real person\'s photo, deepfake caution.','AI image generation ethics and consent'),
 121:('E','kiss-day-wishes-link','en','Sending Kiss Day wishes as a link: what a wish link is, how it differs from an image, privacy (who can open it), how to send on WhatsApp/Instagram.','digital greeting and link sharing'),
 123:('E','kiss-day-card-ideas','en','Handmade Kiss Day card ideas (lipstick-print-free options, pop-up, envelope), materials and time per idea; what to write inside.','handmade gifts and effort'),
 124:('E','kiss-day-greeting-card','en','Kiss Day greeting card: printable vs digital vs handmade, size/paper, what to write, posting deadlines (India Post) if mailing.','greeting cards and relationship rituals'),
 219:('E','kiss-day-ai-photo-editing','en','AI photo editing for Kiss Day couple photos: what tools do (background, lighting, stickers), privacy and consent for the other person\'s photo, keeping it real.','photo editing and authenticity in couple photos'),
 249:('E','kiss-day-wish-kaise-kare','hi','How to wish Kiss Day (Hindi-led): by relationship, timing, medium, words; original lines; consent and family-safe framing.','expressing affection verbally'),
 153:('F','kiss-day-quotes-crush','en','Kiss Day lines for a crush that do not pressure: friendly-flirty, no-kiss-assumed lines, how to read a reply, school/teen safety note.','romantic interest signalling and rejection'),
 159:('F','kiss-day-quotes-him','en','Kiss Day quotes for him by stage (new, years in, married, far away), original only, with a note on what men report liking to receive.','men receiving affection'),
 160:('F','kiss-day-quotes-mother','en','Kiss Day lines for a mother (parent-child affection, cheek/forehead), no romance wording; say the templates are built for couples.','parent-child affection'),
 190:('F','kiss-day-quotes-baby-boy','en','Kiss Day lines for a baby son (from parents), with the infant-kissing health caution (cold sores/HSV-1 from NHS/WHO).','infant kissing and HSV-1 risk'),
 119:('F','kiss-day-wishes-long-distance-girlfriend','en','Long-distance Kiss Day wishes for a girlfriend sorted by time gap and medium (call, voice note, page), with a send-time table computed by zoneinfo; distinct from the LDR and LD-boyfriend posts.','long-distance relationship maintenance'),
 163:('G','kiss-day-sad-quotes','en','Sad Kiss Day quotes: after a breakup, far away, missing someone who died; original lines with a gentle note and help-line pointer from an official source.','loneliness on romantic holidays'),
 174:('G','kiss-day-one-line-quotes','en','One-line Kiss Day quotes, counted and sorted by length and mood, each under a stated character count for status/bio use.','brevity and memorability of messages'),
 99:('G','kiss-day-motivational-quotes','en','"Motivational" Kiss Day quotes: what searchers want (self-love, singles, keep-going lines), original lines; honest that the query is odd.','self-compassion'),
 101:('G','kiss-day-simple-quotes','en','Simple Kiss Day quotes in plain words for people who hate cheesy lines; sorted by relationship.','plain vs flowery language in romantic messages'),
 173:('G','kiss-day-shayari-boyfriend','hi','Kiss Day shayari for a boyfriend, Devanagari + Roman + gloss, by mood; distinct from live shayari pages.','romantic expression by women in Hindi poetry'),
 246:('H','kiss-day-shayari-2-line-hindi','hi','Only two-line Kiss Day shers, counted, grouped by mood; radif/qafiya explained simply.','the couplet (sher) as a form'),
 243:('H','kiss-day-sad-shayari-hindi','hi','Sad Kiss Day shayari (doori, judai, after a breakup), Devanagari + Roman + gloss, gentle help-line note.','viraha (separation) in Hindi-Urdu poetry'),
 128:('H','kiss-day-shayari-punjabi','pa','Kiss Day shayari in Gurmukhi + Roman + gloss; PD Punjabi poets only if fetched.','Punjabi romantic poetry'),
 158:('H','kiss-day-quotes-punjabi','pa','Short Punjabi Kiss Day quotes (one-liners, not shayari), Gurmukhi + Shahmukhi note + Roman + gloss; distinct from the shayari sibling.','Punjabi terms of endearment'),
 194:('H','kiss-day-nepali-shayari','ne','Nepali Kiss Day shayari/muktak in Devanagari + Roman + gloss; distinct from live kiss-day-wishes-nepali.','Nepali romantic poetry (muktak)'),
 125:('I','kiss-day-shayari-marathi','mr','Marathi Kiss Day charoli/shayari, Devanagari + Roman + gloss, Molesworth checks; distinct from live kiss-day-quotes-marathi.','Marathi poetic forms (charoli)'),
 134:('I','kiss-day-wishes-girlfriend-marathi','mr','Marathi Kiss Day wishes for a girlfriend by stage.','Marathi romantic address'),
 136:('I','kiss-day-quotes-wife-marathi','mr','Marathi Kiss Day quotes for a wife by what the year held.','spousal appreciation'),
 146:('I','kiss-day-captions-marathi','mr','Marathi Instagram captions for Kiss Day, counted, with character counts; couple-photo etiquette.','couple display on social media'),
 235:('I','kiss-day-wishes-girlfriend-kannada','kn','Kannada Kiss Day wishes for a girlfriend (Kannada script + Roman + gloss, Kittel-checked); distinct from live kiss-day-quotes-kannada.','Kannada romantic address'),
 127:('J','kiss-day-shayari-bengali','bn','Bengali Kiss Day couplets (Bengali script + Roman + gloss); Tagore only if PD text fetched; distinct from live quotes-bengali.','Bengali romantic poetry'),
 137:('J','kiss-day-wishes-girlfriend-bangla','bn','Bangla Kiss Day wishes for a girlfriend by stage.','Bengali terms of endearment'),
 141:('J','kiss-day-wishes-wife-bengali','bn','Bengali Kiss Day wishes for a wife (married years, new parents, far away).','spousal affection in marriage'),
 191:('J','happy-kiss-day-odia-shayari','or','Odia Kiss Day shayari-style lines (Odia script + Roman + gloss); distinct from live kiss-day-quotes-odia.','Odia romantic poetry'),
 183:('J','kiss-day-wishes-girlfriend-nepali','ne','Nepali Kiss Day wishes for a girlfriend (Devanagari + Roman + gloss); distinct from the Nepali shayari sibling and live kiss-day-wishes-nepali.','Nepali terms of endearment'),
}
ROSE = {
 107:('A','rose-day-captions-love-bengali','bn','Bengali Rose Day captions for a partner (Bengali script + Roman + gloss), counted, character counts.','Bengali romantic expression on social media'),
 148:('A','rose-day-captions-myself','en','Rose Day captions for yourself (self-love, buying your own roses), counted; distinct from singles.','self-compassion'),
 149:('A','rose-day-captions-bestie','en','Rose Day captions for a best friend (yellow rose for friendship, sourced or labelled), counted.','friendship maintenance'),
 153:('A','rose-day-captions-singles','en','Rose Day captions for singles: funny, proud, hopeful; counted.','singlehood and well-being'),
 119:('A','rose-day-captions-girlfriend','en','Rose Day captions for a girlfriend photo post, counted, with posting etiquette (ask before posting her photo); distinct from live captions-for-boyfriend.','couple display on social media'),
 146:('B','rose-day-captions-wife','en','Rose Day captions for a wife, by years married, counted.','spousal appreciation'),
 192:('B','rose-day-captions-husband','en','Rose Day captions for a husband, counted, distinct from wife sibling.','appreciation in marriage'),
 210:('B','rose-day-shayari-husband','hi','Rose Day shayari for a husband (Devanagari + Roman + gloss) by situation.','spousal appreciation in Hindi poetry'),
 232:('B','rose-day-emotional-quotes-husband','en','Emotional Rose Day quotes for a husband (far away, after hard year, new parents).','gratitude in marriage'),
 199:('B','rose-day-messages-fiance','en','Rose Day messages for a fiance(e): the engaged-not-married stage, wedding countdown, family.','engagement period'),
 116:('C','rose-day-emotional-quotes','en','Emotional Rose Day quotes by feeling (longing, gratitude, apology, first love), original.','emotional expression in romantic messages'),
 163:('C','rose-day-quotes-one-line','en','One-line Rose Day quotes counted and sorted by length, for status/bio.','brevity and memorability'),
 214:('C','rose-day-quotes-kids','en','Rose Day for kids: lines kids can write to parents/teachers/friends, school activity ideas, no romance.','children\'s friendship and gratitude'),
 227:('C','rose-day-wishes-copy-paste','en','Copy-paste Rose Day wishes: ready-to-paste lines with emoji that render everywhere (Unicode-checked), sorted by recipient.','emoji rendering and message sharing'),
 150:('C','rose-day-status-sad','en','Sad Rose Day status lines (breakup, alone, missing someone), gentle help-line note; distinct from live status pages.','loneliness on romantic holidays'),
 126:('D','rose-day-quotes-ex-girlfriend','en','Rose Day quotes for an ex-girlfriend: whether to send at all, closure vs reconnect lines, respect a no reply.','post-breakup contact'),
 224:('D','rose-day-wishes-ex-boyfriend','en','Rose Day wishes for an ex-boyfriend: friendly-closure vs reconnect, when not to send.','post-dissolution relationships'),
 175:('D','rose-day-proposal-quotes-girlfriend','en','Rose Day proposal quotes for a girlfriend (asking with a rose on 7 Feb), consent line.','relationship initiation'),
 189:('D','rose-day-proposal-quotes-boyfriend','en','Rose Day proposal quotes for a boyfriend (she asks), consent line; distinct from girlfriend sibling.','women initiating relationships'),
 216:('D','rose-day-messages-girl','en','Rose Day messages for a girl you know (classmate, friend, crush) that do not presume; no-pressure note.','friendship-to-romance transitions'),
 197:('E','rose-day-messages-her','en','Rose Day messages for her (partner) by situation; distinct from the girl sibling and live girlfriend quotes.','romantic expression'),
 208:('E','rose-day-letter-girlfriend','en','How to write a Rose Day letter to a girlfriend: structure, length, a worked original example, paper vs digital.','expressive writing in relationships'),
 191:('E','rose-day-gift-message','en','What to write on a rose gift card: by bouquet size/colour, character limits on florist cards, original lines.','gift messages'),
 233:('E','roses-boyfriend-birthday','en','Roses for a boyfriend\'s birthday: how many, which colour, how to give, alternatives; not Rose Day-specific.','men receiving flowers'),
 206:('E','book-and-rose-day-2027','en','Book and Rose Day = Sant Jordi (23 April, Catalonia) and its link to World Book Day - verify at official sources; how it differs from Rose Day 7 Feb 2027.','Sant Jordi tradition'),
 111:('F','rose-color-meaning-hindi','hi','Rose colour meanings explained in Hindi (Devanagari) with the caveat that colour meanings are Victorian/popular, not fixed.','floriography (language of flowers)'),
 130:('F','rose-color-meaning-tamil','ta','Rose colour meanings in Tamil (Tamil script + Roman + gloss), Tamil rose-name vocabulary checked.','floriography'),
 134:('F','rose-color-meaning-bengali','bn','Rose colour meanings in Bengali, script + Roman + gloss.','floriography in Bengali culture'),
 135:('F','rose-colour-meaning-marathi','mr','Rose colour meanings in Marathi, Devanagari + Roman + gloss.','floriography'),
 244:('F','rose-color-meaning-new-beginnings','en','Which rose colour is said to mean new beginnings (and the evidence: none is fixed), for new jobs, homes, babies, reconciliations.','colour symbolism'),
 245:('G','rose-color-meaning-funeral','en','Rose colours at funerals and memorials across traditions (Christian, Hindu, Muslim norms differ - source each), condolence card lines.','flowers in mourning rituals'),
 248:('G','rose-color-meaning-mom','en','Which rose colour for mum (pink, yellow, mixed), for birthday/Mother\'s Day/Rose Day, with lines.','gratitude to mothers'),
 236:('G','rose-day-pic-girlfriend-boyfriend-cartoon','en','Cartoon/illustrated couple pics for Rose Day: making your own (tools, licences), styles, original captions.','illustrated couple imagery'),
 240:('G','rose-day-girlfriend-boyfriend-hand-pic','en','Hand-holding-a-rose photo ideas (no faces, privacy), how to shoot on a phone, captions.','privacy and couple photos'),
 237:('G','rose-day-baby-photoshoot-ideas-home','en','Rose Day baby photoshoot at home: safety first (thorns, petals as choking hazard - sourced), setups, lighting.','infant photography safety'),
 156:('H','rose-day-shayari-hindi-2-line','hi','Two-line Rose Day shers in Hindi, counted, by mood.','the couplet (sher) as a form'),
 164:('H','rose-day-shayari-boyfriend-hindi','hi','Rose Day shayari for a boyfriend in Hindi by mood.','romantic expression by women in Hindi poetry'),
 178:('H','rose-day-emotional-quotes-hindi','hi','Emotional Rose Day quotes in Hindi (Devanagari + Roman + gloss), by feeling.','emotion words in Hindi'),
 217:('H','happy-rose-day-all-of-you-meaning-hindi','hi','What "Happy Rose Day to all of you" means in Hindi and how to say it naturally (group wishes for class/office/family groups).','group greetings'),
 109:('H','rose-day-wishes-boyfriend-hindi','hi','Rose Day wishes for a boyfriend in Hindi by stage.','Hindi terms of endearment'),
 120:('I','rose-day-quotes-tamil','ta','Tamil Rose Day quotes (Tamil script + Roman + gloss); Bharathiyar PD only if fetched.','Tamil romantic poetry'),
 165:('I','rose-day-quotes-malayalam','ml','Malayalam Rose Day quotes (script + Roman + gloss).','Malayalam romantic expression'),
 114:('I','rose-day-quotes-kannada','kn','Kannada Rose Day quotes (script + Roman + gloss, Kittel-checked); distinct from live wishes-for-boyfriend-in-kannada.','Kannada romantic address'),
 105:('I','rose-day-wishes-girlfriend-kannada','kn','Kannada Rose Day wishes for a girlfriend by stage.','Kannada terms of endearment'),
 137:('I','rose-day-wishes-boyfriend-tamil','ta','Tamil Rose Day wishes for a boyfriend; distinct from the Tamil quotes sibling.','Tamil terms of endearment'),
 159:('J','rose-day-quotes-gujarati','gu','Gujarati Rose Day quotes (script + Roman + gloss).','Gujarati romantic expression'),
 200:('J','rose-day-quotes-assamese','as','Assamese Rose Day quotes (script + Roman + gloss); verify every word.','Assamese romantic expression'),
 110:('J','rose-day-wishes-girlfriend-bangla','bn','Bangla Rose Day wishes for a girlfriend; distinct from the Bengali captions sibling.','Bengali terms of endearment'),
 112:('J','rose-day-wishes-boyfriend-marathi','mr','Marathi Rose Day wishes for a boyfriend.','Marathi romantic address'),
 172:('J','rose-day-shayari-english','en','Rose Day shayari in English (couplets in English and Roman Hindi), rhyme schemes shown.','transliteration and Roman-script Hindi online'),
}
TEDDY = {
 112:('A','teddy-bear-gift-box','en','Teddy bear gift box: what goes in one, DIY vs ready-made, sizes and costs (EST), BIS toy-safety note; distinct from live gift-package/basket.','gift packaging and perceived value'),
 119:('A','teddy-bear-gift-packing','en','How to pack a teddy for gifting and for courier (compression, box size, India Post/courier limits verified).','packaging and gift presentation'),
 157:('A','teddy-bear-gift-wrap','en','How to wrap a teddy bear (cellophane, fabric/furoshiki, paper cone), step-by-step, eco options.','gift wrapping effects on recipients'),
 201:('A','teddy-bear-gift-tags','en','Teddy gift tags: what to write, tag sizes and character counts, printable vs handwritten, original lines.','gift messages'),
 244:('A','teddy-bear-gift-hamper','en','Teddy hamper: build-your-own combinations by budget (EST), food-safety for edibles; distinct from live gift-basket.','gift bundling'),
 120:('B','teddy-bear-gift-kids','en','Teddy bears for kids: age-appropriate choice (under-3 small parts, BIS ISI mark - verified), washing, comfort-object research.','transitional objects in childhood'),
 106:('B','teddy-bear-gift-best-friend','en','Teddy for a best friend: platonic framing, which teddy, what to write.','friendship gifts'),
 166:('B','teddy-bear-gift-chocolate','en','Teddy + chocolate combos linking Chocolate Day (9 Feb) and Teddy Day (10 Feb), storage/heat, budget bands.','chocolate as a gift'),
 199:('B','teddy-bear-gift-big-size','en','Big teddy bears: sizes in feet/cm, real space and cleaning cost, delivery, when big is a bad idea.','gift size and recipient preference'),
 249:('B','teddy-bear-gift-light','en','Light-up/LED teddy bears: battery safety (button cells - sourced warning), kids, how they work.','button battery ingestion risk'),
 207:('C','teddy-bear-gift-quotes','en','Quotes to give with a teddy, by recipient, original.','gift messages'),
 215:('C','teddy-bear-gift-message-her','en','Teddy gift messages for her (partner), by stage; distinct from gift-quotes sibling.','romantic messages'),
 209:('C','teddy-bear-gift-captions','en','Captions for posting the teddy you got/gave, counted.','gift display on social media'),
 150:('C','teddy-bear-captions-instagram','en','Teddy bear Instagram captions (not Teddy Day-only), counted, character counts.','social media captions'),
 203:('C','teddy-bear-captions-girls','en','Teddy captions girls post about their teddies (self-posted), counted; distinct from live teddy-bear-gift-girls.','comfort objects in adulthood'),
 237:('D','teddy-bear-gift-valentines','en','Teddy as a Valentine\'s Day (14 Feb) gift vs Teddy Day (10 Feb): timing both, combos.','Valentine gift-giving'),
 245:('D','teddy-bear-gift-india','en','Buying a teddy in India: where (types of sellers, not named retailers), price bands EST, BIS ISI mark, delivery by city.','toy safety regulation'),
 152:('D','teddy-day-gift-photo','en','Photo ideas with a teddy gift (unboxing, flat lay), phone tips, privacy.','gift unboxing'),
 142:('D','teddy-day-card-messages','en','What to write in a Teddy Day card, by recipient, card size.','greeting card messages'),
 143:('D','teddy-bear-quotes-inspirational','en','Inspirational teddy bear quotes (comfort, resilience), original; PD only if fetched.','comfort objects and coping'),
 127:('E','teddy-day-images-love','en','Teddy Day images for your love: make vs pick, licences, original overlay lines.','romantic image sharing'),
 128:('E','teddy-day-images-wife','en','Teddy Day images for a wife.','spousal appreciation'),
 126:('E','teddy-day-images-husband','en','Teddy Day images for a husband; distinct from wife sibling.','appreciation in marriage'),
 129:('E','teddy-day-images-good-morning','en','Good-morning Teddy Day images, send-time table by time zone (zoneinfo).','morning messages'),
 140:('E','teddy-day-photo-editing-online','en','Online photo editing for Teddy Day pics: what to do, privacy of uploads.','photo editing and privacy'),
 175:('F','teddy-day-emotional-quotes','en','Emotional Teddy Day quotes by feeling.','emotional expression'),
 195:('F','teddy-day-quotes-daughter','en','Teddy Day lines for a daughter (parent-child), say templates are for couples.','parent-child affection'),
 200:('F','teddy-day-wishes-line','en','Teddy Day wishes in one line, counted.','brevity'),
 123:('F','teddy-day-ideas-boyfriend','en','Teddy Day ideas for a boyfriend (activities, not gifts list).','shared activities in couples'),
 115:('F','teddy-day-images-hindi','hi','Hindi Teddy Day images: lines in Devanagari to overlay, fonts that render.','Hindi text on images'),
 135:('G','teddy-day-wishes-boyfriend-long-distance','en','LDR Teddy Day wishes for a boyfriend, time-gap table (zoneinfo), sending a teddy abroad (customs verified).','long-distance relationships'),
 136:('G','teddy-day-wishes-girlfriend-long-distance','en','LDR Teddy Day wishes for a girlfriend; distinct from boyfriend sibling and live quotes-LDR.','long-distance relationships'),
 101:('G','teddy-day-shayari-girlfriend','hi','Teddy Day shayari for a girlfriend, Devanagari + Roman + gloss.','Hindi romantic poetry'),
 102:('G','teddy-day-shayari-husband','hi','Teddy Day shayari for a husband.','spousal appreciation in Hindi poetry'),
 190:('G','teddy-day-shayari-love','hi','Love shayari for Teddy Day by stage of relationship.','romantic love in Hindi-Urdu poetry'),
 217:('H','teddy-day-shayari-2-line','hi','Two-line Teddy Day shers, counted; distinct from live shayari-hindi.','the couplet as a form'),
 145:('H','teddy-day-shayari-urdu','ur','Urdu Teddy Day shayari in Nastaliq + Roman + gloss; distinct from live shayari-rekhta.','Urdu ghazal and sher'),
 109:('H','teddy-day-quotes-tamil','ta','Tamil Teddy Day quotes.','Tamil romantic expression'),
 179:('H','teddy-day-quotes-malayalam','ml','Malayalam Teddy Day quotes.','Malayalam romantic expression'),
 235:('H','teddy-day-quotes-husband-kannada','kn','Kannada Teddy Day quotes for a husband.','Kannada spousal address'),
 111:('I','teddy-day-shayari-marathi','mr','Marathi Teddy Day charoli/shayari.','Marathi poetic forms'),
 151:('I','teddy-day-caption-marathi','mr','Marathi Teddy Day captions, counted.','social media captions in Marathi'),
 164:('I','teddy-day-quotes-love-marathi','mr','Marathi Teddy Day love quotes.','Marathi romantic address'),
 194:('I','teddy-day-wishes-girlfriend-marathi','mr','Marathi Teddy Day wishes for a girlfriend.','Marathi terms of endearment'),
 117:('I','teddy-day-wishes-nepali','ne','Nepali Teddy Day wishes.','Nepali romantic expression'),
 121:('J','teddy-day-shayari-odia','or','Odia Teddy Day shayari-style lines.','Odia romantic poetry'),
 122:('J','teddy-day-shayari-bengali','bn','Bengali Teddy Day couplets.','Bengali romantic poetry'),
 189:('J','teddy-day-shayari-gujarati','gu','Gujarati Teddy Day shayari.','Gujarati poetry'),
 155:('J','teddy-day-shayari-wife-hindi','hi','Teddy Day shayari for a wife in Hindi; distinct from live wishes-wife-hindi.','spousal appreciation'),
 181:('J','happy-teddy-day-hindi-meaning','hi','What "Happy Teddy Day" means and how to say it in Hindi; distinct from live teddy-day-meaning (history).','loanwords in Hindi'),
}

DAYS = {
 'kiss': dict(ID='2026-12-21-kiss-b2', ROWS=KISS, NAME='Kiss Day', T=['/happy-kiss-day','/happy-kiss-day-premium','/happy-kiss-day-ultra'], PREV=R+'2026-12-19-kiss-b1/'),
 'rose': dict(ID='2026-12-21-rose-b3', ROWS=ROSE, NAME='Rose Day', T=['/happy-rose-day','/happy-rose-day-premium','/happy-rose-day-ultra'], PREV=R+'2026-12-05-rose-b2/'),
 'teddy': dict(ID='2026-12-21-teddy-b3', ROWS=TEDDY, NAME='Teddy Day', T=['/happy-teddy-day','/happy-teddy-day-premium','/happy-teddy-day-ultra'], PREV=R+'2026-12-10-teddy-b2/'),
}

def disk():
    out = {}
    for f in glob.glob(R + '*/blogs/*.json'):
        b = f.split('/')[2]
        if b.startswith('2026-12-21-'): continue
        out.setdefault(os.path.basename(f)[:-5], b)
    return out
DISK = disk()
STOP = {'day','happy','for','the','a','in','of','and','on','to','with','2027','my','your','par','de','ka','ke','kya','quotes','wishes','images','messages','message'}
def toks(s): return set(t for t in s.replace('-', ' ').split() if t not in STOP)
OTHER = ['hug','kiss','promise','teddy','chocolate','rose','propose']
def analogs(slug, day):
    t = toks(slug); best = []
    for s in set(DISK) | LIVE:
        if day not in s: continue
        o = len(t & toks(s))
        if o: best.append((o, -len(toks(s) ^ t), s))
    best.sort(reverse=True)
    out = []
    for _, _, s in best[:3]:
        out.append(f'{DISK[s]}/{s}' if s in DISK else f'LIVE https://subhsandesh.in/blog/{s}')
    pre = f'{day}-day-'
    if slug.startswith(pre):
        rest = slug[len(pre):]
        for d in OTHER:
            if d == day: continue
            tw = f'{d}-day-{rest}'
            if tw in DISK: out.append(f'{DISK[tw]}/{tw}'); break
    return out

src = {}
for day in DAYS:
    for i in range(1, 6):
        for x in SRC[f'{day}-B{i}']: src.setdefault((day, x['rank']), dict(x, src=f'{day}-B{i}'))

allslugs = [v[1] for d in DAYS.values() for v in d['ROWS'].values()]
assert len(allslugs) == 150 and len(set(allslugs)) == 150, (len(allslugs), len(set(allslugs)))
clash = [s for s in allslugs if s in DISK or s in LIVE]
assert not clash, clash

TPL = open(R + '2026-12-21-kiss-b2/brief-template.md').read()
DAYTEXT = json.load(open(R + '2026-12-21-kiss-b2/day-blocks.json'))
IDS = [d['ID'] for d in DAYS.values()]
for day, d in DAYS.items():
    ID, ROWS = d['ID'], d['ROWS']
    assert len(ROWS) == 50, (day, len(ROWS))
    D = R + ID + '/'
    os.makedirs(D + 'blogs', exist_ok=True); os.makedirs(D + 'research', exist_ok=True)
    T = ['https://subhsandesh.in' + p for p in d['T']]
    rows = []
    for rank, (w, slug, lang, angle, ph) in ROWS.items():
        x = src[(day, rank)]
        assert x['action'] == 'new-page', (day, rank, x['action'])
        rows.append(dict(n=rank, writer=w, keyword=x['keyword'], anchorKeyword=x['keyword'], slug=slug, angle=angle,
                         phenomenon=ph, language=lang, templateUrls=T, priorOverlap=analogs(slug, day),
                         planBand=x['band'], weakTop10=x['weak'], planAction=x['action'], sourcePlanBatch=x['src']))
    for r in rows:
        r['siblings'] = sorted(f'{ID}/{o["slug"]}' for o in rows if o['slug'] != r['slug'] and
                               (o['writer'] == r['writer'] or len(toks(o['slug']) & toks(r['slug'])) >= 2))
    json.dump({'batchId': ID, 'source': f'content/keywords/2026-10-21-valentine-week/batches/PLAN.json {day}-B1..B5',
               'why': 'new-page rows with no live / on-disk post on the same sub-intent (ORCH-NOTES.md in 2026-12-21-kiss-b2)', 'rows': rows},
              open(D + 'PLAN.json', 'w'), ensure_ascii=False, indent=1)
    nb = {'kiss': 'Batch 2 (50 blogs)', 'rose': 'Batch 3 (50 blogs)', 'teddy': 'Batch 3 (50 blogs)'}[day]
    json.dump({'kind': 'blog-automation/batch', 'id': ID, 'name': f'{d["NAME"]} 2027 — {nb}', 'branch': BRANCH,
               'createdAt': '2026-12-21', 'keywords': [r['keyword'] for r in rows], 'blogs': [r['slug'] for r in rows]},
              open(D + 'batch.json', 'w'), ensure_ascii=False, indent=1)
    sis = ', '.join(i for i in IDS if i != ID)
    existing = sorted(s for s in set(DISK) | LIVE if day in s)
    open(D + f'existing-{day}-slugs.txt', 'w').write('\n'.join(f'{s}\t{DISK.get(s, "LIVE only")}' for s in existing) + '\n')
    b = TPL.replace('{LIVEBLOCK}', DAYTEXT[day]['live']).replace('{CALLINKS}', DAYTEXT[day]['cal'])
    b = b.replace('{ID}', ID).replace('{SISTER}', sis).replace('{NAME}', nb).replace('{DAY}', d['NAME']).replace('{DAYLOWER}', day)
    open(D + 'BRIEF.md', 'w').write(b)
    # scaffold copies from the Propose batch, ids swapped
    for f in ['capcheck.mjs', 'jcheck.mjs', 'findpapers.mjs', 'ngram.mjs', 'WRITER.md', 'REMEDIATE.md', 'template-spec.md']:
        s = open(PROPOSE + f).read().replace('2026-12-20-propose-b1', ID).replace('762065467229', '070112879862')
        s = s.replace('Propose Day templates', f'{d["NAME"]} templates').replace('Link ALL THREE Propose Day', f'Link ALL THREE {d["NAME"]}')
        s = s.replace('(Propose Day entries)', f'({d["NAME"]} entries)')
        if f == 'REMEDIATE.md':
            tiers, date, rule, owns = DAYTEXT[day]['rem']
            a = s.index('    Propose Day (/happy-propose-day)'); b = s.index('    `batchMeta.templateUrls` must equal')
            s = s[:a] + f'    {tiers} — and\n' + s[b:]
            s = s.replace('every post must link ALL THREE Propose Day tiers', f'every post must link ALL THREE {d["NAME"]} tiers')
            s = s.replace('Propose Day 2027 = Monday 8 February 2027', date)
            s = re.sub(r'    - Propose Day meaning/origin belongs.*\n', f'    - {owns}\n', s)
            a = s.index('  - Every post needs a short consent line'); b = s.index('## Batch-specific remediation items')
            s = s[:a] + f'  - {rule}\n  - SAGE and Elsevier host many relationship studies — banned.\n\n' + s[b:]
            s = s.replace('Rose, Propose, Chocolate, Teddy, Promise, Hug, Valentine batches', 'Rose, Propose, Chocolate, Teddy, Promise, Hug, Kiss, Valentine batches')
            s = s.replace('/ earlier Propose post', '/ Propose / earlier same-day post')
            s = s.replace('- Orchestrator (2026-12-20): writers converged', '- Propose-batch lesson (2026-12-20): writers converged')
            assert 'propose-day' not in s.lower().replace('propose / earlier', ''), (ID, 'propose left in REMEDIATE')
        open(D + f, 'w').write(s)
    cfg = json.load(open(PROPOSE + 'verify.config.json'))
    cfg['mandatoryLinks'] = d['T']
    cfg['_why'] = f'{d["NAME"]} ({ID}, 2026-12-21): owner rule — every post links all three {d["NAME"]} tiers exactly once.'
    json.dump(cfg, open(D + 'verify.config.json', 'w'), ensure_ascii=False, indent=2)
    print(ID, len(rows), 'writers', sorted({r['writer'] for r in rows}), 'existing', len(existing))
