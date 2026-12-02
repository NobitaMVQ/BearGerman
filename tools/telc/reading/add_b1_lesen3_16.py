"""Adds b1-lesen3-16 (ALEX/COBRA: cafés, courses, restaurants), supplied by the learner. Key worked out from the ads by Claude."""
import json
P = '/home/user/Student-Parttime/data/telc/b1/lesen3.json'
d = json.load(open(P, encoding='utf8'))
assert not any(i['id'] == 'b1-lesen3-16' for i in d)
ads = [
    ('a', ['Café Simon – 3× in Passau (Ihr Konditor).', '1 = Rindermarkt 10, 2 = Ludwigsplatz 6, 3 = Donau-Passage. Hausgemachte Pralinen, Kuchen, Torten und Eis, kleiner Mittagstisch.']),
    ('b', ['Tourismusschulen, 4150 Bad Leonfelden, Hagauer Str. 17, Tel. 07213/8595.', 'Höhere Lehranstalt (5 Jahre, Matura), FV-Kolleg (4 Semester nach der Matura), Hotelfachschule (3 Jahre), Tourismusfachschule (3 Jahre).']),
    ('c', ['Liederbühne Robinson – KLEINKUNST VOM FEINSTEN.', 'Urgemütliche Gaststube, idyllischer Biergarten, preiswerte Schmankerl, vegetarische Spezialitäten.', 'Seeweg 2, 93486 Runding-Vierau, Tel. 09971-4651, an der B20 Cham–Furth i. W. Geöffnet Mi bis Sa 17:00–1:00 Uhr, Sonn- und Feiertage ab 11:00 Uhr.']),
    ('d', ['Interkulturelle Arbeit.', 'Berufsbegleitende Fortbildung für Fachkräfte in pädagogischen, sozialen und Gesundheitsberufen. Jan./Feb.', 'Paritätisches Bildungswerk, Tel. 0421/174720.']),
    ('e', ['Restaurant-Café CHESA PRESSL.', 'Schweizer und bayerische Küche, Fischspezialitäten aus heimischen Gewässern.', 'Römerplatz 3 (Hängebrücke), 94032 Passau, Tel. 0851/33331.']),
    ('f', ['Sie stehen vor beruflichen Entscheidungen? Dann informieren Sie sich im BIZ – Berufsinformationszentrum.', 'Öffnungszeiten: Mo, Di, Mi 8–12 u. 14–15.30 Uhr; Do 8–12 u. 14–18 Uhr; Fr 8–12 Uhr. Breitgefächertes Angebot an Medien zu Ausbildung und Studium.', 'Arbeitsamt Passau, Innstraße 30, Tel. 0851/508-390.']),
    ('g', ['Keine Angst vor neuen Technologien – Abendkurs für Einsteiger.', 'Dieser Kurs spricht alle an, die sich bisher mit dem Computer noch gar nicht befasst haben. Neben theoretischem Grundwissen wird ein praktischer Einstieg in die Betriebssysteme Windows und Linux vermittelt.', 'VHS Favoriten, Tel. 01-785342.']),
    ('h', ['AQUARIUM.', 'Täglich bis 18 Uhr: „Kaffee so viel du willst“ – eine Tasse Kaffee und dann wird ganz nachgeschenkt, nur 3,-. Täglich von 18 bis 21 Uhr: Beck’s, Jever, Bitburger, Radeberger, Budweiser 3,-.', 'Café Unterer Sand 2, Passau.']),
    ('i', ['Rathauskeller.', 'Originelles Weinlokal mit österreichischen, italienischen und französischen Qualitätsweinen sowie großer Auswahl an kalten und warmen Buffets. Montag und Dienstag Ruhetag.', 'A-4785 Haibach/Freinberg, Tel. 0043/7713/8104.']),
    ('j', ['Internationales Studium: Fremdsprachen + Betriebswirtschaft.', 'Staatlicher Uni-Abschluss B.A. in European Administration. 2 Jahre in Köln + 1 Jahr in England oder Frankreich.', 'Infos: Euro Akademie, Elsa-Brandström-Str. 8, 50668 Köln, (0221) 736074.']),
    ('k', ['USA-Aufenthalt für Schüler.', 'Ein Schuljahr an einer High School, sehr gute Betreuung, Prospekte und ausführliches Video kostenlos von: fee-Sprachreisen, Leibnizstr. 3, 70193 Stuttgart, Tel. 0711/658048.']),
    ('l', ['Bachls Kerzenstub’n – TANZEN + ESSEN, Live-Musik mit Tanz.', '94136 Keiberg, Tel. 08601/9111-8. Geöffnet Di–Sa ab 17.00 Uhr, Übernachtung für Reisende.']),
]
sit = [
    ('Sie verbringen gern viele Stunden im Café, wollen aber nicht viel Geld ausgeben.', 'h'),
    ('Sie haben gerade den Beruf gewechselt und brauchen für die neue Aufgabe Grundkenntnisse für die Arbeit am Computer.', 'g'),
    ('Sie arbeiten in einem Krankenhaus und haben dort häufig mit Patienten aus aller Welt zu tun. Sie möchten für diese Arbeit noch besser qualifiziert sein.', 'd'),
    ('Sie möchten gern einen Tanzkurs für Anfänger besuchen. Sie haben nur abends Zeit.', None),
    ('Sie möchten beruflich etwas mit Fremdsprachen machen. Deshalb wollen Sie im Ausland studieren, um später vielleicht auch dort zu arbeiten.', 'j'),
    ('Sie wollen mit einem Bekannten einen gemütlichen Nachmittag in der Stadt verbringen. Sie wissen, dass Ihr Bekannter am liebsten süße Sachen isst.', 'a'),
    ('Ihr Freund aus den USA ist zu Besuch. Er ist Weinkenner und möchte europäische Weine probieren.', 'i'),
    ('In Ihrer Freizeit möchten Sie sich mit anderen Ländern, fremden Kulturen und Traditionen beschäftigen.', None),
    ('Die Tochter Ihrer Freunde hat gerade Abitur gemacht und ist nicht sicher, was sie später machen will. Sie braucht Informationen und Beratung.', 'f'),
    ('Sie möchten mit Freunden in einem Lokal mit Unterhaltungsprogramm essen. Ihre Freunde essen aber weder Fleisch noch Fisch.', 'c'),
]
item = {'id': 'b1-lesen3-16', 'level': 'b1', 'part': 'lesen3', 'type': 'ad_match', 'title': 'ALEX/COBRA', 'source': 'added by the learner',
        'ads': [{'letter': l, 'paras': p} for l, p in ads],
        'situations': [{'text': t, 'answer': a} for t, a in sit],
        'key_notes': ['The answer key was worked out by Claude from the ads, it is not from the source. Situation 4 (a dance course for beginners) has no matching ad: L is a restaurant with dance music, not a course, so the answer is X. Situation 8 (leisure interest in other cultures) has no ad either: D is a professional training course, so the answer is X.',
                      'Situation 10: ad C (Liederbühne Robinson) offers entertainment and vegetarian dishes. L has live music but says nothing about vegetarian food. Ads B, E, K and L are not used.',
                      'Typos in the pasted text were fixed: Compurter, qualitiziert, studierem um, Kulteren, "am Liebsten", and missing full stops.']}
d.append(item)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('added', item['id'], len(item['ads']), [s['answer'] for s in item['situations']])
