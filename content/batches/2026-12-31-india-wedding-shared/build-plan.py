# Builds the 12 India wedding batches 2026-12-31-india-wedding-b{1..12} (600 posts) from the keyword run
# content/keywords/2026-12-31-india-wedding/batches/wed-b<n>-*.csv (keyword column verbatim).
# Run from the repo root:  python3 content/batches/2026-12-31-india-wedding-shared/build-plan.py
import csv, glob, json, os, re
R = 'content/batches/'
SH = R + '2026-12-31-india-wedding-shared/'
SCAF = R + '2026-12-26-us-sorry-b4/'
KW = 'content/keywords/2026-12-31-india-wedding/batches/'
BRANCH = 'batch/2026-12-31-india-wedding'
S = 'https://subhsandesh.in'
TPL = open(SH + 'brief-template.md').read()
LIVE = set(l.split('\t')[0] for l in open(SH + 'live-blog-posts.tsv').read().split('\n')[1:] if l)
EXIST = set(open(SH + 'all-existing-slugs.txt').read().split())
NAMES = dict(re.findall(r'^## (/[a-z0-9-]+) — (.+)$', open(SH + 'wedding-template-spec.md').read(), re.M))
assert len(NAMES) == 21, len(NAMES)
F = {
 'occ': '- Occasion-dated pages, every festival plus every wedding type, are 144 of 3,894 pages, 3.7%; the platform is 96.3% romantic and everyday pages — measured 2026-09-09',
 'phone': '- 48.3% of shared pages are opened on a phone (27,725 of 57,456 views) — measured 2026-09-24',
 'pwd': '- 38.5% of creators password-protect their page before sharing it (2,000 of 5,199) — measured 2026-09-24',
 'pub': '- 90.9% of started pages are actually published and shared (4,724 of 5,199) — measured 2026-09-24',
 'views': '- Average views per created page: 11.1 — measured 2026-09-24',
}
GEN = ['/wedding-invitation-premium', '/wedding-invitation']
# per batch: theme name, default mandatory, default related, phenomenon seed
B = {
 1: ('Hindi belt & North India shaadi card wording', ['/wedding-shaadi', '/shaadi-card', '/wedding-invitation-premium'], ['/royal-wedding-invitation', '/palace-door-wedding-invitation', '/reception'], 'north Indian Hindu wedding invitation customs kinship'),
 2: ('West India: Marathi, Gujarati, Rajasthani & Marwari', ['/marathi-wedding-invitation', '/wedding-invitation-premium', '/royal-wedding-invitation'], ['/palace-door-wedding-invitation', '/garden-wedding-invitation', '/shaadi-card'], 'western Indian wedding rituals Maharashtra Gujarat Rajasthan'),
 3: ('East India: Bengali, Odia, Assamese, Bihari, Pahadi & Nepali', ['/wedding-invitation-premium', '/royal-wedding-invitation', '/floral-wedding-invitation'], ['/wedding-shaadi', '/reception', '/shaadi-card'], 'eastern Indian wedding rituals Bengal Odisha Assam Bihar'),
 4: ('South India: Tamil', ['/tamil-wedding-invitation', '/lotus-wedding-invitation', '/wedding-invitation-premium'], ['/reception', '/telugu-wedding-invitation', '/kannada-wedding-invitation', '/malayalam-wedding-invitation'], 'Tamil wedding rituals kinship invitation customs'),
 5: ('South India: Telugu, Kannada & Kerala', ['/lotus-wedding-invitation', '/wedding-invitation-premium'], ['/reception', '/tamil-wedding-invitation', '/telugu-wedding-invitation', '/kannada-wedding-invitation', '/malayalam-wedding-invitation'], 'south Indian wedding rituals Telugu Kannada Kerala'),
 6: ('Christian weddings across India', ['/christian-wedding', '/christian-wedding-2', '/christian-wedding-invitation'], ['/reception', '/floral-wedding-invitation'], 'Christian marriage India church wedding customs'),
 7: ('Muslim weddings: Nikah, Walima & Urdu wording', ['/muslim-wedding-invitation', '/garden-wedding-invitation', '/wedding-invitation-premium'], ['/reception', '/floral-wedding-invitation'], 'Muslim marriage nikah walima customs South Asia'),
 8: ('Sikh, Jain, Buddhist, Parsi, inter-faith & court marriage', ['/wedding-invitation-premium', '/wedding-invitation'], ['/reception', '/floral-wedding-invitation'], 'religious minority marriage rituals India'),
 9: ('Wedding functions: haldi, mehndi, sangeet, engagement, tilak, roka', ['/wedding-invitation-premium', '/floral-wedding-invitation', '/shaadi-card'], ['/wedding-shaadi', '/reception'], 'Indian pre-wedding ceremonies haldi mehndi sangeet ritual'),
 10: ('Digital invitations: WhatsApp, video, link & website', ['/wedding-invitation', '/wedding-invitation-premium', '/shaadi-card'], ['/royal-wedding-invitation', '/palace-door-wedding-invitation', '/reception'], 'WhatsApp family groups digital invitations India'),
 11: ('Digital trends: AI, caricature, QR, maps, RSVP & themes', ['/wedding-invitation', '/wedding-invitation-premium', '/shaadi-card'], ['/garden-wedding-invitation', '/floral-wedding-invitation', '/reception'], 'digital wedding invitation technology adoption India'),
 12: ('Planning & etiquette: reception, RSVP, save the date, NRI, dates', ['/wedding-invitation', '/wedding-invitation-premium', '/reception'], ['/shaadi-card', '/royal-wedding-invitation'], 'wedding guest etiquette India invitation timing'),
}
ROW_T = [  # keyword pattern -> template that must also be linked (added to mandatory)
 (r'tamil|kalyana pathirikai|thirumana|iyer|iyengar|chettinad|nadar|nalangu|muhurtham|nichayathartham', '/tamil-wedding-invitation'),
 (r'telugu|pelli|nischitartham|pellikuthuru|pellikoduku', '/telugu-wedding-invitation'),
 (r'kannada|maduve|lagna patrike|kodava|mangalore', '/kannada-wedding-invitation'),
 (r'malayalam|kerala|syro|knanaya', '/malayalam-wedding-invitation'),
 (r'marathi|lagna patrika|sakharpuda|maharashtra|gondhal|kelvan|simant|goan hindu', '/marathi-wedding-invitation'),
 (r'muslim|nikah|walima|urdu|islamic|bismillah|manjha|bohra|memon|dawat', '/muslim-wedding-invitation'),
 (r'sikh|anand karaj|gurdwara|gurudwara|gurmukhi|jago|jaggo|chunni|sukhmani|akhand path', '/sikh-wedding-invitation'),
 (r'christian|church|bible|catholic|holy matrimony|pentecostal|betrothal|csi', '/christian-wedding-invitation'),
 (r'court marriage|registered marriage|civil marriage|special marriage', '/court-marriage'),
 (r'reception|walima|bahubhoj|aashirwad|ashirwad|boubhat|bou bhat', '/reception'),
 (r'royal|palace|rajasthani|udaipur', '/royal-wedding-invitation'),
 (r'mughal|garden', '/garden-wedding-invitation'),
 (r'floral|flower|boho|haldi|mehndi|mehendi', '/floral-wedding-invitation'),
 (r'animated|gif', '/shaadi-card'),
]
BLOG_RULES = [
 (r'engagement|sagai|ring ceremony|roka|rokka|betrothal|nischitartham|nichayathartham|sakharpuda', ['engagement-gift-for-couple', 'how-to-propose-for-engagement']),
 (r'gujarati|kankotri|garba', ['garba-invitation-card-in-gujarati']),
 (r'marathi|lagna patrika', ['dandiya-invitation-in-marathi']),
 (r'ganesh|ganpati|ganeshaya', ['ganpati-invitation-card']),
 (r'hindi|shadi|shaadi|vivah', ['navratri-invitation-message-in-hindi']),
 (r'rsvp|regret|attend|etiquette|boss|colleague|manager|hr\b|should', ['sorry-message-not-attending-wedding']),
 (r'whatsapp', ['whatsapp-birthday-invitation-template']),
 (r'floral|flower|haldi|mehndi', ['digital-floral-invitation']),
 (r'countdown|save the date|date|muhurat|muhurtham', ['romantic-countdown-link-creator-for-upcoming-wedding-day']),
 (r'parents|arranged|love marriage|inter', ['how-to-tell-parents-about-marriage', 'proposal-ideas-arranged-marriage']),
]
DEF_BLOGS = ['what-is-a-digital-invitation', 'wedding-wish-page-online', 'aesthetic-beige-wedding-memory-wall-builder', 'romantic-countdown-link-creator-for-upcoming-wedding-day']
for _, bl in BLOG_RULES:
    for b in bl: assert b in LIVE, b
