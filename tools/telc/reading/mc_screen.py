"""mc_screen.py -- screen Lesen 2 (multiple choice) answer keys. Weak signal only: the keyed option should share
more content words with the passage than the other options do. Low ranks are listed for hand reading."""
import json, re, sys

D = '/home/user/Student-Parttime/data/telc'
STOP = set('der die das den dem des ein eine einer einem einen eines und oder aber auch nicht sich ist sind war waren wird werden wurde wurden hat haben hatte hatten kann können konnte sein ihr ihre ihren ihrem ihrer sie er es wir ich man mit von für auf aus bei nach zu zur zum im in am an um als wie dass weil wenn dann noch nur sehr viel mehr schon immer diese dieser dieses jede jeder jedes durch über unter vor gegen ohne bis seit während'.split())


def stems(t, n=5):
    return {w[:n] for w in re.findall(r'[a-zäöüß]{4,}', t.lower()) if w not in STOP}


rows = []
for lv in ('b1', 'b2'):
    for it in json.load(open(f'{D}/{lv}/lesen2.json', encoding='utf8')):
        if it.get('damaged'):
            continue
        P = stems(' '.join(it['passage']))
        for qi, q in enumerate(it['questions']):
            sc = {o['key']: len(stems(o['text']) & P) / max(1, len(stems(o['text']))) for o in q['options']}
            ans = q['answer']
            if ans not in sc:
                rows.append((9, it['id'], qi + 1, 'KEY NOT IN OPTIONS', ans)); continue
            rank = sorted(sc.values(), reverse=True).index(sc[ans])  # 0 = keyed option overlaps most
            rows.append((rank, it['id'], qi + 1, sc, ans))
bad = [r for r in rows if r[0] >= 2 or r[0] == 9]
print(len(rows), 'questions;', len(bad), 'with the keyed option ranked last by overlap or invalid')
json.dump([[r[0], r[1], r[2]] for r in bad], open(sys.argv[1], 'w'))
by = {}
for r in bad:
    by.setdefault(r[1], []).append(r[2])
print(len(by), 'items:', dict(list(by.items())[:60]))
