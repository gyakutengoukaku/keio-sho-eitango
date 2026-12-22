# 学部別の収録データを作る: words720.json + 既存アプリの語 + fac/n1〜n5.txt → words.json
# w['t'][学部番号] = 0:入らない 1:その学部で2回以上 2:その学部で1回(慶應全体では2試験以上) 3:慶應全体でもここで1回だけ 4:他学部に出た関連分野の語
import json,sys,re,cmudict
from collections import Counter
sys.path.insert(0,'fac')
from tags import TG
from other import lem
FAC=['shou','kei','hou','bun','sou','kank','i','ri','yaku','kang']
FT={'shou':'e','kei':'e','hou':'h','bun':'p','sou':'s','kank':'kt','i':'m','ri':'rt','yaku':'m','kang':'m'}   # 学部→関連分野
C=json.load(open('counts.json'));S=C['sur']
A=json.load(open('words720.json'));O={w['w'].lower():w for w in json.load(open('/home/user/keio-sho-eitango/app/words.json'))}
q=open('q.txt').read().split('\n')
SKIP=set('leer tempura mafia lobster lounge pistol noodle ballet lawn lime linen cardigan croissant doughnut slab casino sushi manga panda goat trillion gasoline cocktail cocoa font cottage blouse beak warthog ostrich shepherd lobster windowsill onwards packet sack barn aerobic horrific cyclone'.split())-{'trillion','cyclone','gasoline','font','shepherd','lawn'}
D=cmudict.dict()
V=dict(AA='ɑ',AE='æ',AH='ʌ',AO='ɔ',AW='aʊ',AY='aɪ',EH='ɛ',ER='ɜr',EY='eɪ',IH='ɪ',IY='i',OW='oʊ',OY='ɔɪ',UH='ʊ',UW='u')
K=dict(B='b',CH='tʃ',D='d',DH='ð',F='f',G='ɡ',HH='h',JH='dʒ',K='k',L='l',M='m',N='n',NG='ŋ',P='p',R='r',S='s',SH='ʃ',T='t',TH='θ',V='v',W='w',Y='j',Z='z',ZH='ʒ')
def ipa(w):
    if w not in D: return ''
    ph=D[w][0];o=[];on=[]
    vs=[i for i,p in enumerate(ph) if p[-1].isdigit()]
    ONS={'P L','P R','B L','B R','T R','D R','K L','K R','G L','G R','F L','F R','TH R','SH R','S P','S T','S K','S L','S M','S N','S W','T W','K W','S P R','S P L','S T R','S K R','S K W','P Y','B Y','K Y','M Y','F Y','V Y','HH Y'}
    st={}
    for n,i in enumerate(vs):
        lo=vs[n-1]+1 if n else 0;j=i
        while j>lo and (j==i or ' '.join(ph[j-1:i]) in ONS) and ph[j-1]!='NG': j-=1
        if n==0:j=0
        if len(vs)>1 and ph[i][-1] in'12': st[j]='ˈ' if ph[i][-1]=='1' else 'ˌ'
    for i,p in enumerate(ph):
        o.append(st.get(i,''))
        if p[-1].isdigit(): b=p[:-1];o.append('ə' if b=='AH' and p[-1]=='0' else 'ər' if b=='ER' and p[-1]=='0' else V[b])
        else:o.append(K[p])
    return ''.join(o)
W=[];seen=set()
for w in A: w['e']=w.get('e','');W.append(w);seen.add(w['w'].lower())
for k in (1,5):
    for x in q[k].split():
        if x in seen or x in SKIP: continue
        o=O[x];W.append(dict(id=o['id'],w=o['w'],ipa=o['ipa'],pos=o['pos'],m=o['m'],syn='',fam=o.get('rel',''),pt=o.get('n',''),ph=o['ph'],phj=o['phj'],e=o['e'],ej=o['ej'],f=o['f'],src='o'));seen.add(x)
tag={};n=0;noipa=[]
for i in range(1,6):
    for l in open(f'fac/n{i}.txt',encoding='utf8'):
        w,pos,m,syn,ph,phj,t=l.rstrip('\n').split('|');assert w not in seen,w
        seen.add(w);tag[w]=set(t);p=ipa(w)
        if not p: noipa.append(w)
        W.append(dict(id=10144+n,w=w,ipa=p,pos=pos,m=m,syn=syn,fam='',pt='',ph=ph,phj=phj,e='',ej='',f=', '.join(sorted(k for k in S if k==w or lem(k)==w)) or w,src='n'));n+=1
