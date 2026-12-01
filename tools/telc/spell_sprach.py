import json, re, sys, glob
import language_tool_python as L

D = '/home/user/Student-Parttime/data/telc'
tool = L.LanguageTool('de-DE')
out = []
for f in sorted(glob.glob(D + '/b?/sprach?.json')):
    for it in json.load(open(f, encoding='utf8')):
        full = ' '.join(it['text'])
        if it['type'] == 'cloze_mc':
            keys = {b['n']: b['answer'] for b in it['blanks']}
        else:
            keys = {b['n']: b['answer'] for b in it['blanks']}
        filled = re.sub(r'\{(\d+)\}', lambda m: keys.get(int(m.group(1)), '?').replace('---', ' '), full)
        for m in tool.check(filled):
            rid = m.rule_id
            if 'SPELLER' in rid or m.category == 'TYPOS':
                w = filled[m.offset:m.offset + m.error_length]
                ctx = filled[max(0, m.offset - 40):m.offset + m.error_length + 30]
                out.append(dict(id=it['id'], word=w, rule=rid, sugg=m.replacements[:4], ctx=ctx))
        # options / bank words
        words = []
        if it['type'] == 'cloze_mc':
            for b in it['blanks']: words += b['options']
        else:
            words += it.get('bank', [])
        for w in set(words):
            for m in tool.check(w if ' ' in w or '---' in w else 'Das ' + w):
                if 'SPELLER' in m.rule_id:
                    out.append(dict(id=it['id'], word=w, rule='OPTION:' + m.rule_id, sugg=m.replacements[:4], ctx=w))
    print(f, flush=True)
json.dump(out, open(sys.argv[1], 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('DONE', len(out))
