# v16（非公開版のみ）: 本人提供の慶應の写真・塾章・ペンマークを入れる。公開版(make_web.py)には使わない
# 使い方: python3 v16priv.py IN.html OUT.html [pub]
# pub: 公開版。本人撮影の日吉記念館の写真だけ使い、塾章・ペンマーク・ロゴ入り三田写真は使わない
import sys
PUB=len(sys.argv)>3 and sys.argv[3]=='pub'
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
CSS=('''<style>
h1 .pen{height:22px;width:auto;vertical-align:-3px;margin-right:7px}
.hero.hero2{background:linear-gradient(180deg,rgba(0,30,98,.80),rgba(0,19,63,.93)),url(img/${HERO}.jpg) center 35%/cover}
.htop img.crest{width:auto!important;height:40px!important;filter:drop-shadow(0 2px 6px rgba(0,0,0,.4))}
.ahead{background-size:cover!important;background-position:center!important}
.kban{margin:14px 0 0;border-radius:16px;overflow:hidden;position:relative;height:120px;background:#001E62}
.kban img{width:100%;height:100%;object-fit:cover;object-position:center 40%;display:block}
.kban span{position:absolute;left:12px;bottom:10px;color:#fff;font:700 13px "Shippori Mincho B1",serif;text-shadow:0 1px 4px rgba(0,0,0,.6)}
</style>
''').replace('${HERO}','hiyoshi' if PUB else 'mita')
rep('</head>',CSS+'</head>')
if not PUB: rep('<h1>慶應商 英単語','<h1><img class="pen" src="img/pen.png" alt="">慶應商 英単語')
if not PUB:
  i=s.find('<svg class="emb sm"'); j=s.find('</svg>',i)+6; assert i>0
  s=s[:i]+'<img class="emb sm crest" src="img/crest.png" alt="慶應義塾">'+s[j:]
rep("const AREA=[","const PUBIMG="+('1' if PUB else '0')+";const AREA=[")
rep("  $('#aName').textContent=an(f);","  $('#aName').textContent=an(f);\n  {const nm=an(f),img=PUBIMG?(ac(f)==='日吉'?'hiyoshi':''):(nm==='記念館'?'hiyoshi':nm==='図書館旧館'?'mita':ac(f)==='日吉'?'hiyoshi':'mita');$('.ahead').style.backgroundImage=img?`linear-gradient(180deg,rgba(0,30,98,.55),rgba(0,19,63,.85)),url(img/${img}.jpg)`:''}")
rep('<div class="sec"><h2>過去問演習</h2>',('<div class="kban"><img src="img/hiyoshi.jpg" alt="日吉記念館"><span>日吉キャンパス・日吉記念館</span></div>' if PUB else '<div class="kban"><img src="img/mita.jpg" alt="慶應義塾図書館旧館"><span>三田キャンパス・図書館旧館</span></div>')+'\n<div class="sec"><h2>過去問演習</h2>')
open(sys.argv[2],'w').write(s); print('ok')
