"""Mechanical text normalisation + generic item walker.
usage: python3 -I tools/clean.py   (items_raw.json -> items_a.json)"""
import re, json, os, sys, unicodedata

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {'id', 'level', 'part', 'label', 'source', 'type', 'group', 'audio', 'file', 'key', 'n', 'minutes', 'min_words'}
# fields whose strings are complete sentences -> make sure they end with punctuation
SENT = {'statements', 'situations', 'passage', 'situation', 'points', 'text_para', 'options_mc', 'ad', 'reminder', 'instruction'}


def clean_str(s, sentence=False):
    if not isinstance(s, str):
        return s
    s = unicodedata.normalize('NFC', s).replace('\xa0', ' ').replace('​', '').replace('‎', '').replace('‏', '')
    # quotes: ,,xxx” ,,xxx'' "xxx" -> „xxx“
    s = re.sub(r',,\s*([^“”"]+?)\s*[”“"]', r'„\1“', s)
    s = re.sub(r'(^|[\s(])"([^"]+?)"', r'\1„\2“', s)
    s = s.replace(',,', '„').replace('”', '“').replace('‚‚', '„')
    # unbalanced opening quote without closing -> leave to manual review
    s = re.sub(r'\s+', ' ', s).strip()
    # "23 – jährige", "25- Jährige" -> hyphenated compound
    s = re.sub(r'(\d+)\s*[–-]\s*(jährig\w*|Jährig\w*)', lambda m: m.group(1) + '-' + m.group(2).lower() if m.group(2)[0] == 'J' and False else m.group(1) + '-' + m.group(2), s)
    # space before closing punctuation
    s = re.sub(r'\s+([,.;:!?)])', r'\1', s)
    s = re.sub(r'([(„])\s+', r'\1', s)
    # missing space after punctuation  (not inside numbers 1,5 / 12.30 / 10:30 / abbreviations)
    s = re.sub(r'([a-zäöüß]{2,}),(?=[A-Za-zÄÖÜäöü])', r'\1, ', s)
    s = re.sub(r'([a-zäöüß]{2,})\.(?=[A-ZÄÖÜ][a-zäöüß])', r'\1. ', s)
    s = re.sub(r'([a-zäöüß]{2,})([?!;])(?=[A-Za-zÄÖÜäöü])', r'\1\2 ', s)
    s = re.sub(r'([a-zäöüß]{3,}):(?=[A-ZÄÖÜa-zäöü])', r'\1: ', s)
    s = re.sub(r' {2,}', ' ', s)
    # repeated punctuation
    s = re.sub(r'([,;])\1+', r'\1', s)
    s = re.sub(r'(?<!\.)\.\.(?!\.)', '.', s)
    s = re.sub(r',\s*\.', '.', s)
    s = re.sub(r'\s+–\s+', ' – ', s)
    if sentence and s and s[-1] not in '.!?:;…“)”' and not s.endswith('…'):
        s += '.'
    return s


def walk(obj, fn, key=None, in_sent=False):
    """rebuild obj applying fn(str, key, in_sent) to every str; key = nearest dict key."""
    if isinstance(obj, dict):
        return {k: (v if k in SKIP else walk(v, fn, k, in_sent or k in SENT)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [walk(v, fn, key, in_sent) for v in obj]
    if isinstance(obj, str):
        return fn(obj, key, in_sent)
    return obj


def iter_str(obj, path=()):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP:
                continue
            yield from iter_str(v, path + (k,))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from iter_str(v, path + (i,))
    elif isinstance(obj, str):
        yield path, obj


def clean_item(it):
    t = it['type']

    def fn(s, key, in_sent):
        sent = in_sent
        if key == 'text' and t == 'headline_match':
            sent = True
        if key in ('answer', 'q', 'heading', 'title', 'ad_title', 'pool', 'bank', 'answers', 'options') and t not in ('mc', 'tf'):
            sent = False
        if t == 'cloze_bank' and key in ('bank', 'answers'):
            return re.sub(r'\s+', ' ', s).strip()
        if t == 'cloze_mc' and key in ('options', 'answer'):
            return re.sub(r'\s+', ' ', s).strip()
        if t == 'headline_match' and key in ('pool', 'answer'):
            return clean_str(s, False)
        if t == 'ad_match' and key in ('pool', 'answer'):
            return clean_str(s, True)
        if t == 'mc' and key == 'text':      # option text
            return clean_str(s, True)
        if t == 'mc' and key == 'answer':
            return s
        if t == 'tf' and key == 'answer':
            return s
        if key in ('heading', 'title', 'label', 'ad_title', 'q'):
            return clean_str(s, False)
        return clean_str(s, sent)
    return walk(it, fn)


if __name__ == '__main__':
    items = json.load(open(os.path.join(S, 'items_raw.json'), encoding='utf8'))
    out = [clean_item(i) for i in items]
    json.dump(out, open(os.path.join(S, 'items_a.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    n = sum(1 for i, j in zip(items, out) if i != j)
    print('changed items:', n, 'of', len(items))
