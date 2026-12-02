"""Adds b1-lesen3-14 (TAMARA/JACOB: furniture, holidays, jobs), supplied by the learner. Key worked out from the ads by Claude."""
import json
P = '/home/user/Student-Parttime/data/telc/b1/lesen3.json'
d = json.load(open(P, encoding='utf8'))
assert not any(i['id'] == 'b1-lesen3-14' for i in d)
ads = [
    ('a', ['„Und wenn mal Besuch kommt …“', 'Doppelbett-Couch, Leder, schwarz, ausklappbar, mit Bettkasten, Fußteil und vier Kissen, neuwertig. 650 Euro. Tel. 06323/981428.']),
    ('b', ['ConCon Wohntextilien bietet Ihnen alles in großer Auswahl: schöne Bettwäsche, Kissen, edle Bettdecken, feine Tischwäsche, Teppiche, Gardinen und vieles mehr.', 'ConCon, Grünwaldstr. 127, 77340 Anderstadt, Tel. 06750-762949. www.concon.de.']),
    ('c', ['Doppelstöckiges Kinderbett (fast neuwertig) mit Rück- und Frontgitter, aus Metall, braun, Kopf- und Fußteil mit hellem Holzeinsatz, sehr stabil, auch einzeln aufzustellen, inklusive Metallroste.', 'Ladenpreis 400 Euro, jetzt zum halben Preis abzugeben. Tel. 06333 - 987 654.']),
    ('d', ['Tankstelle – 24-Stunden-Service sucht für Waschanlage und Shop Aushilfskräfte, stundenweise, vorwiegend abends.', 'Bitte melden bei Fr. Schneider, Tel. 0621 17 98 05 78.']),
    ('e', ['Sonderpreis für Kurzentschlossene: 1 Woche Vollpension 199 €/Person oder Halbpension 98 €/Person.', 'Bayrischer Wald, schönes Haus, Hallenbad, Sauna, Massage, Kosmetik, Wander- und Fahrradwege in direkter Umgebung.', 'Bachmann Ferienwohnungen, Kallingstr. 2, 94535 Eging, Tel. 08544-916044. www.ch-bachmann.de.']),
    ('f', ['Urlaub auf dem Bauernhof.', 'Große Apartments, EZ, DZ, 3-4-Bett-Zimmer, ÜF (Frühstücksbuffet) 19 €, HP (3-Gang-Abendmenü) 25 €, 50 % Kinderermäßigung bis einschließlich 11 Jahre, großer Abenteuerspielplatz, Kinderklub, tägliche Aktivitäten!', 'Familie Schmidt-Kreling, D-94239 Gotteszell/Zachenberg, Tel. 09929-2323.']),
    ('g', ['Ferienwohnungen und Häuser an der Nordsee.', 'Winter- und Frühjahrsangebote, noch Wohnungen/Häuser frei mit direktem Zugang zum Strand. Wangerland-Hooksiel, Horumersiel-Schillig.', 'Holger Dormann, Tel. 08532/676567. www.h-dormann.de.']),
    ('h', ['… gleich hinter den Ostseedünen. Jugendcamp im Ostseebad Grömitz für Kinder und Jugendliche von 8–15 Jahren.', 'Sommerferien ohne Eltern, viel Spaß, neue Freunde. Individuell buchbar 20.06.–30.08. Leistungen: Übernachtung in Doppelwandzelten (Schlafsack mitbringen!), Vollpension (aktive Mithilfe), Sport- und Freizeitprogramm, Teambetreuer. Preis p.P./Tag: 19 €.', 'www.ostseejugendcamp.de.']),
    ('i', ['Kieferhochbett.', 'Stabil, massiv, ca. 2 Jahre alt, mit Treppe, Rutsche, Vorhängen, nur für großes Kinderzimmer geeignet. Neuwert 800 €, Verkaufspreis jetzt 300 €. Tel. 06897-7675.']),
    ('j', ['Mit dem Rad durch die Lüneburger Heide.', 'Wir sind ein kleiner Familienbetrieb mitten in der Heide. Wir senden Ihnen gern unseren Hausprospekt mit 20 ausgearbeiteten Vorschlägen (10–40 km pro Tag) zu. Abends Rücktransport möglich.', 'Fam. Bevensen, Moosweg 3, 21274 Undeloh, Tel./Fax 04189-564534.']),
    ('k', ['Restaurant RODENHOF (mit Biergarten), Grülingsstr. 91, 66113 Saarbrücken, sucht Kellner/in (Vollzeitbeschäftigung).', 'Tel. 0681/4 45 48.']),
    ('l', ['Neue und gebrauchte Fahrräder.', 'Fachhandel, Werkstatt, Reparaturdienst, Zubehör.', 'WESTSPANGE, St. Johanner Straße 60, 66117 Saarbrücken, Tel. 0681 14 93 18.']),
]
sit = [
    ('Sie suchen für Ihre beiden Kinder neue Betten und möchten höchstens 200 Euro ausgeben.', 'c'),
    ('Sie haben Probleme mit dem Rücken und suchen ein Gesundheitsbett.', None),
    ('Sie suchen ein schönes Sofa, das man auch als Gästebett benutzen kann.', 'a'),
    ('Vor Ihrer Urlaubsreise möchten Sie Ihr Fahrrad überprüfen lassen.', 'l'),
    ('Ihre Freunde möchten eine organisierte Radtour machen und suchen ein geeignetes Angebot.', 'j'),
    ('Ihre Verwandten haben eine Woche Urlaub und suchen einen Ferienort am Meer.', 'g'),
    ('Sie suchen für drei Vormittage pro Woche eine Stelle als Küchenhilfe.', None),
    ('Sie suchen eine leichte Arbeit für abends, um sich noch etwas Geld dazuzuverdienen.', 'd'),
    ('Ihre Bekannte möchte als Bedienung in einer Gaststätte arbeiten.', 'k'),
    ('Ihre Freunde wollen Familienurlaub machen und suchen ein Angebot, das auch ein Kinderprogramm enthält.', 'f'),
]
item = {'id': 'b1-lesen3-14', 'level': 'b1', 'part': 'lesen3', 'type': 'ad_match', 'title': 'TAMARA/JACOB', 'source': 'added by the learner',
        'ads': [{'letter': l, 'paras': p} for l, p in ads],
        'situations': [{'text': t, 'answer': a} for t, a in sit],
        'key_notes': ['The answer key was worked out by Claude from the ads, it is not from the source. Situation 2 (a bed for a bad back) and situation 7 (kitchen help, three mornings a week) have no matching ad, so the answer is X: the only restaurant ad is a full-time waiter job (K) and the evening job is a petrol station (D).',
                      'Situation 1: the bunk bed for two children (C) costs 400 Euro, half price now = 200 Euro. The high bed (I) costs 300 Euro, over the limit. Ads B, E, H and I are not used.',
                      'Typo fixed in situation 5: "Vor Ihre Urlaubsreise" -> "Vor Ihrer Urlaubsreise".']}
d.append(item)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('added', item['id'], len(item['ads']), [s['answer'] for s in item['situations']])
