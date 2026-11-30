"""items_b.json -> final per-part JSON files + validation.
usage: python3 -I tools/build.py items_b.json OUTDIR"""
import json, os, sys, re, collections

TITLE_FIX = {}


REPAIR_LOG = []
AUDIO = set()


def repair(it):
    """structural source repairs (documented in data/REPAIRS.md)"""
    i = it['id']
    if i == 'b1-lesen3-07':
        drop = [p for p in it['pool'] if p.startswith('Am nächsten Montag möchten Sie mit Ihren Freunden')]
        for p in drop: it['pool'].remove(p)
        REPAIR_LOG.append((i, 'Lesen 3: keyed situation (Wandern in den Bergen) was missing from the situation list; re-added it and removed the unkeyed extra distractor so the set is the standard 10.'))
    if i == 'b1-sprach1-16':
        for b in it['blanks']:
            if b['n'] == 10 and b['options'] == ['welche', 'welche', 'welches']:
                b['options'] = ['welche', 'welcher', 'welches']
                REPAIR_LOG.append((i, 'Sprachbausteine 1, blank 10: options were [welche, welche, welches] but the key is "welcher"; restored the missing option.'))
    if i == 'b2-sprach1-33':
        for bl in it['blanks']:
            if bl['n'] == 9 and bl['answer'] == 'totalem':
                bl['answer'] = 'totalen'
                REPAIR_LOG.append((i, 'Sprachbausteine 1, blank 9: key was "totalem" but "in einem ___ Chaos" requires "totalen" (dative, weak declension after "einem").'))
    if i == 'b2-sprach1-21':
        for bl in it['blanks']:
            if bl['n'] == 5 and bl['answer'] == 'verwandeten':
                bl['answer'] = 'verwandte'
                REPAIR_LOG.append((i, 'Sprachbausteine 1, blank 5: key "verwandeten" is not a German word; "alle Freunde und ___" needs "Verwandte". Key set to "verwandte".'))
    return it


def conv(it):
    it = repair(it)
    t = it['type']
    base = {k: it[k] for k in ('id', 'level', 'part', 'type') if k in it}
    base['title'] = it['label']
    base['source'] = it['source']
    if it.get('group'):
        base['group'] = it['group']
    if t == 'headline_match':
        heads = list(it['pool'])
        texts = []
        for x in it['texts']:
            a = None
            if x['answer'] is not None:
                a = heads.index(x['answer'])
            texts.append({'paras': x['text'], 'answer': a})
        base.update(headlines=heads, texts=texts)
    elif t == 'ad_match':
        letters = 'abcdefghijklmnopqrstuvwxyz'
        for a in it['ads']:
            if a['answer'] is not None and a['answer'] not in it['pool']:
                it['pool'].append(a['answer']); print('  [repaired] %s: keyed situation missing from pool -> added: %s' % (it['id'], a['answer'][:50]))
        ads = [{'letter': letters[i], 'paras': a['text']} for i, a in enumerate(it['ads'])]
        by_sit = {}
        for i, a in enumerate(it['ads']):
            if a['answer'] is not None:
                by_sit.setdefault(a['answer'], []).append(letters[i])
        sits = []
        for s in it['pool']:
            ans = by_sit.get(s)
            sits.append({'text': s, 'answer': ans[0] if ans else None})  # None == "x" (no matching ad)
        base.update(ads=ads, situations=sits)
    elif t == 'mc':
        base.update(heading=it['heading'], passage=it['passage'], questions=it['questions'])
    elif t == 'cloze_mc':
        base.update(text=it['text'], blanks=it['blanks'])
    elif t == 'cloze_bank':
        base.update(heading=it['heading'], text=it['text'], bank=it['bank'],
                    blanks=[{'n': i + 1, 'answer': a} for i, a in enumerate(it['answers'])])
    elif t == 'tf':
        gs = []
        for g in it['groups']:
            au = g['audio'] if (g['audio'] and g['audio'] in AUDIO) else None
            if it['part'] != 'hoeren': au = None
            gs.append({'title': g['title'], 'audio': au, 'testable': bool(au) if it['part'] == 'hoeren' else True,
                       'statements': [{'text': s['text'], 'answer': s['answer'] == 'richtig'} for s in g['statements']]})
        base.update(groups=gs)
    elif t == 'schreiben':
        for k in ('kind', 'minutes', 'min_words', 'ad_title', 'ad', 'situation', 'instruction', 'points', 'reminder'):
            base[k] = it[k]
    elif t == 'pdf':
        base['file'] = it['file']
    return base


def validate(x):
    errs = []
    t = x['type']
    if t == 'headline_match':
        ans = [a['answer'] for a in x['texts'] if a['answer'] is not None]
        if len(set(ans)) != len(ans): errs.append('dup headline answer')
    if t == 'ad_match':
        keyed = [s for s in x['situations'] if s['answer']]
        if len(x['situations']) != 10: errs.append('situations=%d' % len(x['situations']))
        if len({s['answer'] for s in keyed}) != len(keyed): errs.append('two situations -> same ad')
    if t == 'mc':
        for q in x['questions']:
            if q['answer'] not in [o['key'] for o in q['options']]: errs.append('mc key')
    if t == 'cloze_mc':
        for b in x['blanks']:
            if b['answer'] not in b['options']: errs.append('cloze_mc key %s' % b['n'])
            if len(set(b['options'])) != len(b['options']): errs.append('dup options %s' % b['n'])
    if t == 'cloze_bank':
        for b in x['blanks']:
            if b['answer'] not in x['bank']: errs.append('cloze_bank key %s' % b['n'])
    return errs


if __name__ == '__main__':
    src, outdir = sys.argv[1], sys.argv[2]
    if len(sys.argv) > 3: AUDIO.update(os.listdir(sys.argv[3]))
    items = json.load(open(src, encoding='utf8'))
    out = []
    bad = {}
    for it in items:
        x = conv(it)
        e = validate(x)
        if e: bad[x['id']] = e
        out.append(x)
    os.makedirs(outdir, exist_ok=True)
    groups = collections.defaultdict(list)
    for x in out:
        groups[(x['level'], x['part'])].append(x)
    for (lv, part), xs in groups.items():
        d = os.path.join(outdir, lv)
        os.makedirs(d, exist_ok=True)
        json.dump(xs, open(os.path.join(d, part + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    json.dump(REPAIR_LOG, open(os.path.join(outdir, 'repairs.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    index = {}
    for (lv, part), xs in sorted(groups.items()):
        index.setdefault(lv, {})[part] = {'file': '%s/%s.json' % (lv, part), 'count': len(xs),
                                          'items': [{'id': x['id'], 'title': x['title']} for x in xs]}
    json.dump(index, open(os.path.join(outdir, 'index.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(len(out), 'items,', len(groups), 'files;', len(bad), 'invalid')
    for k, v in bad.items(): print(' ', k, v)
