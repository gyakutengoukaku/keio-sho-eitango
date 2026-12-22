# v20: 起動時のオープニング「問題冊子」（本人希望 2026-12-22）
# 紺の机の上の冊子の表紙 → 赤い印 → 今日の一語をタイプ → 表紙が左を軸にめくれてホームへ。約2.8秒、タップで省略、設定でなし
import re
p='index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)

CSS='''<style id="opcss">
#op{position:fixed;inset:0;z-index:9999;display:flex;flex-direction:column;align-items:center;justify-content:center;background:radial-gradient(130% 90% at 50% 30%,#0b2668,#000c2c 72%);perspective:1200px;cursor:pointer;-webkit-user-select:none;user-select:none;transition:opacity .4s ease .5s;--so:cubic-bezier(.16,1,.3,1)}
#op .obx{position:relative;width:min(78vw,340px);height:min(108vw,470px,74vh);animation:opIn .75s var(--so) both}
#op .opg,#op .obk{position:absolute;inset:0;border-radius:3px 7px 7px 3px}
#op .opg{background:#fbfaf6 repeating-linear-gradient(#0000 0 27px,#0a1a4a14 27px 28px);background-origin:content-box;padding:18% 9%;box-shadow:0 28px 60px -18px #000c}
#op .obk{background:linear-gradient(158deg,#fcf8ee,#f0e8d4);color:#0a1a4a;box-shadow:0 28px 60px -18px #000c,inset 0 0 0 1px #0a1a4a14;transform-origin:0 50%;backface-visibility:hidden;padding:8% 9% 15%;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;text-align:center;overflow:hidden}
#op .obk::before{content:"";position:absolute;left:0;top:0;bottom:0;width:12px;background:linear-gradient(90deg,#0a1a4a26,#0a1a4a00)}
#op .orl{width:100%;height:4px;border-top:1.6px solid #0a1a4a;border-bottom:.6px solid #0a1a4a;flex:none}
#op .oeb{font:600 clamp(8.5px,2.5vw,10px)/1 var(--en);letter-spacing:.28em;white-space:nowrap;color:#5a6380;margin-top:14px;padding-left:.34em}
#op h1{font:600 clamp(25px,7.6vw,31px)/1.25 var(--mi);letter-spacing:.1em;margin:10px 0 4px;padding-left:.1em}
#op .osb{font:400 11.5px/1.5 var(--ja);color:#5a6380;letter-spacing:.14em}
#op .owb{margin:auto 0;width:100%;padding:13px 0 11px;border-top:.6px solid #0a1a4a40;border-bottom:.6px solid #0a1a4a40;opacity:0;transition:opacity .25s}
#op .owb.on{opacity:1}
#op .owb small{display:block;font:600 10px/1 var(--ja);letter-spacing:.32em;color:#C63527;padding-left:.32em}
#op .owt{display:block;font:400 clamp(27px,8.6vw,36px)/1.3 var(--en);margin-top:8px;min-height:1.3em;white-space:nowrap}
#op .owt::after{content:"";display:inline-block;width:2px;height:.85em;background:#C63527;margin-left:3px;vertical-align:-.06em;animation:opCar .7s steps(1) infinite}
#op .owm{display:block;font:400 13.5px/1.5 var(--ja);color:#33405f;margin-top:2px;min-height:1.5em;opacity:0;transform:translateY(5px);transition:opacity .35s,transform .45s var(--so)}
#op .owm.on{opacity:1;transform:none}
#op .ody{font:600 14px/1.4 var(--mi);letter-spacing:.08em}#op .ody b{font:600 25px/1 var(--ga);color:#C63527;margin:0 4px;font-variant-numeric:tabular-nums}
#op .oqt{font:400 10.5px/1.6 var(--ja);color:#5a6380;margin:6px 0 12px;letter-spacing:.04em}
#op .ost{position:absolute;right:7%;bottom:2.6%;width:34px;height:34px;box-sizing:border-box;border:2px solid #C63527;border-radius:5px;color:#C63527;font:600 19px/30px var(--mi);text-align:center;opacity:0;transform:rotate(-9deg);animation:opSt .5s .42s cubic-bezier(.3,1.5,.5,1) both}
#op .otp{position:absolute;left:0;right:0;bottom:calc(20px + env(safe-area-inset-bottom));text-align:center;font:400 11px/1 var(--ja);color:#ffffff66;letter-spacing:.24em;animation:opFd .6s .9s both}
#op.out{pointer-events:none;opacity:0}
#op.out .obk{animation:opOpen .85s cubic-bezier(.6,0,.2,1) forwards}
#op.out .otp{opacity:0;transition:opacity .2s}
#op.out.fast{transition-delay:0s;transition-duration:.25s}#op.out.fast .obk{animation-duration:.3s}
@keyframes opIn{from{opacity:0;transform:translateY(28px) scale(.97)}}
@keyframes opSt{from{opacity:0;transform:rotate(-9deg) scale(1.9)}to{opacity:.9;transform:rotate(-9deg) scale(1)}}
@keyframes opCar{50%{opacity:0}}
@keyframes opFd{from{opacity:0}}
@keyframes opOpen{75%{opacity:1}to{transform:rotateY(-108deg);opacity:0}}
@media(prefers-reduced-motion:reduce){#op{display:none}}
</style>'''
HTML='''<div id="op" aria-hidden="true"><div class="obx"><div class="opg"></div><div class="obk">
<div class="orl"></div><div class="oeb">ENGLISH VOCABULARY · 2027</div><h1>慶應商 英単語</h1><div class="osb">英語・語彙　入試対策</div>
<div class="owb" id="opW"><small>今日の一語</small><span class="owt" id="opWt"></span><span class="owm" id="opWm"></span></div>
<div class="ody" id="opD"></div><div class="oqt" id="opQ"></div><div class="orl"></div><div class="ost">商</div>
</div></div><div class="otp">タップで始める</div></div>'''
r('</head>',CSS+'\n</head>')
r('<body>\n','<body>\n'+HTML+'\n')

