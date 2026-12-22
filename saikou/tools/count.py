# 慶應全学部の英語 OCR から、見出し語ごと・学部ごとの出現回数を数える → counts.json
import re,glob,json,os
from collections import defaultdict,Counter
from other import lem,known,EX,CE,z
FAC=['shou','kei','hou','bun','sou','kank','i','ri','yaku','kang']
T=defaultdict(str)
for p in sorted(glob.glob('/home/user/cat/txt/*.txt')):
    y,f=os.path.basename(p).split('-')[:2]; T['20'+y,f]+='\n'+open(p,encoding='utf8').read()
for p in glob.glob('/mnt/project-files/keio_sho_eigo/ocr_text/*.txt'):
    y=os.path.basename(p)[:4]; T[y,'shou']=open(p,encoding='utf8').read()
base=known|EX|CE
STOP={'shouldn','hadn','wouldn','couldn','didn','doesn','wasn','weren','aren','isn','hasn','haven','caput','itunes','versa','https'}
def clean(t):  # 日本語をローマ字に誤読した行を捨てる
    o=[]
    for L in t.split('\n'):
        w=re.findall('[A-Za-z]{2,}',L)
        if not w: continue
        g=sum(z(x.lower(),'en')>=(3 if len(x)>3 else 4.5) and not(x.isupper() and len(x)>3) and not re.search('[a-z][A-Z]',x) for x in w)
        if len(w)<=2: k=g==len(w) or all(x.islower() and len(x)>4 and z(x,'en')>=1.6 for x in w)
        else: k=g/len(w)>=.6
        if k: o.append(L)
    return '\n'.join(o)
memo={}
FIX={'develope':'develop','fixe':'fix','gree':'agree','singe':'single','lade':'laden','shelve':'shelf','pend':'pending','axel':'axis','weil':None,'itis':None,'modell':'model','todo':None,'donna':None,'dine':'dining','mores':'more','attache':'attach','chimp':'chimpanzee'}
def norm(s):
    s=s.lower()
    if s not in memo:
        l=lem(s) if s not in('is','are','was','were','been','am') else 'be'
        if l in FIX: l=FIX[l]
        elif l.endswith('e') and l not in base and l[:-1] in base: l=l[:-1]
        if not l: memo[s]=None;return None
        ok=(l in base or s in base) if len(l)<4 else (l in base or z(l,'en')>=1.6)
        memo[s]=l if ok else None
    return memo[s]
N=defaultdict(Counter);SUR=defaultdict(Counter);cap=Counter();tot={};ctx=defaultdict(list)
for (y,f),t in sorted(T.items(),reverse=True):
    t=clean(t)
    t=re.sub(r'(\w)[-‐]\s*\n\s*(?=[a-z])',r'\1',t).replace('\n',' ');n=0
    for m in re.finditer(r"(?<![A-Za-z'’])[A-Za-z]{2,}(?![A-Za-z])",t):
        if t[m.start()-1:m.start()] in "'’" and m.start(): continue
        l=norm(m.group())
        SUR[m.group().lower()][y+f]+=1
        if not l or l in STOP: continue
        n+=1;N[l][y,f]+=1;cap[l]+=m.group()[0].isupper()
        if len(ctx[l])<3: ctx[l].append((y+f,t[max(0,m.start()-50):m.end()+50]))
    tot[y+f]=n
out={}
for l,c in N.items():
    s=sum(c.values())
    if cap[l]>=.8*s and l not in base: continue      # ほぼ大文字始まり＝人名・地名
    out[l]={'n':s,'cap':round(cap[l]/s,2),'by':{f:sum(v for (y,g),v in c.items() if g==f and y>='2006') for f in FAC},'old':sum(v for (y,g),v in c.items() if y<'2006'),'ex':sorted(y+g for y,g in c)}
json.dump(dict(words=out,tot=tot,ctx=ctx,sur={k:v for k,v in SUR.items() if len(k)>3}),open('/home/user/sk/counts.json','w'),ensure_ascii=False)
if __name__=='__main__': print(len(out),len(tot),sum(tot.values()),min(tot.items(),key=lambda x:x[1]))
