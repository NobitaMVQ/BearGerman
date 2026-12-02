"""Adds b1-lesen3-15 (concerts, restaurants, gifts; no title was given), supplied by the learner. Key worked out from the ads by Claude."""
import json
P = '/home/user/Student-Parttime/data/telc/b1/lesen3.json'
d = json.load(open(P, encoding='utf8'))
assert not any(i['id'] == 'b1-lesen3-15' for i in d)
ads = [
    ('a', ['Münchner Konzerthaus.', 'Haydn-Symphonie „Der Bär“, Beethoven Chor-Symphonie. In diesem Sommer spielt Rudolf Buchbinder berühmte Werke der Welt; bei den Münchner Philharmonikern tritt er mit Beethovens 4. Klavierkonzert auf. Jeden Samstagabend von Juni bis August.']),
    ('b', ['SCHWEIZER KINDERZEITSCHRIFTEN – „SPICK“, das einzige Kinder- und Jugendmagazin dieser Art im deutschsprachigen Raum.', 'Eine gute Zeitschrift für Kinder ist vor allem vielseitig, mit spannenden Themen, die Kinder begeistern. Auf unserer Homepage finden Sie auch Geschenkideen für Ihre Kleinen. Tel. 978-77 6632.']),
    ('c', ['KOREA PAVILLON.', 'Bei uns genießen Sie Spezialitäten aus Süd-Korea wie Kimchi und Kimbap, authentisch aus koreanischer Küche. Hier essen Sie in einer musikalischen Stimmung mit weltbekannten koreanischen Liedern von beliebten Musikbands. Tel. 978-77 6632.']),
    ('d', ['CH-5000 Aarau, Schweiz. Im Saalbau: Samstag, 30. Januar, 17.00 Uhr.', 'Das Casal Quartett spielt Werke von Ludwig van Beethoven, George Crumb und Antonín Dvořák. Vorverkauf: Info-Aarau 062 822 75 22.']),
    ('e', ['CANTINO. Mo–Fr 12.00–15.00 und 18.00–23.00 Uhr, Samstag ab 18.00 Uhr, Sonntag Tapas-Brunch 12–15 Uhr.', 'Essen Sie Tapas, so viel Sie wollen! Modern gestalteter Innenraum, Eingang direkt neben der Museumskasse.']),
    ('f', ['GALAKONZERT. Zürich, Donnerstag, 17. Juli 19:30 Uhr.', 'Symphonisches Blasorchester – Stadtharmonie Zürich-Oerlikon Seebach. Karten zu Fr. 19,-, 29,- und 35,- Billett-Service Migros (City Shopping), Tel. 01 221 1671. Musikhaus Bucher, 8050 Zürich. Abendkasse am Konzerttag ab 18 Uhr.']),
    ('g', ['Gastland NORWEGEN – Kulinarische Märchen aus Fjordlachs. Vom 26. Mai bis 22. Juni.', 'Frisch aus Norwegen und köstlich zubereitet – lassen Sie sich von unseren sommerlichen Lachs-Kreationen überraschen. Flughafenrestaurant TOP AIR, ASIA COFFEE SHOP, „BINARIO UNO“ und Brasserie. Reservation 01-816 60 60.']),
    ('h', ['Alpenklänge – die andere Schweizer Volksmusik.', 'Do. 17. Juli 20 Uhr „Oberwalliser Spirit“, Gast: Sina (Paul Locher – Geige, Elmar Schmid – Klarinette u.a.). Do. 24. Juli 20 Uhr „Roots of Communication“, Gast: Erika Stucky. Hofkonzerte, Zentrum am Obertor 8, Winterthur. Vorverkauf 052 213 88 88.']),
    ('i', ['Hiltl – Vegetarisch nach Lust und Laune.', 'Zum Jubiläum des Hiltl in Zürich, des ersten vegetarischen Restaurants, veröffentlicht Rolf Hiltl über 60 der beliebtesten Rezepte zum Nachkochen. „Hiltl Vegetarisch nach Lust und Laune“, 168 Seiten, 120 farbige Abbildungen, 59 Fr., Werder Verlag, Zürich. Jetzt im Buchhandel erhältlich.']),
    ('j', ['Andrés Adorján (Flöte), Uwe Komischke (Trompete), Friedmann Winklhofer (Cembalo und Leitung).', 'Konzert für Orchester, Trompeten und Flöten. Di. 22.06., 20 Uhr. Bei schlechtem Wetter im Herkulessaal.']),
    ('k', ['SCHWEIZER HEIMATWERK – Geschenke von hier, von heute, von Hand.', 'Hier finden Sie das optimale Geschenk für jede und jeden: traditionelles Kunsthandwerk und Trachten, Panorama-Poster. Jetzt neu: große Auswahl an CDs verschiedenster Schweizer Künstler. Genf, Aarau, St. Gallen, Zürich, Tel. 01 211 57 80. www.heimatwerk.ch.']),
    ('l', ['Neuburger Küche.', 'Genießen Sie unsere Gastronomie mit sagenhafter Auswahl. Am Wochenende griechische Speisen. Hopfenstraße 19, Tel. 01 44 552. Mo–Fr 11:30–14:00 und 17:00–22:00 Uhr, Samstag/Sonntag.']),
]
sit = [
    ('Während Ihres Sommerurlaubs in der Schweiz möchten Sie ein Konzert besuchen. Sie interessieren sich für die traditionelle Musik dieses Landes.', 'h'),
    ('Ein Freund von Ihnen interessiert sich für Norwegen. Sie wollen ihm ein passendes Buch schenken.', None),
    ('Sie möchten gerne in einem Restaurant mit Live-Musik essen.', 'c'),
    ('Sie suchen ein Geschenk für die 12-jährige Tochter Ihrer Schweizer Freunde.', 'b'),
    ('Sie suchen für Ihre Freunde ein passendes Geschenk. Ihre Freunde kochen gern selbst und probieren oft neue Rezepte.', 'i'),
    ('Sie möchten am Samstagabend griechisch essen gehen.', 'l'),
    ('Sie suchen ein Restaurant, in dem Sie draußen sitzen können.', None),
    ('Sie sind im Juni in München und möchten ein Konzert mit Gesang besuchen.', 'a'),
    ('Sie sind in der Schweiz und suchen ein Souvenir für Ihre Freunde.', 'k'),
    ('Sie sind am Flughafen und möchten etwas essen.', 'g'),
]
item = {'id': 'b1-lesen3-15', 'level': 'b1', 'part': 'lesen3', 'type': 'ad_match', 'title': 'Konzerte und Restaurants', 'source': 'added by the learner',
        'ads': [{'letter': l, 'paras': p} for l, p in ads],
        'situations': [{'text': t, 'answer': a} for t, a in sit],
        'key_notes': ['The answer key was worked out by Claude from the ads, it is not from the source. Situation 2 (a book about Norway) has no matching ad: G is a restaurant with Norwegian salmon and I is a vegetarian cookbook, so the answer is X. Situation 7 (a restaurant with outdoor seating) has no ad that mentions it, so the answer is X.',
                      'Situation 3 (live music) is the least certain: the Korea Pavillon (C) only says it plays songs of popular bands for a musical atmosphere. It is the only restaurant ad with music, so it is keyed as C. Ads D, E, F and J are not used.',
                      'The learner gave no title for this set. Typos in the pasted text were fixed: situation 1 was missing a full stop, and situation 2 ended without a verb ("schenken" added).']}
d.append(item)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('added', item['id'], len(item['ads']), [s['answer'] for s in item['situations']])
