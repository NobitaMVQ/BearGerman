"""Extract every saved quiz page into uniform JSON items.
usage: python3 -I tools/extract.py  (writes ../items_raw.json)"""
import re, os, sys, json, html, collections
sys.path.insert(0, os.path.dirname(__file__))
from bs4 import BeautifulSoup, Comment
from idx import parse
from classify import feat

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEC = {
    'Lesen Teil 1': 'lesen1', 'Lesen Teil 2': 'lesen2', 'Lesen Teil 3': 'lesen3',
    'Sprachbausteine Teil 1': 'sprach1', 'Sprachbausteine Teil 2': 'sprach2',
    'Hören': 'hoeren', 'Schreiben : Beschwerdebrief': 'schreiben', 'Sprechen': 'sprechen',
}


def cfdecode(hx):
    k = int(hx[:2], 16)
    return ''.join(chr(int(hx[i:i + 2], 16) ^ k) for i in range(2, len(hx), 2))


def soup_of(path):
    h = open(path, encoding='utf8').read()
    s = BeautifulSoup(h, 'lxml')
    for t in s(['style', 'script']):
        t.decompose()
    for c in s.find_all(string=lambda x: isinstance(x, Comment)):
        c.extract()
    for a in s.select('[data-cfemail]'):
        a.replace_with(cfdecode(a['data-cfemail']))
    return s, h


