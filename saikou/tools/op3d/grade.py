# 仕上げ: にじみ(グロー)・影を紺へ・光を金へ・周辺減光・粒子
import sys,numpy as np
from PIL import Image,ImageFilter
def grade(src,dst,w,glow=.55,q=80,vig=.35,cool=.8,grain=2.0):
    im=Image.open(src).convert('RGB');h=round(im.height*w/im.width);im=im.resize((w,h),Image.LANCZOS)
    a=np.asarray(im,np.float32)/255;L=a.mean(-1,keepdims=True)
    hi=np.clip((a-.62)/.38,0,1);g=0
    sm=Image.fromarray((hi*255).astype('uint8')).resize((w//4,h//4))
    for rad,k in((3,.5),(10,.4),(34,.45)):g=g+k*np.asarray(sm.filter(ImageFilter.GaussianBlur(rad*w/780)).resize((w,h),Image.BICUBIC),np.float32)/255
    g=g*np.array([1.0,.74,.42]);a=1-(1-a)*(1-np.clip(g*glow,0,1))
    L=a.mean(-1,keepdims=True);sh=np.clip(1-L/.42,0,1)**1.4*cool
    a=a*(1-sh)+(L*np.array([.42,.80,1.95])+np.array([0,.012,.05]))*sh
    hl=np.clip((L-.55)/.45,0,1);a=a*(1-hl*.5)+(a*np.array([1.03,.985,.86]))*hl*.5
    y,x=np.mgrid[0:h,0:w];v=np.hypot((x/w-.5)*1.1,(y/h-.52)*1.0);a*=(1-vig*np.clip((v-.25)/.5,0,1)**1.5)[...,None]
    r=np.random.default_rng(1);n=r.normal(0,grain/255,(h,w,1));a=a+n
    Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save(dst,quality=q,method=6)
if __name__=='__main__':
    w=int(sys.argv[1])
    import os
    for k in sys.argv[2:]:
        kw=dict(vig=.0) if 'home' in k else {}
        grade(f'o/{k}.png',f'g/{k}.webp',w,**kw);print(k,os.path.getsize(f'g/{k}.webp')//1024,end='KB ')
