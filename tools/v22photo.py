# v22: 最高水準英単語と同じ作風に（2026-12-22 本人「慶應商学部の方もこんな感じのデザインが良い」）
# 起動の演出=3Dで描いた絵(op/a,b=縦 / op/ha,h=横)。暗い机に灯りが入り、カメラがゆっくり寄って、時計へ吸い込まれてホームへ
# ホームの上部=同じ机の絵(op/h.webp)＋細い数字。v20の演出(#op, opcss, opening)は取り除いて置き換える
import re,base64
p='index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
def cut(a,b):
    global s
    i=s.index(a);j=s.index(b,i)+len(b);s=s[:i]+s[j:]
cut('<style id="opcss">','</style>\n')
cut('<div id="op" aria-hidden="true">','<div class="omt">独立自尊</div></div>\n</div>\n')
i=s.index('/* ---------- opening (v20) ---------- */');j=s.index('function askGrade(');s=s[:i]+s[j:]

L=base64.b64encode(open('fonts/ss-l.woff2','rb').read()).decode()
CSS='''<style id="opcss">
@font-face{font-family:SSerifL;font-weight:300;font-display:block;src:url(data:font/woff2;base64,%s) format("woff2")}
#op{position:fixed;inset:0;z-index:9999;overflow:hidden;background-color:#010612;color:#f4ecd8;cursor:pointer;-webkit-user-select:none;user-select:none;transition:background-color .5s .45s}
#op .cam,#op img{position:absolute;inset:0;width:100%%;height:100%%}#op img{object-fit:cover;object-position:50%% 60%%}
#op .cam{transform-origin:48%% 62%%;opacity:0;will-change:transform,opacity}
#op.opg .cam{animation:ocI .7s ease-out both,ocZ 3.4s cubic-bezier(.25,.5,.6,1) both}
#op .b{opacity:0}#op.opg .b{animation:ocI 1.3s .6s cubic-bezier(.5,0,.3,1) both}
#op::after{content:"";position:absolute;inset:0;background:linear-gradient(#010718d6,#0107185c 30%%,#01071800 50%%);pointer-events:none;transition:opacity .4s}
#op .tx{position:absolute;inset:0;z-index:2;opacity:0;transition:opacity .3s}#op.opg .tx{opacity:1}
#op .dn{position:absolute;left:28px;top:calc(12vh + env(safe-area-inset-top))}
#op .dn p{margin:0;font:400 12px/1.6 var(--ja);letter-spacing:.08em;color:#f4ecd8c4}
#op .dn b{display:inline-block;font:300 clamp(84px,min(25vw,13vh),150px)/1 SSerifL,var(--ga);letter-spacing:-.03em;margin:6px 0 0 -4px}
#op .dn i{font:600 17px/1 var(--mi);font-style:normal;margin-left:8px}
#op .nm{position:absolute;right:26px;top:calc(12vh + env(safe-area-inset-top));writing-mode:vertical-rl;display:flex;gap:12px}
#op .nm h2{margin:0;font:600 clamp(27px,4.2vh,40px)/1 var(--mi);letter-spacing:.2em}
#op .nm span{font:600 13px/1 var(--mi);letter-spacing:.34em;color:#f4ecd8c4;padding-top:4px}
#op.opg .nm{animation:ocI 1.1s .2s ease-out both}#op.opg .dn{animation:ocI 1.1s .6s ease-out both}
#op.out{pointer-events:none;background-color:#01061200}
#op.out .cam{animation:ocX 1.05s cubic-bezier(.55,0,.35,1) forwards}
#op.out .tx{opacity:0}#op.out::after{opacity:0}
#op.fast{transition-delay:0s;transition-duration:.3s}#op.fast .cam{animation-duration:.45s}
@keyframes ocI{from{opacity:0}to{opacity:1}}
@keyframes ocZ{from{transform:scale(1.03)}to{transform:scale(1.13)}}
@keyframes ocX{from{transform:scale(1.13);opacity:1}15%%{opacity:1}to{transform:scale(1.75);opacity:0}}
@media(prefers-reduced-motion:reduce){#op{display:none}}
/* ホーム上部: 同じ机の絵 */
.hero2{background:#020a1f url(op/h.webp) 50%% 62%%/cover no-repeat!important}
.hero2::before{inset:0!important;border:0!important;border-radius:0!important;background:linear-gradient(180deg,#010718eb 0%%,#010718ad 50%%,#010718e6 100%%)}
.hero2 .s3 b,.hero2 .covt b{font-family:SSerifL,var(--ga)!important;font-weight:300!important;color:#ecdcb4!important;letter-spacing:-.01em}
.hero2 .all97{background:#01071866!important;border-color:#ecdcb455!important}.hero2 .all97 b{color:#ecdcb4!important}
.hero2 .ltn{color:#ecdcb4!important}
header{background:#010718!important}
</style>'''%L
r('</head>',CSS+'\n</head>')
HTML='''<div id="op" aria-hidden="true"><div class="cam"><picture><source media="(orientation:landscape)" srcset="op/ha.webp"><img src="op/a.webp" alt=""></picture><picture class="b"><source media="(orientation:landscape)" srcset="op/h.webp"><img src="op/b.webp" alt=""></picture></div>
<div class="tx"><div class="dn" id="opD"></div><div class="nm"><h2>慶應商英単語</h2><span>独立自尊</span></div></div></div>
'''
r('<body>\n','<body>\n'+HTML)
JS='''/* ---------- opening (v22) ---------- */
let OPT=[];
function opening(){const o=document.getElementById('op');if(!o)return;
  if(S.op==='0'||matchMedia('(prefers-reduced-motion:reduce)').matches){o.remove();return}
  const a=Math.round((new Date(...EXAM)-parse(today()))/864e5),dt=`${EXAM[0]}年2月14日${exApprox()?'ごろ':''}`;
  $('#opD').innerHTML=a>0?`<p>${dt}<br>入試まで${exApprox()?'（約）':''}</p><b>${a}</b><i>日</i>`:a===0?`<p>${dt}</p><b>入試</b>`:`<p>${dt}</p><b>✓</b>`;
  o.addEventListener('click',()=>opClose(true));
  let st=0;const go=()=>{if(st||!o.isConnected)return;st=1;o.classList.add('opg');OPT.push(setTimeout(()=>opClose(false),3300))};
  Promise.allSettled([...o.querySelectorAll('img')].map(i=>i.decode())).then(go);OPT.push(setTimeout(go,1500))}
function opClose(now){const o=document.getElementById('op');if(!o||o.classList.contains('out'))return;OPT.forEach(clearTimeout);OPT=[];
  if(now)o.classList.add('fast');o.classList.add('out');setTimeout(()=>o.remove(),now?500:1100)}
'''
r('function askGrade(',JS+'function askGrade(')
r('<span>アプリを開いたときの約3秒の演出。タップで省略できます。</span>','<span>アプリを開いたときの約4秒の演出。タップで省略できます。</span>')
open(p,'w',encoding='utf8').write(s);print('ok')
