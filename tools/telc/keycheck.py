"""Heuristic key plausibility: does the keyed headline/situation overlap its own text more than any other text?"""
import json,re,sys,collections,math
items=json.load(open(sys.argv[1],encoding='utf8'))
STOP=set('der die das den dem des ein eine einen einem einer eines und oder aber ist sind war waren wird werden hat haben hatte sie er es wir ihr ihre ihren ihrem ihrer sich mit von zu zum zur im in an auf für bei nach aus über unter vor auch nicht noch nur wie als wenn dass daher suchen möchten möchte sie ich du man was wer wo kann können soll sollen muss müssen wollen will dann denn dort hier schon sehr mehr viel viele'.split())
def toks(s):
    out=[]
    for w in re.findall(r'[A-Za-zÄÖÜäöüß]{4,}',s):
        w=w.lower()
        if w in STOP: continue
        out.append(w[:7])        # crude stem
    return out
def score(a,b):
    A=set(toks(a)); B=set(toks(b))
    return len(A&B)/math.sqrt(len(A)*len(B)+1e-9) if A and B else 0
flag=[]
for it in items:
    if it['type'] not in ('headline_match','ad_match'): continue
    key='texts' if it['type']=='headline_match' else 'ads'
    boxes=it[key]; pool=it['pool']
    for bi,b in enumerate(boxes):
        if not b['answer']: continue
        txt=' '.join(b['text'])
        sc={p:score(txt,p) for p in pool}
        if b['answer'] not in sc: continue
        best=max(sc,key=sc.get)
        if best!=b['answer'] and sc[best]>sc[b['answer']]+0.08:
            flag.append((it['id'],bi+1,round(sc[b['answer']],2),round(sc[best],2),b['answer'][:60],best[:60]))
print(len(flag),'flagged of', sum(1 for it in items if it['type'] in('headline_match','ad_match')),'items')
for f in flag: print(f)
