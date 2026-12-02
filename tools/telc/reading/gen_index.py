import json, shutil, os
S = '/tmp/claude-0/-home-user-Student-Parttime/99973008-a288-528f-b405-4ac2a7c9a0fa/scratchpad'
D = '/home/user/Student-Parttime/data/telc'
out = {}
for lv in ('b1', 'b2'):
    out[lv] = {}
    for part in ('lesen1', 'lesen2', 'lesen3', 'sprach1', 'sprach2', 'hoeren', 'schreiben'):
        fn = f'{D}/{lv}/{part}.json'
        if not os.path.exists(fn):
            continue
        d = json.load(open(fn, encoding='utf8'))
        if part == 'hoeren':
            n = sum(len(i['groups']) for i in d)
            t = sum(1 for i in d for g in i['groups'] if g['testable'] and g['audio'])
        else:
            n = len(d)
            t = sum(1 for i in d if not i.get('damaged'))
        out[lv][part] = {'count': n, 'testable': t}
out['sprechen'] = [{'file': 'sprechen/sprechen1.pdf', 'title': 'Sprechen 1'}, {'file': 'sprechen/sprechen2.pdf', 'title': 'Sprechen 2'},
                   {'file': 'sprechen/sprechen3_1.pdf', 'title': 'Sprechen 3 (part 1)'}, {'file': 'sprechen/sprechen3_2.pdf', 'title': 'Sprechen 3 (part 2)'}]
out['damaged'] = sorted(i['id'] for lv in ('b1', 'b2') for part in ('lesen1', 'lesen2', 'lesen3', 'sprach1', 'sprach2')
                        if os.path.exists(f'{D}/{lv}/{part}.json') for i in json.load(open(f'{D}/{lv}/{part}.json', encoding='utf8')) if i.get('damaged'))

# ---- same-text families: sets that reuse the same passage, ads or headlines ----
import re
def _norm(t): return re.sub(r'\W+', ' ', t.lower()).strip()
def _text(part, it):
    if part == 'lesen1': return ' '.join(' '.join(x['paras']) for x in it['texts'])
    if part == 'lesen2': return ' '.join(it['passage'])
    if part == 'lesen3': return ' '.join(' '.join(a['paras']) for a in it['ads'])
    return ' '.join(it['text'])
def _sig(part, it):
    if part == 'lesen1': return json.dumps([it['headlines'], [t['answer'] for t in it['texts']]], sort_keys=True)
    if part == 'lesen2': return json.dumps([[q['q'], q['answer']] for q in it['questions']], ensure_ascii=False)
    if part == 'lesen3': return json.dumps([[x['text'], x['answer']] for x in it['situations']], ensure_ascii=False)
    return json.dumps([[b['n'], b['answer']] for b in it['blanks']], ensure_ascii=False)
def _sh(t):
    w = t.split()
    return {' '.join(w[k:k + 6]) for k in range(max(1, len(w) - 5))}
fam, dupes = {}, []
for lv in ('b1', 'b2'):
    for part in ('lesen1', 'lesen2', 'lesen3', 'sprach1', 'sprach2'):
        fn = f'{D}/{lv}/{part}.json'
        if not os.path.exists(fn):
            continue
        items = [i for i in json.load(open(fn, encoding='utf8')) if not i.get('damaged')]
        SH = [_sh(_norm(_text(part, i))) for i in items]
        par = list(range(len(items)))
        def find(a):
            while par[a] != a:
                par[a] = par[par[a]]
                a = par[a]
            return a
        for a in range(len(items)):
            for b in range(a + 1, len(items)):
                if SH[a] and SH[b] and len(SH[a] & SH[b]) / min(len(SH[a]), len(SH[b])) >= 0.7:
                    par[find(b)] = find(a)
        groups = {}
        for k, it in enumerate(items):
            groups.setdefault(find(k), []).append(it)
        units = 0
        for g in groups.values():
            units += 1
            if len(g) < 2:
                continue
            key = g[0]['id']
            seen = set()
            for it in g:
                fam[it['id']] = key
                sg = _sig(part, it)
                if sg in seen:
                    dupes.append(it['id'])
                seen.add(sg)
        out[lv][part]['units'] = units
dset = set(dupes)
for lv in ('b1', 'b2'):
    for part in ('lesen1', 'lesen2', 'lesen3', 'sprach1', 'sprach2'):
        if part in out[lv]:
            out[lv][part]['testable'] -= sum(1 for i in dset if i.startswith(f'{lv}-{part}-'))
out['families'] = fam
out['dupes'] = sorted(dset)
print('families', len(set(fam.values())), 'members', len(fam), 'dupes', sorted(dset))

json.dump(out, open(f'{S}/art/exam/index.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
# validate structure of what the page reads
bad = 0
for lv in ('b1', 'b2'):
    for part in ('lesen1', 'lesen2'):
        for it in json.load(open(f'{D}/{lv}/{part}.json', encoding='utf8')):
            if part == 'lesen1':
                assert len(it['texts']) == 5 and all(isinstance(p, str) and p for t in it['texts'] for p in t['paras']), it['id']
                for t in it['texts']:
                    assert t['answer'] is None or 0 <= t['answer'] < len(it['headlines']), it['id']
            else:
                assert it['passage'] and all(isinstance(p, str) and p for p in it['passage']), it['id']
                assert all(q['answer'] in [o['key'] for o in q['options']] for q in it['questions']), it['id']
print(json.dumps({k: v for k, v in out.items() if k != 'sprechen'}))
print('structure OK')
