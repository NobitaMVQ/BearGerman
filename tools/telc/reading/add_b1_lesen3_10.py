"""b1-lesen3-03 (IRIS) had the ads of a different exercise. The learner supplied the real ads A-L; the stored answer key
(situations 11-20) matches them, so the corrected exercise is added as b1-lesen3-10 and -03 stays withdrawn (moved_to).
A new id keeps old tries of the broken version out of the statistics."""
import json
P = '/home/user/Student-Parttime/data/telc/b1/lesen3.json'
d = json.load(open(P, encoding='utf8'))
assert not any(i['id'] == 'b1-lesen3-10' for i in d)
old = next(i for i in d if i['id'] == 'b1-lesen3-03')
ads = [
    ('a', ['Spanisch lernen. Andalusien: Sevilla/Conil, Ecuador: Quito.', 'Kombiangebot: Kurs plus Unterkunft, ganzjährig, alle Niveaus, Bildungsurlaub. 2 Wochen ab 280 Euro.', 'ACADÉMIA ATLANTIKA (seit 1984), Elbbecken 7, 22299 Hamburg, Tel. 040/477587. www.atlantika.net.']),
    ('b', ['Can Ribes. Spanischkurse – Urlaub – Seminare.', 'Spanischkurse mit Kinderbetreuung. Kurse für Schüler in altem Landhaus in Katalonien.', 'Kontakt: Ch. Eckhardt, Dellstr. 13, 47051 Duisburg, Tel. (0203) 287588.']),
    ('c', ['„Einmal was erleben!“', 'Wenn Sie mit Ihrer Klasse Abenteuer, Romantik, Natur pur und Gemeinschaftssport erleben wollen, dann sollten Sie mit uns Kanu fahren. Wir organisieren die komplette Tour, Versicherungsschutz auf dem Wasser, Betreuung durch einen erfahrenen Kanufan.', 'Am Sportplatz 70, 49459 Lembruch, Tel. 05447-525.']),
    ('d', ['Autoreparatur – schnell und günstig.', 'Auspuff, Bremsen, AU, Kupplung, TÜV, Unfall. Kaum Wartezeit. Rufen Sie uns an:', 'Fa. ASS, Landsberger Str. 328, Telefon 54 64 47 33.']),
    ('e', ['Schrott-Autos, Unfall-Autos.', 'Wir erledigen alles für Sie: Ankauf, Abholen, Abmelden.', 'Tel. (089) 8 63 39 75, 9–18 Uhr.']),
    ('f', ['Radio- und Fernsehtechnik GmbH SCHMIDT & MÜLLER. TV – HiFi – Video.', 'Reparaturen, Kabelanschlüsse, Antennenbau, Satellitenanlagen.', 'Limesstraße 103, 81243 München, Tel. 089-8 71 20 20.']),
    ('g', ['Liebevolle Geschenkideen für Klein und Groß im Harlachinger Kinderladen.', 'Puppendoktor – wir reparieren Puppen und Stofftiere jeder Art.', 'Heigelstr. 1, Ecke Naupliastraße, Tel. 089-644838.']),
    ('h', ['FACHHANDEL GRÜN.', 'Haushaltsgeräte, Einbauküchen, Haushaltswaren, Bestecke, Porzellan und Glaswaren, Geschenke, Geschenkgutscheine und Hochzeitslisten.', 'Leiblstraße 9, 82166 Lochham/München, Tel. 089-87 53 23.']),
    ('i', ['Praxis Dr. W. Penners. Orthopäde, Chirotherapie, Sportmedizin.', 'Rothenfelserstraße 4, München-Neuaubing. Geöffnet Montag bis Donnerstag 8–13 Uhr, Termine nach Vereinbarung. Telefon 87 04 01.', 'Vertretung in dringenden Notfällen: Dr. Heyn, Tel. 8344025.']),
    ('j', ['MÜNCHENSTIFT – wohnen und pflegen in der Stadt.', 'Pflege zu Hause. Ambulanter Dienst in Laim/Pasing, Alfons-Hoffmann-Haus.', 'Agnes-Bernauer-Straße 185, 80687 München, Tel. (089) 5 45 47 230.']),
    ('k', ['PIZZA AVANTI – Heimservice, gut und frisch.', 'Chicken-Aktion: Chicken-Chips-Menü, Chicken-Wings-Menü je mit Salat und Getränk 6,20 €; Firmen-Menü Pizza nach Wahl mit Salat und Getränk 7,20 €.', 'Tel. 89 66 90 99. Landsberger Straße 487, Mo–Fr 10–23, Sa/So/Feiertag 11–23 Uhr.']),
    ('l', ['„Allein kochen?? Nein! Danke!“', 'Auch Sa + So warmes Essen. Wir bringen zu Ihnen ins Haus: werktags eine warme Mahlzeit (mit oder ohne Suppe); an Samstagen, Sonntagen, Feiertagen auf Wunsch tiefgefroren. Normalkost, Schonkost, Diät, vegetarisch oder Luxus – à la carte. Weit über 100 Menüs.', 'Tel. 89 11 66-17/-18. Caritas-Zentrum Menzing, Pippinger Str. 97']),
]
sit = [dict(s) for s in old['situations']]
sit[0]['text'] = 'Ihre Freunde wollen einen Sprachkurs in Spanien machen und ihre Kinder mitnehmen.'
new = {'id': 'b1-lesen3-10', 'level': 'b1', 'part': 'lesen3', 'type': 'ad_match', 'title': 'IRIS', 'source': old['source'] + ' (ads supplied by the learner)',
       'ads': [{'letter': l, 'paras': p} for l, p in ads], 'situations': sit,
       'key_notes': ['The ads of the stored version belonged to a different exercise. The learner supplied the real ads; the answer key that came with the situations fits them (B, D, X, C, F, H, G, X, L, I).',
                     'Situations 3 (video program for learning German) and 8 (children\'s doctor) have no matching ad, so the answer is X. Ads A, E, J and K are not used.',
                     'Typo fixed in situation 1: "Ihre Freund wollen" -> "Ihre Freunde wollen".']}
old['moved_to'] = 'b1-lesen3-10'
d.append(new)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('added', new['id'], [s['answer'] for s in new['situations']])
