"""Adds b1-lesen3-13 (VIKTOR: courses, repairs, shops), supplied by the learner. Key worked out from the ads by Claude."""
import json
P = '/home/user/Student-Parttime/data/telc/b1/lesen3.json'
d = json.load(open(P, encoding='utf8'))
assert not any(i['id'] == 'b1-lesen3-13' for i in d)
ads = [
    ('a', ['Volkshochschule: Schreib- und Literaturwerkstatt.', 'Einführung in das kreative Schreiben. Lesen und Diskutieren aktueller Texte und Bücher.', 'Kurs 52 M 595. Ab 25. Feb., 12 Termine. Helene-Kaisen-Weg 1.']),
    ('b', ['Antik- u. Sammlermarkt.', 'Am kommenden Sonntag im Parkhaus. Antiquitäten, alte Möbel, Kunst und Sammlerstücke. Frei von 10 bis 18 Uhr.', 'Isenburg-Zentrum.']),
    ('c', ['Defekte Wasserleitungen? Wasserschäden? Rostiges Wasser? Probleme mit dem Wasseranschluss?', 'Walter GmbH – Ihr Fachmann. Schallstadt-Mengen.']),
    ('d', ['auspuff sucht Euch!', 'Schüler und Studenten gesucht für Redaktion/Praktikum bei einer Zeitung. Themen: Musik, Ausbildung, Veranstaltungen. Frankfurt.']),
    ('e', ['Thermokomfort – Alles aus einer Hand.', 'Zuverlässige Lieferung, fachgerechte Montage, regelmäßige Wartung, 24-Stunden-Service für Ihre Heizung.']),
    ('f', ['Lagerverkauf Jukebox.', 'Schallplatten, CDs, Comics und Romane. Donnerstags 15–18 Uhr. Bischmisheim.']),
    ('g', ['Wir machen Häuser trocken!', 'Nasse Wände, feuchte Keller, Schimmel? Trocknung aller Mauern mit Garantie. Fa. Peter Hinz.']),
    ('h', ['Volkshochschule: Schneidern für alle.', 'Nähen, Schneiden und Entwerfen von Kleidung. Besonders Kinderkleidung. Kurs 52 E 684.']),
    ('i', ['Pianos und Flügel.', 'Bechstein, Yamaha, Seiler, Zimmermann. Auch gebrauchte Klaviere. Mietkauf und Finanzierung. Musikhaus Arthur Knopp.']),
    ('j', ['Telefonmarketing / Telefonservice.', 'Kuck und Schmidt, Hamburg. Wir telefonieren für Ihren Erfolg.']),
    ('k', ['Volkshochschule: Einführung in das Saz-Spiel.', 'Klassisches asiatisches Saiteninstrument. Kurs 52 S 560.']),
    ('l', ['Miele Waschmaschinen.', 'Ausstellung, Beratung, Verkauf. Vertriebszentrum Rhein-Main. Kundendienst in Ihrer Nähe.']),
]
sit = [
    ('Sie interessieren sich für eine neue Waschmaschine.', 'l'),
    ('Ihr Freund sucht einen Praktikumsplatz bei einer Zeitung.', 'd'),
    ('Sie wollen ein neues Musikinstrument spielen lernen.', 'k'),
    ('In Ihrer Wohnung gibt es Probleme mit dem Wasser in Bad und Küche und Sie wollen das verändern.', 'c'),
    ('Ihre Wohnung ist immer zu kalt und Sie wollen das ändern.', 'e'),
    ('Sie suchen einen Klavierlehrer für Ihre Tochter.', None),
    ('Sie möchten lernen, Kleider selber zu machen.', 'h'),
    ('In Ihrer Wohnung gibt es Probleme mit feuchten Wänden.', 'g'),
    ('Sie möchten einen schönen, alten Schrank kaufen.', 'b'),
    ('Sie wollen lernen, wie man kleine Geschichten auf Deutsch schreibt.', 'a'),
]
item = {'id': 'b1-lesen3-13', 'level': 'b1', 'part': 'lesen3', 'type': 'ad_match', 'title': 'VIKTOR', 'source': 'added by the learner',
        'ads': [{'letter': l, 'paras': p} for l, p in ads],
        'situations': [{'text': t, 'answer': a} for t, a in sit],
        'key_notes': ['The answer key was worked out by Claude from the ads, it is not from the source. Situation 6 (a piano teacher for your daughter) has no matching ad: ad I only sells pianos, so the answer is X. Ads F, I and J are not used.']}
d.append(item)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('added', item['id'], len(item['ads']), [s['answer'] for s in item['situations']])
