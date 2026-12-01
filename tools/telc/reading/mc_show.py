"""mc_show.py FLAGS.json START COUNT -- for flagged MC questions print the stem, the options (key marked) and, per option,
the passage sentence that shares the most words with it, so the key can be judged by hand."""
import json, re, sys

D = '/home/user/Student-Parttime/data/telc'
STOP = set('der die das den dem des ein eine einer einem einen eines und oder aber auch nicht sich ist sind war waren wird werden wurde wurden hat haben hatte hatten kann können konnte sein ihr ihre ihren ihrem ihrer sie er es wir ich man mit von für auf aus bei nach zu zur zum im in am an um als wie dass weil wenn dann noch nur sehr viel mehr schon immer diese dieser dieses jede jeder jedes durch über unter vor gegen ohne bis seit während'.split())


def stems(t):
    return {w[:5] for w in re.findall(r'[a-zäöüß]{4,}', t.lower()) if w not in STOP}


flags = json.load(open(sys.argv[1]))
a, n = int(sys.argv[2]), int(sys.argv[3])
cache = {}
for rank, iid, qn in flags[a:a + n]:
    lv = iid.split('-')[0]
    data = cache.setdefault(lv, json.load(open(f'{D}/{lv}/lesen2.json', encoding='utf8')))
    it = next(x for x in data if x['id'] == iid)
    q = it['questions'][qn - 1]
    sents = [s.strip() for p in it['passage'] for s in re.split(r'(?<=[.!?])\s+', p) if len(s.strip()) > 25]
    print(f"\n## {iid} Q{qn} (key {q['answer'].upper()}): {q['q']}")
    for o in q['options']:
        best = max(sents, key=lambda s: len(stems(s) & stems(o['text'])), default='')
        print(f"  {'*' if o['key'] == q['answer'] else ' '}{o['key']}) {o['text'][:110]}\n       ~ {best[:210]}")
