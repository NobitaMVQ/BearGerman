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
