# v20: 起動時のオープニング（2026-12-22 本人「安っぽい・ださい、分析してプロ感」で冊子案をやめて作り直し）
# 方針: 要素を絞る(題・金の線・残り日数・独立自尊だけ)／動きは「マスクから現れる」「線が引かれる」「封が上下に切れる」の3拍子
# 色は紺の闇＋くすんだ金(黄色F1C400は使わない)、書体は2種・大小差を大きく。transform/opacity のみ。タップで省略、設定でなし
p='index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)

GRAIN="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .07 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E\")"
CSS='''<style id="opcss">
#op{position:fixed;inset:0;z-index:9999;cursor:pointer;-webkit-user-select:none;user-select:none;--g1:#eadbb2;--g2:#a98a52;--ez:cubic-bezier(.19,1,.22,1);--cut:cubic-bezier(.77,0,.18,1)}
#op .oh{position:absolute;left:0;right:0;height:50.2%;display:flex;flex-direction:column;align-items:center;overflow:hidden;
 background-image:GRAIN,radial-gradient(90% 60% at 50% 50%,#0b2459 0%,#04113a 46%,#000616 100%);background-repeat:repeat,no-repeat;background-size:160px,100% 100vh;will-change:transform;transition:transform 1s var(--cut)}
#op .ot{top:0;justify-content:flex-end;padding-bottom:clamp(26px,3.4vh,44px);background-position:0 0,center top}
#op .ob{bottom:0;justify-content:flex-start;padding-top:clamp(24px,3.2vh,42px);background-position:0 0,center bottom}
#op .oey{font:600 clamp(9.5px,1.9vh,16px)/1 var(--en);letter-spacing:.46em;padding-left:.46em;color:var(--g2);margin-bottom:clamp(20px,2.6vh,32px);animation:opUp 1.2s .35s var(--ez) both}
#op .oti{display:flex;font:600 clamp(30px,min(9.2vw,10.5vh),92px)/1.15 var(--mi);color:#f3eee3;letter-spacing:.16em;padding-left:.16em;overflow:hidden;padding-bottom:.08em}
#op .oti i{font-style:normal;display:inline-block;animation:opRise 1.1s var(--ez) both}
#op .oti i.sp{width:.45em}
#op .oln{position:absolute;left:50%;top:50%;width:min(66vw,max(290px,64vh));height:1px;transform:translateX(-50%);z-index:2;overflow:hidden;transition:opacity .25s}
#op .oln::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0000,var(--g2) 18%,var(--g1) 50%,var(--g2) 82%,#0000);animation:opLine 1.3s .12s var(--ez) both}
#op .oln::after{content:"";position:absolute;top:0;bottom:0;width:25%;left:0;background:linear-gradient(90deg,#fff0,#fffbea,#fff0);animation:opGl 1.1s 1.25s cubic-bezier(.45,0,.2,1) both}
#op .ocl{overflow:hidden;text-align:center}
#op .ocl>div{animation:opDrop 1.1s .95s var(--ez) both}
#op .ocs{font:400 clamp(11px,2.1vh,19px)/1 var(--ja);letter-spacing:.42em;padding-left:.42em;color:#8d98b8}
#op .ocn{display:flex;align-items:baseline;justify-content:center;gap:6px;margin-top:clamp(12px,1.6vh,20px);color:var(--g1)}
#op .ocn b{font:400 clamp(50px,min(15vw,17vh),150px)/.9 var(--ga);font-variant-numeric:lining-nums tabular-nums;letter-spacing:.02em}
#op .ocn span{font:600 clamp(15px,2.8vh,28px)/1 var(--mi);color:#c9cfdf;letter-spacing:.1em}
#op .omt{position:absolute;left:0;right:0;bottom:calc(9% + env(safe-area-inset-bottom));text-align:center;font:600 clamp(11px,2vh,18px)/1 var(--mi);letter-spacing:.6em;padding-left:.6em;color:#6c789c;animation:opFd 1.4s 1.45s both}
#op.out{pointer-events:none}
#op.out .ot{transform:translateY(-101%)}#op.out .ob{transform:translateY(101%)}
#op.out .oln{opacity:0}
#op.fast .oh{transition-duration:.45s}
@keyframes opUp{from{opacity:0;transform:translateY(8px)}}
@keyframes opRise{from{transform:translateY(105%)}}
@keyframes opDrop{from{transform:translateY(-102%)}}
@keyframes opLine{from{transform:scaleX(0)}}
@keyframes opGl{from{transform:translateX(-100%)}to{transform:translateX(400%)}}
@keyframes opFd{from{opacity:0}}
@media(prefers-reduced-motion:reduce){#op{display:none}}
</style>'''.replace('GRAIN',GRAIN)
HTML='''<div id="op" aria-hidden="true">
<div class="oh ot"><div class="oey">ENTRANCE EXAMINATION · 2027</div><div class="oti" id="opT"></div></div>
<div class="oln"></div>
<div class="oh ob"><div class="ocl"><div><div class="ocs" id="opS">入試まで</div><div class="ocn" id="opN"></div></div></div><div class="omt">独立自尊</div></div>
</div>'''
r('</head>',CSS+'\n</head>')
r('<body>\n','<body>\n'+HTML+'\n')

JS='''
/* ---------- opening (v20) ---------- */
let OPT=[];
function opening(){const o=document.getElementById('op');if(!o)return;
  if(S.op==='0'||matchMedia('(prefers-reduced-motion:reduce)').matches){o.remove();return}
  $('#opT').innerHTML=[...'慶應商 英単語'].map((c,i)=>c===' '?'<i class="sp"></i>':`<i style="animation-delay:${(.42+i*.055).toFixed(3)}s">${c}</i>`).join('');
  const a=Math.round((new Date(...EXAM)-parse(today()))/864e5);
  if(a>0)$('#opN').innerHTML=`<b>${a}</b><span>日</span>`;else{$('#opS').textContent=a===0?'本日':'2027';$('#opN').innerHTML=`<span>${a===0?'入試':'おつかれさまでした'}</span>`}
  o.addEventListener('click',()=>opClose(true));
  OPT.push(setTimeout(()=>opClose(false),2450))}
function opClose(now){const o=document.getElementById('op');if(!o||o.classList.contains('out'))return;OPT.forEach(clearTimeout);OPT=[];
  if(now)o.classList.add('fast');o.classList.add('out');setTimeout(()=>o.remove(),now?500:1050)}
'''
r("/* ---------- boot ---------- */\nloadLocal(); migrate(); syncControls(); render();",
  JS+"/* ---------- boot ---------- */\nloadLocal(); migrate(); syncControls(); render(); try{opening()}catch(e){const o=document.getElementById('op');if(o)o.remove()}")
r('''<label>読み上げの速さ<select id="sRate">''','''<label>起動時の演出<span>アプリを開いたときの約3秒の演出。タップで省略できます。</span><select id="sOp"><option value="1">あり</option><option value="0">なし</option></select></label>
<label>読み上げの速さ<select id="sRate">''')
r("['sRate','rate']];","['sRate','rate'],['sOp','op']];")
r("hide:true,tl:3,engine:'device'}","hide:true,tl:3,engine:'device',op:'1'}")
open(p,'w',encoding='utf8').write(s);print('ok',len(s))
