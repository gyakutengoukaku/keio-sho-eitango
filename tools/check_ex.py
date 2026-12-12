import json,re,sys,glob
W=json.load(open('/home/user/keio/words.json'));R=json.load(open('/home/user/keio/allrows.json'))
forms={}
for r in R:
    forms[r[1].lower()]=set([r[1].lower()]+[x.strip().lower() for x in str(r[8]).split(',') if x.strip()])
grams=set()
def toks(t):return re.findall(r"[a-z]+",t.lower())
N=6
import os,pickle
pk='/tmp/grams6.pkl'
if os.path.exists(pk):grams=pickle.load(open(pk,'rb'))
else:
    for f in glob.glob('/mnt/project-files/keio_sho_eigo/ocr_text/*.txt'):
        t=toks(open(f,errors='ignore').read())
        for i in range(len(t)-N+1):grams.add(' '.join(t[i:i+N]))
    pickle.dump(grams,open(pk,'wb'))
bad=0;seen=set()
for f in sys.argv[1:]:
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln:continue
        p=ln.split('|')
        if len(p)!=3:print('FMT',f,ln[:60]);bad+=1;continue
        i=int(p[0]);w=W[i];fs=forms.get(w['w'].lower(),{w['w'].lower()})|{w['w'].lower()}
        t=toks(p[1])
        lw=w['w'].lower()
        if not (set(t)&fs or any(x.startswith(lw[:max(4,len(lw)-2)]) for x in t) or lw in p[1].lower()):print('NOWORD',i,w['w'],p[1]);bad+=1
        for k in range(len(t)-N+1):
            g=' '.join(t[k:k+N])
            if g in grams:print('OVERLAP',i,w['w'],'|',g,'|',p[1]);bad+=1;break
        if i in seen:print('DUP',i)
        seen.add(i)
print('lines',len(seen),'bad',bad)
