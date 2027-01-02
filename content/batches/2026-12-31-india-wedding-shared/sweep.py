# Orchestrator sweep for one India wedding batch. Run from the repo root:
#   python3 -I content/batches/2026-12-31-india-wedding-shared/sweep.py 2026-12-31-india-wedding-b1
# Prints structure problems, mandatory-link problems, factsUsed<3 count, verify-batch non-factsUsed fails, cap checks;
# writes /private/tmp/claude-501/s/753266747633/scratchpad/wed/sweeprows-<ID>.json for REPORT.md.
import json, os, re, subprocess, sys
ID = sys.argv[1]
D = f'content/batches/{ID}/'
SH = 'content/batches/2026-12-31-india-wedding-shared/'
LIVE = set(l.split('\t')[0] for l in open(SH + 'live-blog-posts.tsv').read().split('\n')[1:] if l)
TL = set(re.findall(r'^## (/[a-z0-9-]+) — ', open(SH + 'wedding-template-spec.md').read(), re.M))
plan = json.load(open(D + 'PLAN.json'))['rows']
prob, mandp, rows = [], [], []
fu = 0
for r in plan:
    s = r['slug']; p = D + 'blogs/' + s + '.json'
    if not os.path.exists(p): prob.append(f'{s}: MISSING'); continue
    try: j = json.load(open(p))
    except Exception as e: prob.append(f'{s}: bad JSON {e}'); continue
    a, m = j.get('article', {}), j.get('batchMeta', {})
    body = a.get('contentMarkdown', '')
    words = len(body.split()); faqs = len(a.get('faqs', []))
    if a.get('slug') != s: prob.append(f'{s}: article.slug={a.get("slug")}')
    if m.get('keyword') != r['keyword']: prob.append(f'{s}: keyword mismatch')
    if m.get('categorySlug') != 'big-fat-weddings': prob.append(f'{s}: category {m.get("categorySlug")}')
    if not 1500 <= words <= 1800: prob.append(f'{s}: words {words}')
    if not 8 <= faqs <= 12: prob.append(f'{s}: faqs {faqs}')
    if re.search(r'^#+\s*(FAQ|Frequently)', body, re.M | re.I): prob.append(f'{s}: FAQ heading in body')
    au = m.get('auditReport', {}); ps = au.get('passed', []); fl = [x.get('item') if isinstance(x, dict) else x for x in au.get('failed', [])]
    if set(ps) & set(fl): prob.append(f'{s}: audit passed∩failed')
    if len(ps) + len(fl) != 50: prob.append(f'{s}: audit items {len(ps) + len(fl)}')
    if not os.path.exists(D + 'research/' + s + '.md'): prob.append(f'{s}: no research brief')
    if sorted(m.get('templateUrls', [])) != sorted(r['templateUrls']): prob.append(f'{s}: batchMeta.templateUrls != PLAN')
    links = re.findall(r'\]\((https?://(?:www\.)?subhsandesh\.in)?(/[a-z0-9-]+(?:/[a-z0-9-]+)?)/?(?:[?#][^)]*)?\)', body)
    paths = [l[1] for l in links]
    tl = [x for x in paths if not x.startswith('/blog/')]
    for u in r['mandatory']:
        x = u.replace('https://subhsandesh.in', '')
        c = tl.count(x)
        if c != 1: mandp.append(f'{s}: {x} linked {c}x')
    bad = [x for x in tl if x not in TL]
    if bad: mandp.append(f'{s}: non-wedding/unknown template links {sorted(set(bad))}')
    if len(set(tl)) > 7: mandp.append(f'{s}: {len(set(tl))} template links')
    bl = [x[6:] for x in paths if x.startswith('/blog/')]
    if not 2 <= len(set(bl)) <= 3: mandp.append(f'{s}: {len(set(bl))} blog links')
    for b in bl:
        if b not in LIVE: mandp.append(f'{s}: blog link not live {b}')
    if re.search(r'\bfree\b[^.]{0,40}subhsandesh|subhsandesh[^.]{0,40}\bfree\b|costs nothing', body, re.I): mandp.append(f'{s}: price wording')
    if len(m.get('factsUsed', [])) < 3: fu += 1
    rows.append([s, words, faqs, f'{len(ps)}/{len(fl)}', len(set(tl)), (au.get('honestAssessment') or '').strip()])
print('STRUCTURE problems:', len(prob))
for x in prob[:40]: print('  ', x)
print('MANDATORY/LINK problems:', len(mandp))
for x in mandp[:40]: print('  ', x)
print('factsUsed<3:', fu)
v = subprocess.run(['node', 'scripts/verify-batch.mjs', D], capture_output=True, text=True).stdout
fails = [l for l in v.split('\n') if '✗' in l and 'factsUsed' not in l and 'blogs != files' not in l]
print('verify ✗ (non-factsUsed):', len(fails))
for l in fails[:30]: print('  ', l.strip())
c = subprocess.run(['node', D + 'capcheck.mjs'], capture_output=True, text=True).stdout
over = [l for l in c.split('\n') if re.search(r'\(([4-9]|\d\d) posts\)', l) or 'BANNED URLS USED' in l]
print('capcheck:', over[:8] or 'clean')
jc = subprocess.run(['node', D + 'jcheck.mjs'], capture_output=True, text=True).stdout
print('jcheck:', [l for l in jc.split('\n') if 'OVER' in l][:8] or 'clean')
os.makedirs('/private/tmp/claude-501/s/753266747633/scratchpad/wed', exist_ok=True)
json.dump(rows, open(f'/private/tmp/claude-501/s/753266747633/scratchpad/wed/sweeprows-{ID}.json', 'w'), ensure_ascii=False)