IP=json.load(open('fac/ipa.json')) if __import__('os').path.exists('fac/ipa.json') else {}
for t,v in TG.items():
    for x in v.split(): tag.setdefault(x,set()).add(t)
for o in W:
    c=Counter()
    for f in {o['w'].lower(),*[x.lower() for x in o['f'].split(', ')]}: c.update(S.get(f,{}))
    o['by']=[sum(v for k,v in c.items() if k[4:]==f and k>='2006') for f in FAC];o['nx']=len([k for k in c if k>='2006'])
    if 'ys' not in o: o['ys']=sorted({int(k[:4]) for k in c if k.endswith('shou')})
    if not o['ipa']: o['ipa']=IP.get(o['w'],'')
    o['pos']=o['pos'].replace('・','').replace('/','')
    tg=tag.get(o['w'].lower(),set());old=o['id']<10000 and 'src' not in o
    t=[]
    for i,f in enumerate(FAC):
        b=o['by'][i];rel=bool(tg&set(FT[f]))
        t.append(1 if b>=2 else 2 if b and o['nx']>=2 else 3 if b else 4 if rel else 3 if f=='shou' and o['ys'] else 0)
    o['t']=t;o['g']=''.join(sorted(tg))
if __name__=='__main__':
    print(len(W),'noipa',[w for w in noipa if w not in IP])
    for i,f in enumerate(FAC): print(f,{k:sum(w['t'][i]==k for w in W) for k in(1,2,3,4)},sum(w['t'][i]>0 for w in W),'T4 nx>=2',sum(w['t'][i]==4 and w['nx']>=2 for w in W),'nx>=3',sum(w['t'][i]==4 and w['nx']>=3 for w in W))
    print('unused',[w['w'] for w in W if not any(w['t'])])
    print([ (w['w'],w['ipa']) for w in W if w.get('src')=='n'][::90])

    # 追加語のオリジナル例文 (語|英文|和訳)
    EX=dict((l.split('|')[0],l.rstrip('\n').split('|')[1:]) for i in (1,2,3) for l in open(f'fac/ex{i}.txt',encoding='utf8'))
    for o in W:
        if o.get('src')=='n' and o['w'] in EX: o['e'],o['ej']=EX[o['w']]
    json.dump([o for o in W if o.get('src')=='n'],open('new.json','w'),ensure_ascii=False)
    # 音声パック番号: 既存0-12, 既存アプリ由来13〜, 新語は単語のみ
    n=0
    for src in 'on':
        X=[o for o in W if o.get('src')==src]
        for i,o in enumerate(X): o['a']=13+n+i//60
        n+=-(-len(X)//60)
    # 意味を推測できる派生語・複合語と、市販4冊にある語を外す（残す語 = fac/final.txt。IDと音声パックは変えない）
    KEEP=set(open('fac/final.txt').read().split('\n')); W=[o for o in W if o['w'] in KEEP]
    # 覚え方 (語|接頭辞・語根・イメージ)。残す語すべてに必要
    MEM=dict(l.rstrip('\n').split('|') for i in (1,2,3) for l in open(f'fac/k{i}.txt',encoding='utf8'))
    for o in W: o['k']=MEM[o['w']]
    # 4択の誤答 (語|誤答/誤答/…)。意味の分野が近い語・つづりが似た語の意味を手で選んだもの
    DIS=dict(l.rstrip('\n').split('|') for i in (1,2,3) for l in open(f'fac/x{i}.txt',encoding='utf8'))
    for o in W: o['d']=DIS[o['w']].split('/')
    # 言い換え (語|言い換え, 言い換え)。やさしい語句で。1つ目は「言い換え」問題の選択肢にも使う。ここに無い語は元の syn のまま
    PAR=dict(l.rstrip('\n').split('|') for i in (1,2,3) for l in open(f'fac/p{i}.txt',encoding='utf8'))
    for o in W: o['syn']=PAR.get(o['w'],o['syn']);assert o['syn'],o['w']
    json.dump([{k:v for k,v in o.items() if k!='src' and k!='g' and not(k in('f',) and v==o['w'])} for o in W],open('words.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
