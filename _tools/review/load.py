import re,json
def load(p='index.html'):
    t=open(p,encoding='utf-8').read();dec=json.JSONDecoder()
    i=t.index('const R=')+8;R,_=dec.raw_decode(t[i:])
    for m in re.finditer(r'R\.push\(',t):
        j=m.end()
        while True:
            o,e=dec.raw_decode(t[j:]);R.append(o);j+=e
            if t[j]==',':j+=1;continue
            break
    m=re.search(r'/\*ETH\*/const ETH=',t);E={int(k):v for k,v in dec.raw_decode(t[m.end():])[0].items()} if m else {}
    return t,R,E
