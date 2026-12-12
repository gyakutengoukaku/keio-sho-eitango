# 全語での読める割合(過去問の延べ語数 120,173 に対する割合)を最初に。見出しを小さく
h=open('index.html').read()
if 'ALLTOT' in h: raise SystemExit('already')
def rep(a,b):
    global h
    assert h.count(a)==1,(a[:70],h.count(a)); h=h.replace(a,b)
rep('<div class="big2">','<p class="all97" id="all97"></p>\n<div class="big2">')
rep('const TOT=()=>W.reduce((a,w)=>a+(w.t||0),0);','const ALLTOT=120173; // 過去問31年分の延べ語数（固有名詞・数字なども含む全単語）\nconst TOT=()=>ALLTOT;')
rep("  $('#covN').textContent=","  {const a97=Math.round(W.reduce((a,w)=>a+(w.t||0),0)/ALLTOT*100);$('#all97').innerHTML=`全${W.length.toLocaleString()}語を覚えると、過去問の英文の<b>約${a97}%</b>の単語が分かる`}\n  $('#covN').textContent=")
rep("<p class=\"cnt\">出題回数の多い順に覚えると、少ない語数でも英文の大部分が読めるようになります。このアプリのステージはこの順番です。</p>",
    "<p class=\"cnt\">過去問31年分の英文の延べ${ALLTOT.toLocaleString()}語に対する割合。全語でも100%にならないのは、残りが人名・地名などの固有名詞や数字だからです。出題回数の多い順（＝このアプリのステージ順）に覚えると、少ない語数でも大部分が読めます。</p>")
rep("<span>上位${n===W.length?'全':n.toLocaleString()}語</span>","<span>${n===W.length?'全'+n.toLocaleString():'上位'+n.toLocaleString()}語</span>")
css='''
.all97{margin:12px 0 0!important;padding:8px 12px;border:1px solid rgba(241,196,0,.45);border-radius:10px;text-align:center;font-size:13px!important;opacity:1!important;background:rgba(255,255,255,.04)}
.all97 b{color:var(--ky);font:700 22px "EB Garamond",serif;margin:0 2px}
.htop h2{font-size:16px!important;font-weight:700!important;opacity:.95}
.sec h2,.h2{font-size:16px!important}
.quote blockquote{font-size:15px!important}
.anah h2{font-size:20px!important}
.hero h2{font-size:clamp(18px,5vw,22px)}
.ahead h2{font-size:22px!important}
.camp{font-size:15px!important}
.dleft b{font-size:clamp(56px,17vw,84px)!important}
.covt b{font-size:clamp(36px,10.5vw,50px)!important}
'''
rep('</style>\n</body>',css+'</style>\n</body>')
open('index.html','w').write(h);print('ok')
