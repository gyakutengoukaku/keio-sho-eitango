import re,html,csv,json
from other import EX as EXRAW,lem,z
def tab(f):
    t=open(f'/home/user/uk/{f}.html',encoding='utf8').read();o=[]
    for r in re.findall(r'<tr.*?</tr>',t,re.S):
        c=[html.unescape(re.sub('<[^>]+>','',x)).strip() for x in re.findall(r'<td.*?</td>',r,re.S)]
        n=[i for i,x in enumerate(c) if re.fullmatch(r'\d{1,4}',x)]
        if n: o.append((int(c[n[0]]),c[n[0]+1]))
    return o
T=tab('target-1900-word-list');Y=tab('systan-word-list')
def exp(ws):
    s=set()
    for w in ws:
        for p in re.split(r'[/,・()（）\s]+',w.lower()):
            if re.fullmatch(r"[a-z-]{2,}",p): s|={p,lem(p)}
    return s
B={'T':exp(w for _,w in T),'S':exp(w for _,w in Y),'E':exp(EXRAW)}
J=set()
for r in csv.reader(open('/home/user/cat/cefrj.csv',encoding='utf8')):
    if r[2] in('A1','A2'): J|=exp([r[0].replace('/',' ')])
ALL=B['T']|B['S']|B['E']|J
SUF=['ization','isation','ational','fulness','ousness','iveness','ability','ibility','ically','ation','ition','ments','ment','ness','less','able','ible','ally','ical','ious','ance','ence','ancy','ency','ship','hood','wise','ward','tion','sion','ism','ist','ity','ive','ful','ous','ant','ent','ary','ory','ize','ise','ify','ial','ian','ion','ure','age','ate','ing','ed','er','or','ly','al','ic','en','th','y','s','e']
PRE=['counter','inter','super','under','over','trans','multi','anti','mis','non','pre','dis','out','sub','self','un','in','im','il','ir','re','co','de','en','em','up','bi']
def stems(w):
    o={w}
    for s in SUF:
        if w.endswith(s) and len(w)-len(s)>=3:
            b=w[:-len(s)];o|={b,b+'e',b+'y',b+'t',b+'te',b+'ate',b+'ous'}
            if b.endswith('i'): o.add(b[:-1]+'y')
            if len(b)>3 and b[-1]==b[-2]: o.add(b[:-1])
    return o
def root(w):
    c=stems(w)
    for x in list(c): c|={y for y in stems(x) if len(y)>=4}
    for p in PRE:
        if w.startswith(p) and len(w)-len(p)>=4: 
            c|={y for y in stems(w[len(p):]) if len(y)>=4}
    c.discard(w)
    h=[x for x in c if x in ALL]
    if h: return max(h,key=len)
    for i in range(3,len(w)-2):       # 複合語
        a,b=w[:i],w[i:]
        if a in ALL and b in ALL and z(a,'en')>3.5 and z(b,'en')>3.5: return a+'+'+b
    return ''
if __name__=='__main__':
    print(len(T),len(Y),{k:len(v) for k,v in B.items()},len(J),len(ALL))
    C=json.load(open('counts.json'))['words'];R=[]
    for w,d in C.items():
        if w in ALL or lem(w) in ALL or len(w)<4 or d['cap']>.5: continue
        s=sum(d['by'].values());ex=[e for e in d['ex'] if e>='2006']
        if not s: continue
        R.append((w,s,len(ex),root(w)))
    A=[r for r in R if not r[3]];D=[r for r in R if r[3]]
    print(len(R),'root less',len(A),{k:sum(r[2]>=k for r in A) for k in(1,2,3,4,5)},'derived',{k:sum(r[2]>=k for r in D) for k in(1,2,3,4,5)})
    A.sort(key=lambda r:(-r[2],-r[1]))
    print(' '.join(f'{r[0]}{r[2]}' for r in A if r[2]>=3))
    print('=====D');D.sort(key=lambda r:(-r[2],-r[1]));print(' '.join(f'{r[0]}<{r[3]}' for r in D if r[2]>=5))
    app=json.load(open('words.json'));print('app720 not in books',sum(w['w'].lower() not in ALL for w in app),'in',[w['w'] for w in app if w['w'].lower() in ALL][:200])
