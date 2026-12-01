"""h_show.py FLAGS.json START COUNT -- print flagged Lesen 1 texts with the keyed headline and the best word-overlap headline."""
import json, sys

D = '/home/user/Student-Parttime/data/telc'
flags = json.load(open(sys.argv[1]))
a, n = int(sys.argv[2]), int(sys.argv[3])
cache = {}
for iid, ti, k, best in flags[a:a + n]:
    lv = iid.split('-')[0]
    data = cache.setdefault(lv, json.load(open(f'{D}/{lv}/lesen1.json', encoding='utf8')))
    it = next(x for x in data if x['id'] == iid)
    H = it['headlines']
    txt = ' '.join(it['texts'][ti - 1]['paras'])
    print(f"\n## {iid} T{ti}: {txt[:430]}")
    print(f"   KEY  {k}: {H[k][:110]}")
    if best != k:
        print(f"   ALT  {best}: {H[best][:110]}")
