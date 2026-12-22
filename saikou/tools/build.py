import json,sys
from sel import W
from wordfreq import zipf_frequency as z
by={}
for w in W.values(): by.setdefault(w['w'].lower(),w)
rows=[];bad=[];seen=set()
for f in ('cur1','cur2','cur3'):
    for l in open(f+'.txt',encoding='utf8'):
        p=l.rstrip('\n').split('|')
        if len(p)!=6: bad.append(l);continue
        if p[0] in seen: bad.append('dup '+p[0]);continue
        seen.add(p[0])
        w=by.get(p[0])
        if not w: bad.append('missing '+p[0]);continue
        rows.append((p,w))
print(len(rows),'bad',bad)
rows.sort(key=lambda r:(-r[1]['y'],-z(r[0][0],'en')))
out=[]
for i,(p,w) in enumerate(rows):
    ys=[1996+b for b in range(31) if w['yb']>>b&1]
    out.append(dict(id=w['id'],w=w['w'],ipa=w['ipa'],pos=p[1],m=p[2],syn=p[3],fam=p[4],pt=p[5],ph=w['ph'],phj=w['phj'],e=w['e'],ej=w['ej'],f=w['f'],ys=ys,a=i//60))
json.dump(out,open('words.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
from collections import Counter
print(Counter(o['pos'] for o in out),Counter(len(o['ys']) for o in out),sum(max(o['ys'])>=2017 for o in out))
if '-v' in sys.argv:
    for o in out: print(o['w'],o['ipa'],o['ph'],o['phj'],o['e'],o['ej'],sep=' | ')
# --- 後処理: IPAの強勢位置の修正・不足分の補完、句の修正、音声パック ---
import re,os
IPA={'multilingualism':'ˌmʌltiˈlɪŋɡwəlɪzəm','destine':'ˈdɛstɪn','mindfulness':'ˈmaɪndfəlnəs','genealogical':'ˌdʒiniəˈlɑdʒɪkəl','declarative':'dɪˈklærətɪv','connectedness':'kəˈnɛktɪdnəs','neurobiology':'ˌnʊroʊbaɪˈɑlədʒi','conceptualize':'kənˈsɛptʃuəlaɪz','mockingly':'ˈmɑkɪŋli','acculturation':'əˌkʌltʃəˈreɪʃən','genealogist':'ˌdʒiniˈælədʒɪst','hierarchically':'ˌhaɪəˈrɑrkɪkli','nostalgically':'nəˈstældʒɪkli','livability':'ˌlɪvəˈbɪləti','analogical':'ˌænəˈlɑdʒɪkəl','sociologically':'ˌsoʊsiəˈlɑdʒɪkli','contrastingly':'kənˈtræstɪŋli','degrowth':'diˈɡroʊθ','unsustainability':'ˌʌnsəˌsteɪnəˈbɪləti',
'flourish':'ˈflɜrɪʃ','nuance':'ˈnuɑns','robust':'roʊˈbʌst','allege':'əˈlɛdʒ'}
C='bcdfgɡkpstmnlrwjzvhθðʃʒŋ'
def fix(s):
    s=re.sub(rf'^([{C}ʧʤ]+)([ˈˌ])',r'\2\1',s)
    s=re.sub(r'([pbtdkgf])([ˈˌ])([lrjw])',r'\2\1\3',s)
    s=re.sub(rf'(s)([ˈˌ])([ptk])',r'\2\1\3',s)
    return s.replace('ʧ','tʃ').replace('ʤ','dʒ')
for o in out:
    o['ipa']=IPA.get(o['w'],fix(o['ipa']))
    if o['w']=='allege': o['ph'],o['phj']='allege that ...','〜と主張する'
    for k in ('ph','phj'): o[k]=o[k].replace('～','〜')
assert all(o['ipa'] for o in out)
json.dump(out,open('words.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
SRC='/home/user/keio-sho-eitango/app'
for k in 'we':
    src={}
    for n in range(63): src.update(json.load(open(f'{SRC}/a{k}/{n:02d}.json')))
    os.makedirs('a'+k,exist_ok=True)
    for a in sorted({o['a'] for o in out}):
        d={str(o['id']):src[str(o['id'])] for o in out if o['a']==a and str(o['id']) in src}
        assert len(d)==sum(o['a']==a for o in out),(k,a)
        json.dump(d,open(f'a{k}/{a:02d}.json','w'),separators=(',',':'))
