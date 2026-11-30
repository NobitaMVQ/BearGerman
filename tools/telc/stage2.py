"""stage 2: LT case-only fixes (position based) + hyphen join + quote typography + vetted dictionary.
items_a.json + lt_a.json -> items_b.json"""
import json,re,os,sys,collections
sys.path.insert(0,os.path.dirname(__file__))
from clean import walk,SKIP
import fixes as FX
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items=json.load(open(os.path.join(S,'items_a.json'),encoding='utf8'))
lt=json.load(open(os.path.join(S,'lt_a.json'),encoding='utf8'))
byid={i['id']:i for i in items}
def lev(a,b):
    p=list(range(len(b)+1))
    for x in range(1,len(a)+1):
        q=[x]
        for y in range(1,len(b)+1): q.append(min(p[y]+1,q[y-1]+1,p[y-1]+(a[x-1]!=b[y-1])))
        p=q
    return p[-1]
def get(o,p):
    for k in p: o=o[k]
    return o
def put(o,p,v):
    for k in p[:-1]: o=o[k]
    o[p[-1]]=v
# ---- 0. remember answer links so they can be re-pointed after text edits
links={}
for it in items:
    if it['type']=='ad_match':
        for a in it['ads']:
            if a['answer'] is not None and a['answer'] not in it['pool']: it['pool'].append(a['answer'])
    if it['type']=='headline_match':
        links[it['id']]=[None if x['answer'] is None else it['pool'].index(x['answer']) for x in it['texts']]
    if it['type']=='ad_match':
        links[it['id']]=[None if x['answer'] is None else it['pool'].index(x['answer']) for x in it['ads']]
# ---- 1. LT case-only fixes
edits=collections.defaultdict(list); skipped=collections.Counter()
for r in lt:
    it=byid[r['id']]
    if it['type'] in ('cloze_mc','cloze_bank'): continue
    if not r['rep']: continue
    rep=r['rep'][0]; bad=r['bad']
    if r['rule'] in ('DE_AGREEMENT','PRAEP_DAT'):
        bw,rw=bad.split(),rep.split()
        if len(bw)!=len(rw) or bw==rw or sum(lev(a,b) for a,b in zip(bw,rw))>3: continue
        if any(lev(a,b)>2 for a,b in zip(bw,rw)): continue
        agree=True
    else:
        agree=False
        if rep.lower()!=bad.lower() or rep==bad: continue
        if r['rule'] not in ('UPPERCASE_SENTENCE_START','DE_CASE','GERMAN_SPELLER_RULE'): continue
    if r['rule']=='UPPERCASE_SENTENCE_START' and 'options' in r['path']:
        skipped['option-start']+=1; continue          # multiple-choice options continue the stem -> lowercase is correct
    if r['rule']=='GERMAN_SPELLER_RULE' and not rep[0].isupper(): continue
    s=get(it,r['path']); 
    if not isinstance(s,str): continue
    ci=s.find(r['ctx'])
    if ci<0: skipped['ctx-miss']+=1; continue
    k=r['ctx'].find(bad,0,min(len(r['ctx']),36+len(bad)))
    if k<0: skipped['bad-miss']+=1; continue
    edits[(r['id'],tuple(r['path']))].append((ci+k,len(bad),rep,bad))
n=0
for (iid,path),es in edits.items():
    it=byid[iid]; s=get(it,list(path))
    for pos,ln,rep,bad in sorted(set(es),reverse=True):
        if s[pos:pos+ln]==bad: s=s[:pos]+rep+s[pos+ln:]; n+=1
        else: skipped['pos-mismatch']+=1
    put(it,list(path),s)
print('LT case-only fixes applied:',n,dict(skipped))
# ---- 2. typography
def typo(s,key):
    if not isinstance(s,str): return s
    # line-break hyphenation leftovers: "Studie- rende" -> "Studierende"   (keep "Ein- und Ausgang")
    s=re.sub(r'([a-zäöüß]{2,})- ([a-zäöüß]{3,})',lambda m: m.group(0) if m.group(2) in ('und','oder','bzw','sowie') else m.group(1)+m.group(2),s)
    s=re.sub(r'\s+–\s+(?=[a-zäöüß])',' – ',s)
    # quotes: pair them per string, German style
    def q(m_s):
        out=[];op=False
        for ch in m_s:
            if ch in '"“”„':
                if op: out.append('“'); op=False
                else: out.append('„'); op=True
            else: out.append(ch)
        return ''.join(out)
    if any(c in s for c in '"“”„'): s=q(s)
    s=re.sub(r'„\s+','„',s); s=re.sub(r'\s+“',' “' if False else '“',s) if False else s
    s=re.sub(r'(?<=\S)\s+“(?=[\s,.;:!?)]|$)','“',s)
    s=re.sub(r' {2,}',' ',s)
    return s
def fn(s,key,in_sent):
    if key in ('answer','options','bank','answers','key') : return s
    return typo(s,key)
items=[walk(it,fn) for it in items]
# keep headline/ad answers aligned with (edited) pool
for it in items:
    if it['id'] in links:
        arr=it['texts'] if it['type']=='headline_match' else it['ads']
        for x,idx in zip(arr,links[it['id']]):
            x['answer']=None if idx is None else it['pool'][idx]
# ---- 3. dictionary
json.dump(items,open(os.path.join(S,'items_a2.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
out,log=FX.apply(items)
# dictionary may also touch pool strings -> realign again
for it in out:
    if it['id'] in links:
        arr=it['texts'] if it['type']=='headline_match' else it['ads']
        for x,idx in zip(arr,links[it['id']]):
            x['answer']=None if idx is None else it['pool'][idx]
json.dump(out,open(os.path.join(S,'items_b.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('dictionary applications:',len([l for l in log if l[0]=='word']),'| unused item-fixes:',[l for l in log if l[0]=='UNUSED-FIX'])
