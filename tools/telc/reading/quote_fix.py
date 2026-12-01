"""quote_fix.py [--apply] -- hand-checked quotation-mark repairs in reading texts.
Each edit is (item id, old substring, new substring); the old text must occur exactly once in the item.
Every edit is checked: only punctuation/case/spacing may change, except the words listed in WORD_OK."""
import json, re, sys, difflib

DATA = '/home/user/Student-Parttime/data/telc'
apply = '--apply' in sys.argv

E = [
 # --- B1 Lesen 2: Die Sendung mit der Maus
 ('b1-lesen2-04', 'Wie heißt doch noch mal der, der die Maus gezeichnet hat? Fragt Anna.', '„Wie heißt doch noch mal der, der die Maus gezeichnet hat?“, fragt Anna.'),
 ('b1-lesen2-04', 'Maus Oleum heißt', '„Maus Oleum“ heißt'),
 ('b1-lesen2-04', 'Was steckt in einer Parkuhr? Wie funktioniert eine Luftpumpe? Woraus wird Creme gemacht? Wie kommen die Löcher in den Käse?', '„Was steckt in einer Parkuhr? Wie funktioniert eine Luftpumpe? Woraus wird Creme gemacht? Wie kommen die Löcher in den Käse?“'),
 ('b1-lesen2-04', 'Liebe Maus heißt es da. Wir sind heute an einem Druckzentrum vorbeigefahren. Bitte sage uns doch wie eine Zeitung gemacht wird seit 1971 ist die Maus aktiv: Sie reist in die Vergangenheit oder blickt in die Zukunft sie beantwortet',
  '„Liebe Maus“, heißt es da. „Wir sind heute an einem Druckzentrum vorbeigefahren. Bitte sage uns doch, wie eine Zeitung gemacht wird.“ Seit 1971 ist die Maus aktiv: Sie reist in die Vergangenheit oder blickt in die Zukunft, sie beantwortet'),
 # --- B1 Lesen 1
 ('b1-lesen1-19', 'Unterschied. “Die Schokolade bei uns ist immer knackiger als im Supermarkt.„Offenbar', 'Unterschied. Die Schokolade bei uns ist immer knackiger als im Supermarkt.“ Offenbar'),
 # --- B1 Lesen 2: Haustiere
 ('b1-lesen2-15', 'Schröther: Morgens vor der Arbeit', 'Schröther: „Morgens vor der Arbeit'),
 ('b1-lesen2-15', 'Wellnesshotel für Hunde.„.', 'Wellnesshotel für Hunde.“'),
 ('b1-lesen2-15', 'aus Erfurt: Unsere Familie', 'aus Erfurt: „Unsere Familie'),
 ('b1-lesen2-15', 'Hundefreunde eingeladen.„.', 'Hundefreunde eingeladen.“'),
 ('b1-lesen2-15', 'bestätigen auch Fachleute: Haustiere können', 'bestätigen auch Fachleute: „Haustiere können'),
 ('b1-lesen2-15', 'eine wichtige Rolle.„Das Haustier', 'eine wichtige Rolle.“ Das Haustier'),
 ('b1-lesen2-18', 'wie eine deutsche Anwältin.', 'wie eine deutsche Anwältin.“'),
 # --- B1 Lesen 3 (a quoted title split over two lines)
 ('b1-lesen3-04', 'Glas-Palast„, Aquqrelle', 'Glas-Palast“, Aquarelle'),
 # --- B2 Lesen 1
 ('b2-lesen1-01', 'anregen \' immer', 'anregen, immer'),
 ('b2-lesen1-01', 'führen Langfristig', 'führen. Langfristig'),
 ('b2-lesen1-01', 'Grüßen.um sie', 'Größen, um sie'),
 ('b2-lesen1-01', 'Online -Handel nie ganz vermeiden lassen. Erklärt Birgit', 'Online-Handel nie ganz vermeiden lassen“, erklärt Birgit'),
 ('b2-lesen1-01', 'Kunden nutzen im Online-Handel gerne', 'Kunden nutzen im Online-Handel gerne'),
 ('b2-lesen1-18', 'Bären, wir machen keine niedlichen Plüschtiere.', 'Bären. „Wir machen keine niedlichen Plüschtiere.'),
 ('b2-lesen1-18', 'in ihrer Umwelt sind„, erklärt', 'in ihrer Umwelt sind“, erklärt'),
 ('b2-lesen1-18', 'Gründe. Wer will schon', 'Gründe. „Wer will schon'),
 ('b2-lesen1-18', 'wecken dagegen Gefühle„, erklärt', 'wecken dagegen Gefühle“, erklärt'),
 ('b2-lesen1-18', 'Zusammengehörigkeit, „Bei solchen Spielen', 'Zusammengehörigkeit. „Bei solchen Spielen'),
 ('b2-lesen1-18', 'an einem Tisch zusammen, erklärt Stefan Wiese', 'an einem Tisch zusammen“, erklärt Stefan Wiese'),
 ('b2-lesen1-18', 'Nach einer gemeinsamen Spielrunde stehen meist alle mit einem Lächeln vom Tisch auf, ergänzt er.', '„Nach einer gemeinsamen Spielrunde stehen meist alle mit einem Lächeln vom Tisch auf“, ergänzt er.'),
 ('b2-lesen1-18', 'Wenn ein Kind zu viel Spielzeug hat, wird sich seine Phantasie nicht weiterentwickeln„, warnt', '„Wenn ein Kind zu viel Spielzeug hat, wird sich seine Phantasie nicht weiterentwickeln“, warnt'),
 ('b2-lesen1-34', 'Schulanfang in der Rabenschule. So heißt', '„Schulanfang in der Rabenschule“. So heißt'),
 # --- B2 Lesen 2
 ('b2-lesen2-07', 'vor Speicher voll„. Damit', 'vor „Speicher voll“. Damit'),
 ('b2-lesen2-07', 'Melanie Hoffmann sagt: “Starke', 'Melanie Hoffmann sagt: „Starke'),
 ('b2-lesen2-07', 'in Neu York passiert ist„. In', 'in Neu York passiert ist.“ In'),
 ('b2-lesen2-07', 'sich so “Eselsbrücken„zu bauen', 'sich so „Eselsbrücken“ zu bauen'),
 ('b2-lesen2-07', 'Hartmann “sortiert„jetzt', 'Hartmann „sortiert“ jetzt'),
 ('b2-lesen2-07', 'Schubladen ihres Aktenschrankes in ihrem Büro: “Ich', 'Schubladen ihres Aktenschrankes in ihrem Büro: „Ich'),
 ('b2-lesen2-07', 'Ich vergesse viel weniger„', 'Ich vergesse viel weniger.“'),
 ('b2-lesen2-23', 'Das fasziniert mich», erklärt', 'Das fasziniert mich“, erklärt'),
 ('b2-lesen2-23', 'einen Termin in einer anderen Stadt hat?', 'einen Termin in einer anderen Stadt hat?“'),
 ('b2-lesen2-26', '„Eine “Blüte„findet, kann', 'Eine „Blüte“ findet, kann'),
 # --- B2 Lesen 3
 ('b2-lesen3-04', 'AUSBILDUNG ZU MACHEN», heißt', 'AUSBILDUNG ZU MACHEN“, heißt'),
 ('b2-lesen3-05', 'AUSBILDUNG ZU MACHEN», heißt', 'AUSBILDUNG ZU MACHEN“, heißt'),
 ('b2-lesen3-13', 'Kochen und waschen um 1900 lautet', '„Kochen und Waschen um 1900“ lautet'),
 ('b2-lesen3-13', 'Puppentheater „Die Langohren- am', 'Puppentheater „Die Langohren“ am'),
 ('b2-lesen3-13', 'spielt “Hätschi. Kleine Anna„und', 'spielt „Hätschi. Kleine Anna“ und'),
 ('b2-lesen3-26', 'Schokolade und Pommes frites„: 14.', '„Schokolade und Pommes frites“: 14.'),
 ('b2-lesen3-28', 'das Thema Tiere im Mietrecht„,', 'das Thema „Tiere im Mietrecht“,'),
]
E = [e for e in E if e[1] != e[2]]
WORD_OK = {('Aquqrelle', 'Aquarelle'), ('Grüßen', 'Größen')}


