"""apply_reading.py [--apply] FIXFILE...  -- verify hand edits against the original, optionally write them.
Shows every word that was added/removed/changed so punctuation-only edits are provable."""
import json, re, sys, os, difflib

DATA = '/home/user/Student-Parttime/data/telc'
args = [a for a in sys.argv[1:] if a != '--apply']
apply = '--apply' in sys.argv


def toks(paras):
    s = ' '.join(paras).lower()
    s = re.sub(r'[„“”"‚‘’\'.,;:!?()–—\-/]+', ' ', s)
    return [t for t in s.split() if t]


FIX = {}
for f in args:
    ns = {}
    exec(open(f, encoding='utf8').read(), ns)
    FIX.update(ns['FIX'])

cache = {}
changed_words = 0
punct_only = 0
for (iid, path), new in FIX.items():
    lv, part, _ = iid.split('-')
    fn = f'{DATA}/{lv}/{part}.json'
    data = cache.setdefault(fn, json.load(open(fn, encoding='utf8')))
    it = next(x for x in data if x['id'] == iid)
    ref = it
    for k in path[:-1]:
        ref = ref[k]
    old = ref[path[-1]]
    old_l = [old] if isinstance(old, str) else old
    new_l = [new] if isinstance(new, str) else new
    a, b = toks(old_l), toks(new_l)
    ops = [(t, ' '.join(a[i1:i2]), ' '.join(b[j1:j2])) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != 'equal']
    if not ops:
        punct_only += 1
        status = 'punctuation/case/breaks only'
    else:
        changed_words += len(ops)
        status = 'WORD CHANGES: ' + '; '.join(f'"{x}"→"{y}"' if x and y else (f'-"{x}"' if x else f'+"{y}"') for _, x, y in ops)
    print(f'{iid} {list(path)}: {status}')
    if apply:
        if isinstance(old, str) and isinstance(new, list):      # splice several paragraphs in place of one
            i = path[-1]
            ref[i:i + 1] = new
        else:
            ref[path[-1]] = new
if apply:
    for fn, data in cache.items():
        json.dump(data, open(fn, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('written', len(cache), 'files')
print(f'\n{len(FIX)} passages: {punct_only} punctuation-only, {len(FIX)-punct_only} with word changes ({changed_words} edits)')