for b in DEF_BLOGS: assert b in LIVE, b
STOP = {'for', 'in', 'the', 'a', 'an', 'of', 'to', 'with', 'and', 'on', 'my', 'your', 'is', 'how', 'what', 'from', 'by'}
def slugify(kw):
    w = [x for x in re.sub(r"[^a-z0-9 ]", ' ', kw.lower().replace("'", '')).split() if x not in STOP]
    s = '-'.join(w)
    while len(s) > 60: w = w[:-1]; s = '-'.join(w)
    return s
def intent(kw, given):
    if re.search(r'video|maker|online|app|link|website|digital|e invite|e-invite|qr|generator|create|kaise banaye|banaye', kw): return 'create'
    if re.search(r'meaning|kya hota|what is|why|explained|rituals|list|difference|timing|dates|muhurat|muhurtham|menu|wear|how long|when', kw): return 'info'
    return given or 'wording'
JOB = {
 'create': "The reader wants to MAKE and SEND an invitation now: give a step-by-step (what details to collect, wording to paste, how to share on WhatsApp), an honest comparison of printed card vs PDF/image vs one-link page (₹ EST), then show how the linked templates do it — exactly per wedding-template-spec.md.",
 'wording': "The reader wants READY-TO-USE wording: give original, copyable lines sorted by who is inviting (parents, couple, siblings) and by tone, with the exact structure of the card (invocation, hosts, couple, functions, venue, RSVP), transliteration + meaning for any regional lines, then the one-link digital version via the linked templates.",
 'info': "The reader wants to UNDERSTAND (meaning, rituals, order, dates, etiquette): answer precisely with sourced facts, then turn it into invitation practice (what to write on the card for this function/date) and show the linked templates as the way to invite everyone in one link.",
 'ideas': "The reader wants IDEAS: give specific, original ideas sorted by budget/time/style with real examples, then the linked templates.",
 'etiquette': "The reader wants to know the RIGHT WAY to invite: concrete rules with timings (weeks before), scripts for each relationship, mistakes to avoid, then the linked templates.",
}
seen = set()
os.makedirs(SH, exist_ok=True)
ALLIDS = [f'2026-12-31-india-wedding-b{n}' for n in B]
tok = lambda s: set(t for t in re.findall(r'[a-z0-9]+', s) if t not in STOP and t not in {'wedding', 'invitation', 'card', 'marriage', 'message', 'shadi'})
for n, (theme, mand0, rel0, phen) in B.items():
    f = glob.glob(KW + f'wed-b{n}-*.csv'); assert len(f) == 1, n
    rs = list(csv.DictReader(open(f[0])))
    assert len(rs) == 50
    # writers: greedy similarity clusters of 5
    pool = rs[:]; groups = []
    while pool:
        seed = pool.pop(0); t = tok(seed['keyword'])
        pool.sort(key=lambda r: -len(t & tok(r['keyword'])))
        groups.append([seed] + pool[:4]); pool = pool[4:]
    ID = f'2026-12-31-india-wedding-b{n}'
    D = R + ID + '/'
    os.makedirs(D + 'blogs', exist_ok=True); os.makedirs(D + 'research', exist_ok=True)
    rows = []; i = 0
    for wi, g in enumerate(groups):
        w = 'ABCDEFGHIJ'[wi]
        for r in g:
            i += 1
            kw = r['keyword'].strip()
            slug = slugify(kw)
            k = 2
            while slug in seen or slug in EXIST or slug in LIVE: slug = slugify(kw) + f'-guide' if k == 2 else slugify(kw) + f'-{k}'; k += 1
            assert len(slug) <= 66, slug
            seen.add(slug)
            mand = list(mand0)
            extra = [t for p, t in ROW_T if re.search(p, kw)]
            # row-specific templates go first in mandatory (court-marriage only as related keepsake)
            for t in extra:
                if t == '/court-marriage': continue
                if t not in mand: mand.insert(0, t)
            mand = mand[:4]
            if n == 5 and not any(t in mand for t in ['/telugu-wedding-invitation', '/kannada-wedding-invitation', '/malayalam-wedding-invitation']):
                mand.insert(0, '/telugu-wedding-invitation' if 'telugu' in kw else '/kannada-wedding-invitation' if 'kannada' in kw else '/malayalam-wedding-invitation')
            rel = [t for t in rel0 + extra if t not in mand]
            rel = list(dict.fromkeys(rel))[:max(0, 7 - len(mand))]
            for t in mand + rel: assert t in NAMES, (slug, t)
            assert len(mand) + len(rel) <= 7, slug
            bl = []
            for p, lst in BLOG_RULES:
                if re.search(p, kw): bl += lst
            bl += DEF_BLOGS[i % 4:] + DEF_BLOGS[:i % 4]
            bl = list(dict.fromkeys(bl))[:3]
            it = intent(kw, r['intent'])
            rows.append(dict(n=i, writer=w, keyword=kw, anchorKeyword=kw, slug=slug, language='en-IN', intent=it,
              angle=JOB.get(it, JOB['wording']) + f" Primary template for this keyword: {NAMES[mand[0]]} ({mand[0]}). Research evidence: {r['evidence_type'][:120]}; seen at {r['source_url'][:160]}. Estimated volume {r['est_volume']}, KD {r['weakness_count']}.",
              phenomenon=phen, templateUrls=[S + x for x in mand + rel], mandatory=[S + x for x in mand], related=[S + x for x in rel],
              templateNames={x: NAMES[x] for x in mand + rel}, blogLinks=bl, priorOverlap=[],
              keywordSource='content/keywords/2026-12-31-india-wedding (India autocomplete gl=in + research agents)'))
    for r in rows:
        r['siblings'] = sorted(f'{ID}/{o["slug"]}' for o in rows if o['slug'] != r['slug'] and
                               (o['writer'] == r['writer'] or len(tok(o['keyword']) & tok(r['keyword'])) >= 2))
    nb = f'Batch {n} (50 blogs) — {theme}'
    json.dump({'batchId': ID, 'source': 'India wedding keyword run 2026-12-31 (see build-plan.py header)', 'rows': rows},
              open(D + 'PLAN.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({'kind': 'blog-automation/batch', 'id': ID, 'name': f'India Wedding — {nb}', 'branch': BRANCH,
               'createdAt': '2026-12-31', 'keywords': [r['keyword'] for r in rows], 'blogs': [r['slug'] for r in rows]},
              open(D + 'batch.json', 'w'), ensure_ascii=False, indent=1)
    sis = ', '.join(x for x in ALLIDS if x != ID)
    note = (f"For this batch the base set is {', '.join(NAMES[x] + ' (' + x + ')' for x in mand0)}; rows add their own regional/faith "
            "template where the keyword names one. Your row's `mandatory` list is binding — link each exactly once by full name.")
    b = (TPL.replace('{ID}', ID).replace('{TOPIC}', 'Wedding invitations').replace('{NAME}', nb).replace('{SISTER}', sis)
         .replace('{CATEGORY}', 'big-fat-weddings').replace('{MANDATORY_NOTE}', note)
         .replace('{FACTS}', '\n'.join('  ' + F[k] for k in ['phone', 'pwd', 'pub', 'views', 'occ'])))
    open(D + 'BRIEF.md', 'w').write(b)
    for fn in ['capcheck.mjs', 'jcheck.mjs', 'findpapers.mjs', 'ngram.mjs']:
        s = open(SCAF + fn).read().replace('2026-12-26-us-sorry-b4', ID)
        if fn == 'ngram.mjs':
            s = s.replace("/(birthday|bouquet|flower|sorry|apolog|forgive|-us-)/", "/(wedd|marri|shaadi|shadi|invit|nikah|ganesh|navratri|garba|dandiya|-india-)/")
        open(D + fn, 'w').write(s)
    open(D + 'WRITER.md', 'w').write(open(SH + 'writer-template.md').read().replace('{ID}', ID))
    open(D + 'REMEDIATE.md', 'w').write(open(SH + 'remediate-template.md').read().replace('{ID}', ID).replace('{CATEGORY}', 'big-fat-weddings'))
    cfg = json.load(open(SCAF + 'verify.config.json'))
    cfg['mandatoryLinks'] = []
    cfg['capExemptDomains'] = [d for d in cfg['capExemptDomains'] if 'drikpanchang' not in d] + ['indiacode.gov.in', 'www.indiacode.gov.in', 'indiacode.nic.in', 'www.indiacode.nic.in']
    cfg.pop('oneOfLinks', None)
    cfg['maxLinks'] = 7
    cfg['_why'] = f'{ID} (2026-12-31): owner rule — every post links all related wedding templates (row PLAN `mandatory`, checked per row in the orchestrator sweep) + related; body template links capped at 7.'
    json.dump(cfg, open(D + 'verify.config.json', 'w'), ensure_ascii=False, indent=2)
    print(ID, len(rows))
print('total', len(seen))
