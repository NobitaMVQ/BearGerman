"""tag_gaps.py [--apply] -- give every Sprachbausteine gap a grammar tag (blank['g']) by rules on the option set,
the key and the neighbouring words. Rules are deliberately simple; the distribution and a sample are printed for hand review."""
import json, glob, re, sys, collections

D = '/home/user/Student-Parttime/data/telc'
apply = '--apply' in sys.argv

ART = set('der die das den dem des ein eine einen einem einer eines kein keine keinen keinem keiner dieser diese dieses diesen diesem jede jeder jedes jeden jedem manche mancher manchen alle allen aller'.split())
POSS = re.compile(r'^(mein|dein|sein|ihr|unser|euer|eur|dies|jed|manch|kein|all|solch|welch|einig|viel|wenig|mehrer)(e|en|em|er|es)?$')
RELW = set('der die das den dem des denen deren dessen welche welcher welches welchen welchem was wer wen wem wo'.split())
PERS = set('ich mich mir du dich dir er ihn ihm es sie ihr wir uns ihr euch ihnen sich'.split())
PREP = set('an auf in mit bei zu von für über um aus nach durch vor unter ohne gegen seit bis wegen trotz während statt anstatt am im zum zur vom beim ins ans aufs hinter neben zwischen ab außer entlang innerhalb außerhalb gemäß laut dank'.split())
CONTR = set('am im zum zur vom beim ins ans aufs'.split())
CONJ = set('weil denn obwohl dass wenn als da damit ob bevor nachdem während seit seitdem sodass falls indem aber sondern und oder wann wie bis solange sobald obgleich'.split())
CONNADV = set('deshalb deswegen darum daher trotzdem außerdem dann danach sonst also allerdings jedoch dennoch folglich zudem ferner schließlich zunächst'.split())
PAIR = set('zwar sondern weder noch sowohl entweder desto je'.split())
MODAL = set('kann kannst können könnte könntest könnten könntet konnte konntest konnten konntet musst muss müssen müsste müsstest müssten musste musstest mussten soll sollst sollen sollte solltest sollten solltet will willst wollen wollte wolltest wollten wolltet darf darfst dürfen dürfte dürftest dürften durfte durftest durften mag magst mögen möchte möchtest möchten mochte mochten'.split())
KONJ = set('würde würden würdest wäre wären hätte hätten hättest'.split())
AUX = set('hat habe haben hatte hatten ist sind war waren wird werden wurde wurden worden geworden bin bist'.split())
QW = set('wann wie wer wen wem wessen warum weshalb wieso wo woher wohin wofür womit worüber woran worauf'.split())
NEG = set('kein keine keinen keinem keiner nicht nichts niemand nie niemals'.split())
COMP = re.compile(r'(er|r)$')
DA = re.compile(r'^(da|wo)(r)?(für|von|mit|bei|zu|an|auf|über|um|aus|nach|durch|gegen|ran|rauf|rüber|rum|raus|rin|rin|rin|vor|hin|neben|zwischen|unter|in)$')

LABEL = {
    'art-case': 'Articles and case endings', 'adj-ending': 'Adjective endings', 'pers-pron': 'Personal pronouns',
    'reflexive': 'Reflexive pronouns', 'rel-pron': 'Relative pronouns', 'prep': 'Prepositions and case',
    'da-compound': 'Verbs with prepositions (da-/wo- compounds)', 'conj': 'Conjunctions and connectors',
    'conj-pair': 'Two-part conjunctions', 'wenn-als': 'wenn / als / wann / da', 'modal': 'Modal verbs',
    'konj2': 'Konjunktiv II', 'aux': 'Perfekt, Passiv and auxiliary verbs', 'verb-form': 'Verb forms and tenses',
    'question-word': 'Question words', 'comparison': 'Comparison', 'negation': 'Negation', 'noun-form': 'Plural and noun forms', 'vocab': 'Vocabulary and meaning',
}


def ctx(it, n):
    full = ' '.join(it['text'])
    m = re.search(r'\{%d\}' % n, full)
    if not m:
        return '', ''
    before = re.findall(r"[\wÄÖÜäöüß\-]+|[,.;:!?]", full[:m.start()])
    after = re.findall(r"[\wÄÖÜäöüß\-]+|[,.;:!?]", full[m.end():])
    return (before[-1] if before else ''), (after[0] if after else '')


