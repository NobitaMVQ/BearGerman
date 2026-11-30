import re,json,html
def parse(p):
    h=open(p,encoding='utf8').read()
    h=re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->','',h,flags=re.S)
    toks=re.findall(r'<h[1-3][^>]*>(.*?)</h[1-3]>|<a [^>]*href="((?:quizz?)/[^"]+)"[^>]*>(.*?)</a>',h,re.S)
    sec=None; out=[]
    for hd,href,lab in toks:
        if hd:
            sec=html.unescape(re.sub(r'<[^>]+>','',hd)).strip()
        else:
            out.append((sec,href,html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',lab))).strip()))
    return out
if __name__=='__main__':
    import collections
    for p in ['indexb1.html','indexb2.html']:
        o=parse(p); c=collections.Counter(s for s,_,_ in o); print(p,len(o)); print(dict(c))
