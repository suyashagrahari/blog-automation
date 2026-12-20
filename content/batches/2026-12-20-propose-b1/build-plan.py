# Builds PLAN.json + batch.json + BRIEF.md for 2026-12-20-propose-b1 and 2026-12-20-propose-b2.
# Rows selected 2026-12-20 from content/keywords/2026-10-21-valentine-week/batches/PLAN.json propose-B1..B5:
# new-page rows (one per cluster) minus rows that cannibalise a live post or a sibling, plus improve-existing rows whose
# own_url was a loose generic match (distinct cluster, no live page on that sub-intent). See ORCH-NOTES.md.
# Run from the repo root: python3 content/batches/2026-12-20-propose-b1/build-plan.py
import json, glob, os, re
R = 'content/batches/'
SRC = json.load(open('content/keywords/2026-10-21-valentine-week/batches/PLAN.json'))
STOP = {'day','happy','for','the','a','in','of','and','on','to','with','2027','propose','proposal','quotes','wishes','my','your','par','de'}
T = ['https://subhsandesh.in/happy-propose-day', 'https://subhsandesh.in/happy-propose-day-premium', 'https://subhsandesh.in/happy-propose-day-ultra']

# rank: (writer, slug, lang, angle, phenomenon)
B1 = {
 25:('A','propose-day-gift-husband','en','For a husband (marriage already done): a re-proposal gift that says "I would choose you again", by budget band (EST, Dec 2026, Rs), by marriage length, with what to write on the card; experiences vs objects.','renewing commitment in long marriages'),
 24:('A','propose-day-gift-wife','en','For a wife: gifts that re-ask the question (vow-renewal style, recreate the first proposal, a letter), by budget and by what she carries now (new mother, working, far away); distinct from girlfriend gifts.','appreciation and perceived partner responsiveness in marriage'),
 26:('A','propose-day-gift-boyfriend','en','When she proposes or re-proposes to a boyfriend: gifts by stage (asking him out, 1 year in, asking him to marry), what men report valuing, budget bands, no ring-only thinking.','women initiating proposals and gender norms in courtship'),
 44:('A','propose-day-gift-him','en','Gift-for-him as a decision guide by who "him" is (crush, boyfriend, fiance, husband), with one table of gift, effort, cost (EST) and message; distinct from boyfriend/husband pages.','gift choice by relationship stage'),
 30:('A','propose-day-gift-men','en','Gifts men actually keep and use: practical vs sentimental, grooming/watch/experience, with a "too much too soon" check and budget bands; cite research on recipient vs giver gift preferences.','giver-recipient mismatch in gift preferences'),
 45:('B','propose-day-gift-boys','en','For young men / college boys and first relationships: low-budget (under Rs 500/1,000, EST) gifts, handmade options, and safety and pressure notes for teens.','adolescent and emerging-adult romance'),
 133:('B','propose-day-gift-girl','en','For a girl you are asking out for the first time: small, no-pressure gifts (no jewellery or anything that obligates), what to write, how to take a no; college and workplace caution.','romantic initiation, reciprocity pressure and rejection'),
 31:('B','propose-day-gift-ideas','en','The head gift-ideas page: 20 ideas sorted by relationship stage and budget (EST, Dec 2026), with delivery-timing for Mon 8 Feb 2027 and what each gift signals; distinct from the live girlfriend-gift page.','gifts as relationship signals'),
 66:('B','propose-day-gift-ideas-handmade','en','Handmade propose day gifts: 10 makeable projects with time, materials and cost (EST), skill level, and why effort reads as care (research), with photos-to-print tips.','the effort heuristic and handmade gift valuation'),
 176:('B','propose-day-par-kya-gift-de','hi','Hindi-first answer to "propose day par kya gift de": gifts by relation (girlfriend, boyfriend, wife, husband, crush) and budget in Rs, with Hindi card lines (Devanagari + Roman).','gift choice by relationship stage in Indian couples'),
 102:('C','proposal-gift-ideas','en','Gifts to give WITH a proposal (asking out or marriage) when not using a ring or alongside one: ring alternatives, keepsakes, and what to hand over after a yes or a no.','engagement rings, alternatives and commitment signals'),
 96:('C','proposal-gift-message','en','What to write on the card or note that goes with a proposal gift: structures by length (one line, a paragraph, a letter), examples by relationship, and how to word it so a no stays easy.','written self-disclosure in romantic initiation'),
 86:('C','propose-day-gift-card','en','Propose day gift cards: printable/handwritten card ideas vs e-gift cards (store credit) - what each is good for, wording, and when a card beats a gift; no retailer recommendations.','greeting cards and written affection'),
 93:('C','propose-day-gift-link','en','What a "gift link" is (a personal web page sent by link), how it differs from e-gift vouchers, safety (what a safe link should not ask for), and a 5-step build for Mon 8 Feb 2027.','link-based digital gifts and phishing risk'),
 89:('C','propose-day-wish-maker','en','Online propose day wish makers: what they do (name-on-image, link pages, card makers), privacy of uploading photos/names, and a compare table; write-your-own guidance.','personalisation and self-relevance in messages'),
 73:('D','propose-day-ideas-husband','en','Celebrating Propose Day with a husband on a Monday (working day): 12 ideas by time needed (5 min to an evening), re-proposal, recreating the first date, for arranged and love marriages.','rekindling and novelty in long-term marriage'),
 74:('D','propose-day-ideas-boyfriend','en','Ideas to celebrate Propose Day with a boyfriend: plans by budget and time, ideas if you are the one proposing, and ideas for a shy partner; Monday-evening timing.','shared novel activities and relationship quality'),
 75:('D','propose-day-ideas-wife','en','Ideas for a wife: re-proposals at home, with kids around, in a joint family, or apart; 12 ideas by time and cost (EST) with what to say.','marital affection and joint-family privacy in India'),
 76:('D','propose-day-ideas-girlfriend','en','Ideas for an existing girlfriend (not first-time proposing - that is live): ways to mark the day together, by city/home/far, budget and time, plus a promise-for-the-year idea.','relationship rituals and couple identity'),
 15:('D','propose-day-ideas-long-distance-relationship','en','Propose Day ideas for an LDR couple already together: call plans with time-zone pairs (Python zoneinfo, IST vs common cities), delivery logistics, online activities; distinct from live virtual-proposal posts.','long-distance relationship maintenance'),
 78:('E','proposal-ideas-him','en','Proposal ideas when you are proposing to a man (asking out or marriage): settings, wording, ring or no ring, and how men report feeling about being proposed to; consent first.','women proposing and gendered courtship scripts'),
 238:('E','best-proposal-ideas','en','What makes a proposal idea "best": a scored table (privacy, cost EST, planning time, risk) of 12 ideas, with the research on public vs private proposals.','public vs private marriage proposals'),
 240:('E','surprise-proposal-ideas','en','How to plan a surprise proposal safely: checking the answer first, who to tell, logistics checklist with lead times, 10 surprise formats, and what to do if it goes wrong.','surprise, expectation and proposal outcomes'),
 242:('E','proposal-ideas-kids','en','Proposing when one or both of you have children: including kids (age-appropriate roles), blended-family sensitivity, asking the kids first or not, 8 ideas.','stepfamily formation and children\'s adjustment'),
 250:('E','simple-proposal-ideas-her','en','Simple, low-key proposal ideas for her (under an hour of setup, small budget EST): at home, on a walk, by letter; why simple can land better; consent.','preference for private vs grand romantic gestures'),
 244:('F','how-to-propose-which-knee','en','Answer first: custom is the left knee down (ring in the left hand to place on her left hand) - verify any origin claim; no rule exists; when kneeling is not possible (injury, culture), and Indian context.','ritual and convention in marriage proposals'),
 247:('F','how-to-propose-crush','en','How to ask out a crush: a step ladder (friendship first, read signals, low-stakes invite, the words), handling a no gracefully, teen/college safety, never in public first.','rejection sensitivity and romantic initiation'),
 243:('F','how-to-propose-best-friend-chat','en','Proposing to a best friend over chat: how to protect the friendship, testing the waters, exact message drafts by tone, what to do with "let\'s stay friends".','friends-to-lovers transitions'),
 236:('F','propose-picture-ideas','en','Photo ideas for a proposal (capturing the moment, poses, hidden photographer, phone settings) and propose-day picture ideas for couples; privacy before posting.','couple photography and relationship display'),
 249:('F','propose-day-baby-photoshoot-ideas-home','en','Propose Day themed baby photoshoots at home: 10 setups with props (no small parts), safety rules (newborn posing, heat, never leave alone), phone settings and light.','infant safety in home photography'),
 14:('G','propose-day-images','en','Making your own Propose Day images: what to put on them, sizes for WhatsApp/Instagram/print, licence-safe stock (verify), text legibility; distinct from greeting-card page.','image sharing in digital romantic communication'),
 79:('G','propose-day-images-whatsapp','en','WhatsApp-specific: chat image vs status vs sticker, compression and sizes (WhatsApp Help, say unverified if unreadable), view-once, privacy settings; lines to overlay.','messaging-app image sharing and status behaviour'),
 80:('G','propose-day-images-best-friend','en','Platonic or joking "propose" images for a best friend: friendship-proposal formats ("be my plus-one"), meme vs card, and how to avoid sending mixed signals.','platonic friendship affection and mixed signals'),
 81:('G','propose-day-images-husband','en','Images for a husband: photo choices from your own album (wedding, first trip), text overlay lines by marriage stage, private vs status.','marital appreciation display'),
 87:('G','propose-day-photo-editing-online','en','Editing a Propose Day photo online: what to fix (light, crop, text, frame), tools by type (built-in phone editors vs web editors, no brand claims you cannot verify), privacy of uploading faces.','photo editing and self-presentation online'),
 121:('H','propose-day-images-hindi','hi','Hindi text-on-image: Devanagari font rendering (conjuncts, matras) in common apps, original Hindi lines with Roman + gloss, image ideas by relationship.','Hindi script typography and digital rendering'),
 130:('H','propose-day-images-marathi','mr','Marathi text-on-image: Devanagari Marathi lines (original, dictionary-checked), Roman + gloss, image ideas and font legibility; distinct from live Marathi quotes/message posts.','Marathi script use in digital greetings'),
 99:('H','proposal-2027','en','Planning a proposal in 2027: date-picking (Propose Day Mon 8 Feb, Valentine Sun 14 Feb, auspicious-date context labelled, long weekends computed for India 2027), cost bands (EST), and timeline from now.','timing of engagement and marriage decisions'),
 100:('H','proposal-captions-short','en','Short captions for posting your engagement / "she said yes" photos: counted (under 8 words), by tone, plus when to wait before posting (families first).','relationship disclosure on social media'),
 101:('H','proposal-captions-instagram','en','Instagram captions for a proposal/engagement post: by photo type (ring close-up, the moment, couple portrait), caption length limits (verify), hashtags count (verify both sources), tag etiquette.','engagement announcements and social media'),
 47:('I','propose-day-captions-husband','en','Captions for posting with a husband on Propose Day: by marriage stage and photo type, counted; distinct from live captions-for-instagram.','married couples\' social media display'),
 50:('I','propose-day-captions-love','en','Captions for your love (partner, any stage): romantic, funny, short, poetic - counted lengths, with privacy choices (close friends list).','romantic self-presentation online'),
 71:('I','propose-day-captions-boyfriend','en','Captions for a boyfriend: soft-launch vs hard-launch, by stage, counted, tag or not.','relationship visibility and soft-launching'),
 106:('I','propose-day-captions-girlfriend','en','Captions for a girlfriend: by photo type and stage, counted, with consent to post her photo.','consent and partner photo posting'),
 124:('I','propose-day-captions-wife','en','Captions for a wife: by marriage stage (newlywed, parents, 20 years), counted, family-audience friendly.','marital appreciation in public posts'),
 143:('J','propose-day-caption-bestie','en','Captions for a bestie on Propose Day (platonic, funny, "friendship proposal"), counted, with how to keep it clearly platonic.','close friendship and playful affection'),
 165:('J','propose-day-captions-hindi','hi','Hindi captions (Devanagari + Roman + gloss) by mood and relationship, Hinglish vs shuddh, counted characters.','code-switching (Hinglish) in captions'),
 226:('J','propose-day-captions-bangla','bn','Bangla captions (Bengali script + Roman + gloss), by mood, character counts, dictionary-checked words.','short-form Bengali social media writing'),
 248:('J','happy-propose-day-jaan-i-love-you','en','"Happy Propose Day jaan, I love you" - what "jaan" means (Platts/dictionary), how to say it in a message, 15 original messages built around it by stage, Roman + Devanagari.','terms of endearment in Hindi-Urdu'),
 206:('J','propose-day-wishes-kaise-kare','hi','Hindi how-to: "propose day wishes kaise kare" - step-by-step how to wish (text, call, in person, link), timing on Mon 8 Feb 2027, with sample lines in Devanagari + Roman.','how people communicate affection by channel'),
}
B2 = {
 55:('A','proposal-lines-crush','en','Lines to ask out a crush (what to actually say), from safest to boldest, by setting (text, in person, college); how to take a no; teen safety.','romantic initiation and rejection sensitivity'),
 56:('A','proposal-lines-him','en','Lines for proposing to a man (asking out or marriage), by setting and tone; women-initiated proposals in research; consent.','women initiating romance'),
 117:('A','proposal-lines-boyfriend','en','Lines to ask your boyfriend to marry you or to make it official (exclusivity talk), by stage; what to do with "not yet".','commitment conversations and relationship status'),
 114:('A','proposal-lines-girlfriend','en','Marriage-proposal lines for a girlfriend: what to say on one knee (structure: memory, reason, question), 15 originals by length, rehearsal tips.','marriage proposal scripts'),
 115:('A','proposal-lines-girl','en','Lines to ask a girl out for the first time (not yet your girlfriend): short openers, how to read interest, no-pressure wording, workplace/college caution.','first-date initiation'),
 110:('B','proposal-lines-wife','en','Re-proposal lines for your wife (vow renewal or anniversary re-ask), by years married, with what to say before and after.','vow renewal and marital commitment'),
 104:('B','famous-proposal-lines','en','Famous proposals from public-domain literature (Austen, Bronte, Dickens, Shakespeare - fetched, quoted exactly with work and year) and what makes each work; film proposals described, not quoted.','proposals in English literature'),
 113:('B','proposal-lines-english','en','English proposal lines for non-native speakers in India: simple grammar, pronunciation tips, register (formal vs casual), 15 lines by setting.','second-language romantic expression'),
 119:('B','different-proposal-lines','en','Unusual / different proposal lines: by format (puzzle, letter, playlist, map, quiz) with exact wording, and when "different" backfires.','novelty and creativity in courtship'),
 97:('B','proposal-message-example','en','Proposal message examples by length and medium (text, letter, email for long distance), annotated: what each part does.','written self-disclosure and romantic texting'),
 112:('C','proposal-lines-hindi','hi','Hindi proposal lines (Devanagari + Roman + gloss) by relation and tone; tum/aap explained; distinct from live propose-message-in-hindi.','politeness forms and romantic address in Hindi'),
 139:('C','proposal-lines-urdu','ur','Urdu proposal lines in Nastaliq + Roman + gloss, by tone, adab-style formal phrasing; PD Ghalib/Mir only if fetched.','Urdu romantic register and adab'),
 140:('C','proposal-lines-bengali','bn','Bengali proposal lines (Bengali script + Roman + gloss), tumi/apni explained, by relation.','Bengali romantic address forms'),
 163:('C','proposal-lines-marathi','mr','Marathi proposal lines (Devanagari + Roman + gloss), by relation; distinct from live propose-message-in-marathi and how-to-propose-girl-in-marathi.','Marathi romantic expression'),
 205:('C','proposal-lines-assamese','as','Assamese proposal lines (Assamese script + Roman + gloss), dictionary-checked; distinct from live propose-day-wishes-in-assamese.','Assamese terms of affection'),
 98:('D','proposal-message-friend','en','Proposal message for a friend: turning friendship into romance by message, drafts by how close you are, protecting the friendship if the answer is no.','friends-to-lovers transitions and friendship preservation'),
 191:('D','propose-day-messages-fiance','en','Messages for a fiance(e) on Propose Day after engagement: by planning stage (just engaged, wedding months away, families meeting).','engagement period and wedding-planning stress'),
 181:('D','propose-day-messages-wife-marathi','mr','Marathi messages for a wife (Devanagari + Roman + gloss), by marriage stage; distinct from live Marathi quotes/message posts.','spousal affection in Marathi'),
 214:('D','propose-day-wishes-nepali-text','ne','Nepali propose day wishes as copyable text (Devanagari Nepali + Roman + gloss), Nepal and Indian Nepali-speaking audiences.','Nepali terms of affection'),
 88:('D','propose-day-quotes-long-distance-relationship','en','Quotes for an LDR partner on Propose Day: by distance type, with call-timing pairs (Python zoneinfo); distinct from live virtual-proposal posts.','long-distance relationship maintenance'),
 65:('E','propose-day-quotes-copy-paste','en','Copy-paste-ready lines: plain text that survives WhatsApp/SMS/Instagram formatting (emoji support, line breaks, character counts), grouped by recipient.','text formatting across messaging platforms'),
 149:('E','propose-day-quotes-one-line','en','Only one-liners (each under 12 words, counted) by use: status, card, caption, text.','brevity and message memorability'),
 228:('E','propose-day-quotes-long','en','Long quotes / paragraphs (80-200 words, counted) for a letter or long message, by relationship, plus how to write your own.','expressive writing and romantic letters'),
 122:('E','propose-day-emotional-quotes','en','Emotional lines for heavy moments (after a fight, far away, after a loss, re-proposing after a hard year), with a support line where needed.','emotional disclosure and relationship repair'),
 153:('E','propose-day-quotes-one-sided-love','en','Lines for one-sided love: what to send (or keep), how to confess without pressure, how to accept a no and move on; mental-health support line.','unrequited love'),
 152:('F','propose-day-quotes-ex-girlfriend','en','Decision guide first (should you message an ex?), then respectful lines only for good-terms exes; no guilt or pressure; when not to (labelled suggestion).','post-breakup contact and recovery'),
 233:('F','propose-day-quotes-ex-boyfriend','en','Same decision-first approach for an ex-boyfriend, with distinct lines and research on getting back together (relationship cycling).','on-again/off-again relationships'),
 231:('F','propose-day-quotes-best-friend-girl','en','Lines for a female best friend: platonic and funny friendship-proposal lines, plus the separate case of confessing feelings to her; distinct from live wishes-for-friends.','cross-sex friendship'),
 216:('F','propose-day-quotes-daughter-mother','en','From a mother to her daughter on Propose Day: self-worth lines, "choose someone who chooses you" advice, by daughter\'s age; no romance wording towards the daughter.','mother-daughter communication about relationships'),
 148:('F','propose-day-quotes-after-marriage','en','Quotes for married couples (after marriage), by years married and situation; re-proposal angle; distinct from wife/husband head pages.','marital satisfaction over time'),
 146:('G','propose-day-anniversary-quotes-husband','en','When Propose Day is also your proposal anniversary: lines for a husband by years since he proposed (or you did), with a memory prompt.','anniversary rituals and couple memory'),
 144:('G','propose-day-anniversary-quotes-wife','en','Proposal-anniversary lines for a wife by years since the proposal, with how to recreate the moment.','reminiscence and relationship satisfaction'),
 209:('G','propose-day-quotes-husband-hindi','hi','Hindi lines for a husband (aap/tum choice), by marriage stage, Devanagari + Roman + gloss; distinct from live wife-in-hindi and husband wishes.','spousal address forms in Hindi'),
 170:('G','propose-day-quotes-husband-marathi','mr','Marathi lines for a husband (aho address explained from a dictionary), by stage, Devanagari + Roman + gloss.','spousal address forms in Marathi'),
 167:('G','propose-day-quotes-husband-kannada','kn','Kannada lines for a husband (Kannada script + Roman + gloss, Kittel-checked), by stage; distinct from live Kannada quotes/lines.','spousal address in Kannada'),
 52:('H','propose-day-shayari-hindi','hi','Original Hindi shayari for Propose Day (2- and 4-line), metre explained simply, Devanagari + Roman + gloss; distinct from live propose-girlfriend-shayari.','Hindi-Urdu poetic forms'),
 53:('H','propose-day-shayari-english','hi-Latn','Roman-script shayari and English couplets for people who cannot read Devanagari; original only, rhyme schemes shown.','transliteration and Roman-script Hindi online'),
 35:('H','propose-day-shayari-urdu','ur','Urdu shayari in Nastaliq + Roman + gloss; PD Ghalib/Mir/Iqbal only if fetched; original shers labelled.','classical Urdu ghazal and the sher'),
 179:('H','propose-day-shayari-2-line','hi','Only two-line shers, counted, grouped by mood, radif/qafiya explained from a dictionary or PD source.','the couplet (sher) as a form'),
 188:('H','propose-day-shayari-love','hi','Love shayari for a partner (not the first ask - that is the girlfriend shayari page), by stage of the relationship.','romantic love in Hindi-Urdu poetry'),
 68:('I','propose-day-shayari-husband','hi','Shayari for a husband by situation (away for work, after a fight, new parents), Devanagari + Roman + gloss.','spousal appreciation and reconciliation'),
 70:('I','propose-day-shayari-wife','hi','Shayari for a wife, by what she carried this year, Devanagari + Roman + gloss; distinct from live wife-in-hindi quotes.','household labour recognition'),
 129:('I','propose-day-shayari-boyfriend','hi','Shayari for a boyfriend, by stage and mood, Devanagari + Roman + gloss.','romantic expression by women in Hindi poetry'),
 218:('I','propose-day-shayari-best-friend','hi','Dosti shayari for Propose Day (platonic, funny, the confession case kept separate).','friendship in Hindi-Urdu poetry'),
 210:('I','propose-day-shayari-long-distance-relationship','hi','LDR shayari (doori, intezaar) by distance type, Devanagari + Roman + gloss, with a call-timing note (Python zoneinfo).','longing and separation (viraha)'),
 137:('J','propose-day-shayari-marathi','mr','Marathi shayari/charoli for Propose Day, Devanagari + Roman + gloss, Molesworth/Vaze checks.','Marathi poetic forms (charoli)'),
 185:('J','propose-day-shayari-bengali','bn','Bengali shayari-style couplets (Bengali script + Roman + gloss); Tagore only if PD text fetched.','Bengali romantic poetry'),
 201:('J','propose-day-shayari-punjabi','pa','Punjabi shayari in Gurmukhi + Roman + gloss; PD Punjabi poets only if fetched; distinct from live Punjabi quotes.','Punjabi romantic poetry'),
 197:('J','propose-day-quotes-girlfriend-kannada','kn','Kannada lines for a girlfriend (Kannada script + Roman + gloss, Kittel-checked); distinct from live Kannada quotes and love-proposal-lines-in-kannada.','Kannada romantic address'),
 46:('J','propose-day-gifts-her','en','Gifts for her when you are proposing marriage on Propose Day (fiancee-to-be): ring alternatives, keepsakes, budget bands (EST); distinct from live girlfriend gift page.','commitment signalling with gifts'),
}

