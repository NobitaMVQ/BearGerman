"""Adds b1-lesen3-11 (VERA: TV/radio programme and job ads), supplied by the learner. Key worked out from the ads by Claude."""
import json
P = '/home/user/Student-Parttime/data/telc/b1/lesen3.json'
d = json.load(open(P, encoding='utf8'))
assert not any(i['id'] == 'b1-lesen3-11' for i in d)
ads = [
    ('a', ['22.55 Stern TV-Countdown (VOX).', 'In zehn Reportagen zeigt Spiegel-TV-Mann Jörg Haffmann, wie sich die ersten Monate der neuen Regierung gestalten. Jetzt werden Weichen für die Zukunft Deutschlands gestellt. (bis 21.45 Uhr)']),
    ('b', ['20.15 Tatort aus Münster.', 'Nun kommen die Fans von Frank Thiel (alias Axel Prahl) wieder auf ihre Kosten. Ihm zur Seite steht Denise Merter; die Schweizerin spielt die Freundin des rüden Ermittlers – eine Frau mit Stil. Mit dieser Rolle hofft sie, im deutschen Fernsehen bekannt zu werden. (bis 21.45 Uhr)']),
    ('c', ['Lieben Sie den Umgang mit Menschen? Sind Sie obendrein dynamisch und ehrgeizig, dann sind Sie bei uns richtig.', 'Münchens bekannte PRIMA-Werbung bietet Ihnen neben einem tollen Team hervorragende Verdienst- und Aufstiegsmöglichkeiten. Wir brauchen Leute wie Sie! Rufen Sie uns an!']),
    ('d', ['Lukrative Halbtagstätigkeit.', 'High-Tech-Unternehmen sucht für Empfang und einfache Büroarbeiten Aushilfe. MS-Office- und Englischkenntnisse erforderlich!', 'Interessenten: Loewe New Media GmbH, Tel. 089/45 79 00.']),
    ('e', ['Wir suchen junge Mitarbeiter für eine freiberufliche Nebentätigkeit (telefonische Absprache und Planung von Interviewer-Einsätzen, 15–25 Std./Woche).', 'Spezielle Vorkenntnisse nicht erforderlich, wichtig ist sicheres Auftreten am Telefon. Nähere Informationen unter (089) 92 23-421.']),
    ('f', ['ARTE Themenabend. 20.45 „Was ist mit unserer Jugend los? UNSERE ZUKUNFT!“', 'Wie kommen Jugendliche in Deutschland und Frankreich mit der Wirtschafts- und Bildungspolitik zurecht? bis 23.45.']),
    ('g', ['22.15 Radio Bremen.', 'Bei einem internationalen Kongress präsentierten vergangenes Wochenende in Bremen Architekten ihre Projekte zum Thema „Städtische Freiräume“. Weiterhin: Rückschau und Vorschau auf das Programm der Bremer Schule für Dichtung; und ein Bericht über die Obdachlosenbetreuung.']),
    ('h', ['Wir suchen ständig Studenten für Schüler-Nachhilfeunterricht: Englisch, Französisch, Mathematik. Außerdem Messehostessen, Babysitter, Tiersitter.', 'Std.-Lohn ca. 13,00 EUR. Vermittlungsagentur Gerdsschwager, Tel. 089/74 68 91 93.']),
    ('i', ['Max Frisch: „Biedermann und die Brandstifter“. Samstag, 19. September, 20.10–21.17 Uhr, HR2.', '„Ein Lehrstück ohne Lehre“ nannte Frisch sein ursprünglich als Hörspiel gedachtes, dann für das Theater bearbeitetes Stück, das 1958 in Zürich uraufgeführt wurde. Man sah darin eine Warnung vor dem Kommunismus wie vor dem Faschismus.']),
    ('j', ['20.15 LIVE „Drei Länder – ein Thema“, Talk-Show: Kommt die Öko-Diktatur? Zündstoff Benzinpreis.', 'Wie begegnet man in Deutschland, der Schweiz und Österreich dem Verkehrskollaps? Wie retten wir die Umwelt? bis 21.30.']),
    ('k', ['Wir suchen für unseren Hotelbereich in München, Frankfurt und Berlin Mitarbeiter/innen am Empfang.', 'Wenn Sie bereits Rezeptionserfahrung haben oder gerade ausgelernt haben und mindestens eine Fremdsprache (E) sprechen, senden Sie Ihre Bewerbung an 3 Blatt’s Hotels, Zentralbüro Personal, Postfach 22 11 44, 00591 München.']),
]
sit = [
    ('Sie haben von einer noch unbekannten Schauspielerin gehört und möchten gern einen Film sehen.', 'b'),
    ('Sie haben bereits in einem Hotel gearbeitet und suchen wieder eine neue interessante Stelle.', 'k'),
    ('Sie interessieren sich für Umweltschutz und suchen eine passende Sendung.', 'j'),
    ('Ihr Freund, der am Institut für Film und Bild studiert, sucht einen geeigneten Praktikumsplatz.', None),
    ('In einer Sendereihe wird im Fernsehen über die neue politische Entwicklung in Deutschland berichtet. Sie wollen sich informieren.', 'a'),
    ('Sie interessieren sich für moderne Stadtentwicklung und suchen dazu eine Sendung im Rundfunk.', 'g'),
    ('Sie wollen bei der Deutschen Bahn eine Ausbildung machen.', None),
    ('Sie interessieren sich für politisches Theater und möchten am Wochenende dazu etwas hören oder sehen.', 'i'),
    ('Sie arbeiten gern mit anderen zusammen und suchen eine Tätigkeit bei einer Werbefirma.', 'c'),
    ('Sie studieren Fremdsprachen und suchen einen Job, bei dem Sie mit Kindern arbeiten können.', 'h'),
]
item = {'id': 'b1-lesen3-11', 'level': 'b1', 'part': 'lesen3', 'type': 'ad_match', 'title': 'VERA', 'source': 'added by the learner',
        'ads': [{'letter': l, 'paras': p} for l, p in ads],
        'situations': [{'text': t, 'answer': a} for t, a in sit],
        'key_notes': ['The answer key was worked out by Claude from the ads, it is not from the source. Situations 4 (film internship) and 7 (apprenticeship at the Deutsche Bahn) have no matching ad, so the answer is X. Ads D, E and F are not used.',
                      'The pasted text had ads A to K only, there was no ad L, so this set has 11 ads.']}
d.append(item)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('added', item['id'], len(item['ads']), [s['answer'] for s in item['situations']])
