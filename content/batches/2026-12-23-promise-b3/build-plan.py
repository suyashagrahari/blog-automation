# Builds PLAN.json + batch.json + BRIEF.md (+ scaffold copies) for the nine batches
# 2026-12-23-{promise,hug,kiss}-b{3,4,5} (450 posts: 150 Promise Day, 150 Hug Day, 150 Kiss Day).
# Rows: content/batches/2026-12-23-<day>-b3/rows.py (B3/B4/B5), curated 2026-12-23 by per-day planners from the ac-<day>-*
# autocomplete harvests, keeping only sub-intents no live (live-slugs-1220.json) or on-disk post serves.
# Run from the repo root:  python3 content/batches/2026-12-23-promise-b3/build-plan.py
import json, glob, os, runpy
R = 'content/batches/'
HERE = R + '2026-12-23-promise-b3/'
SP = '/private/tmp/claude-501/s/122292859171/scratchpad'
LIVE = set(json.load(open(SP + '/live-slugs-1220.json')))
BRANCH = 'batch/2026-12-23-promise-hug-kiss-b3-b5'
SCAF = R + '2026-12-20-propose-b1/'
DAYS = {
    'promise': ('Promise Day', ('promise',), '2026-12-22-rose-b4/REMEDIATE.md'),
    'hug': ('Hug Day', ('hug',), '2026-12-22-rose-b4/REMEDIATE.md'),
    'kiss': ('Kiss Day', ('kiss',), '2026-12-22-rose-b4/REMEDIATE.md'),
}
DB = {d: json.load(open(R + f'2026-12-23-{d}-b3/day-block.json'))[d] for d in ('promise','hug','kiss')}
TPL = open(HERE + 'brief-template.md').read()
ALLIDS = [f'2026-12-23-{d}-b{n}' for d in DAYS for n in (3, 4, 5)]
NEW = set(ALLIDS)

def disk():
    out = {}
    for f in glob.glob(R + '*/blogs/*.json'):
        b = f.split('/')[2]
        if b in NEW: continue
        out.setdefault(os.path.basename(f)[:-5], b)
    return out
DISK = disk()
GEN = {'day','happy','for','the','a','in','of','and','on','to','with','2027','my','your','par','de','ka','ke','quotes','wishes',
       'images','messages','message','how','lines','status','captions','caption','shayari'}

