"""Flag items whose source text lost words/figures beyond honest repair. They stay in the data but are skipped by the mock test."""
import json, re, glob

D = '/home/user/Student-Parttime/data/telc'
# (snippet that identifies the damaged text, reason)
DAMAGED = [
    ('Osterm metas Leben', 'text has lost words and a figure in the first paragraph (assisted-living text)'),
    ('Gallup', 'coffeehouse survey text is missing words and figures'),
    ('BildungsDidacta eröffnet', 'BildungsDidacta text is missing most of its second half'),
    ('Regensburger Altstadt', 'Christmas market text has lost words'),
    ('ange Tir es für Milch', 'glass-bottle text ends in unreadable fragments'),
    ('quilt kaum ein Regeln', 'toy-industry text has lost words in the middle'),
    ('Nun haben wir {7} Bitte', 'word list was cut to the 10 answers (no distractors) and the key for gaps 6-8 does not fit the sentence ("Nun haben wir nun Bitte")'),
    ('Freund wollen einen Sprachkurs in Spanien', 'the ads and the situations come from different exercises: most situations (car repair, TV repair, video course, children\'s doctor, tennis injury) have no matching ad, so the answer list is wrong'),
    ('Wildes Wetter, Teil2', 'the keys contradict the ads: two situations fit each of the crime ad (C) and the weather ad (D), and the Australia-immigration situation is keyed to a fiction series, so the answer list cannot be trusted'),
    ('Projekt Sonnenhalde richtet sich', 'question 3 has three correct options (the text supports all three), so its key cannot be trusted'),
    ('Auf meinen elektronischen Steuerberater', 'the headlines belong to a different exercise (cars, travel, sharing): four of the five computer texts have no matching headline, so the keys cannot be right'),
    ('Münzen fast allen europäischen Mitgliedsstaaten', 'banknote forgery text has garbled sentences in its last three paragraphs'),
]
found = []
for lv in ('b1', 'b2'):
    for part in ('lesen1', 'lesen2', 'sprach1', 'sprach2', 'lesen3'):
        fn = f'{D}/{lv}/{part}.json'
        data = json.load(open(fn, encoding='utf8'))
        for it in data:
            blob = json.dumps(it, ensure_ascii=False)
            for snip, why in DAMAGED:
                if snip in blob:
                    it['damaged'] = True
                    it.setdefault('damaged_reasons', [])
                    if why not in it['damaged_reasons']:
                        it['damaged_reasons'].append(why)
                    found.append({'id': it['id'], 'title': it['title'], 'reason': why})
        json.dump(data, open(fn, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
seen = {}
for f in found:
    seen.setdefault(f['id'], f)
json.dump(list(seen.values()), open(f'{D}/damaged.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(seen), 'items flagged:')
for f in seen.values():
    print(' ', f['id'], '-', f['reason'])
