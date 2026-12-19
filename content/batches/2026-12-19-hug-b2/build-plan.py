# Builds PLAN.json + batch.json for 2026-12-19-hug-b2 and 2026-12-19-kiss-b1.
# Rows were selected 2026-12-19 from content/keywords/2026-10-21-valentine-week/batches/PLAN.json:
# new-page rows only (secondary-on-cluster and improve-existing rows skipped), one row per cluster,
# rows that would cannibalise a live post or a sibling dropped (see ORCH-NOTES.md), filled from the next plan batch.
import json, glob, os, re
R = 'content/batches/'
SRC = json.load(open('content/keywords/2026-10-21-valentine-week/batches/PLAN.json'))
STOP = {'day','happy','for','the','a','in','of','and','on','to','with','2027','hug','kiss','hugs','kisses','quotes','wishes'}

# rank: (writer, slug, lang, angle, phenomenon)
HUG = {
 52:('A','types-of-hugs','en','Each hug type named, described step by step, what it usually signals (labelled as interpretation, not science), when it fits and when to ask first; one table of 10-12 types by closeness, duration and context; what touch research does and does not show about hug length.','hug form, duration and embrace style'),
 54:('A','types-of-hugs-bed','en','Couples-only, non-graphic: sleeping and lying-down cuddle positions (spoon, back-to-back with touch, head-on-chest, leg hook) with comfort, sleep and dead-arm trade-offs; co-sleeping research; consent and different sleep needs.','co-sleeping, sleep quality and couple touch'),
 51:('A','hug-day-activities-toddlers','en','Hug Day for ages 1-3 at home, creche or playschool: 10 activities with age, time and materials (hug-a-teddy, paper-chain hugs, hug songs), safety (small parts, choking), and teaching body autonomy (ask before hugging).','early childhood touch, attachment and body autonomy'),
 124:('A','hug-day-quotes-kids','en','Lines for parents to say to children and lines children can say (by age 3-6, 7-10, 11-14), reading-level friendly, with a consent-for-kids note (a hug is offered, never demanded).','parent-child affection and child consent education'),
 103:('A','hug-day-quotes-daughter','en','From parent to daughter by life stage (toddler, school, teen, away at college, married, far abroad), plus lines from mother and from father; no romance wording.','parent-daughter affection across the lifespan'),
 60:('B','virtual-hug-ai','en','What "AI virtual hug" searches actually want: AI-written hug messages, AI images and haptic hug devices; tested prompts, what AI gets wrong (generic, wrong names), privacy of uploading photos, and when a personal page beats AI.','mediated and haptic social touch technology'),
 61:('B','hug-day-wishes-link-generator','en','How hug wish link generators work, what a safe one should and should not ask for (contacts, login, permissions), a 5-step way to make one in under 15 minutes, and original wishes to put inside.','link-based digital greeting sharing and phishing risk'),
 66:('B','virtual-hug-and-kiss','en','Sending a hug and a kiss by text: emoji meanings checked at Unicode (🫂 💋 😘 🤗), XOXO origin from a dictionary source, what each combo signals by relationship, and lines; family-safe.','emoji meaning and affectionate text communication'),
 63:('B','virtual-hug-tagalog','tl','How to say and send a virtual hug in Tagalog/Filipino (yakap, payakap, with dictionary checks), usage by relationship, OFW long-distance context, and original lines with gloss.','Filipino terms of affection and family long-distance touch'),
 68:('B','virtual-hug-malay','ms','Virtual hug in Malay (peluk, pelukan maya, with DBP/wiktionary checks), Malaysia vs Indonesia usage, modesty norms, and lines with gloss.','Malay terms of affection and cross-cultural touch norms'),
 55:('C','hug-day-images-best-friend','en','Image ideas for a best friend you can make yourself: photo choices, text-on-image lines, layout sizes, licence-safe stock (verify licences), and when a meme beats a card.','friendship affection and image sharing'),
 56:('C','hug-day-images-whatsapp','en','WhatsApp-specific: status vs chat vs sticker, sizes and compression (check WhatsApp Help), view-once, privacy settings, and original lines for each format.','messaging-app image sharing and status behaviour'),
 57:('C','hug-day-images-love','en','Images for a partner: which of your own photos works, text-on-image lines, colour and font choices that read on a phone, and private vs public posting.','couples\' photo sharing and relationship display'),
 58:('C','hug-day-images-husband','en','Images for a husband by marriage stage and situation (newly married, apart for work, new parents), with lines to overlay and a photo-choice guide; distinct from b1 husband quotes.','marital affection display and appreciation'),
 67:('C','hug-day-images-name','en','Putting a name on a Hug Day image: free-form tools vs templates, font legibility, Devanagari and other scripts rendering, name spelling check, and lines that use the name.','name personalisation and self-relevance in messages'),
 113:('D','hug-day-images-hindi','hi','Hindi text-on-image: Devanagari font rendering (conjuncts, matras) in common apps, original Hindi lines with transliteration and gloss, image ideas by relationship.','Hindi script typography and digital rendering'),
 80:('D','hug-day-caption-hindi','hi','Hindi captions for Instagram/WhatsApp by relationship and mood, with Roman transliteration and gloss, caption length limits (verify), and Hinglish vs shuddh Hindi.','code-switching (Hinglish) in social media captions'),
 81:('D','hug-day-wishes-girlfriend-hindi','hi','Hindi wishes for a girlfriend by stage (new, steady, long-distance, after a fight), Devanagari + Roman + gloss, distinct from b1 girlfriend and Hindi posts.','romantic expression in Hindi and politeness forms (tum/aap)'),
 92:('D','hug-day-quotes-best-friend-hindi','hi','Hindi lines for a best friend (yaar, dost, behen-type closeness), platonic and funny, Devanagari + Roman + gloss, with dictionary checks.','friendship terms and platonic touch norms in India'),
 131:('D','hug-day-quotes-husband-hindi','hi','Hindi lines for a husband (aap/tum choice explained), by marriage stage, with Devanagari + Roman + gloss; distinct from b1 husband quotes.','address forms between spouses in Hindi'),
 69:('E','hug-day-shayari-love','hi','Original two- and four-line love shayari on hugs with metre explained simply (beher), Devanagari + Roman + gloss; any classical line only if public domain and fetched.','Urdu-Hindi poetic forms (sher, ghazal) and metre'),
 70:('E','hug-day-shayari-sad','hi','Sad shayari for a hug you cannot give (distance, breakup, loss), handled gently with a support line (Tele-MANAS 14416, verify) for grief.','longing, separation (viraha) and grief'),
 71:('E','hug-day-shayari-best-friend','hi','Dosti shayari on hugs: funny, emotional, farewell; Devanagari + Roman + gloss; distinct from b1 best-friend posts.','friendship in Hindi-Urdu poetry'),
 78:('E','hug-day-shayari-english','hi-Latn','Shayari in Roman script (Hinglish) and English couplets with rhyme schemes, for people who cannot read Devanagari; original lines only.','transliteration and Roman-script Hindi use online'),
 86:('E','hug-day-shayari-husband','hi','Shayari for a husband by situation (away for work, after a fight, new parents) with Devanagari + Roman + gloss.','spousal appreciation and reconciliation'),
 88:('F','hug-day-shayari-hindi-2-line','hi','Only two-line shers, counted, grouped by mood, with why two lines work (radif/qafiya explained from a dictionary or PD source).','the couplet (sher) as a form'),
 90:('F','hug-day-shayari-wife-hindi','hi','Shayari for a wife by what she carried this year, Devanagari + Roman + gloss; distinct from b1 wife posts.','household labour recognition and appreciation'),
 99:('F','hug-day-quotes-long-distance-relationship-hindi','hi','Hindi LDR lines by distance type (other city, abroad, time-zone gap) with a call-timing note (compute IST pairs with Python zoneinfo); distinct from b1 LDR posts.','long-distance relationship maintenance'),
 132:('F','hug-day-shayari-marathi','mr','Marathi shayari/charoli on hugs, Devanagari + Roman + gloss, Molesworth/Vaze checks (avoid entries b1 used).','Marathi poetic forms (charoli) and affection words'),
 100:('F','hug-day-quotes-husband-marathi','mr','Marathi lines for a husband (aho-jaao address explained), by marriage stage, with gloss.','spousal address forms in Marathi'),
 104:('G','hug-day-wishes-wife-marathi','mr','Marathi wishes for a wife, by situation, Devanagari + Roman + gloss; distinct from the husband Marathi post.','spousal affection in Marathi'),
 89:('G','hug-day-quotes-telugu','te','Telugu lines with Telugu script + Roman + gloss (dictionary-checked, Brown on dsal), by relationship.','Telugu terms of affection'),
 94:('G','hug-day-quotes-punjabi','pa','Punjabi lines in Gurmukhi + Roman + gloss (jhappi/japphi checked), by relationship, with the famous "jaadu ki jhappi" film reference handled without copyrighted dialogue.','Punjabi affection words and the jhappi'),
 96:('G','hug-day-wishes-nepali','ne','Nepali wishes (angalo) in Devanagari + Roman + gloss, Nepal and Indian Nepali-speaking audiences, by relationship.','Nepali terms of affection'),
 114:('G','hug-day-quotes-malayalam','ml','Malayalam lines (ആലിംഗനം etc., dictionary-checked) + Roman + gloss, by relationship; Kerala and Gulf diaspora.','Malayalam terms of affection and Gulf migration families'),
 116:('H','hug-day-wishes-girlfriend-bengali','bn','Bengali wishes for a girlfriend, Bengali script + Roman + gloss, Tagore only if PD text fetched; distinct from b1 Bengali quotes.','Bengali romantic expression'),
 118:('H','hug-day-caption-bengali','bn','Short Bengali captions for posts and status, by mood, with character counts and gloss.','short-form Bengali social media writing'),
 125:('H','hug-day-quotes-odia','or','Odia lines in Odia script + Roman + gloss (dictionary-checked), by relationship.','Odia terms of affection'),
 133:('H','hug-day-quotes-gujarati','gu','Gujarati lines in Gujarati script + Roman + gloss (dictionary-checked), by relationship; Gujarat and diaspora.','Gujarati terms of affection'),
 73:('H','hug-day-captions-boyfriend','en','Captions for posting about a boyfriend: soft-launch vs hard-launch, by relationship stage, with lengths counted, and privacy (tag or not).','relationship disclosure on social media'),
 75:('I','hug-day-captions-husband','en','Captions for a husband by marriage stage and photo type (wedding photo, kids, apart), counted, distinct from b1 captions posts.','married couples\' social media display'),
 85:('I','hug-day-quotes-one-line','en','Only one-liners (each under 12 words, counted) by use: status, card, caption, text; original only.','brevity and message memorability'),
 106:('I','hug-day-emotional-quotes','en','Emotional lines for hard moments: after a fight, after a loss, a friend in a bad week, a parent who is ill; with a gentle support note.','social support touch and stress buffering'),
 127:('I','hug-day-missing-quotes','en','Missing-someone lines (far away, after a breakup, someone who has died) kept separate, with what to send vs keep; grief support line.','missing someone, longing and touch deprivation'),
 120:('I','hug-day-quotes-funny','en','Funny lines by relationship with the joke explained once, avoiding body-shaming or consent jokes; teasing research.','humour and playful teasing in relationships'),
 65:('J','hug-day-wishes-long-distance-boyfriend','en','For a boyfriend far away: by reason apart (study, work, abroad), timed messages across time zones (compute with Python zoneinfo), and a next-visit plan; distinct from b1 LDR posts.','long-distance dating and anticipation of reunion'),
 98:('J','hug-day-messages-fiance','en','For a fiance(e) between engagement and wedding: wedding stress, families meeting, first Hug Day engaged; by stage of planning.','engagement period and wedding-planning stress'),
 108:('J','hug-day-quotes-ex-girlfriend','en','Honest decision guide first (should you send anything?), then respectful lines only for good-terms exes; no pressure, no guilt lines; when not to contact (labelled our suggestion).','post-breakup contact and recovery'),
 111:('J','hug-day-quotes-best-friend-boy','en','Lines for a male best friend: bro-hug humour, platonic and cross-gender friendships, and the side-hug norm; distinct from b1 best-friend-girl.','male friendship and touch norms'),
 147:('J','hug-day-wishes-crush','en','For a crush: a low-pressure ladder of messages, timing on Fri 12 Feb 2027, reading the reply, consent (no surprise hugs), teen safety.','romantic interest signalling and rejection sensitivity'),
}
KISS = {
 6:('A','kiss-day-2027','en','Kiss Day 2027 is Saturday 13 February: the week around it (computed), what the day is and is not (no documented origin; distinguish International Kissing Day 6 July), how people mark it, and a family-safe plan.','romantic kissing across cultures'),
 11:('A','when-is-kiss-day-2027','en','Answer in sentence one: Saturday 13 February 2027; Valentine week dates computed, time-zone note for diaspora (Python zoneinfo), and the next years\' dates.','calendar and observance of Valentine week'),
 37:('A','types-of-kisses-list','en','A family-safe list of kiss types (forehead, cheek, hand, nose/Eskimo, air/flying, butterfly, romantic kiss on the lips) with what each usually signals (labelled as interpretation) and cultural greetings (cheek kissing by country); no graphic content.','kiss forms and cultural greeting kisses'),
 77:('A','first-kiss-day-quotes','en','For the first Kiss Day together: lines by how new it is, consent-first guidance (ask, read the room), and what research says about first kisses and attraction (adults).','first kiss, consent and mate assessment'),
 94:('A','kiss-day-quotes-kids','en','Parent-to-child lines (goodnight kiss, forehead kiss) and a body-autonomy note (children may refuse kisses, including from relatives); no romance wording.','parental affection and child body autonomy'),
 1:('B','kiss-day-quotes','en','The head page: original lines sorted by recipient and mood, plus verified public-domain kiss lines (Shakespeare, Burns, Keats - fetched, with work and year), with secondaries (kiss day wishes, messages, happy kiss day) answered.','kissing in literature and romantic expression'),
 22:('B','kiss-day-quotes-english','en','English-only lines and public-domain English literary kisses (checked word for word), separate from the head page\'s lines.','English literary treatment of the kiss'),
 90:('B','kiss-day-quotes-short','en','Short lines only (under 10 words each, counted) by use (status, card, text).','brevity in messages'),
 19:('B','kiss-day-quotes-love','en','Lines for a partner by stage (new, years together, married), with the forehead-kiss and hand-kiss lines that work in front of family.','affectionate behaviour and relationship satisfaction'),
 69:('B','kiss-day-emotional-quotes','en','Emotional lines for the kiss you cannot give (distance, after a fight, loss), with a support line where needed.','longing and affection deprivation'),
 3:('C','kiss-day-quotes-girlfriend','en','For a girlfriend by stage and situation, with secondaries (wishes/messages for girlfriend) answered; distinct from hug b1 girlfriend.','romantic affection in dating couples'),
 4:('C','kiss-day-quotes-boyfriend','en','For a boyfriend by stage and situation; secondaries (wishes for boyfriend) answered.','romantic affection in dating couples (men as receivers)'),
 24:('C','kiss-day-quotes-wife','en','For a wife by marriage stage; secondaries (wishes for wife) answered; forehead-kiss lines.','marital affection and kissing frequency'),
 63:('C','kiss-day-messages-her','en','Messages to send her by channel and time of day on Sat 13 Feb 2027 (morning, midday, night), with lengths counted.','timing and channel of romantic messages'),
 89:('C','kiss-day-quotes-daughter','en','Parent-to-daughter lines across ages (goodnight forehead kiss, flying kiss at the school gate, daughter far away); no romance wording.','parent-child affection over the lifespan'),
 9:('D','kiss-day-shayari','hi','Original love shayari on kisses, tasteful and family-safe, Devanagari + Roman + gloss; classical lines only if PD and fetched.','Hindi-Urdu romantic poetry'),
 52:('D','kiss-day-shayari-english','hi-Latn','Roman-script shayari and English couplets; original only.','Roman-script Hindi use online'),
 75:('D','kiss-day-shayari-girlfriend','hi','Shayari for a girlfriend by stage, Devanagari + Roman + gloss.','romantic expression in Hindi poetry'),
 79:('D','kiss-day-shayari-wife','hi','Shayari for a wife, Devanagari + Roman + gloss, distinct from the wife quotes post.','spousal affection in Hindi poetry'),
 20:('D','kiss-day-quotes-hindi','hi','Hindi lines across recipients with Devanagari + Roman + gloss and the chumban/pappi/chumma register explained (dictionary-checked).','Hindi words for kissing and their registers'),
 27:('E','kiss-day-wishes-girlfriend-hindi','hi','Hindi wishes for a girlfriend, tum/aap explained, by stage.','romantic address forms in Hindi'),
 28:('E','kiss-day-wishes-wife-hindi','hi','Hindi wishes for a wife by marriage stage, Devanagari + Roman + gloss.','spousal address forms in Hindi'),
 59:('E','kiss-day-quotes-best-friend-hindi','hi','Platonic Hindi lines for a best friend (flying kiss, cheek-kiss norms explained), funny and warm.','platonic affection norms in India'),
 71:('E','kiss-day-images-hindi','hi','Hindi text-on-image lines and Devanagari rendering tips, image ideas by relationship.','Hindi typography on images'),
 74:('E','kiss-day-wishes-nepali','ne','Nepali wishes in Devanagari + Roman + gloss (dictionary-checked), by relationship.','Nepali terms of affection'),
 14:('F','kiss-day-images','en','What to put on a Kiss Day image and how to make it yourself: photo choice, layouts, sizes, licence-safe stock (verify), family-safe imagery.','image sharing in relationships'),
 39:('F','kiss-day-images-my-love','en','Images for a partner: your own photos, overlay lines, private vs public, consent before posting a couple photo.','consent and privacy in couple photo posting'),
 40:('F','kiss-day-images-whatsapp','en','WhatsApp formats (status, chat, sticker, view-once), sizes/compression from WhatsApp Help, privacy settings, and lines.','messaging-app sharing behaviour'),
 110:('F','kiss-day-images-wife','en','Images for a wife by marriage stage with overlay lines and photo-choice guide.','marital affection display'),
 111:('F','kiss-day-images-best-friend','en','Platonic images for a best friend (flying-kiss emoji art, funny memes you make yourself), and when not to post.','friendship display on social media'),
 42:('G','kiss-day-online-photo-editing','en','How to edit a Kiss Day photo online: tool types, step-by-step text and sticker edits, export sizes, privacy of uploading photos (check each tool\'s policy), and what to avoid (filters that alter faces).','photo editing and image privacy'),
 43:('G','happy-kiss-day-images-name-edit','en','Adding a name to a Kiss Day image: tools, fonts, scripts (Devanagari etc.), spelling checks, export, and lines that use the name.','name personalisation in messages'),
 16:('G','kiss-day-wishes-name','en','Wishes that use their name: name-placement patterns, acrostic method, nicknames, and checks before sending.','self-relevance and name effects in messages'),
 33:('G','kiss-day-captions-love','en','Captions for a couple post, counted, by photo type; tag/privacy guidance.','relationship display on social media'),
 56:('G','kiss-day-captions-instagram','en','Instagram-specific: caption and hashtag limits (verify both Help and developer docs), alt text, close friends list, original captions.','Instagram posting behaviour'),
 15:('H','kiss-day-wishes-long-distance-relationship','en','LDR wishes by distance type with time-zone timing (Python zoneinfo) and a next-meeting line; secondaries (LDR quotes) answered; Ultra template fit.','long-distance relationship maintenance'),
 44:('H','kiss-day-wishes-long-distance-boyfriend','en','For a boyfriend far away, by reason apart, distinct from the general LDR post.','long-distance dating and reunion'),
 57:('H','kiss-day-captions-boyfriend','en','Captions about a boyfriend: soft/hard launch, stage, privacy; counted.','relationship disclosure online'),
 17:('H','kiss-day-quotes-best-friend','en','Platonic lines for a best friend (flying kisses, air kisses, funny), and the cross-cultural cheek-kiss greeting explained.','platonic affection and greeting kisses'),
 45:('H','kiss-day-quotes-best-friend-girl','en','For a female best friend: warm, funny, platonic; distinct from the general best-friend post.','female friendship affection'),
 18:('I','kiss-day-quotes-bengali','bn','Bengali lines (Bengali script + Roman + gloss), Tagore only if PD text fetched, by relationship.','Bengali romantic expression'),
 88:('I','kiss-day-caption-bangla','bn','Short Bangla captions by mood with counts and gloss; Bangladesh and West Bengal usage.','short-form Bengali writing'),
 60:('I','kiss-day-quotes-odia','or','Odia lines in Odia script + Roman + gloss, dictionary-checked.','Odia terms of affection'),
 30:('I','kiss-day-quotes-marathi','mr','Marathi lines in Devanagari + Roman + gloss, dictionary-checked, by relationship.','Marathi terms of affection'),
 47:('I','kiss-day-quotes-gujarati','gu','Gujarati lines in Gujarati script + Roman + gloss, by relationship.','Gujarati terms of affection'),
 67:('J','kiss-day-shayari-gujarati','gu','Gujarati shayari in Gujarati script + Roman + gloss; distinct from the Gujarati quotes post.','Gujarati poetic forms'),
 49:('J','kiss-day-quotes-kannada','kn','Kannada lines in Kannada script + Roman + gloss (Kittel-checked).','Kannada terms of affection'),
 54:('J','kiss-day-quotes-tamil','ta','Tamil lines in Tamil script + Roman + gloss (Tamil Lexicon-checked); Sangam-era lines only if PD and fetched.','Tamil romantic expression'),
 96:('J','kiss-day-quotes-malayalam','ml','Malayalam lines in Malayalam script + Roman + gloss, dictionary-checked.','Malayalam terms of affection'),
 102:('J','kiss-day-quotes-telugu','te','Telugu lines in Telugu script + Roman + gloss (Brown-checked).','Telugu terms of affection'),
}
def disk_slugs():
    out = {}
    for f in glob.glob(R + '*/blogs/*.json'):
        b = f.split('/')[2]
        if re.search(r'-(rose|propose|chocolate|teddy|promise|hug|kiss|valentine)-', b) and not b.startswith('2026-12-19'):
            out[os.path.basename(f)[:-5]] = b
    return out
