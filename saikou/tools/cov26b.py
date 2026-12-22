from cov26 import *
from none3 import FALSE
from none import root
J=set('''ong eensyweensy olar anic abath acommitment gj foilowing mln cqythe sivamp bloomderg toour doit trys qtaste ikewise scthe orno ekos arisky ainhaling lfactory gshrivel ymucus alcoho gintimately grudimentary gpermits gintermittent gserendipitous idje gseen adegree der dazeddigital jhe bl cig qgypost asever processof itpit cnes hunterhunted childled hora hh bb nr il ct ql cc hist fleme trpm un isit ye al ej lhere jdleness tyenigh inthe ofcourse acreative toconvince wecannot torepeat acomic jt waq bis allelite qla ddt schr obps predictablyx acircular whortt lignosat'''.split())
FN=set('nayra pachana goluboy siniy anthropos techne lauryl'.split())|{'judson'}
NOTNAME=set('portability palatability taster rainwater regrettably blatantly trailblazer bluntly scholarliness peninsula lastly predictably eucalyptus capsaicin preverbal morphology linguaphile synanthrope goodtimes'.split())
var=lambda w:{w.replace('our','or'),w.replace('ise','ize'),w.replace('re','er'),w+'l'}
def kn(l,w,b): 
    s=prev|ALL if b else prev
    return l in s or w.lower() in s or any(v in s for v in var(l)-{l})
def cls(w):
    l=L(w)
    if l in J: return 'junk'
    if (name(l) and l not in NOTNAME) or l in FN: return 'name'
    return 'ok'
def rate(c,b):
    n=k=0;tn=set();tk=set()
    for w,m in c.items():
        if cls(w)!='ok': continue
        l=L(w);n+=m;tn.add(l)
        if kn(l,w,b): k+=m;tk.add(l)
    return n,k,len(tn),len(tk),tn-tk
A=Counter()
for c in cur.values(): A.update(c)
print('incl names raw',end=' ')
r=sum(m for w,m in A.items() if kn(L(w),w,0) and cls(w)!='name');print(r/sum(A.values()))
print(Counter({k:sum(m for w,m in A.items() if cls(w)==k) for k in('ok','name','junk')}))
for f,c in [('all',A)]+list(cur.items()):
    for b in(0,1):
        n,k,a,t,u=rate(c,b);print(f,b,n,k,f'{k/n:.2%}',a,t,f'{t/a:.2%}')
        if f=='all': U=u
der=[l for l in U if root(l) and l not in FALSE];print(len(U),'derived',len(der));Un=Counter({l:sum(m for w,m in A.items() if L(w)==l) for l in U})
print('top',[(l,n) for l,n in Un.most_common(25)])
print('saved by books',[l for l in rate(A,0)[4]-U])
# 商だけの過去問で商2026
sp={x for (y,f),t in T.items() if f=='shou' and y<'2026' for w,_ in toks(t) for x in(L(w),w.lower())}
prev_all=prev;prev=sp
import builtins
for b in(0,1): n,k,a,t,_=rate(cur['shou'],b);print('shou only prev',b,f'{k/n:.2%} {t/a:.2%}',n-k,a-t)
prev=prev_all;print('shou unknown',rate(cur['shou'],1)[4])
