"""Lesen 3 ads: lowercase mid-sentence capitals that start a layout line (LanguageTool DE_CASE on the whole ad),
and collect spelling flags for review.  usage: ads_case.py [--apply]"""
import json, sys, collections
import language_tool_python as L

D = '/home/user/Student-Parttime/data/telc'
apply = '--apply' in sys.argv
tool = L.LanguageTool('de-DE')
fixes = []
spell = collections.Counter()
spell_ctx = {}
for lv in ('b1', 'b2'):
    fn = f'{D}/{lv}/lesen3.json'
    data = json.load(open(fn, encoding='utf8'))
    for it in data:
        for ai, a in enumerate(it['ads']):
            paras = a['paras']
            text = '\n'.join(paras)
            starts = []
            pos = 0
            for p in paras:
                starts.append(pos)
                pos += len(p) + 1
            edits = []
            for m in tool.check(text):
                bad = text[m.offset:m.offset + m.error_length]
                rep = m.replacements[0] if m.replacements else ''
                if m.rule_id == 'DE_CASE' and rep and rep.lower() == bad.lower() and rep != bad and bad[:1].isupper() and rep[:1].islower():
                    # only when the word starts a line (that is the layout artefact)
                    if m.offset in starts:
                        edits.append((m.offset, bad, rep))
                elif m.rule_id == 'GERMAN_SPELLER_RULE':
                    spell[bad] += 1
                    spell_ctx.setdefault(bad, (it['id'], rep, text[max(0, m.offset - 25):m.offset + len(bad) + 15].replace('\n', ' ⏎ ')))
            for off, bad, rep in sorted(edits, reverse=True):
                pi = max(i for i, s in enumerate(starts) if s <= off)
                assert paras[pi].startswith(bad), (it['id'], bad, paras[pi][:20])
                paras[pi] = rep + paras[pi][len(bad):]
                fixes.append((it['id'], ai, bad, rep))
            if apply:
                a['paras'] = paras
    if apply:
        json.dump(data, open(fn, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(fixes), 'line-start capitals lowercased' + ('' if apply else ' (dry run)'))
for f in fixes[:12]:
    print('  ', f)
json.dump({w: [n, spell_ctx[w]] for w, n in spell.items()}, open('ads_spell.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(spell), 'distinct spelling flags written to ads_spell.json')
tool.close()
