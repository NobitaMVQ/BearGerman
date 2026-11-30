"""LanguageTool error density per reading text. usage: lt_reading.py OUT SHARD NSHARDS"""
import json, sys, glob, os, time
import language_tool_python as L

D = '/home/user/Student-Parttime/data/telc'
out, shard, nsh = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
units = []
for lv in ('b1', 'b2'):
    for part in ('lesen1', 'lesen2'):
        for it in json.load(open(f'{D}/{lv}/{part}.json', encoding='utf8')):
            if part == 'lesen1':
                for i, t in enumerate(it['texts']):
                    units.append((it['id'], ['texts', i, 'paras'], t['paras']))
            else:
                units.append((it['id'], ['passage'], it['passage']))
tool = L.LanguageTool('de-DE')
SKIP = {'UPPERCASE_SENTENCE_START', 'DE_UNPAIRED_QUOTES', 'FALSCHES_ANFUEHRUNGSZEICHEN', 'EINHEIT_LEERZEICHEN', 'DE_COMPOUNDS', 'EMPFOHLENE_ZUSAMMENSCHREIBUNG',
        'EMPFOHLENE_GETRENNTSCHREIBUNG', 'F_ANSTATT_PH', 'DE_DASH', 'MATHE', 'DE_SENTENCE_WHITESPACE', 'AUSLASSUNGSPUNKTE_LEERZEICHEN', 'LEERZEICHEN_NACH_VOR_ANFUEHRUNGSZEICHEN'}
res = []
t0 = time.time()
for k, (iid, path, paras) in enumerate(units):
    if k % nsh != shard:
        continue
    text = '\n\n'.join(paras)
    n = 0
    kinds = {}
    for m in tool.check(text):
        if m.rule_id in SKIP:
            continue
        n += 1
        kinds[m.rule_id] = kinds.get(m.rule_id, 0) + 1
    w = len(text.split())
    res.append(dict(id=iid, path=path, words=w, errs=n, per100=round(n / max(1, w) * 100, 2), kinds=kinds))
    if len(res) % 10 == 0:
        print(k, round(time.time() - t0), flush=True)
json.dump(res, open(out, 'w', encoding='utf8'), ensure_ascii=False)
print('DONE', len(res))
tool.close()
