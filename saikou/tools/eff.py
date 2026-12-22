import json
from collections import defaultdict
from cov26 import T,toks,L
W=json.load(open('words.json'));M={}
for w in W:
    for x in [w['w']]+[s.strip() for s in w.get('f','').split(',') if s.strip()]: M[x.lower()]=w['id']
B={w['id']:w for w in W}
print(sorted({f for _,f in T}),sorted({y for y,_ in T})[:3])
H=defaultdict(lambda:defaultdict(int));N={}
for (y,f),t in T.items():
    n=0
    for w,_ in toks(t):
        n+=1;i=M.get(w.lower()) or M.get(L(w))
        if i:H[(y,f)][i]+=1
    N[(y,f)]=n
import sys
S='shou'
acc=[]
for y in range(2018,2027):
    y=str(y);cur=H[(y,S)]
    ps={i for (a,f),h in H.items() if f==S and a<y for i in h};pa={i for (a,f),h in H.items() if a<y for i in h}
    p2={i for i in ps if sum(1 for (a,f),h in H.items() if f==S and a<y and i in h)>=2}
    sho=[i for i in cur if B[i]['t'][0]]
    print(y,'本文',N[(y,S)],'難語種',len(cur),'延べ',sum(cur.values()),'| 前年までの商に既出',len(set(cur)&ps),'/候補',len(ps),'| 商2回以上',len(set(cur)&p2),'/',len(p2),'| 全学部既出',len(set(cur)&pa),'/',len(pa));acc.append((len(cur),len(set(cur)&ps),len(set(cur)&pa),len(set(cur)&p2),len(p2),len(ps)))
a=acc[-5:];print('22-26平均',[round(sum(x[k] for x in a)/5,1) for k in range(6)])
y='2026';print([B[i]['w'] for i in H[(y,S)]])
