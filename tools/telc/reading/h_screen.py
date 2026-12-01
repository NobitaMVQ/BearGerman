"""h_screen.py OUT.json -- screen Lesen 1 (headline matching) keys. Weak signal: the keyed headline should share words with its text.
Lists texts where the keyed headline ranks outside the top 2 by word overlap, plus structural problems (duplicate keys)."""
import json, re, sys

D = '/home/user/Student-Parttime/data/telc'
STOP = set('der die das den dem des ein eine einer einem einen eines und oder aber auch nicht sich ist sind war waren wird werden wurde wurden hat haben hatte hatten kann können konnte sein ihr ihre ihren ihrem ihrer sie er es wir ich man mit von für auf aus bei nach zu zur zum im in am an um als wie dass weil wenn dann noch nur sehr viel mehr schon immer diese dieser dieses jede jeder jedes durch über unter vor gegen ohne bis seit während'.split())


def stems(t):
    return {w[:5] for w in re.findall(r'[a-zäöüß]{4,}', t.lower()) if w not in STOP}


rows, struct = [], []
for lv in ('b1', 'b2'):
    for it in json.load(open(f'{D}/{lv}/lesen1.json', encoding='utf8')):
        if it.get('damaged'):
            continue
        H = it['headlines']
        keys = [t['answer'] for t in it['texts'] if t['answer'] is not None]
        if len(keys) != len(set(keys)):
            struct.append((it['id'], 'duplicate keyed headline', keys))
        for ti, t in enumerate(it['texts']):
            if t['answer'] is None:
                continue
            T = stems(' '.join(t['paras']))
            sc = [len(stems(h) & T) / max(1, len(stems(h))) for h in H]
            k = t['answer']
            rank = sorted(sc, reverse=True).index(sc[k])
            rows.append((rank, it['id'], ti + 1, k, max(range(len(H)), key=lambda i: sc[i])))
bad = [r for r in rows if r[0] >= 2]
print(len(rows), 'texts;', len(bad), 'with the keyed headline ranked 3rd or lower;', len(struct), 'structural problems')
for s in struct:
    print('STRUCT', s)
by = {}
for r in bad:
    by.setdefault(r[1], []).append(r[2])
print(len(by), 'items:', by)
json.dump([[r[1], r[2], r[3], r[4]] for r in bad], open(sys.argv[1], 'w'))
