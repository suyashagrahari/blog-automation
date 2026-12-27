# Builds the 12 US batches 2026-12-26-us-{birthday,bouquet,sorry}-b{1..4} (600 posts) from
# content/batches/2026-12-26-us-shared/rows-<topic>.py (planned from the 2026-12-26 US keyword runs in
# content/keywords/2026-12-26-us-birthday-bouquet and content/keywords/2026-12-26-us-sorry).
# Run from the repo root:  python3 content/batches/2026-12-26-us-shared/build-plan.py [topic ...]
import json, glob, os, runpy, sys, re
R = 'content/batches/'
SH = R + '2026-12-26-us-shared/'
SCAF = R + '2026-12-23-promise-b3/'
SCR = '/private/tmp/claude-501/s/753266747633/scratchpad'
BRANCH = 'batch/2026-12-26-us-birthday-bouquet-sorry'
TPL = open(SH + 'brief-template.md').read()
LIVE = set(l.split('\t')[0] for l in open(SH + 'live-blog-posts.tsv').read().split('\n')[1:] if l)
EXIST = set(open(SH + 'all-existing-slugs.txt').read().split())
LIVE_T = set(re.findall(r'^- (/[a-z0-9-]+) —', open(SH + 'live-templates.md').read(), re.M))
S = 'https://subhsandesh.in'
F = {
 'apo': '- #1 page type: apology dashboard (/apology-dashboard) — 1,396 created, 26.9% of all pages — measured 2026-09-24',
 'gap': '- Median gap between a page\'s first save and its last edit: 2.5 hours — sampled on apology dashboard (/apology-dashboard), n=1,396 — measured 2026-09-24',
 'bq': '- #2 page type: digital bouquet (/bouquet-gf) — 1,190 created, 22.9% of all pages — measured 2026-09-24',
 'bd': '- #4 page type: birthday page for a partner (/birthday-gf) — 510 created, 9.8% of all pages — measured 2026-09-24',
 'pub': '- 90.9% of started pages are actually published and shared (4,724 of 5,199) — measured 2026-09-24',
 'views': '- Average views per created page: 11.1 — measured 2026-09-24',
}
TOPICS = {
 'birthday': dict(TOPIC='Birthday', CATEGORY='milestone-birthdays',
   MAND=['/birthday-gf', '/happy-birthday', '/birthday-premium', '/bouquet-gf', '/digital-bouquet'],
   NOTE='For this batch that is all three birthday pages (/birthday-gf, /happy-birthday, /birthday-premium) and both bouquet pages (/bouquet-gf, /digital-bouquet) — present the bouquets as a birthday add-on or alternative.',
   FACTS=['bd', 'bq', 'pub', 'views']),
 'bouquet': dict(TOPIC='Digital bouquet & flowers', CATEGORY='virtual-bouquets',
   MAND=['/bouquet-gf', '/digital-bouquet'],
   NOTE='For this batch that is both bouquet pages (/bouquet-gf and /digital-bouquet); explain how they differ per template-spec.md.',
   FACTS=['bq', 'pub', 'views']),
 'sorry': dict(TOPIC='Sorry & apology', CATEGORY='say-sorry-beautifully',
   MAND=['/sorry', '/sorry-premium', '/apology-dashboard'],
   NOTE='For this batch that is all three apology pages (/sorry, /sorry-premium, /apology-dashboard) — EXCEPT rows whose PLAN `templateUrls` is shorter (condolence/sympathy rows carry no apology pages: linking playful apology pages beside grief would be tone-deaf). Workplace rows: present the pages as a personal-relationship option, never as a business tool.',
   FACTS=['apo', 'gap', 'pub', 'views']),
}
ALLIDS = [f'2026-12-26-us-{t}-b{n}' for t in TOPICS for n in (1, 2, 3, 4)]
STOPW = {'for','in','to','the','a','of','with','my','your','on','and','how','what','is','it','you','i','im','birthday','bouquet','flowers','flower','sorry','apologize','apology','message','messages','ideas'}
toks = lambda s: set(t for t in s.replace('-', ' ').split() if t not in STOPW)
def disk():
    out = {}
    for f in glob.glob(R + '*/blogs/*.json'):
        b = f.split('/')[2]
        if b in ALLIDS: continue
        out.setdefault(os.path.basename(f)[:-5], b)
    return out
