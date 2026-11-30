"""apply vetted fixes. words.json: global; items.json: exact find/replace per item (all prose strings of the item)."""
import json,re,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from clean import walk
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load():
    w=json.load(open(os.path.join(S,'fixes','words.json'),encoding='utf8')); w.pop('_doc',None)
    it=json.load(open(os.path.join(S,'fixes','items.json'),encoding='utf8'))
    return w,it
def apply(items):
    words,ifix=load(); log=[]
    wre=[(re.compile(r'(?<![\wÄÖÜäöüß])'+re.escape(a)+r'(?![\wÄÖÜäöüß])'),b) for a,b in words.items()]
    byid={}
    for f in ifix: byid.setdefault(f['id'],[]).append(f)
    out=[]
    for it in items:
        used=set()
        def fn(s,key,in_sent):
            for r,b in wre:
                s2=r.sub(b,s)
                if s2!=s: log.append(('word',it['id'],r.pattern,b)); s=s2
            for k,f in enumerate(byid.get(it['id'],[])):
                if f['find'] in s:
                    s=s.replace(f['find'],f['replace']); used.add(k)
            return s
        it=walk(it,fn)
        for k,f in enumerate(byid.get(it['id'],[])):
            if k not in used: log.append(('UNUSED-FIX',it['id'],f['find'],f['replace']))
        for f in byid.get(it['id'],[]):
            pass
        out.append(it)
    return out,log
if __name__=='__main__':
    items=json.load(open(os.path.join(S,sys.argv[1]),encoding='utf8'))
    out,log=apply(items)
    json.dump(out,open(os.path.join(S,sys.argv[2]),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(len(log),'fix applications'); 
    for l in log:
        if l[0]=='UNUSED-FIX': print(l)
