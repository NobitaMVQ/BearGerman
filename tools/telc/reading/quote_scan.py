"""quote_scan.py OUT.json -- list reading paragraphs that probably lack quotation marks (direct speech, quoted titles)."""
import json, glob, re, sys

D = '/home/user/Student-Parttime/data/telc'
Q = '„“”"‚‘’'
SPEECH = r'(?:sagt|sagte|sagen|fragt|fragte|fragen|erklärt|erklärte|meint|meinte|antwortet|antwortete|ruft|rief|betont|betonte|erzählt|erzählte|schreibt|schrieb|behauptet|warnt|findet|glaubt|kommentiert|berichtet|erwidert|lobt|verrät|bestätigt|ergänzt|fügt|denkt|dachte|lacht|lachte|flüstert|schimpft|klagt|beklagt|heißt es|stellt fest|so lautet|lautet)'
rows = []


def paras(it):
    out = []
    if 'texts' in it:
        for k, t in enumerate(it['texts']):
            for j, p in enumerate(t['paras']): out.append((('texts', k, 'paras', j), p))
    if 'passage' in it:
        for j, p in enumerate(it['passage']): out.append((('passage', j), p))
    if 'ads' in it:
        for k, t in enumerate(it['ads']):
            for j, p in enumerate(t['paras']): out.append((('ads', k, 'paras', j), p))
    return out


for f in sorted(glob.glob(D + '/b?/lesen?.json')):
    for it in json.load(open(f, encoding='utf8')):
        for path, p in paras(it):
            nq = sum(p.count(c) for c in Q)
            why = []
            if re.search(r'\?\s+' + SPEECH + r'\b', p) or re.search(r'[?!]\s+(?:so\s+)?' + SPEECH + r'\s+(?:er|sie|es|man|ich|wir|der|die|das|[A-ZÄÖÜ]\w+)\b', p): why.append('question/exclamation followed by speech verb')
            if re.search(r'\b' + SPEECH + r'\s+(?:er|sie|man|ich|wir|es|[A-ZÄÖÜ]\w+)\s*:', p): why.append('speech verb + colon')
            if re.search(r'\b(?:Liebe[rn]?|Lieber|Hallo|Sehr geehrte)\b[^.?!]{0,40}\s' + SPEECH + r'\b', p): why.append('letter greeting quoted without marks')
            if re.search(r'\b(?:heißt|heißen|hieß|nennt|genannt|nannte|Titel|Motto|Slogan)\b[^.?!]{0,60}', p) and nq == 0 and re.search(r'\b(?:heißt|hieß|nennt|nannte|genannt|Titel|Motto|Slogan|heißen)\s+(?:die|der|das|den|dem|ein|eine|ihr|sein|ihre)?\s*[A-ZÄÖÜ]\w+(?:\s+[A-ZÄÖÜ]\w+)?', p): why.append('name/title after heißt/nennt without marks')
            if nq % 2 == 1 and p.count('„') != p.count('“'): why.append('unbalanced quotation marks')
            if nq == 0 and p.count('?') >= 2 and re.search(SPEECH, p): why.append('several ? and a speech verb, no quote marks')
            if why:
                rows.append(dict(id=it['id'], path=list(path), nq=nq, why=why, text=p))
json.dump(rows, open(sys.argv[1], 'w', encoding='utf8'), ensure_ascii=False, indent=1)
import collections
print(len(rows), 'paragraphs flagged;', collections.Counter(w for r in rows for w in r['why']))
