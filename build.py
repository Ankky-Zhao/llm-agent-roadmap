#!/usr/bin/env python3
"""Build index.html from template.html + data/*.json.  Usage: python build.py [--fragment out.html]"""
import json, sys, pathlib
root = pathlib.Path(__file__).parent
data = {k: json.load(open(root/'data'/f'{k}.json', encoding='utf-8')) for k in ('content','resources','papers')}
D = dict(data['content']); D['resources'] = data['resources']; D['papers'] = data['papers']
D['figures'] = {f.name: f.read_text(encoding='utf-8') for f in sorted((root/'data'/'figures').glob('*.svg'))}
# exercises: one folder each, meta.json plus (for code exercises) starter.py, tests.py, solution.py
D['exercises'] = {}
for d in sorted((root/'exercises').iterdir()) if (root/'exercises').exists() else []:
    if not d.is_dir(): continue
    ex = json.loads((d/'meta.json').read_text(encoding='utf-8'))
    if ex['kind'] == 'code':
        for name in ('starter', 'tests', 'solution'):
            ex[name] = (d/f'{name}.py').read_text(encoding='utf-8').rstrip() + '\n'
    D['exercises'][d.name] = ex
both = lambda o, where: all(isinstance(o.get(k), str) and o[k].strip() for k in ('zh', 'en')) or (_ for _ in ()).throw(AssertionError(f'missing zh/en text in {where}'))
GT = {g['term']['en'] for g in D.get('glossary', [])}
for k, m in D['modules'].items():
    if not m.get('explain'): continue           # modules without a lesson keep the short format
    for field in ('num', 'plain', 'faq', 'exercises'):
        assert m.get(field), f'lesson module {k} lacks {field}'
    for p in m['explain']: both(p, f'{k}.explain')
    for f in m['faq']: both(f['q'], f'{k}.faq'); both(f['a'], f'{k}.faq')
    for dv in m.get('derivations', []):
        for st in dv['steps']: assert st['tex'].strip(); both(st['note'], f'{k}.derivation')
    if m.get('figure'): assert m['figure']['file'] in D['figures'], f'{k}: figure file not found'
    missing = set(m.get('terms', [])) - GT; assert not missing, f'{k}: terms not in the glossary: {missing}'
    for e in m['exercises']:
        assert e in D['exercises'] and D['exercises'][e]['module'] == k, f'{k}: exercise {e} missing or assigned to another module'
    m['notebook'] = f"{m['num']}_{k}.ipynb"
for k, e in D['exercises'].items():
    assert e['module'] in D['modules'], f'exercise {k}: unknown module'
    both(e['title'], k); both(e['prompt'], k); assert e['hints'], f'exercise {k}: at least one hint'
    assert e['kind'] in ('code', 'derivation')
    if e['kind'] == 'derivation': both(e['solution'], k)
    assert 'TODO' in e.get('starter', 'TODO'), f'exercise {k}: starter has no TODO'
for g in D.get('glossary', []):
    both(g['term'], 'glossary'); both(g['def'], g['term']['en']); assert g['module'] is None or g['module'] in D['modules']
# sanity checks contributors get for free
mods = set(D['modules']); used = [m for s in D['stages'] for m in s['modules']]
assert set(used) == mods, f"stage/module mismatch: {set(used) ^ mods}"
bad = {r['topic'] for r in D['resources']} - mods; assert not bad, f"resources with unknown topic: {bad}"
urls = [r['url'] for r in D['resources']]; assert len(urls) == len(set(urls)), "duplicate resource urls"
tpl = open(root/'template.html', encoding='utf-8').read()
tr = D['tracks']
tpl = tpl.replace('__TRJOB_ZH__', tr['job']['zh']).replace('__TRRES_ZH__', tr['research']['zh']).replace('__TRJOB_EN__', tr['job']['en']).replace('__TRRES_EN__', tr['research']['en'])
payload = json.dumps(D, ensure_ascii=False, separators=(',',':')).replace('</', '<\\/')
html = tpl.replace('__DATA__', payload)
open(root/'index.html', 'w', encoding='utf-8').write(html)
print('index.html', len(html), 'bytes;', len(D['resources']), 'resources;', len(D['papers']), 'papers;', len(mods), 'modules;', sum(1 for m in D['modules'].values() if m.get('explain')), 'with lessons;', len(D['exercises']), 'exercises')
if '--fragment' in sys.argv:
    out = sys.argv[sys.argv.index('--fragment')+1]
    frag = html.split('<head>',1)[1]
    head, body = frag.split('</head>',1)
    head = head.replace('<meta charset="utf-8">','').replace('<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">','')
    body = body.split('<body>',1)[1].rsplit('</body>',1)[0]
    open(out,'w',encoding='utf-8').write(head.strip()+'\n'+body.strip())
    print('fragment', out)
