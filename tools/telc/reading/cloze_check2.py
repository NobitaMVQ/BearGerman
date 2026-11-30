import json,sys,os,re,time
import language_tool_python as L
items=json.load(open(sys.argv[1],encoding='utf8')); out=sys.argv[2]
shard,nsh=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,1)
tool=L.LanguageTool('de-DE')
SKIP_CAT={'TYPOGRAPHY','CASING','PUNCTUATION','HILFESTELLUNG_KOMMASETZUNG','COMPOUNDING','EMPFOHLENE_RECHTSCHREIBUNG'}
KEEP_RULE={'DE_AGREEMENT','PRAEP_DAT','DE_VERBAGREEMENT','DE_CASE','DE_SUBJECT_VERB_AGREEMENT'}
def parts(opt): return opt.split('---') if '---' in opt else [opt]
def build(item,n,fill):
    """return (text window, span start, span end) for blank n with fill (str or list of parts)"""
    full=' '.join(item['text']); 
    if item['type']=='cloze_mc': keys={b['n']:b['answer'] for b in item['blanks']}
    else: keys={b['n']:b['answer'].lower() for b in item['blanks']}
    marks=[m for m in re.finditer(r'\{(\d+)\}',full)]
    pieces=[];last=0;spans=[];occ=0
    ps=parts(fill) if isinstance(fill,str) else fill
    for m in marks:
        pieces.append(full[last:m.start()]); last=m.end()
        k=int(m.group(1))
        if k==n:
            f=ps[min(occ,len(ps)-1)] if len(ps)>1 else ps[0]; occ+=1
            st=sum(len(x) for x in pieces); pieces.append(f); spans.append((st,st+len(f)))
        else:
            pieces.append(parts(keys.get(k,'?'))[0] if '---' in keys.get(k,'') and False else keys.get(k,'?').replace('---',' '))
    pieces.append(full[last:]); txt=''.join(pieces)
    a=min(s for s,_ in spans); b=max(e for _,e in spans)
    lo=max(0,a-140); hi=min(len(txt),b+140)
    # cut to sentence-ish bounds
    w=txt[lo:hi]
    return w,a-lo,b-lo
def errs(item,n,fill):
    w,a,b=build(item,n,fill)
    res=[]
    for m in tool.check(w):
        if m.category not in SKIP_CAT and m.rule_id not in ('UPPERCASE_SENTENCE_START','DE_CASE','GERMAN_SPELLER_RULE_X','EINHEIT_LEERZEICHEN','LEERZEICHEN_VOR_KLAMMER') or m.rule_id in KEEP_RULE:
            if m.offset<b+6 and m.offset+m.error_length>a-6: res.append((m.rule_id,w[m.offset:m.offset+m.error_length],m.message[:60]))
    return res
report=[];t0=time.time()
for ii,it in enumerate(items):
    if it['type'] not in('cloze_mc','cloze_bank') or ii%nsh!=shard: continue
    print(ii,it['id'],round(time.time()-t0),flush=True)
    for b in it['blanks']:
        key=b['answer']
        e=errs(it,b['n'],key)
        if not e: continue
        cands=b['options'] if it['type']=='cloze_mc' else it['bank']
        better=[]
        for c in cands:
            if c==key: continue
            if it['type']=='cloze_bank': c=c.lower()
            if not errs(it,b['n'],c): better.append(c)
        report.append(dict(id=it['id'],n=b['n'],key=key,key_errs=e,clean_alternatives=better))
json.dump(report,open(out,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('DONE',len(report))