DISK = disk_slugs()
def toks(s): return set(t for t in s.replace('-', ' ').split() if t not in STOP)
KEEP = {'day','happy','for','the','a','in','of','and','on','to','with','2027','hug','kiss','hugs','kisses'}
def toks2(s): return set(t for t in s.replace('-', ' ').split() if t not in KEEP)
def analogs(slug, day):
    out = []
    twin = slug.replace('kisses', 'hugs').replace('kiss', 'hug')
    if twin != slug and twin in DISK: out.append(f'{DISK[twin]}/{twin}')
    t = toks2(slug); best = []
    for s, b in DISK.items():
        if 'hug' not in s or s == twin: continue
        o = len(t & toks2(s))
        if o: best.append((o, -len(toks2(s) ^ t), f'{b}/{s}'))
    best.sort(reverse=True)
    return out + [x[2] for x in best[:3 - len(out)]]

for day, ID, TABLE, key in (('hug','2026-12-19-hug-b2',HUG,['hug-B2','hug-B3','hug-B4']), ('kiss','2026-12-19-kiss-b1',KISS,['kiss-B1','kiss-B2','kiss-B3'])):
    src = {}
    secs = {}
    for k in key:
        for x in SRC[k]:
            src.setdefault(x['rank'], dict(x, src=k))
            if x['action'].startswith('secondary'):
                secs.setdefault(x['cluster_primary'], []).append(x['keyword'])
    T = [f'https://subhsandesh.in/happy-{day}-day', f'https://subhsandesh.in/happy-{day}-day-premium', f'https://subhsandesh.in/happy-{day}-day-ultra']
    rows = []
    for rank, (w, slug, lang, angle, ph) in TABLE.items():
        x = src[rank]
        rows.append(dict(n=rank, writer=w, keyword=x['keyword'], anchorKeyword=x['keyword'], secondaries=secs.get(x['cluster_primary'], []) if day=='kiss' else [],
                         slug=slug, angle=angle, phenomenon=ph, language=lang, templateUrls=T, priorOverlap=analogs(slug, day),
                         planBand=x['band'], weakTop10=x['weak'], sourcePlanBatch=x['src']))
    for r in rows:
        r['siblings'] = sorted(o['slug'] for o in rows if o is not r and (o['writer'] == r['writer'] or len(toks(o['slug']) & toks(r['slug'])) >= 2))
    assert len(rows) == 50 and len({r['slug'] for r in rows}) == 50, (day, len(rows))
    D = R + ID + '/'
    json.dump({'batchId': ID, 'source': 'content/keywords/2026-10-21-valentine-week/batches/PLAN.json ' + '/'.join(key),
               'why': 'new-page rows only, one per cluster, cannibalising rows dropped (ORCH-NOTES.md)', 'rows': rows},
              open(D + 'PLAN.json', 'w'), ensure_ascii=False, indent=1)
    name = 'Hug Day 2027 — Batch 2 (50 blogs)' if day == 'hug' else 'Kiss Day 2027 — Batch 1 (50 blogs)'
    json.dump({'kind': 'blog-automation/batch', 'id': ID, 'name': name, 'branch': 'batch/2026-12-19-hug-b2-kiss-b1', 'createdAt': '2026-12-19', 'blogs': [r['slug'] for r in rows]}, open(D + 'batch.json', 'w'), ensure_ascii=False, indent=1)
    print(ID, len(rows), 'writers', sorted({r['writer'] for r in rows}))
