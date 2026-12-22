import re,json
from collections import Counter,defaultdict
from count import T,clean,norm
from none import ALL
from none2 import D
from other import z,lem
def toks(t):
    t=re.sub(r'(\w)[-‐]\s*\n\s*(?=[a-z])',r'\1',clean(t)).replace('\n',' ')
    for m in re.finditer(r"(?<![A-Za-z'’])[A-Za-z]+(?![A-Za-z])",t):
        w=m.group()
        if len(w)==1 and w not in('a','I','A'): continue
        yield w,t[max(0,m.start()-45):m.end()+45].strip()
L=lambda w: norm(w) or lem(w.lower())
capn=Counter();tot=Counter();prev=set();cur={};ctx={}
for (y,f),t in T.items():
    c=Counter()
    for w,x in toks(t):
        l=L(w);tot[l]+=1;capn[l]+=w[0].isupper()
        if y<'2026': prev|={l,w.lower()}
        else: c[w]+=1;ctx.setdefault(l,x)
    if y=='2026': cur[f]=c
def name(l): return capn[l]>=.8*tot[l] and l not in ALL and l!='i'
if __name__=='__main__':
    A=Counter()
    for c in cur.values(): A.update(c)
    U=Counter();P=Counter()
    for w,n in A.items():
        l=L(w)
        if name(l): P[l]+=n
        elif l not in prev and w.lower() not in prev: U[l]+=n
    print(sum(A.values()),'names',sum(P.values()),len(P),'unk',sum(U.values()),len(U))
    print('NAMES',' '.join(P))
    print('UNK');[print(l,n,int(l in ALL),'D' if l in D else '-',ctx[l] if l not in D else '') for l,n in U.most_common()]