seen = set()
for day, (DAY, pats, rem_src) in DAYS.items():
    rows_py = runpy.run_path(R + f'2026-12-23-{day}-b3/rows.py', run_name='rows')
    STOP = GEN | set(pats)
    toks = lambda s: set(t for t in s.replace('-', ' ').split() if t not in STOP)
    EXIST = sorted(s for s in set(DISK) | LIVE if any(p in s for p in pats))
    def analogs(slug):
        t = toks(slug); best = []
        for s in EXIST:
            o = len(t & toks(s))
            if o: best.append((o, -len(toks(s) ^ t), s))
        best.sort(reverse=True)
        return [f'{DISK[s]}/{s}' if s in DISK else f'LIVE https://subhsandesh.in/blog/{s}' for _, _, s in best[:3]]
    T = [f'https://subhsandesh.in/happy-{day}-day', f'https://subhsandesh.in/happy-{day}-day-premium', f'https://subhsandesh.in/happy-{day}-day-ultra']
    dt = DB[day]
    for n, key in ((3, 'B3'), (4, 'B4'), (5, 'B5')):
        ID = f'2026-12-23-{day}-b{n}'
        ROWS = rows_py[key]; theme = rows_py['THEME_' + key]
        nb = f'Batch {n} (50 blogs) — {theme}'
        assert len(ROWS) == 50 and all(sum(1 for r in ROWS if r[0] == w) == 5 for w in 'ABCDEFGHIJ'), ID
        for r in ROWS:
            s = r[1]
            assert s not in seen and s not in DISK and s not in LIVE and len(s) <= 60, (ID, s)
            seen.add(s)
        D = R + ID + '/'
        os.makedirs(D + 'blogs', exist_ok=True); os.makedirs(D + 'research', exist_ok=True)
        rows = []
        for i, (w, slug, lang, kw, angle, ph) in enumerate(ROWS, 1):
            rows.append(dict(n=i, writer=w, keyword=kw, anchorKeyword=kw, slug=slug, angle=angle, phenomenon=ph, language=lang,
                             templateUrls=T, priorOverlap=analogs(slug), keywordSource='google-autocomplete-harvest / valentine-week PLAN'))
        for r in rows:
            r['siblings'] = sorted(f'{ID}/{o["slug"]}' for o in rows if o['slug'] != r['slug'] and
                                   (o['writer'] == r['writer'] or len(toks(o['slug']) & toks(r['slug'])) >= 2))
        json.dump({'batchId': ID, 'source': f'{DAY} autocomplete harvests + valentine-week PLAN (see build-plan.py header)', 'rows': rows},
                  open(D + 'PLAN.json', 'w'), ensure_ascii=False, indent=1)
        json.dump({'kind': 'blog-automation/batch', 'id': ID, 'name': f'{DAY} 2027 — {nb}', 'branch': BRANCH,
                   'createdAt': '2026-12-23', 'keywords': [r['keyword'] for r in rows], 'blogs': [r['slug'] for r in rows]},
                  open(D + 'batch.json', 'w'), ensure_ascii=False, indent=1)
        open(D + f'existing-{day}-slugs.txt', 'w').write('\n'.join(f'{s}\t{DISK.get(s, "LIVE only")}' for s in EXIST) + '\n')
        sis = ', '.join(i for i in ALLIDS if i != ID)
        b = TPL.replace('{LIVEBLOCK}', dt['live']).replace('{CALLINKS}', dt['cal'])
        b = b.replace('{ID}', ID).replace('{SISTER}', sis).replace('{NAME}', nb).replace('{DAY}', DAY).replace('{DAYLOWER}', day)
        open(D + 'BRIEF.md', 'w').write(b)
        for f in ['capcheck.mjs', 'jcheck.mjs', 'findpapers.mjs', 'ngram.mjs', 'WRITER.md', 'template-spec.md']:
            s = open(SCAF + f).read().replace('2026-12-20-propose-b1', ID).replace('762065467229', '122292859171')
            if f == 'WRITER.md':
                s = s.replace('Propose Day', DAY)
                assert 'ropos' not in s, s
            open(D + f, 'w').write(s)
        # REMEDIATE: rose-b3 / teddy-b3 file with this day's tiers, date and rules.
        src = R + rem_src; srcid = rem_src.split('/')[0]
        s = open(src).read().replace(srcid, ID)
        L = s.split('\n')
        def sub(prefix_contains, new):
            k = [i for i, l in enumerate(L) if prefix_contains in l]
            assert len(k) == 1, (prefix_contains, k); L[k[0]] = new
        sub('every post must link ALL THREE', f'  - Templates (owner requirement): every post must link ALL THREE {DAY} tiers by full name in the body —')
        k = [i for i, l in enumerate(L) if '-day-ultra) — and' in l]; assert len(k) == 1; L[k[0]] = '    ' + dt['rem'][0] + ' — and'
        sub('2027 = ', f'  - {dt["rem"][1]}. Never print another date for it.')
        k = [i for i, l in enumerate(L) if l.startswith('    - ') and ('belongs to' in l)]; assert len(k) == 1; L[k[0]] = '    - ' + dt['rem'][3]
        k = [i for i, l in enumerate(L) if ('colour meanings' in l or 'Gift rows:' in l) and l.startswith('  - ')]; assert len(k) == 1, k; L[k[0]] = '  - ' + dt['rem'][2]
        s = '\n'.join(L)
        s = s.replace('## Batch-specific remediation items', '## Batch-specific remediation items\n\n- Propose b3–b5 lessons: cut any forced facts.md figure; template descriptions only in template-spec words (no invented voice/recording/countdown); at least 3 outbound sources; exact public-domain quotes.\n', 1)
        open(D + 'REMEDIATE.md', 'w').write(s)
        cfg = json.load(open(SCAF + 'verify.config.json'))
        cfg['mandatoryLinks'] = [f'/happy-{day}-day', f'/happy-{day}-day-premium', f'/happy-{day}-day-ultra']
        cfg['_why'] = f'{DAY} ({ID}, 2026-12-22): owner rule — every post links all three {DAY} tiers exactly once.'
        json.dump(cfg, open(D + 'verify.config.json', 'w'), ensure_ascii=False, indent=2)
        print(ID, len(rows), 'existing', len(EXIST))
print('total', len(seen))
