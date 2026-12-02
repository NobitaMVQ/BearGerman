"""Creates data/telc/b1/schreiben.json: seven B1 e-mail writing tasks supplied by the learner (PETRA ... ANNIKA)."""
import json, os
OUT = '/home/user/Student-Parttime/data/telc/b1/schreiben.json'
WORDS = 100  # telc sets no word count for B1 (checked in the official Uebungstest 1); about 100 words is a guideline


def task(n, name, mail, points, sender=None):
    sender = (sender or name).title()
    return {'id': f'b1-schreiben-{n:02d}', 'level': 'b1', 'part': 'schreiben', 'type': 'schreiben', 'title': name,
            'source': 'added by the learner', 'kind': 'Schreiben: E-Mail', 'minutes': 30, 'words': WORDS,
            'ad_title': f'E-Mail von {sender}',
            'ad': mail,
            'situation': [f'Ihre Freundin / Ihr Freund {sender} hat Ihnen geschrieben. Antworten Sie auf die E-Mail.'],
            'instruction': 'Schreiben Sie etwas zu allen vier Punkten:',
            'points': points,
            'reminder': 'Überlegen Sie sich vor dem Schreiben eine passende Reihenfolge der Punkte, einen passenden Betreff, eine passende Anrede, Einleitung und einen passenden Schluss. telc gibt keine feste Wortzahl vor; etwa 100 Wörter genügen.'}


T = []
T.append(task(1, 'PETRA', [
    'Liebe(r) ……..',
    'Ich habe eine tolle Überraschung. Stell dir vor, was mir mein Onkel angeboten hat. Er rief mich am Samstag an. Er hat ein großes Ferienhaus im Schwarzwald. Das Haus kann ich für die Ferien kostenlos haben. Ich kann auch Freunde mitbringen! Wäre das nichts für uns? Wir könnten uns alle dort treffen. Du, deine Eltern und Freunde, und ich mit meiner Familie und meinen Freunden. Ich würde mich wahnsinnig freuen, wenn das klappen würde. Bitte schreibe mir so schnell du kannst, damit wir alles planen können. Urlaub im Schwarzwald - das wird traumhaft schön!',
    'Herzliche Grüße', 'Petra'],
    ['Warum Sie gern nach Deutschland kommen möchten', 'Wie Sie anreisen wollen', 'Was Sie gemeinsam machen könnten', 'Wen Sie mitbringen möchten']))
T.append(task(2, 'EVA', [
    'Liebe(r) ……..',
    'wie geht es denn so mit dem Deutsch lernen? Kommst du gut voran, und was machst du im Moment so? Stell dir vor, ich habe die neue Stelle bei der Zeitschrift VIA bekommen! Ich arbeite jetzt als Journalistin, und das war ja immer mein Traumberuf!',
    'VIA wird vor allem von jüngeren Leuten gelesen. Deshalb schreiben wir viel über Berufe und Ausbildungen und auch über Freizeit und Sport. Für die nächsten Hefte von VIA planen wir jetzt eine neue Serie über Berufswünsche. Was ist eigentlich dein Traumberuf? Wenn du möchtest, schicke ich dir gerne einmal ein Exemplar von VIA, damit du siehst, was ich so mache.',
    'Ich freue mich schon auf deine Antwort.', 'Herzliche Grüße', 'Eva'],
    ['Fortschritte beim Deutschlernen', 'Auf Evas neue Stelle reagieren', 'Was es Neues bei Ihnen gibt', 'Ihr Traumberuf']))
T.append(task(3, 'JAN', [
    'Liebe(r) ……..',
    'wir haben lange nichts mehr voneinander gehört. Ich hoffe, es geht dir gut. Gibt es bei dir Neuigkeiten? Ich bin nun schon seit zwei Monaten in Würzburg, und mein neuer Job gefällt mir sehr gut. In der Firma fühle ich mich wohl, mit meinen Kollegen verstehe ich mich prima und die Arbeit macht mir großen Spaß.',
    'Allerdings habe ich ein Problem: Außer meinen Kollegen kenne ich hier in der Stadt noch niemanden. In meiner Freizeit bin ich oft allein und weiß nicht, was ich machen soll. Wie könnte ich neue Leute kennenlernen? Hast du vielleicht einen Tipp für mich?',
    'Würzburg ist wirklich eine schöne Stadt mit vielen Sehenswürdigkeiten. Hast du Lust, mich mal an einem Wochenende zu besuchen? Ich würde mich sehr freuen.',
    'Viele Grüße', 'Sophie'],
    ['Was es Neues bei Ihnen gibt', 'Was Sie selbst gerne in Ihrer Freizeit machen', 'Tipps für Sophie', 'Reaktion auf den Vorschlag'], sender='Sophie'))
