"""Adds b1-lesen3-09 (ads ANLO ... HOT@SPOT, supplied by the learner). Answer key worked out from the ads by Claude."""
import json
P = '/home/user/Student-Parttime/data/telc/b1/lesen3.json'
d = json.load(open(P, encoding='utf8'))
assert not any(i['id'] == 'b1-lesen3-09' for i in d)
ads = [
    ('a', ['ANLO inter@ctiv NETWORK – Internet, Webdesign, E-Marketing.',
           'Sie haben eine abgeschlossene Ausbildung und mindestens zwei Jahre Berufserfahrung als Mediengestalter und Webentwickler? Dann sind Sie bei uns richtig! Nutzen Sie Ihre Chance in unserer Werbeagentur.',
           'Schriftliche Bewerbungen an ANLO inter@ctiv NETWORK GmbH, Seilergasse 5, 60313 Frankfurt. info@anlo.net.']),
    ('b', ['INFURN – Designermöbel in Spitzenqualität, Einzelstücke zu angemessenen Preisen.',
           'Sorgfältig ausgewählte Produkte junger, talentierter Designer sowie Möbelentwürfe, die von den großen Klassikern des 20. Jahrhunderts inspiriert sind. Jetzt Schlussverkauf!',
           'www.infurn.de. Beratung Mo–Fr 9–18 Uhr. Landsberger Straße 285, 80687 München, Tel. 089/5 89 89 114.']),
    ('c', ['FIT fürs INTERNET.',
           'Das Internet ist ein selbstverständliches Informations- und Kommunikationsmittel – auch im Alltag: Bankgeschäfte, Warenbestellungen, Reisebuchungen von zu Hause. Um zu zeigen, wie das geht, bieten wir Internet-Kurse für Computer-Neulinge an.',
           'VHS der Stadt Cuxhaven, Abendrothstraße 16, 27474 Cuxhaven, Tel. 04721-7352-0.']),
    ('d', ['Wohnen im friesischen Landhausstil – Ferien in Schleswig-Holstein.',
           'Original friesisches Wohnhaus im hohen Norden Deutschlands, vollständig renoviert, behagliche Atmosphäre, geschmackvolle Möblierung, großzügiges Bad, gepflegter Garten. Geeignet für 2 bis 5 Personen.',
           'Infos: office@ferienwohnung.de, Tel. +49 461 3853280 (Frau Hilke).']),
    ('e', ['Immer mehr Unternehmen setzen auf die Potenziale von Frauen.',
           'Das NOWA Netzwerk für Berufsausbildung entwickelt in Kooperation mit Betrieben aus Frankfurt und Umgebung verschiedenste Ausbildungsmodelle. Informieren Sie sich über laufende Ausbildungsmöglichkeiten.',
           'NOWA Netzwerk für Berufsausbildung, Schwalbenweg 14, 60437 Frankfurt, Tel. 069-947321-0.']),
    ('f', ['Suche Teilzeitjob als Bürokraft oder Verkäuferin.',
           'Weiblich, 35 Jahre, verheiratet, ein Kind (2,5 Jahre), sucht Teilzeit-/Minijob vormittags zwischen 8 und 14 Uhr in den Bereichen Verwaltung, Buchhaltung oder Verkauf.',
           'Über Angebote unter peggy271076@mail.net würde ich mich sehr freuen.']),
    ('g', ['Suche ab 1. Oktober einen Nachmieter für eine kleine 2-Zimmer-Wohnung in Uninähe.',
           'Miete: 490 € (Nebenkosten extra). Tel. 05020/23 5 98.']),
    ('h', ['WALTER – Modische Berufskleidung: GASTRO-Walter, WORK-Walter, MED-Walter.',
           'Vogelstraße 44, 63850 Aschaffenburg, Tel. 06021/84 24 23. office@walter-berufsmode.net, www.walter-berufsmode.net.']),
    ('i', ['Ihr Internet-Auftritt muss nicht teuer sein – aber gut!',
           'Wir erstellen eine Website für Ihr Unternehmen und sorgen für internationale Bekanntheit: Internetwerbung, Webdesign, Suchmaschineneintrag, Online-Shop-Gestaltung.',
           'Patricia Lohse WEBDESIGN, Hanauer Landstraße 2, 60314 Frankfurt, Tel. 069-20281615, www.lohse-webdesign.de.']),
    ('j', ['ASSO MÖBEL – praktisch & funktionell. Kleinmöbel zu tollen Preisen!',
           'Besuchen Sie unsere Möbelmärkte und überzeugen Sie sich von der Vielfalt der Angebote und unseren sensationell niedrigen Preisen.',
           'Aktuelle Angebote auf www.asso-moebel.de.']),
    ('k', ['KLEIDER MACHEN LEUTE.',
           'Hier finden Sie alles, was Ihr Herz begehrt – von neuesten Trends bis hin zu klassischer Eleganz. Wir freuen uns auf Ihren Besuch!',
           'Ihre Modeboutique in der Innenstadt, Max-Brauer-Allee 175, 22765 Hamburg, Tel. 040 439 7864.']),
    ('l', ['HOT@SPOT – Kopierservice und Internet, geöffnet bis Mitternacht.',
           'Scans, Fotokopien, Ausdrucke, Flyer, Faltblätter, Poster.',
           'Landhausstraße, 70192 Stuttgart, Tel. 0711']),
]
sit = [
    ('Der Computer Ihres Onkels ist kaputt. Er möchte ihn reparieren lassen.', None),
    ('Die Tochter eines Freundes hat die Schule abgeschlossen. Sie weiß noch nicht, welche Ausbildung sie machen soll.', 'e'),
    ('Eine Bekannte möchte lernen, wie man das Internet nutzt.', 'c'),
    ('Ihre Firma möchte sich weltweit präsentieren.', 'i'),
    ('Ihre Tante braucht eine Arbeitshose für ihren Job als Krankenschwester.', 'h'),
    ('Sie haben ein kleines Geschäft und suchen Hilfe für ein paar Stunden pro Tag.', 'f'),
    ('Sie möchten mit Ihrer Familie in Norddeutschland Urlaub machen und suchen eine passende Unterkunft.', 'd'),
    ('Sie möchten sich für Ihr neues Haus ein ganz besonderes Möbelstück leisten.', 'b'),
    ('Sie suchen billige Sitzmöbel für einen Partyraum.', 'j'),
    ('Sie wollen mit Ihrer Familie aufs Land ziehen und suchen eine Wohnung.', None),
]
item = {'id': 'b1-lesen3-09', 'level': 'b1', 'part': 'lesen3', 'type': 'ad_match', 'title': 'Internet, Möbel, Ausbildung', 'source': 'added by the learner',
        'ads': [{'letter': l, 'paras': p} for l, p in ads],
        'situations': [{'text': t, 'answer': a} for t, a in sit],
        'key_notes': ['The answer key was worked out by Claude from the ads, it is not from the source. Situations 1 and 10 have no matching ad (nobody repairs computers; the Frisian house is a holiday rental, not a home to move into), so the correct choice is X.',
                      'Typos in the pasted text were corrected: "ha" -> "ihn", "Der Tochter" -> "Die Tochter", "für ihr neues Haus" -> "für Ihr neues Haus".']}
d.append(item)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('added', item['id'], len(item['ads']), len(item['situations']))
