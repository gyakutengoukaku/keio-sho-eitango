import re,glob,json,html,csv,os
from collections import defaultdict
import simplemma
from wordfreq import zipf_frequency as z
C='/home/user/cat/'
W=json.load(open('/home/user/keio-sho-eitango/app/words.json'))
known=set()
for w in W:
    known.add(w['w'].lower()); known|={x.lower() for x in (w['f'] or '').split(', ')}
ex=html.unescape(re.sub('<[^>]+>','\n',open('/home/user/ex/ex.html',encoding='utf8').read()))
EX={x.strip().lower() for x in ex.split('\n') if re.fullmatch(r"[a-zA-Z][a-zA-Z-]{2,30}",x.strip())}
CE=set()
for r in csv.reader(open(C+'cefrj.csv',encoding='utf8')):
    CE|={a.strip().lower() for a in r[0].split('/')}
lem=lambda t:simplemma.lemmatize(t,lang='en').lower()
KL=known|EX|CE; KL|={lem(x) for x in KL}
ctx=defaultdict(list);ex_=defaultdict(set);cnt=defaultdict(int);cap=defaultdict(int)
for p in sorted(glob.glob(C+'txt/*.txt')):
    n='-'.join(os.path.basename(p).split('-')[:2])
    t=re.sub(r'-\s*\n\s*','',open(p,encoding='utf8').read()).replace('\n',' ')
    for m in re.finditer(r"[A-Za-z]{4,}",t):
        s=m.group();l=lem(s.lower())
        if l in KL or s.lower() in KL: continue
        if z(l,'en')<1.6 or z(l,'en')>4.4: continue
        cnt[l]+=1;ex_[l].add(n);cap[l]+=s[0].isupper()
        if len(ctx[l])<2: ctx[l].append(t[max(0,m.start()-45):m.end()+45])
R=[l for l in cnt if cap[l]<cnt[l]]
if __name__=='__main__':
    R.sort(key=lambda l:(-len(ex_[l]),-z(l,'en')))
    print(len(R),{k:sum(len(ex_[l])==k for l in R) for k in range(1,9)})
    for l in R:
        if len(ex_[l])>=2: print(l,len(ex_[l]),len({e[3:] for e in ex_[l]}),round(z(l,'en'),1),end=' | ')
    print('\n--- single');print(' '.join(l for l in R if len(ex_[l])==1 and z(l,'en')>=2.6))
