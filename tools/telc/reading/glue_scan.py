import json,re,glob,sys,os
D='/home/user/Student-Parttime/data/telc'
STARTERS=r'(?:Man|Wir|Es|Er|Ich|Dann|Doch|Aber|Auch|Zudem|Außerdem|Dazu|Dabei|Damit|Deshalb|Dennoch|Dort|Hier|Allerdings|Allein|Zwar|Trotzdem|Warum|Wer|Wie|Wenn|Weil|Obwohl|Während|Sobald)'
out=[]
def scan(iid,path,paras):
    for k,p in enumerate(paras):
        glue=[m.group(0) for m in re.finditer(r'[a-zäöüß0-9)]\s'+STARTERS+r'\s',p)]
        sents=[s for s in re.split(r'(?<=[.!?])\s+',p) if s]
        long=[s for s in sents if len(s.split())>55]
        lower=[m.group(0) for m in re.finditer(r'[.!?]\s+[a-zäöüß]{2,}',p)]
        if glue or long or lower: out.append((iid,path+[k],glue[:4],len(long),lower[:3],p))
for lv in('b1','b2'):
    for part in('lesen1','lesen2'):
        for it in json.load(open(f'{D}/{lv}/{part}.json',encoding='utf8')):
            if part=='lesen1':
                for i,t in enumerate(it['texts']): scan(it['id'],['texts',i,'paras'],t['paras'])
            else: scan(it['id'],['passage'],it['passage'])
print(len(out),'paragraphs with glue/long-sentence/lowercase-after-period')
json.dump(out,open('glue_flags.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
for o in out[:60]: print(o[0],o[1],'glue',o[2],'long',o[3],'lower',o[4])
