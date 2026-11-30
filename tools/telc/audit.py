import json,sys,collections,re
items=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'items_raw.json',encoding='utf8'))
bad=collections.defaultdict(list)
def add(i,m): bad[i['id']].append(m)
for i in items:
    t=i['type']
    if t=='headline_match':
        n=len(i['texts']); keys=[x['answer'] for x in i['texts'] if x['answer']]
        for k in keys:
            if k not in i['pool']: add(i,'answer not in pool: '+k[:50])
        if len(set(keys))!=len(keys): add(i,'duplicate answers')
        if len(i['pool'])<n: add(i,'pool smaller than texts')
        if any(not x['text'] for x in i['texts']): add(i,'empty text')
        if n not in (5,10): add(i,'unusual #texts %d (pool %d, keyed %d)'%(n,len(i['pool']),len(keys)))
    elif t=='ad_match':
        keys=[x['answer'] for x in i['ads'] if x['answer']]
        for k in keys:
            if k not in i['pool']: add(i,'answer not in pool: '+k[:50])
        if len(set(keys))!=len(keys): add(i,'duplicate answers')
        if len(keys)!=10: add(i,'#keyed %d (ads %d)'%(len(keys),len(i['ads'])))
    elif t=='mc':
        if not i['passage']: add(i,'no passage')
        for q in i['questions']:
            if q['answer'] not in [o['key'] for o in q['options']]: add(i,'bad answer %r in %s'%(q['answer'],q['q'][:30]))
            if len(q['options'])!=3: add(i,'%d options'%len(q['options']))
        if len(i['questions']) not in (5,): add(i,'#q %d'%len(i['questions']))
    elif t=='tf':
        for g in i['groups']:
            for s in g['statements']:
                if s['answer'] not in ('richtig','falsch'): add(i,'bad tf ans %r: %s'%(s['answer'],s['text'][:30]))
            if not g['statements']: add(i,'empty group '+g['title'])
        if i['part']=='hoeren':
            for g in i['groups']:
                if not g['audio']: add(i,'no audio: '+g['title'])
    elif t=='cloze_mc':
        for b in i['blanks']:
            if b['answer'] not in b['options']: add(i,'blank %d answer %r not in %s'%(b['n'],b['answer'],b['options']))
        txt=' '.join(i['text']); 
        ids=sorted(int(x) for x in re.findall(r'\{(\d+)\}',txt))
        if sorted(set(ids))!=[b['n'] for b in i['blanks']]: add(i,'blank ids mismatch %s vs %s'%(ids,[b['n'] for b in i['blanks']]))
    elif t=='cloze_bank':
        txt=' '.join(i['text']); nb=len(re.findall(r'\{\d+\}',txt))
        if nb!=len(i['answers']): add(i,'blank count')
        for a in i['answers']:
            if a not in i['bank']: add(i,'answer %r not in bank'%a)
        if len(i['bank'])<nb: add(i,'bank smaller')
    elif t=='schreiben':
        if not i['points']: add(i,'no points')
c=collections.Counter((i['level'],i['part'],i['type']) for i in items)
for k,v in sorted(c.items()): print(v,k)
print('--- problems',len(bad))
for k,v in bad.items(): print(k,v[:4])
