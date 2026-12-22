import json,glob,re
from none import *
D={}
for f in glob.glob('/home/user/ejd/package/lib/data/dictionary/*.json'):
    d=json.load(open(f,encoding='utf8'))
    for k,v in (d.items() if isinstance(d,dict) else [(x.get('word') or x[0],x) for x in d]): D[k]=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
C=json.load(open('counts.json'))['words']
app={w['w'].lower():w for w in json.load(open('words.json'))}
M={w['w'].lower():w['m'] for w in json.load(open('/home/user/keio-sho-eitango/app/words.json')) if w['m']};M.update({k:w['m'] for k,w in app.items()})
def cand():
    R=[]
    for w,d in C.items():
        if w in ALL or lem(w) in ALL or len(w)<4 or d['cap']>.5: continue
        s=sum(d['by'].values())
        if not s: continue
        R.append(dict(w=w,s=s,n=sum(e>='2006' for e in d['ex']),r=root(w),ej=D.get(w),m=M.get(w),z=z(w,'en')))
    return R
if __name__=='__main__':
    R=cand();print(len(D),D.get('ephemeral'),D.get('felt'),D.get('children'))
    V=[r for r in R if r['ej'] or r['m']];print(len(R),'valid',len(V),'noroot',sum(not r['r'] for r in V),'no meaning M',sum(not r['r'] and not r['m'] for r in V))
    print('INVALID>=2:',' '.join(f"{r['w']}{r['n']}" for r in R if not(r['ej'] or r['m']) and r['n']>=2))
    print('DERIV 1-4:',' '.join(f"{r['w']}<{r['r']}" for r in sorted(V,key=lambda r:-r['n']) if r['r'] and r['n']<5 ))