def tag(it, b):
    key = b['answer'].lower().split('---')[0]
    prev, nxt = ctx(it, b['n'])
    prev_l = prev.lower()
    if it['type'] == 'cloze_mc':
        O = [o.lower() for o in b['options']]
        S = set(O)
        if S <= (RELW | ART) and S & set('der die das den dem des denen deren dessen welche welches'.split()):
            return 'rel-pron' if prev == ',' or prev_l in ('mit', 'für', 'von', 'bei', 'über', 'auf', 'an', 'in') and S & {'denen', 'dem', 'der', 'den', 'die', 'dessen', 'deren'} and prev == ',' else ('rel-pron' if S & {'denen', 'deren', 'dessen', 'welches', 'was'} else 'art-case')
        if all(POSS.match(o) for o in O):
            return 'art-case'
        if 'sich' in S and S <= PERS | {'man', 'sie'}:
            return 'reflexive'
        if S <= PERS:
            return 'pers-pron'
        if key in (CONJ | CONNADV) and (S & CONJ or key in CONNADV) and not (S <= PREP | CONTR):
            return 'wenn-als' if key in {'als', 'wenn', 'wann', 'da'} and len(S & {'als', 'wenn', 'wann', 'da'}) >= 2 else 'conj'
        if S & {'damit', 'um'} == {'damit', 'um'}:
            return 'conj'
        if S <= (CONJ | CONNADV | QW | {'da', 'darum'}):
            if S & {'als', 'wenn', 'wann', 'da'} and len(S & {'als', 'wenn', 'wann', 'da'}) >= 2:
                return 'wenn-als'
            if S & QW and not (S & CONJ - QW):
                return 'question-word'
            return 'conj'
        if sum(1 for o in O if DA.match(o) and o not in ('danach', 'daher')) >= 2:
            return 'da-compound'
        if S <= PREP | CONTR:
            return 'prep'
        if S & KONJ or key in KONJ:
            return 'konj2'
        if S <= MODAL | {'haben', 'brauchen', 'sein', 'werden'} and S & MODAL:
            return 'modal'
        if S <= AUX:
            return 'aux'
        if S & NEG and S <= NEG | ART:
            return 'negation'
        if len(S & {'besser', 'besten', 'bestens', 'beste', 'weniger', 'mehr', 'lieber'}) >= 2:
            return 'comparison'
        if all(o0[:1].isupper() for o0 in b['options']):
            pre0 = b['options'][0]
            for o0 in b['options'][1:]:
                k0 = 0
                while k0 < min(len(pre0), len(o0)) and pre0[k0] == o0[k0]:
                    k0 += 1
                pre0 = pre0[:k0]
            if len(pre0) >= 4:
                return 'noun-form'
        # same stem, different ending -> adjective ending (or verb form)
        pre = O[0]
        for o in O[1:]:
            k = 0
            while k < min(len(pre), len(o)) and pre[k] == o[k]:
                k += 1
            pre = pre[:k]
        if pre.endswith('e') and len(pre) >= 4 and {o[len(pre) - 1:] for o in O} <= {'e', 'en', 'er', 'es', 'em'}:
            pre = pre[:-1]
        if len(pre) >= 3:
            ends = {o[len(pre):] for o in O}
            rest = [o[len(pre):] for o in O]
            if max(len(r) for r in rest) > 5 and not any(o.startswith(('ge', 'zu')) or o.endswith('t') for o in O):
                return 'vocab'
            if ends <= {'', 'e', 'en', 'er', 'es', 'em', 'st', 'te', 'ere', 'eren', 'erem', 'erer', 'eres'} and any(e in ('e', 'en', 'er', 'es', 'em') for e in ends) and prev_l not in ('wird', 'wurde', 'hat', 'ist', 'haben', 'sind', 'können', 'muss', 'kann', 'soll'):
                return 'comparison' if any(o.endswith('er') and o[:-2] + '' == o[:-2] and o.endswith('weniger') for o in O) else 'adj-ending'
            return 'verb-form'
        if S & {'weniger', 'mehr', 'besser', 'lieber'} or any(o.endswith(('er',)) and o.startswith(('wenig', 'viel', 'groß', 'gut')) for o in O):
            return 'comparison'
        if S & {'wie', 'als'} and S <= {'wie', 'als', 'für', 'so', 'denn'}:
            return 'comparison'
        return 'vocab'
    # word bank: classify by the key word itself
    k = key
    if k in KONJ or k in {'möchte', 'möchten', 'könnten', 'hätte', 'würde'}:
        return 'konj2'
    if k in MODAL:
        return 'modal'
    if k in PAIR or (k == 'sondern'):
        return 'conj-pair'
    if k in ('wenn', 'als', 'wann') or (k == 'da' and prev == ','):
        return 'wenn-als'
    if k in CONJ:
        return 'conj'
    if k in CONNADV:
        return 'conj'
    if DA.match(k):
        return 'da-compound'
    if k in QW or k in ('welche', 'welcher', 'welches', 'welchen', 'welchem', 'was'):
        return 'rel-pron' if prev == ',' and k in ('welche', 'welcher', 'welches', 'welchen', 'welchem', 'was') and nxt not in ('für',) else 'question-word'
    if k in ('der', 'die', 'das', 'den', 'dem', 'denen', 'deren', 'dessen'):
        return 'rel-pron' if prev == ',' else 'art-case'
    if k in PREP or k in CONTR:
        return 'prep'
    if k in PERS:
        return 'reflexive' if k == 'sich' else 'pers-pron'
    if k in NEG:
        return 'negation'
    if k in AUX or k in ('wurden', 'wurde', 'werden', 'worden'):
        return 'aux'
    if k in ('weniger', 'mehr', 'besser', 'lieber'):
        return 'comparison'
    if POSS.match(k) and k not in ('allem',):
        return 'art-case'
    if k.startswith('ge') and k.endswith(('t', 'en')) and len(k) > 5:
        return 'verb-form'
    if k.endswith(('en', 'et', 'te', 'ten')) and k[:1].islower() and len(k) > 5:
        return 'verb-form'
    return 'vocab'


cnt = collections.Counter(); rows = []
cache = {}
for f in sorted(glob.glob(D + '/b?/sprach?.json')):
    data = json.load(open(f, encoding='utf8'))
    for it in data:
        for b in it['blanks']:
            t = tag(it, b)
            b['g'] = t
            cnt[t] += 1
            rows.append((it['id'], b['n'], t, b['answer'], b.get('options') or '', ctx(it, b['n'])))
    cache[f] = data
print(sum(cnt.values()), 'gaps tagged')
for t, c in cnt.most_common():
    print(f'  {t:13s} {c:4d}  {LABEL[t]}')
json.dump(rows, open(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '/dev/null', 'w'), ensure_ascii=False)
if apply:
    for f, data in cache.items():
        json.dump(data, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('written')
