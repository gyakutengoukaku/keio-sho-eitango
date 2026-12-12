# ex/*.txt（id|英文|和訳）の新しい例文を words.json に反映
import json,glob,sys
p='/home/user/keio/words.json';W=json.load(open(p,encoding='utf-8'));n=0
for f in sorted(glob.glob('/mnt/project-files/keio_sho_eigo/eitango_app/ex/*.txt')):
    for ln in open(f,encoding='utf-8'):
        a=ln.rstrip('\n').split('|')
        if len(a)==3: W[int(a[0])]['e']=a[1];W[int(a[0])]['ej']=a[2];n+=1
json.dump(W,open(p,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('applied',n)
