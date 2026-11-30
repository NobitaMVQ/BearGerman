import json
D = '/home/user/Student-Parttime/data/telc'


def load(fn):
    return json.load(open(f'{D}/{fn}', encoding='utf8'))


def save(fn, d):
    json.dump(d, open(f'{D}/{fn}', 'w', encoding='utf8'), ensure_ascii=False, indent=1)


def item(d, iid):
    return next(x for x in d if x['id'] == iid)


# word-bank items: fix a typo and three nouns that must be capitalised (bank and key together)
d = load('b2/sprach2.json')
for iid, old, new in (('b2-sprach2-06', 'nahkommen', 'nachkommen'), ('b2-sprach2-02', 'takt', 'Takt'), ('b2-sprach2-08', 'rand', 'Rand'), ('b2-sprach2-10', 'flut', 'Flut')):
    it = item(d, iid)
    assert old in it['bank'], (iid, old)
    it['bank'] = [new if w == old else w for w in it['bank']]
    n = 0
    for b in it['blanks']:
        if b['answer'] == old:
            b['answer'] = new
            n += 1
    assert n == 1, (iid, n)
    print('ok', iid, old, '->', new)
save('b2/sprach2.json', d)


def text_edit(fn, iid, a, b):
    d = load(fn)
    it = item(d, iid)
    hit = 0
    for k, p in enumerate(it['text']):
        if a in p:
            it['text'][k] = p.replace(a, b)
            hit += 1
    assert hit == 1, (iid, a, hit)
    save(fn, d)
    print('ok', iid, repr(a), '->', repr(b))


text_edit('b1/sprach2.json', 'b1-sprach2-15', '{8}.Bitte', '{8}. Bitte')
text_edit('b1/sprach1.json', 'b1-sprach1-10', '{9} Vieles', '{9} vieles')
text_edit('b1/sprach1.json', 'b1-sprach1-19', '{9} Vieles', '{9} vieles')
text_edit('b2/sprach1.json', 'b2-sprach1-18', 'war, Nach so {4}', 'war. Nach so {4}')
text_edit('b2/sprach1.json', 'b2-sprach1-38', 'war, Nach so {4}', 'war. Nach so {4}')
