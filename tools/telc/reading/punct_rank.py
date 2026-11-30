"""Rank reading texts by how far their punctuation density is below normal German prose.
usage: punct_rank.py DATA_DIR -> prints summary, writes review_queue.json (worst first)"""
import json, re, sys, os, glob

D = sys.argv[1]
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
q = []


def metrics(paras):
    s = ' '.join(paras)
    w = len(s.split())
    t = len(re.findall(r'[.!?](?=\s|$|["“])', s))
    c = s.count(',')
    return w, t, c


def add(iid, kind, path, paras):
    w, t, c = metrics(paras)
    if w < 25:
        return
    tr = t / (w / 16)           # 1.0 = a full stop every 16 words
    cr = c / (w / 10)           # 1.0 = a comma every 10 words
    score = (1 - min(tr, 1)) * 0.6 + (1 - min(cr, 1)) * 0.4
    q.append(dict(id=iid, kind=kind, path=path, words=w, terms=t, commas=c, tr=round(tr, 2), cr=round(cr, 2), score=round(score, 3), paras=paras))


for lv in ('b1', 'b2'):
    for f in sorted(glob.glob(os.path.join(D, lv, '*.json'))):
        part = os.path.basename(f)[:-5]
        for it in json.load(open(f, encoding='utf8')):
            if part == 'lesen1':
                for i, t in enumerate(it['texts']):
                    add(it['id'], part, ['texts', i, 'paras'], t['paras'])
            elif part == 'lesen2':
                add(it['id'], part, ['passage'], it['passage'])
            elif part == 'lesen3':
                for i, a in enumerate(it['ads']):
                    add(it['id'], part, ['ads', i, 'paras'], a['paras'])
q.sort(key=lambda x: -x['score'])
json.dump(q, open(os.path.join(S, 'review_queue.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
import collections
for lim in (0.15, 0.25, 0.35, 0.45):
    s = [x for x in q if x['score'] >= lim]
    print('score >=', lim, ':', len(s), 'texts,', sum(x['words'] for x in s), 'words', dict(collections.Counter(x['kind'] for x in s)))
print('all texts>=25 words:', len(q), sum(x['words'] for x in q), 'words', dict(collections.Counter(x['kind'] for x in q)))
