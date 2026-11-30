"""LanguageTool scan. usage: lt_scan.py items.json out.json"""
import json,sys,os,re,collections
sys.path.insert(0,os.path.dirname(__file__))
from clean import iter_str
import language_tool_python as L
src,out=sys.argv[1],sys.argv[2]
shard,nsh=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,1)
items=json.load(open(src,encoding='utf8'))
tool=L.LanguageTool('de-DE')
def fill(i):
    """units to check: (path,text). cloze texts are completed with the key"""
    t=i['type']
    if t=='cloze_mc':
        ans={b['n']:b['answer'] for b in i['blanks']}
        for k,para in enumerate(i['text']):
            def r(m):
                a=ans.get(int(m.group(1)),'?'); return a.split('---')[0] if False else a.replace('---',' … ')
            yield ('text',k),re.sub(r'\{(\d+)\}',lambda m: ans.get(int(m.group(1)),'?').replace('---','…'),para)
        return
    if t=='cloze_bank':
        for k,para in enumerate(i['text']):
            yield ('text',k),re.sub(r'\{(\d+)\}',lambda m: i['answers'][int(m.group(1))-1].lower(),para)
        return
    for p,s in iter_str(i):
        if p and p[-1] in ('answer','pool','bank','answers','options') : continue
        if len(s)<8: continue
        yield p,s
res=[]
import time; t0=time.time()
for n_,it in enumerate(items):
    if n_%nsh!=shard: continue
    print(n_,it["id"],round(time.time()-t0),flush=True)
    for p,s in fill(it):
        for m in tool.check(s):
            res.append(dict(id=it['id'],path=list(p),rule=m.rule_id,cat=m.category,msg=m.message,off=m.offset_in_context if hasattr(m,'offset_in_context') else None,
                            ctx=s[max(0,m.offset-35):m.offset+m.error_length+35],bad=s[m.offset:m.offset+m.error_length],rep=m.replacements[:4]))
json.dump(res,open(out,'w',encoding='utf8'),ensure_ascii=False,indent=0)
print('DONE',len(res))
tool.close()
