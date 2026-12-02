"""The learner supplied the missing ad L of VERA (b1-lesen3-11) and JENNIFER (b1-lesen3-12). It matches situation 4
(a friend studying film who wants an internship), which was keyed X before."""
import json
P = '/home/user/Student-Parttime/data/telc/b1/lesen3.json'
d = json.load(open(P, encoding='utf8'))
L = {'letter': 'l', 'paras': ['PRAKTIKANT/IN im Bereich Medien- und Veranstaltungstechnik gesucht.',
                              'Praktikumszeit 6 Monate. Kurze schriftliche Bewerbung an TAPE Media Film Gen., Heidemannstr. 17, 80939 München.']}
for iid in ('b1-lesen3-11', 'b1-lesen3-12'):
    it = next(i for i in d if i['id'] == iid)
    assert not any(a['letter'] == 'l' for a in it['ads'])
    it['ads'].append(json.loads(json.dumps(L)))
    s = it['situations'][3]
    assert s['text'].startswith('Ihr Freund, der am Institut für Film und Bild') and s['answer'] is None
    s['answer'] = 'l'
    other = 'VERA (b1-lesen3-11)' if iid == 'b1-lesen3-12' else 'JENNIFER (b1-lesen3-12)'
    if iid == 'b1-lesen3-11':
        it['key_notes'] = ['The answer key was worked out by Claude from the ads, it is not from the source. Situation 7 (apprenticeship at the Deutsche Bahn) has no matching ad, so the answer is X. Ads D, E and F are not used.',
                           'Situation 4 (a friend who studies film wants an internship) matches ad L (media and event technology internship, 6 months). The learner supplied ad L after the first version of this set.']
    else:
        it['key_notes'] = ['The answer key was worked out by Claude from the ads, it is not from the source. Situation 7 (apprenticeship at the Deutsche Bahn) has no matching ad, so the answer is X.',
                           'Situation 10 (working in Europe) is the least certain: the only ad about Europe and the economy is the ARTE evening on young people in Germany and France and their economic and education policy (F). No other ad fits better.',
                           'Situation 4 (a friend who studies film wants an internship) matches ad L (media and event technology internship). Same ads as the set VERA (b1-lesen3-11), with different situations.']
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok')
