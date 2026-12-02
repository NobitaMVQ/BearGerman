# -*- coding: utf-8 -*-
"""build_grammar.py -- turn the A1-B2 grammar page plus the B1 extension layers into one fragment for the app.
Output: grammar_fragment.html (all classes and ids prefixed with g-, sections collapsed, filter bar on top)."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bs4 import BeautifulSoup
from grammar_b1 import B1_LAYERS, tbl, V
from drills_data import D as DRILLS, TAG_DRILL
import json

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'german-grammar-a1-b2.html'), encoding='utf8').read()
soup = BeautifulSoup(src, 'html.parser')
layers = soup.select('main#main div.layer')
assert len(layers) == 8, len(layers)
# the B1 topics are not separate layers: each one goes into the original layer it belongs to, next to its related topic
NEW = {x['id']: x for x in BeautifulSoup(B1_LAYERS, 'html.parser').select('div.sec')}
LAYER = {l['id']: l for l in layers}
PLACE = [  # (new topic, layer, insert after this topic; None = end of the layer)
    ('imperative', 'verbs', 'separable'), ('reflexive-verbs', 'verbs', 'imperative'), ('lassen-werden', 'verbs', 'modal'),
    ('plusquam', 'verbs', 'praeteritum'), ('passiv-ext', 'verbs', 'passiv'), ('konj2-past', 'verbs', 'konjunktiv'),
    ('gender', 'articles', 'poss-art'), ('nouns-plural', 'articles', 'gender'), ('n-decl', 'articles', 'nouns-plural'),
    ('participles', 'adj-endings', None), ('nominalisation', 'adj-endings', None), ('dative-verbs', 'cases', 'dativ'),
    ('verb-prep', 'prepositions', None), ('da-wo', 'prepositions', None), ('time-expr', 'prepositions', None),
    ('verb-position', 'sentence', 'word-order'), ('indirect-q', 'sentence', 'questions'), ('conj-pairs', 'sentence', 'conjunctions'),
    ('connectors', 'sentence', 'conj-pairs'), ('wenn-als-ob', 'sentence', 'connectors'), ('rel-ext', 'sentence', 'rel-clauses'), ('tekamolo', 'sentence', 'FIRST'),
]
assert len(PLACE) == len(NEW) == 22 and {p[0] for p in PLACE} == set(NEW), (len(PLACE), len(NEW))
for tid, lid, after in PLACE:
    sec = NEW[tid]
    if after is None:
        LAYER[lid].append(sec)
    elif after == 'FIRST':
        LAYER[lid].select_one('div.sec').insert_before(sec)
    else:
        anchor = next(x for x in LAYER[lid].select('div.sec') if x.get('id') == after)
        anchor.insert_after(sec)

# the original Konjunktiv II topic gets a table by person
kj = next(x for x in LAYER['verbs'].select('div.sec') if x.get('id') == 'konjunktiv')
kj.select_one('div.sb2').append(BeautifulSoup('<h3>Konjunktiv II by person</h3>' + tbl(['Person', 'würde + Inf.', 'wäre', 'hätte', 'könnte'], [
    ['ich', f'{V("würde")} gehen', V('wäre'), V('hätte'), V('könnte')], ['du', f'{V("würdest")} gehen', V('wärst'), V('hättest'), V('könntest')],
    ['er / sie / es', f'{V("würde")} gehen', V('wäre'), V('hätte'), V('könnte')], ['wir', f'{V("würden")} gehen', V('wären'), V('hätten'), V('könnten')],
    ['ihr', f'{V("würdet")} gehen', V('wärt'), V('hättet'), V('könntet')], ['sie / Sie', f'{V("würden")} gehen', V('wären'), V('hätten'), V('könnten')],
]) + '<p>müsste, dürfte (with umlaut) and sollte, wollte follow the same endings as <em>könnte</em>: -e, -(e)st, -e, -en, -(e)t, -en.</p>', 'html.parser'))

root = BeautifulSoup('<div id="grRoot"></div>', 'html.parser').div
VARS = {'--text2': '--mute', '--acc': '--pick', '--bg3': '--soft', '--border': '--edge', '--art': '--g-art', '--adj': '--g-adj',
        '--noun': '--g-noun', '--verb': '--g-verb', '--prep': '--g-prep', '--conj': '--g-conj', '--text': '--ink'}
secs = 0
for l in layers:
    for s in l.select('div.sec'):
        secs += 1
        badge = s.select_one('span.badge')
        lv = [c for c in badge.get('class', []) if c in ('a1', 'a2', 'b1', 'b2')][0] if badge else 'a1'
        s['data-lv'] = lv
        if not s.get('id'):
            s['id'] = 'sec' + str(secs)
        s['data-topic'] = s['id']
        sh = s.select_one('div.sh')
        if sh.has_attr('onclick'):
            del sh['onclick']
        sh['data-gr'] = 'tog'
        sh['role'] = 'button'
        sh['tabindex'] = '0'
        sh['aria-expanded'] = 'false'
        chev = s.select_one('span.chev')
        chev['class'] = ['chev']
        body = s.select_one('div.sb2')
        body['class'] = ['sb2', 'hide']
    root.append(l)

# back-links from the original topics to the new B1 topics (so the logic runs both ways)
BACK = {
    'perfekt': [('plusquam', 'Plusquamperfekt'), ('konj2-past', 'Konjunktiv II in the past')],
    'praeteritum': [('plusquam', 'Plusquamperfekt')],
    'passiv': [('passiv-ext', 'Passive: modal, state, no subject')],
    'konjunktiv': [('konj2-past', 'Konjunktiv II in the past'), ('connectors', 'als ob')],
    'rel-clauses': [('rel-ext', 'Relative clauses with prepositions, Genitiv, wo, was')],
    'rel-pron': [('rel-ext', 'Relative clauses with prepositions')],
    'conjunctions': [('connectors', 'More connectors'), ('conj-pairs', 'Two-part conjunctions'), ('wenn-als-ob', 'wenn / als / ob')],
    'infinitive': [('connectors', 'damit vs um … zu')],
    'reflexive': [('reflexive-verbs', 'Reflexive verbs (Akkusativ and Dativ)')],
    'prep-akk': [('verb-prep', 'Verbs with fixed prepositions'), ('time-expr', 'Time prepositions')],
    'prep-dat': [('verb-prep', 'Verbs with fixed prepositions'), ('time-expr', 'Time prepositions')],
    'prep-gen': [('time-expr', 'Time prepositions')],
    'questions': [('indirect-q', 'Indirect questions')],
    'komparativ': [('wenn-als-ob', 'als vs wie')],
    'dativ': [('dative-verbs', 'Verbs with Dativ')],
    'def-art': [('gender', 'Recognising der / die / das'), ('n-decl', 'N-Deklination'), ('nouns-plural', 'Plural forms')],
    'modal': [('lassen-werden', 'lassen and werden')],
    'word-order': [('tekamolo', 'Order after the verb (Wer – Wem – Was – Wann …)'), ('verb-position', 'Verb position overview')],
}
for l in layers:
    for sec in l.select('div.sec'):
        for tid, label in [] if sec['id'] not in BACK else BACK[sec['id']][:0]:
            pass
        if sec['id'] in BACK:
            links = ' · '.join(f'<a data-gr="go" data-t="{i}">{t}</a>' for i, t in BACK[sec['id']])
            sec.select_one('div.sb2').append(BeautifulSoup(f'<p class="see">B1 follow-up: {links}</p>', 'html.parser'))

# practice button at the end of every topic that has a drill
for l in layers:
    for sec in l.select('div.sec'):
        d = DRILLS.get(sec['id'])
        if d:
            n = len(d[1])
            sec.select_one('div.sb2').append(BeautifulSoup(
                f'<div class="drillrow"><button type="button" class="dbtn" data-gr="drill" data-t="{sec["id"]}">Practise this topic · {n} questions</button>'
                f'<span class="dscore" data-d="{sec["id"]}"></span></div><div class="dpanel" data-d="{sec["id"]}" hidden></div>', 'html.parser'))

gsec = next(x for l in layers for x in l.select('div.sec') if x.get('id') == 'gender')
gsec.select_one('div.sb2').append(BeautifulSoup('<div class="drillrow"><button type="button" class="dbtn" data-gr="gen">Gender trainer with your Wortschatz words</button><span class="dscore">real nouns, with the clue that predicts each article</span></div>', 'html.parser'))

# legend + filter bar
head = BeautifulSoup('''
<div class="bar"><input type="search" id="grQ" placeholder="Search grammar (relative, Dativ, wenn, passive…)" aria-label="Search grammar">
<div class="lvs" role="group" aria-label="Level"><button type="button" data-gr="lv" data-v="all" class="on">All</button><button type="button" data-gr="lv" data-v="a1">A1</button><button type="button" data-gr="lv" data-v="a2">A2</button><button type="button" data-gr="lv" data-v="b1">B1</button><button type="button" data-gr="lv" data-v="b2">B2</button></div>
<div class="acts"><button type="button" data-gr="mix" class="pri">Quick mix · 10 questions</button><button type="button" data-gr="gen" class="pri">Gender trainer · your words</button><button type="button" data-gr="all" data-v="1">Expand all</button><button type="button" data-gr="all" data-v="0">Collapse all</button></div>
<div class="dpanel" id="grMix" hidden></div>
<div class="dpanel" id="grGen" hidden></div>
<p class="gcount" id="grCount" aria-live="polite"></p></div>
<div class="legend"><b>Colours:</b> <span class="art">Article</span> <span class="adj">Adjective</span> <span class="noun">Noun</span> <span class="verb">Verb</span> <span class="prep">Preposition</span> <span class="conj">Conjunction</span></div>
<div class="layers-nav" id="grNav"></div>
''', 'html.parser')
root.insert(0, head)
nav = root.find(id='grNav')
for l in layers:
    t = l.select_one('div.ltitle')
    num = t.select_one('span.lnum').get_text(strip=True)
    title = t.get_text(' ', strip=True)[len(num):].strip()
    b = soup.new_tag('button', type='button')
    b['data-gr'] = 'layer'
    b['data-t'] = l['id']
    b.string = f'{num} · {title.split("—")[0].strip()}'
    nav.append(b)

# short paradigm tables stay real tables; only text-heavy ones (long example cells) stack into cards on phones
for t in root.find_all('table'):
    rows = t.find_all('tr')
    heads = [th.get_text(' ', strip=True) for th in rows[0].find_all('th')] if rows and rows[0].find('th') else []
    cells = [td.get_text(' ', strip=True) for r in rows[1:] for td in r.find_all('td')]
    longest = max((len(c) for c in cells), default=0)
    avg = sum(len(c) for c in cells) / len(cells) if cells else 0
    wrap = soup.new_tag('div')
    wrap['class'] = ['tw']
    if heads and len(heads) == 3 and longest > 100:
        t['class'] = t.get('class', []) + ['stack']
        for r in rows[1:]:
            for i, td in enumerate(r.find_all('td')):
                if i < len(heads) and heads[i]:
                    td['data-l'] = heads[i]
    if len(heads) >= 6:
        t['class'] = t.get('class', []) + ['wide']
    t.wrap(wrap)

# prefix every class and id
for tag in root.find_all(True):
    if tag.has_attr('class'):
        tag['class'] = ['g-' + c for c in tag['class']]
    if tag.has_attr('id') and tag['id'] not in ('grRoot', 'grQ', 'grCount', 'grNav', 'grMix', 'grGen'):
        tag['id'] = 'g-' + tag['id']
    if tag.has_attr('style'):
        st = tag['style']
        for a, b in VARS.items():
            st = st.replace(f'var({a})', f'var({b})')
        tag['style'] = st
out = str(root)
out = out.replace('&amp;amp;', '&amp;')
open(os.path.join(HERE, 'grammar_fragment.html'), 'w', encoding='utf8').write(out)
print('layers', len(layers), 'sections', secs, 'bytes', len(out.encode('utf8')))

js = 'const GR_DRILLS=' + json.dumps({k: {'title': v[0], 'items': [dict({'t': it[0], 'o': it[1], 'a': it[2], 'e': it[3]}, **({'l': it[4]} if len(it) > 4 else {})) for it in v[1]]} for k, v in DRILLS.items()}, ensure_ascii=False, separators=(',', ':')) + ';\nconst GR_TAG_DRILL=' + json.dumps(TAG_DRILL) + ';\n'
open(os.path.join(HERE, 'drills.js'), 'w', encoding='utf8').write(js)
print('drills.js', len(js.encode('utf8')), 'bytes,', sum(len(v[1]) for v in DRILLS.values()), 'questions')
