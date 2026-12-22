# words.json(576語) に追加語144と学部別回数を足す。先に build.py → count.py、音声は gen_new_audio.py
import json,os,base64
from collections import Counter
from other import lem
FAC=['shou','kei','hou','bun','sou','kank','i','ri','yaku','kang']
C=json.load(open('counts.json'));S=C['sur']
W=[w for w in json.load(open('words.json')) if w['id']<10000]
new=[]
for l in open('new.txt',encoding='utf8'):
    w,ipa,pos,m,syn,fam,pt,ph,phj,e,ej=l.rstrip('\n').split('|')
    new.append(dict(w=w,ipa=ipa,pos=pos,m=m,syn=syn,fam=fam,pt=pt,ph=ph,phj=phj,e=e,ej=ej,f=', '.join(sorted(k for k in S if k==w or lem(k)==w)) or w))
def count(o):
    fs={o['w'].lower(),*[x.lower() for x in o['f'].split(', ')]};t=Counter()
    for f in fs: t.update(S.get(f,{}))
    return t
for i,o in enumerate(new): o['id']=10000+i          # ID は new.txt の行順。行は末尾にだけ足す
new.sort(key=lambda o:(-len(count(o)),-sum(count(o).values())))
for i,o in enumerate(new): o['a']=10+i//60
for o in W+new:
    t=count(o); o['by']=[sum(v for k,v in t.items() if k[4:]==f and k>='2006') for f in FAC]
    o['nx']=len([k for k in t if k>='2006'])
    if o['id']>=10000: o['ys']=sorted({int(k[:4]) for k in t if k.endswith('shou')})
json.dump(W+new,open('words.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
json.dump(new,open('new.json','w',encoding='utf8'),ensure_ascii=False)
print(len(W+new),[ (o['w'],o['nx'],o['by']) for o in (W[:3]+new[:4]+new[-3:])],'zero',[o['w'] for o in W+new if sum(o['by'])==0][:40],sum(sum(o['by'])==0 for o in W+new),'new in shou',sum(bool(o['ys']) for o in new))
if os.path.isdir('tts/e'):
    for k in 'we':
        for a in {o['a'] for o in new}:
            json.dump({str(o['id']):base64.b64encode(open(f"tts/{k}/{o['id']}.mp3",'rb').read()).decode() for o in new if o['a']==a},open(f'a{k}/{a:02d}.json','w'),separators=(',',':'))