def tx(el):
    """element -> text with paragraph/line breaks preserved."""
    el = BeautifulSoup(str(el), 'lxml')
    from bs4 import NavigableString
    for ns in list(el.find_all(string=True)):
        if isinstance(ns, NavigableString) and not isinstance(ns, Comment):
            ns.replace_with(re.sub(r'\s+', ' ', str(ns)))
    for b in el.find_all('br'):
        b.replace_with('\n')
    for inp in el.find_all('input'):
        inp.decompose()
    for blk in el.find_all(['p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'li']):
        blk.insert_before('\n')
        blk.insert_after('\n')
    t = el.get_text()
    return t


def flat(t):
    return re.sub(r'\s+', ' ', t.replace('\xa0', ' ')).strip()


def paras(t):
    t = t.replace('\xa0', ' ')
    ps = [flat(x) for x in re.split(r'\n\s*\n|\n', t)]
    return [p for p in ps if p]


def js_answers(raw_html):
    """pull the answer object out of the quiz script."""
    for m in re.finditer(r'(?:const|let|var)\s+(correctAnswers|answers)\s*=\s*\{(.*?)\};?', raw_html, re.S):
        body = re.sub(r'//[^\n]*', '', m.group(2))
        pairs = re.findall(r'["\']?([\w]+)["\']?\s*:\s*["\']([^"\']*)["\']', body)
        if pairs:
            return dict(pairs)
    return {}


def ex_headline(s, lv, sec):
    boxes = s.select('div.question-box')
    texts = []
    for b in boxes:
        qt = b.select_one('.question-text') or b
        corr = b.get('data-correct', '')
        texts.append({'text': paras(tx(qt)), 'answer': None if corr.strip() == '__NO_CORRECT_ANSWER__' else flat(corr)})
    pool = [flat(tx(d)) for d in s.select('.right-column .draggable')]
    return {'texts': texts, 'pool': pool}


def ex_ad(s, lv, sec):
    boxes = s.select('div.question-box')
    ads = []
    for b in boxes:
        qt = b.select_one('.question-text') or b
        corr = b.get('data-correct', '')
        ads.append({'text': paras(tx(qt)), 'answer': None if corr.strip() == '__NO_CORRECT_ANSWER__' else flat(corr)})
    pool = [flat(tx(d)) for d in s.select('.right-column .draggable')]
    return {'ads': ads, 'pool': pool}


def ex_mc(s, raw):
    ans = js_answers(raw)
    ts = s.select_one('.text-section')
    title = flat(ts.h1.get_text()) if ts and ts.h1 else ''
    if ts and ts.h1:
        ts.h1.decompose()
    passage = paras(tx(ts)) if ts else []
    qs = []
    for card in s.select('.question-card'):
        stem = flat(card.h3.get_text()) if card.h3 else ''
        stem = re.sub(r'^\d+\s*[.)]\s*', '', stem)
        opts = []
        name = None
        for lab in card.find_all('label'):
            i = lab.find('input')
            name = i.get('name')
            opts.append({'key': i.get('value'), 'text': flat(lab.get_text())})
        qs.append({'q': stem, 'options': opts, 'answer': ans.get(name)})
    return {'heading': title, 'passage': passage, 'questions': qs}


def ex_tf(s, raw, level_sec):
    ans = js_answers(raw)
    groups = []
    ts = s.select_one('.text-section')
    passage = []
    heading = ''
    if ts:
        if ts.h1:
            heading = flat(ts.h1.get_text()); ts.h1.decompose()
        passage = paras(tx(ts))
    for qc in s.select('.quiz-container'):
        h2 = qc.find('h2')
        title = flat(h2.get_text()).replace('🎧', '').strip() if h2 else ''
        au = qc.find('source')
        audio = au.get('src').lstrip('./') if au and au.get('src') else None
        sts = []
        for tr in qc.find_all('tr'):
            ins = tr.find_all('input')
            if not ins:
                continue
            name = ins[0].get('name')
            tds = tr.find_all('td')
            text = flat(tds[-1].get_text())
            text = re.sub(r'^\d+\s*[.)]\s*', '', text)
            sts.append({'text': text, 'answer': ans.get(name)})
        groups.append({'title': title, 'audio': audio, 'statements': sts})
    # tf reading pages without .quiz-container
    if not groups:
        sts = []
        for tr in s.find_all('tr'):
            ins = tr.find_all('input')
            if not ins:
                continue
            name = ins[0].get('name')
            text = re.sub(r'^\d+\s*[.)]\s*', '', flat(tr.find_all('td')[-1].get_text()))
            sts.append({'text': text, 'answer': ans.get(name)})
        groups.append({'title': heading, 'audio': None, 'statements': sts})
    return {'heading': heading, 'passage': passage, 'groups': groups}


def ex_cloze_mc(s, raw):
    ans = js_answers(raw)
    letter = s.select_one('.letter') or s.select_one('.container')
    for sp in letter.select('span.blank'):
        n = re.sub(r'\D', '', sp.get('id', '') or sp.get_text())
        sp.replace_with('{%s}' % (n or sp.get_text().strip()))
    text = paras(tx(letter))
    blanks = {}
    for blk in s.select('.question-block'):
        n = blk.get('data-blank')
        opts = [flat(l.get_text()) for l in blk.select('label.option')]
        blanks[n] = {'options': opts, 'answer': ans.get(n)}
    ordered = [dict(n=int(k), **v) for k, v in sorted(blanks.items(), key=lambda kv: int(kv[0]))]
    return {'text': text, 'blanks': ordered}


def ex_cloze_bank(s, raw):
    q = s.select_one('.quiz-text')
    hd = s.select_one('.game-layout .header')
    answers = []
    i = 0
    for sp in q.select('span.blank'):
        i += 1
        answers.append(sp.get('data-answer', '').strip())
        sp.replace_with('{%d}' % i)
    text = paras(tx(q))
    bank = [d.get('data-word') or flat(d.get_text()) for d in s.select('.word-bank .draggable')]
    return {'heading': flat(hd.get_text()) if hd else '', 'text': text, 'answers': answers, 'bank': bank}


def ex_schreiben(s, raw):
    ts = s.select_one('.task-side')
    yb = ts.select_one('.yellow-box')
    meta = flat(yb.get_text()) if yb else ''
    ad = ts.select_one('.ad-full')
    ad_title = flat(ad.h3.get_text()) if ad and ad.h3 else ''
    if ad and ad.h3:
        ad.h3.decompose()
    ad_text = paras(tx(ad)) if ad else []
    if ad: ad.decompose()
    if yb: yb.decompose()
    body = paras(tx(ts))
    start = next((k for k, l in enumerate(body) if k > 0 and (l.startswith('Behandeln') or l.startswith('Schreiben Sie eine Antwort') or l.endswith(':'))), None)
    end = next((k for k, l in enumerate(body) if l.startswith('Vergessen')), len(body))
    if start is None:
        situation, instr, points, rest_ = body[:end], '', [], body[end:]
    else:
        situation, instr, points, rest_ = body[:start], body[start], body[start + 1:end], body[end:]
    kind = flat(s.select_one('.header-top div[style]').get_text()) if s.select_one('.header-top div[style]') else ''
    m = re.search(r'(\d+)\s*Minuten', meta); mins = int(m.group(1)) if m else 30
    w = re.search(r'(\d+)\s*Wörter', meta); words = int(w.group(1)) if w else 150
    return {'kind': kind, 'minutes': mins, 'min_words': words, 'ad_title': ad_title, 'ad': ad_text, 'situation': situation, 'instruction': instr, 'points': points, 'reminder': ' '.join(rest_)}


def main():
    items, problems = [], []
    n = 0
    for lv, p in [('b1', 'indexb1.html'), ('b2', 'indexb2.html')]:
        order = collections.Counter()
        for sec, href, lab in parse(os.path.join(S, p)):
            part = SEC.get(sec) or ('hoeren' if 'Hören' in sec else None)
            f = os.path.join(S, 'raw', '%s__%s' % (lv, href.replace('/', '__')))
            order[part] += 1
            base = {'id': '%s-%s-%02d' % (lv, part, order[part]), 'level': lv, 'part': part, 'label': lab,
                    'source': href, 'group': 'tuerkei' if 'Türkei' in sec else None}
            t = feat(f)
            try:
                if t == 'pdf':
                    base.update(type='pdf', file=os.path.basename(f))
                elif t == 'UNKNOWN':
                    problems.append((base['id'], href, 'page missing on server (served home page)'))
                    continue
                else:
                    s, raw = soup_of(f)
                    if t == 'headline_match': base.update(type=t, **ex_headline(s, lv, sec))
                    elif t == 'ad_match': base.update(type=t, **ex_ad(s, lv, sec))
                    elif t == 'mc': base.update(type=t, **ex_mc(s, raw))
                    elif t == 'tf': base.update(type='tf', **ex_tf(s, raw, sec))
                    elif t == 'cloze_mc': base.update(type=t, **ex_cloze_mc(s, raw))
                    elif t == 'cloze_bank': base.update(type=t, **ex_cloze_bank(s, raw))
                    elif t == 'schreiben': base.update(type=t, **ex_schreiben(s, raw))
                items.append(base)
            except Exception as e:
                problems.append((base['id'], href, repr(e)))
    json.dump(items, open(os.path.join(S, 'items_raw.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(len(items), 'items;', len(problems), 'problems')
    for p in problems: print(p)


if __name__ == '__main__':
    main()