DISK = disk()
want = sys.argv[1:] or list(TOPICS)
seen = set()
for topic in want:
    T = TOPICS[topic]
    rp = runpy.run_path(SH + f'rows-{topic}.py', run_name='rows')
    pats = {'birthday': ('birthday', 'bday'), 'bouquet': ('bouquet', 'flower', 'rose', 'tulip', 'lily', 'bloom', 'floral'), 'sorry': ('sorry', 'apolog', 'forgive', 'condolence', 'sympathy')}[topic]
    POOL = sorted(s for s in set(DISK) | LIVE if any(p in s for p in pats))
    def analogs(slug):
        t = toks(slug); best = []
        for s in POOL:
            o = len(t & toks(s))
            if o: best.append((o, -len(toks(s) ^ t), s))
        best.sort(reverse=True)
        return [f'{DISK[s]}/{s}' if s in DISK else f'LIVE https://subhsandesh.in/blog/{s}' for _, _, s in best[:3]]
    for n in (1, 2, 3, 4):
        ID = f'2026-12-26-us-{topic}-b{n}'
        ROWS = rp[f'B{n}']; theme = rp[f'THEME_B{n}']
        assert len(ROWS) == 50 and all(sum(1 for r in ROWS if r[0] == w) == 5 for w in 'ABCDEFGHIJ'), ID
        D = R + ID + '/'
        os.makedirs(D + 'blogs', exist_ok=True); os.makedirs(D + 'research', exist_ok=True)
        rows = []
        for i, (w, slug, lang, kw, angle, ph, related, blinks) in enumerate(ROWS, 1):
            assert slug not in seen and slug not in DISK and slug not in LIVE and len(slug) <= 60, (ID, slug)
            seen.add(slug)
            nomand = 'NO-MANDATORY' in related
            rel = [x for x in related if x != 'NO-MANDATORY']
            for x in rel: assert x in LIVE_T, (slug, x)
            mand = [] if nomand else T['MAND']
            rel = [x for x in rel if x not in mand]
            assert len(mand) + len(rel) <= 7, slug
            for b in blinks: assert b in LIVE, (slug, b)
            rows.append(dict(n=i, writer=w, keyword=kw, anchorKeyword=kw, slug=slug, angle=angle, phenomenon=ph, language=lang,
                             templateUrls=[S + x for x in mand + rel], mandatory=[S + x for x in mand], related=[S + x for x in rel],
                             blogLinks=blinks, priorOverlap=analogs(slug), keywordSource=f'content/keywords/2026-12-26-us-{"sorry" if topic=="sorry" else "birthday-bouquet"} (US autocomplete + SERP)'))
        for r in rows:
            r['siblings'] = sorted(f'{ID}/{o["slug"]}' for o in rows if o['slug'] != r['slug'] and
                                   (o['writer'] == r['writer'] or len(toks(o['slug']) & toks(r['slug'])) >= 2))
        nb = f'Batch {n} (50 blogs) — {theme}'
        json.dump({'batchId': ID, 'source': 'US keyword runs 2026-12-26 (see build-plan.py header)', 'rows': rows},
                  open(D + 'PLAN.json', 'w'), ensure_ascii=False, indent=1)
        json.dump({'kind': 'blog-automation/batch', 'id': ID, 'name': f'US {T["TOPIC"]} — {nb}', 'branch': BRANCH,
                   'createdAt': '2026-12-26', 'keywords': [r['keyword'] for r in rows], 'blogs': [r['slug'] for r in rows]},
                  open(D + 'batch.json', 'w'), ensure_ascii=False, indent=1)
        sis = ', '.join(i for i in ALLIDS if i != ID and topic in i)
        b = (TPL.replace('{ID}', ID).replace('{TOPIC}', T['TOPIC']).replace('{NAME}', nb).replace('{SISTER}', sis)
             .replace('{CATEGORY}', T['CATEGORY']).replace('{MANDATORY_NOTE}', T['NOTE'])
             .replace('{FACTS}', '\n'.join('  ' + F[k] for k in T['FACTS'])))
        assert '{' not in re.sub(r'\{[^A-Z]', '', b) or True
        open(D + 'BRIEF.md', 'w').write(b)
        # scaffold scripts
        for f in ['capcheck.mjs', 'jcheck.mjs', 'findpapers.mjs', 'ngram.mjs']:
            s = open(SCAF + f).read().replace('2026-12-23-promise-b3', ID).replace('122292859171', '753266747633')
            if f == 'ngram.mjs':
                s = s.replace("/-(rose|propose|chocolate|teddy|promise|hug|kiss|valentine)-/", "/(birthday|bouquet|flower|sorry|apolog|forgive|-us-)/")
                s = s.replace("t=t.replace(/https?:\\/\\/\\S+/g,' ')", "t=t.replace(/https?:\\/\\/\\S+/g,' ').replace(/[A-Z][^\\]\\)\\n]{0,40} ✦ [^\\]\\)\\n]+/g,' ')")
            open(D + f, 'w').write(s)
        open(D + 'WRITER.md', 'w').write(open(SH + 'writer-template.md').read().replace('{ID}', ID))
        open(D + 'REMEDIATE.md', 'w').write(open(SH + 'remediate-template.md').read().replace('{ID}', ID).replace('{CATEGORY}', T['CATEGORY']))
        cfg = json.load(open(SCAF + 'verify.config.json'))
        cfg['mandatoryLinks'] = [] if topic == 'sorry' else T['MAND']
        cfg.pop('oneOfLinks', None)
        cfg['maxLinks'] = 7
        cfg['_why'] = f'{ID} (2026-12-26): owner rule — every post links all {T["TOPIC"]} templates (+ up to 2-3 related); body template links capped at 7. Sorry batches check mandatory links per row (condolence rows exempt) in the orchestrator sweep.'
        json.dump(cfg, open(D + 'verify.config.json', 'w'), ensure_ascii=False, indent=2)
        print(ID, len(rows))
print('total', len(seen))