T.append(task(4, 'NADJA', [
    'Liebe(r) ……..',
    'ich hoffe, dir geht’s gut. Stell dir vor, bei mir gibt es Neuigkeiten. Du weißt doch, dass wir schon lange von einem Garten geträumt haben. Jetzt haben wir endlich einen am Stadtrand gefunden. Da er sehr groß ist, wollte ich dich fragen, ob du nicht Lust hast, den Garten mit uns zu teilen.',
    'Die Miete ist gar nicht so hoch. Du könntest dort Salat und Gemüse anpflanzen, natürlich auch Blumen, ganz wie du willst. Es gibt auch Obstbäume und eine große Wiese, auf der man sich einfach hinlegen kann, und wir könnten im Garten auch grillen. Was denkst du? Wäre das nicht toll?',
    'Antworte mir bald.', 'Alles Liebe', 'Deine Nadja'],
    ['Reaktion auf den Vorschlag', 'Fragen zum Garten', 'Weg zum Garten', 'Was es bei Ihnen Neues gibt']))
T.append(task(5, 'NICOLE', [
    'Liebe(r) ……..',
    'entschuldige, dass ich dir so lange nicht mehr geschrieben habe. Aber weißt du, mein älterer Bruder, der schon lange im Ausland lebt, ist jetzt für zwei Monate bei uns. Wir unternehmen einiges zusammen, z.B. gehen wir nachmittags ins Schwimmbad oder abends ins Kino.',
    'Wir verstehen uns eigentlich ganz gut, aber dennoch habe ich ein Problem mit ihm: Wenn es im Fernsehen Sportsendungen gibt, dann bekomme ich ihn nicht mehr weg vom Fernseher! Er sitzt dann stundenlang nur da und sieht fern, ganz egal wie schön das Wetter draußen ist! Was soll ich bloß tun? Überhaupt nichts sagen oder soll ich mit ihm deswegen streiten? Er fährt bald wieder weg und ich möchte doch mit ihm zusammen sein. Was würdest du machen?',
    'Hast du vielleicht ein paar Tipps oder Ratschläge für mich?',
    'Herzliche Grüße', 'Nicole'],
    ['Eigene Erfahrungen mit Geschwistern, Freunden …', 'Tipps für Nicole', 'Was Sie über den Bruder denken', 'Was Sie selbst gern gemeinsam mit anderen machen']))
T.append(task(6, 'ANDREAS', [
    'Liebe(r) ……..',
    'Heute habe ich Zeit, dir ein paar Zeilen zu schreiben. Der Urlaub war so schön, aber seit ich zurück bin, habe ich im Büro sehr viel Arbeit. Bestimmt brauche ich schon bald wieder Urlaub!',
    'Während ich weg war, hat sich hier übrigens einiges geändert: Es gibt einen neuen Kollegen, er heißt Roberto. Was aber die größte Veränderung ist: Er arbeitet mit mir in meinem Büro, das heißt, ich habe endlich jemanden, mit dem ich mich zwischendurch auch ein bisschen unterhalten kann! Roberto ist aus Spanien hierher gezogen. Er kennt noch niemanden hier, außer mir natürlich, und ist meistens allein. Denkst du, dass ich ihn und ein paar andere Arbeitskollegen einmal einladen sollte? Was würdest du tun? Na gut, für heute muss ich Schluss machen. Melde dich doch bald einmal bei mir!',
    'Viele Grüße', 'Andreas'],
    ['Vorschlag, wie Andreas seinem Arbeitskollegen helfen kann', 'Wie Sie am liebsten arbeiten (alleine oder mit Kollegen)', 'Was Sie nach dem Urlaub gemacht haben', 'Was es bei Ihnen Neues gibt']))
T.append(task(7, 'ANNIKA', [
    'Liebe(r) ……..',
    'Wie geht’s dir? Hattest du ein schönes Wochenende? Hier hat es die ganze Zeit geregnet, deshalb bin ich zuhause geblieben.',
    'Du hattest vorgeschlagen, dass wir im Sommer zusammen verreisen könnten. Die Idee finde ich super! An welches Reiseziel denkst du? Ich bin gerne am Meer, mag aber auch Städtereisen. Wichtig ist für mich nur, dass ich auch ein bisschen Sport machen kann. Die Reise sollte aber nicht zu viel kosten, denn ich habe vor Kurzem schon viel für eine Autoreparatur bezahlen müssen. Was meinst du: Wie können wir günstig Urlaub machen? Es muss ja kein Luxushotel sein.',
    'Schreib mir bald, dann können wir anfangen zu planen.',
    'Viele Grüße', 'Annika'],
    ['Was Sie am Wochenende unternommen haben', 'Wohin Sie gerne reisen würden', 'Was Sie im Urlaub gerne machen', 'Wie man beim Reisen Geld sparen kann']))
assert not os.path.exists(OUT)
json.dump(T, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('wrote', len(T), 'tasks')