JS='''
/* ---------- opening (v20) ---------- */
let OPT=[];
function opening(){const o=document.getElementById('op');if(!o)return;
  if(S.op==='0'||matchMedia('(prefers-reduced-motion:reduce)').matches){o.remove();return}
  const a=Math.round((new Date(...EXAM)-parse(today()))/864e5);
  $('#opD').innerHTML=a>0?`入試まで あと<b>${a}</b>日`:a===0?'本日、入試。':'入試おつかれさま';
  const q=QUOTES[Math.floor(Date.now()/864e5)%QUOTES.length];$('#opQ').textContent=`「${q[0]}」`;
  o.addEventListener('click',()=>opClose(true));
  OPT.push(setTimeout(()=>opWord(0),560),setTimeout(()=>opClose(false),2300))}
function opPick(){const c=W.filter(w=>(w.lv==='C'||w.lv==='D')&&w.k&&w.w.length<=12&&!/[ A-Z]/.test(w.w));if(!c.length)return null;
  const d=Math.floor((Date.now()+9*36e5)/864e5);return c[(d*2654435761>>>0)%c.length]}
function opWord(n){const t=$('#opWt');if(!t)return;const w=opPick();if(!w){if(n<5)OPT.push(setTimeout(()=>opWord(n+1),120));return}
  $('#opW').classList.add('on');const s=w.w,dt=Math.max(38,Math.min(75,600/s.length));let i=0;
  const tick=()=>{if(!t.isConnected)return;t.textContent=s.slice(0,++i);if(i<s.length)OPT.push(setTimeout(tick,dt));else{const m=$('#opWm');m.textContent=(w.m||'').split('；')[0];m.classList.add('on')}};tick()}
function opClose(now){const o=document.getElementById('op');if(!o||o.classList.contains('out'))return;OPT.forEach(clearTimeout);OPT=[];
  if(now)o.classList.add('fast');o.classList.add('out');setTimeout(()=>o.remove(),now?380:1000)}
'''
r("/* ---------- boot ---------- */\nloadLocal(); migrate(); syncControls(); render();",
  JS+"/* ---------- boot ---------- */\nloadLocal(); migrate(); syncControls(); render(); try{opening()}catch(e){const o=document.getElementById('op');if(o)o.remove()}")
# 設定
r('''<label>読み上げの速さ<select id="sRate">''','''<label>起動時の演出<span>アプリを開いたとき、問題冊子の表紙から始まる演出（約3秒・タップで省略）。</span><select id="sOp"><option value="1">あり</option><option value="0">なし</option></select></label>
<label>読み上げの速さ<select id="sRate">''')
r("['sRate','rate']];","['sRate','rate'],['sOp','op']];")
r("hide:true,tl:3,engine:'device'}","hide:true,tl:3,engine:'device',op:'1'}")
open(p,'w',encoding='utf8').write(s);print('ok',len(s))
