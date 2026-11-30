"""Split very long reading paragraphs at sentence ends (wording untouched).
usage: split_long.py [--apply]   — only Lesen 2 passages; a paragraph over LIMIT words is cut into chunks of about TARGET words,
never inside a quotation and never before a sentence that starts lowercase."""
import json, re, sys, glob

D = '/home/user/Student-Parttime/data/telc'
LIMIT, TARGET = 140, 95
apply = '--apply' in sys.argv


def sentences(p):
    # split after . ? ! (and after a closing quote that follows them) when followed by whitespace + capital/quote/digit
    parts = re.split(r'(?<=[.!?])(?<!\b[A-Za-zÄÖÜäöü]\.)(?<!z\. B\.)(?<!usw\.)(?<!bzw\.)(?<!ca\.)(?<!Nr\.)(?<!Dr\.)(?<!Prof\.)\s+(?=[A-ZÄÖÜ„“"0-9])|(?<=[.!?][“"])\s+(?=[A-ZÄÖÜ„])', p)
    return [x for x in parts if x]


def balanced(s):
    return s.count('„') == s.count('“')


def split(p):
    ss = sentences(p)
    if len(ss) < 3:
        return [p]
    out, cur = [], []
    for k, s in enumerate(ss):
        cur.append(s)
        w = sum(len(x.split()) for x in cur)
        rest = sum(len(x.split()) for x in ss[k + 1:])
        text = ' '.join(cur)
        if w >= TARGET and rest >= 40 and balanced(text) and k + 1 < len(ss) and not ss[k + 1][0].islower():
            out.append(text)
            cur = []
    if cur:
        out.append(' '.join(cur))
    return out


total_new = 0
changed = {}
for lv in ('b1', 'b2'):
    fn = f'{D}/{lv}/lesen2.json'
    data = json.load(open(fn, encoding='utf8'))
    for it in data:
        new = []
        for p in it['passage']:
            if len(p.split()) > LIMIT:
                parts = split(p)
                if len(parts) > 1:
                    # words must be identical
                    assert ' '.join(parts).split() == p.split(), it['id']
                    total_new += len(parts) - 1
                new.extend(parts)
            else:
                new.append(p)
        if new != it['passage']:
            changed[it['id']] = (len(it['passage']), len(new))
            it['passage'] = new
    if apply:
        json.dump(data, open(fn, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(changed), 'passages split,', total_new, 'paragraph breaks added')
for k, v in changed.items():
    print(' ', k, v[0], '->', v[1], 'paragraphs')
