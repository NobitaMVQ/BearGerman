"""Adds b1-lesen3-12 (JENNIFER): the same ads A-K as VERA (b1-lesen3-11) with a different set of situations. Key worked out by Claude."""
import json, copy
P = '/home/user/Student-Parttime/data/telc/b1/lesen3.json'
d = json.load(open(P, encoding='utf8'))
assert not any(i['id'] == 'b1-lesen3-12' for i in d)
vera = next(i for i in d if i['id'] == 'b1-lesen3-11')
sit = [
    ('Sie haben von einer Schweizer Schauspielerin gehört und möchten gern einen Film sehen.', 'b'),
    ('Sie haben gerade Ihre Ausbildung beendet und suchen eine Stelle an der Rezeption.', 'k'),
    ('Sie interessieren sich für Umweltschutz und suchen eine passende Sendung.', 'j'),
    ('Ihr Freund, der am Institut für Film und Bild studiert, sucht einen geeigneten Praktikumsplatz.', None),
    ('In einer Sendereihe wird im Fernsehen über die neue politische Entwicklung in Deutschland berichtet. Sie wollen sich informieren.', 'a'),
    ('Sie interessieren sich für Großstädte und ihre Entwicklung und suchen dazu eine Sendung im Rundfunk.', 'g'),
    ('Sie sind mit der Schule fertig und wollen bei der Deutschen Bahn eine Ausbildung machen.', None),
    ('Sie interessieren sich für politisches Theater und möchten am Wochenende dazu etwas hören oder sehen.', 'i'),
    ('Sie arbeiten gern mit anderen zusammen und suchen eine Tätigkeit bei einer Werbefirma.', 'c'),
    ('Sie wollen mehr über das Thema Arbeiten in Europa erfahren.', 'f'),
]
item = {'id': 'b1-lesen3-12', 'level': 'b1', 'part': 'lesen3', 'type': 'ad_match', 'title': 'JENNIFER', 'source': 'added by the learner',
        'ads': copy.deepcopy(vera['ads']),
        'situations': [{'text': t, 'answer': a} for t, a in sit],
        'key_notes': ['The answer key was worked out by Claude from the ads, it is not from the source. Situations 4 (film internship) and 7 (apprenticeship at the Deutsche Bahn) have no matching ad, so the answer is X.',
                      'Situation 10 (working in Europe) is the least certain: the only ad about Europe and the economy is the ARTE evening on young people in Germany and France and their economic and education policy (F). No other ad fits better.',
                      'Same ads as the set VERA (b1-lesen3-11), with different situations. The pasted text had ads A to K only, there was no ad L.']}
d.append(item)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('added', item['id'], len(item['ads']), [s['answer'] for s in item['situations']])
