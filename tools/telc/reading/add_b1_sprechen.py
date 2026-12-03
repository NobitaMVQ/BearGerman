"""Creates data/telc/b1/sprechen.json: five B1 speaking sets (Teil 1, 2, 3) supplied by the learner.
The partner profile (Teil 1) is invented for the practice partner played by Claude."""
import json, os
OUT = '/home/user/Student-Parttime/data/telc/b1/sprechen.json'
T1 = ['Name (und Alter)', 'Woher sie oder er kommt', 'Wie sie oder er wohnt (Wohnung, Haus, Garten …)', 'Familie',
      'Wo sie oder er Deutsch gelernt hat', 'Was sie oder er macht (Schule, Beruf …)', 'Sprachen (welche? wie lange? warum?)',
      'Hobby / in der Freizeit', 'Warst du schon mal im Ausland?']


def card(name, age, job, text):
    return {'name': name, 'age': age, 'job': job, 'text': text}


S = [
    {'id': 'b1-sprechen-01', 'title': 'Stress', 'teil1': T1,
     'partner': 'Lena, 26, aus Leipzig, wohnt in einer kleinen Wohnung mit einer Katze, ein Bruder, arbeitet im Büro einer Reiseagentur, spricht Deutsch und Englisch, joggt gern, war schon in Spanien und Italien',
     'teil2': {'topic': 'Stress',
               'a': card('Susi', 27, 'Krankenpflegerin', 'Ich bin sehr beschäftigt. Die Arbeit wächst mir langsam über den Kopf. Aus diesem Grund bin ich immer sehr erschöpft. Für meine eigenen Interessen und zum Entspannen will ich mehr Zeit verbringen. Auch mit meinem Mann und den Kindern möchte ich mehr unternehmen.'),
               'b': card('Dieter', 49, 'Journalist', 'Eine sehr lebhafte und neugierige Person. Für mich ist die Abwechslung im Leben wichtig. Ich habe keine Ahnung, was Stress bedeutet. Ich bin immer unterwegs und das macht mir Spaß. Ich fühle mich wohl, wenn ich viel zu tun habe.')},
     'teil3': {'title': 'Eine Städtereise machen', 'situation': 'Sie und Ihre Gesprächspartnerin / Ihr Gesprächspartner möchten zusammen eine Städtereise machen. Überlegen Sie mit Ihrem Gesprächspartner / Ihrer Gesprächspartnerin, was zu tun ist.',
               'notes': ['In welche Stadt reisen?', 'Wie?', 'Wann?', 'Übernachtung?', '…']}},
    {'id': 'b1-sprechen-02', 'title': 'Sport treiben', 'teil1': T1,
     'partner': 'Jonas, 31, aus Hamburg, wohnt in einer WG mit zwei Freunden, zwei Schwestern, Lehrer an einer Grundschule, spricht Deutsch, Englisch und ein bisschen Französisch, spielt Fußball, war schon in Frankreich',
     'teil2': {'topic': 'Sport treiben',
               'a': card('Manuel Gertz', 41, 'Förster', 'Ich treibe täglich Sport. Mir ist egal, ob das Wetter schön oder schlecht ist. Ich jogge eine Stunde um den See herum. Am liebsten, wenn die Sonne untergeht. Dann fühle ich mich wohl.'),
               'b': card('Patrizia Schröder', 28, 'Metzgerin', 'Sport ist stressig. Wenn meine Beschäftigung beendet ist, kleide ich mich bequem an und entspanne mich im Sessel. Dazu höre ich Jazz und lese Comics.')},
     'teil3': {'title': 'Firmen-Olympiade', 'situation': 'Sie und Ihre Gesprächspartnerin / Ihr Gesprächspartner arbeiten in der gleichen Firma. Sie wollen gemeinsam mit Ihren Kolleginnen und Kollegen eine „Firmen-Olympiade“ organisieren und einen ganzen Tag lang viel Spaß haben.',
               'notes': ['Wo?', 'Wann?', 'Welche Sportarten?', 'Essen und Getränke', 'Kosten']}},
    {'id': 'b1-sprechen-03', 'title': 'Beste Freunde', 'teil1': T1,
     'partner': 'Mia, 24, aus München, wohnt in einer Wohnung mit ihrem Freund, eine Schwester, Studentin der Biologie, spricht Deutsch, Englisch und Spanisch, malt gern, war schon in Mexiko',
     'teil2': {'topic': 'Beste Freunde',
               'a': card('Ella Wegmann', 23, 'Studentin', 'Schon seit meiner Kindheit kenne ich meine beste Freundin. Sie wohnt zwar weit weg von mir, aber wir unterhalten uns ganz oft. Wir kennen uns sehr gut und erzählen uns alles. Konflikte gibt es zwischen uns überhaupt nicht.'),
               'b': card('Max Berger', 25, 'Koch', 'Ich habe keinen besten Freund. Aber durch meinen Sportverein kenne ich viele Bekannte. Wir haben das gemeinsame Hobby, Sport zu machen. Deshalb treffen wir uns am Wochenende und gehen zusammen zum Sport. Danach gehen wir ab und zu in die Kneipe.')},
     'teil3': {'title': 'Eine Spendenaktion', 'situation': 'Sie und Ihre Gesprächspartnerin / Ihr Gesprächspartner möchten armen Familien helfen und eine Spendenaktion organisieren. Überlegen Sie mit Ihrem Gesprächspartner / Ihrer Gesprächspartnerin, was zu tun ist.',
               'notes': ['Für wen bzw. welche Organisation spenden?', 'Wie viele Personen können helfen?', 'Was tun (etwas verkaufen, Geld sammeln, usw.)?', 'Wann?', 'Wo?', '…']}},
    {'id': 'b1-sprechen-04', 'title': 'Auto kaufen', 'teil1': T1,
     'partner': 'Tom, 35, aus Köln, wohnt in einem Haus mit Garten, verheiratet, zwei Kinder, Techniker, spricht Deutsch und Englisch, fährt gern Fahrrad, war schon in Österreich und in der Türkei',
     'teil2': {'topic': 'Auto kaufen',
               'a': card('Sabine Pfister', 38, 'Industriekauffrau', 'Ich möchte mir bald ein neues Auto kaufen: Ich habe schon lange dafür Geld gespart und möchte mir nun diesen Traum erfüllen. Für mich ist ein Auto mehr als nur ein Fahrzeug. Es ist auch ein Stück Lebensstil.'),
               'b': card('Karl Wegmann', 40, 'Verkäufer', 'Derzeit ist meine Familie jeden Tag mit dem Motorrad unterwegs. Autos sind für uns eine teure Sache. Wir müssen jeden Monat viel Geld für Reparaturen ausgeben. Wir werden das überdenken, wenn wir in der Zukunft ein höheres Einkommen haben.')},
     'teil3': {'title': 'Tanzkurs', 'situation': 'Sie und Ihre Gesprächspartnerin / Ihr Gesprächspartner möchten gemeinsam einen Tanzkurs besuchen. Überlegen Sie sich zusammen mit Ihrer Gesprächspartnerin / Ihrem Gesprächspartner, was zu tun ist.',
               'notes': ['Tanzschule oder Verein?', 'Wann und wie oft?', 'Kosten?', 'Welche Tanzart?', 'Andere Freunde fragen?']}},
    {'id': 'b1-sprechen-05', 'title': 'Wohngemeinschaft', 'teil1': T1,
     'partner': 'Anna, 29, aus Stuttgart, wohnt in einer Wohngemeinschaft mit drei Leuten, zwei Brüder, Krankenschwester, spricht Deutsch, Englisch und Italienisch, kocht gern, war schon in Italien und Griechenland',
     'teil2': {'topic': 'Wohngemeinschaft',
               'a': card('Person A', None, None, 'Früher war ich mit Freunden in der WG, allerdings hatten wir viele Meinungsverschiedenheiten, über Hausarbeit, Müll rausbringen, Lebensmittel. Jetzt bin ich allein und genieße meine Unabhängigkeit.'),
               'b': card('Person B', None, None, 'Ich lebe gerne in der WG, dort können wir viele Dinge miteinander teilen und um Hilfe bitten, wenn wir auf Schwierigkeiten stoßen. Wenn ich in der Zukunft heirate, habe ich vielleicht andere Gedanken.')},
     'teil3': {'title': 'Abendessen', 'situation': 'Sie und Ihre Gesprächspartnerin / Ihr Gesprächspartner arbeiten in der gleichen Firma. Sie wollen am Abend gemeinsam etwas essen. Überlegen Sie mit Ihrem Gesprächspartner / Ihrer Gesprächspartnerin, was zu tun ist.',
               'notes': ['Wen einladen?', 'Wann?', 'Wo?', 'Essen / Getränke?', 'Musik?']}},
]
assert not os.path.exists(OUT)
json.dump(S, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('wrote', len(S), 'sets')
