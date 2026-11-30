import re,collections,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from idx import parse
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def feat(f):
    b=open(f,'rb').read()
    if b[:4]==b'%PDF': return 'pdf'
    h=b.decode('utf8'); h=re.sub(r'<style.*?</style>','',h,flags=re.S)
    if 'wrong-flag' in h: return 'ad_match'
    if 'data-correct=' in h and 'draggable' in h: return 'headline_match'
    if 'data-answer=' in h: return 'cloze_bank'
    if 'class="blank"' in h and 'radio' in h: return 'cloze_mc'
    if 'value="richtig"' in h and 'value="falsch"' in h: return 'tf'
    if 'name="q1"' in h and 'checkAnswers' in h: return 'mc'
    if '<textarea' in h: return 'schreiben'
    return 'UNKNOWN'
if __name__=='__main__':
    c=collections.Counter(); unk=[]
    for lv,p in [('b1','indexb1.html'),('b2','indexb2.html')]:
        for sec,href,lab in parse(os.path.join(S,p)):
            f=os.path.join(S,'raw','%s__%s'%(lv,href.replace('/','__')))
            t=feat(f); c[(lv,sec,t)]+=1
            if t=='UNKNOWN': unk.append(f)
    for k,v in sorted(c.items()): print(v,k)
    print(unk)