def toks(s):
    s = re.sub(r'[„“”"»«‚‘’\'.,;:!?()–—\-/]+', ' ', s.lower())
    return s.split()


def paras(it):
    out = []
    for k, t in enumerate(it.get('texts', [])):
        for j in range(len(t['paras'])): out.append((t['paras'], j))
    if 'passage' in it:
        for j in range(len(it['passage'])): out.append((it['passage'], j))
    for k, t in enumerate(it.get('ads', [])):
        for j in range(len(t['paras'])): out.append((t['paras'], j))
    return out


cache = {}
bad = 0
for iid, old, new in E:
    lv, part, _ = iid.split('-')
    fn = f'{DATA}/{lv}/{part}.json'
    data = cache.setdefault(fn, json.load(open(fn, encoding='utf8')))
    it = next(x for x in data if x['id'] == iid)
    hits = [(l, j) for l, j in paras(it) if old in l[j]]
    if len(hits) != 1 or hits[0][0][hits[0][1]].count(old) != 1:
        print('NOT UNIQUE/MISSING', iid, repr(old[:50]), len(hits)); bad += 1; continue
    l, j = hits[0]
    a, b = toks(old), toks(new)
    ops = [(x, y) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != 'equal'
           for x, y in [(' '.join(a[i1:i2]), ' '.join(b[j1:j2]))]]
    # compare case-insensitively against allowed word fixes (original casing)
    ow, nw = old.replace('„', '').split(), new.replace('„', '').split()
    flag = ''
    if ops:
        flag = 'WORDS: ' + '; '.join(f'{x}->{y}' for x, y in ops)
        okw = any((o, n) in WORD_OK for o in old.split() for n in new.split()) or any(x in {'aquqrelle', 'grüßen'} for x, _ in ops)
        if not okw:
            bad += 1; flag = 'UNEXPECTED ' + flag
    print(iid, 'ok' if not flag else flag)
    l[j] = l[j].replace(old, new)
if bad:
    print('PROBLEMS:', bad, '- nothing written'); sys.exit(1)
if apply:
    for fn, d in cache.items():
        json.dump(d, open(fn, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('written', len(cache), 'files')
else:
    print('dry run OK;', len(E), 'edits')
