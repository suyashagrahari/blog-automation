import json, os, re, sys
bid = sys.argv[1]
d = f'content/batches/{bid}/blogs'
print('| slug | words | FAQs | audit pass/fail | template links | honest assessment |')
print('|---|---|---|---|---|---|')
for f in sorted(os.listdir(d)):
    if not f.endswith('.json'): continue
    j = json.load(open(os.path.join(d, f)))
    a = j['article']; m = j['batchMeta']; ar = m['auditReport']
    words = len(a['contentMarkdown'].split())
    tl = len(set(re.findall(r'\]\((?:https://subhsandesh\.in)?(/[a-z0-9-]+)\)', a['contentMarkdown'])) - {'/blog'})
    tl = len([u for u in set(re.findall(r'\]\((?:https://subhsandesh\.in)?(/[a-z0-9-]+)\)', a['contentMarkdown']))])
    ha = ar['honestAssessment'].replace('|', '/').replace('\n', ' ')
    ha = ha[:150] + ('…' if len(ha) > 150 else '')
    print(f"| {a['slug']} | {words} | {len(a['faqs'])} | {len(ar['passed'])}/{len(ar['failed'])} | {tl} | {ha} |")
