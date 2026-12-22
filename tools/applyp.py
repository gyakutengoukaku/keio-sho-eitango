# para/NNN.txt（id|言い換え）を words.json の pa に入れる
import json,glob
D='/mnt/project-files/keio_sho_eigo/eitango_app/para/'
p='/home/user/keio/words.json';W=json.load(open(p));B={w['id']:w for w in W};n=bad=0
for f in sorted(glob.glob(D+'*.txt')):
    for ln,l in enumerate(open(f,encoding='utf8'),1):
        l=l.strip()
        if not l:continue
        try:i,k=l.split('|',1);i=int(i)
        except Exception:print('形式',f,ln,l[:50]);bad+=1;continue
        if i not in B or len(k)<4 or '|' in k:print('NG',f,ln,l[:60]);bad+=1;continue
        B[i]['pa']=k.strip();n+=1
json.dump(W,open(p,'w'),ensure_ascii=False,separators=(',',':'));print('applied',n,'bad',bad,'total pa',sum(1 for w in W if w.get('pa')))