def disk():
    out = {}
    for f in glob.glob(R + '*/blogs/*.json'):
        b = f.split('/')[2]
        if b.startswith('2026-12-20-propose'): continue
        out.setdefault(os.path.basename(f)[:-5], b)
    return out
DISK = disk()
def toks(s): return set(t for t in s.replace('-', ' ').split() if t not in STOP)
OTHER = ['hug','kiss','promise','teddy','chocolate','rose']
def analogs(slug):
    t = toks(slug); best = []
    for s, b in DISK.items():
        if 'propos' not in s: continue
        o = len(t & toks(s))
        if o: best.append((o, -len(toks(s) ^ t), f'{b}/{s}'))
    best.sort(reverse=True)
    out = [x[2] for x in best[:3]]
    # same-format twin from another Valentine-week day (structure-copy check)
    if slug.startswith('propose-day-'):
        rest = slug[len('propose-day-'):]
        for d in OTHER:
            tw = f'{d}-day-{rest}'
            if tw in DISK: out.append(f'{DISK[tw]}/{tw}'); break
    return out

src = {}
for k in ['propose-B1','propose-B2','propose-B3','propose-B4','propose-B5']:
    for x in SRC[k]: src.setdefault(x['rank'], dict(x, src=k))
live = set(json.load(open('content/keywords/live-blog-slugs.json'))) if os.path.exists('content/keywords/live-blog-slugs.json') else set()
BRIEF = open('/private/tmp/claude-501/s/762065467229/scratchpad/propose-brief-template.md').read()
ALL = {**{('b1', r): v for r, v in B1.items()}, **{('b2', r): v for r, v in B2.items()}}
allslugs = [v[1] for v in ALL.values()]
assert len(allslugs) == 100 and len(set(allslugs)) == 100, len(set(allslugs))
clash = [s for s in allslugs if s in DISK]
assert not clash, clash
for b, TABLE, name in (('b1', B1, 'Batch 1 (50 blogs)'), ('b2', B2, 'Batch 2 (50 blogs)')):
    ID = f'2026-12-20-propose-{b}'; SIS = f'2026-12-20-propose-{"b2" if b == "b1" else "b1"}'
    rows = []
    for rank, (w, slug, lang, angle, ph) in TABLE.items():
        x = src[rank]
        rows.append(dict(n=rank, writer=w, keyword=x['keyword'], anchorKeyword=x['keyword'], slug=slug, angle=angle,
                         phenomenon=ph, language=lang, templateUrls=T, priorOverlap=analogs(slug),
                         planBand=x['band'], weakTop10=x['weak'], planAction=x['action'], sourcePlanBatch=x['src']))
    everything = [(bb, v[1], v[0]) for (bb, r), v in ALL.items()]
    for r in rows:
        r['siblings'] = sorted(f'{"2026-12-20-propose-"+bb}/{s}' for bb, s, w in everything if s != r['slug'] and
                               ((bb == b and w == r['writer']) or len(toks(s) & toks(r['slug'])) >= 2))
    assert len(rows) == 50
    D = R + ID + '/'
    json.dump({'batchId': ID, 'source': 'content/keywords/2026-10-21-valentine-week/batches/PLAN.json propose-B1..B5',
               'why': 'new-page rows, one per cluster, cannibalising rows dropped; plus distinct improve-existing rows (ORCH-NOTES.md)', 'rows': rows},
              open(D + 'PLAN.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({'kind': 'blog-automation/batch', 'id': ID, 'name': f'Propose Day 2027 — {name}', 'branch': 'batch/2026-12-20-propose-b1-b2',
               'createdAt': '2026-12-20', 'keywords': [r['keyword'] for r in rows], 'blogs': [r['slug'] for r in rows]},
              open(D + 'batch.json', 'w'), ensure_ascii=False, indent=1)
    open(D + 'BRIEF.md', 'w').write(BRIEF.replace('{ID}', ID).replace('{SISTER}', SIS).replace('{NAME}', name))
    print(ID, len(rows), 'writers', sorted({r['writer'] for r in rows}))
