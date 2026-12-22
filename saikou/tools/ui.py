import re
s=open('index_v1.html',encoding='utf8').read()
js=s[s.index('<script>\n{')+9:s.rindex('</script>')]
CSS='''
:root{color-scheme:light dark;--nv:#001e62;--gd:#f1c400;--rd:light-dark(#c63527,#d8483a);--bg:light-dark(#fff,#050d29);--card:light-dark(#fff,#0d1a44);--soft:light-dark(#edf0f7,#14235400);--soft:light-dark(#edf0f7,#142354);--ink:light-dark(#071231,#eef2ff);--sub:light-dark(#54607e,#a9b5d6);--line:light-dark(#d5dbe9,#2a3b70);--acc:light-dark(#001e62,#ffd84a);--ok:light-dark(#00663f,#7fdcae);--okb:light-dark(#dff3e8,#0d3a32);--ng:light-dark(#b32719,#ff9a8f);--ngb:light-dark(#fde9e6,#451a24);--mi:"Shippori Mincho","Hiragino Mincho ProN",serif;--ga:"EB Garamond","Shippori Mincho",serif}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}[hidden]{display:none!important}
html,body{height:100%}
body{margin:0;background:light-dark(#dfe4ef,#02071a);color:var(--ink);font:16px/1.5 "Zen Kaku Gothic New","Hiragino Sans",sans-serif;overflow:hidden;overscroll-behavior:none}
button{font:inherit;color:inherit;cursor:pointer;border:0;background:none;min-height:44px;border-radius:10px;touch-action:manipulation;-webkit-tap-highlight-color:transparent;padding:8px 12px}
button:disabled{opacity:.45;cursor:default}:focus-visible{outline:3px solid var(--gd);outline-offset:2px}
h1,h2,h3,p{margin:0}.en{font-family:Inter,system-ui,sans-serif}
#app{height:100%;max-width:480px;margin:0 auto;background:var(--bg);display:flex;flex-direction:column;position:relative;overflow:hidden}
.view{display:none;flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain;padding:calc(14px + env(safe-area-inset-top)) 16px 20px}.view.on{display:block}
#v-home.on{display:flex;flex-direction:column;padding:0}
.hero{flex:1;min-height:210px;position:relative;background:var(--nv);color:#fff;overflow:hidden}
.hero svg{position:absolute;inset:0;width:100%;height:100%}
.hero .t{position:relative;display:flex;justify-content:space-between;align-items:start;gap:10px;padding:calc(12px + env(safe-area-inset-top)) 16px 0}
h1{font:700 14px/1.4 var(--mi)}#fac{display:flex;align-items:center;gap:8px;padding:0;text-align:left;font:800 clamp(25px,8vw,32px)/1.2 var(--mi);min-height:44px}#fac::after{content:"";flex:none;width:9px;height:9px;border:solid var(--gd);border-width:0 3px 3px 0;transform:rotate(45deg) translate(-3px,-3px)}
.days{text-align:right;font-size:13px;line-height:1.2;white-space:nowrap}.days b{display:block;font:600 50px/.9 var(--ga);color:var(--gd)}
.pg{padding:12px 16px 0}.pg div:first-child{display:flex;justify-content:space-between;align-items:baseline;font-size:14px}.pg b{font:600 28px/1 var(--ga)}
.bar{height:6px;border-radius:3px;background:var(--soft);overflow:hidden;margin-top:6px}.bar i{display:block;height:100%;background:var(--gd);width:0}
.dock{padding:10px 16px 12px}
.go{display:flex;align-items:center;justify-content:space-between;width:100%;text-align:left;background:var(--rd);color:#fff;padding:12px 18px;border-radius:14px;font:800 22px/1.3 var(--mi);min-height:72px}
.go small{display:block;font:500 14px/1.4 "Zen Kaku Gothic New",sans-serif}.go::after{content:"";flex:none;border:solid transparent;border-width:11px 0 11px 17px;border-left-color:#fff}
.modes{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:10px}.modes button{background:var(--soft);font-weight:700;font-size:14px;padding:6px 2px;line-height:1.3;min-height:52px}.modes small{display:block;font-weight:400;font-size:13px;color:var(--sub)}
h2{font:800 22px/1.3 var(--mi)}
.chap{display:flex;justify-content:space-between;align-items:baseline;margin:18px 0 8px;gap:8px}.chap b{font:800 16px/1.4 var(--mi)}.chap span{font-size:13px;color:var(--sub);white-space:nowrap}
.grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}.grid button{padding:0;aspect-ratio:1;border-radius:10px;background:var(--soft);font:600 21px/1 var(--ga);position:relative;overflow:hidden}
.grid button i{position:absolute;inset:auto 0 0;background:light-dark(#fbe58a,#57521f)}.grid button span{position:relative}
.grid .done{background:var(--gd);color:#001e62}.grid .done i{display:none}.grid .now{box-shadow:0 0 0 3px var(--rd)}
nav{flex:none;background:var(--card);border-top:1px solid var(--line);padding-bottom:env(safe-area-inset-bottom)}
nav div{display:grid;grid-template-columns:repeat(4,1fr)}nav button{border-radius:0;min-height:56px;font-size:13px;line-height:1.2;color:var(--sub);padding:6px 0 4px}
nav svg{display:block;margin:0 auto 2px;width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linejoin:round;stroke-linecap:round}
nav [aria-current=true]{color:var(--acc);font-weight:900}nav [aria-current=true] svg{fill:light-dark(#f1c400,#5e5213)}
input,select{font:inherit;font-size:16px;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:10px;min-height:46px;padding:8px 12px;width:100%}
.fil{position:sticky;top:calc(-14px - env(safe-area-inset-top));z-index:2;background:var(--bg);margin:calc(-14px - env(safe-area-inset-top)) -16px 6px;padding:calc(10px + env(safe-area-inset-top)) 16px 6px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px}.fil input{grid-column:1/-1}
.cnt{font-size:14px;color:var(--sub)}
.li{display:grid;grid-template-columns:minmax(0,42%) minmax(0,1fr) auto;gap:8px;align-items:center;width:100%;text-align:left;border-bottom:1px solid var(--line);border-radius:0;padding:10px 2px;font-size:15px}.li b{font:700 16px/1.3 Inter,sans-serif;overflow-wrap:anywhere}
.dots{display:inline-flex;gap:4px}.dots i{width:9px;height:9px;border-radius:50%;background:var(--line)}.dots .on{background:var(--ok)}.dots .bad{background:var(--ng)}
.nums{display:grid;grid-template-columns:repeat(3,1fr);margin:10px 0 18px;border-block:1px solid var(--line)}.nums div{padding:10px 4px;text-align:center;font-size:13px}.nums b{display:block;font:600 38px/1.05 var(--ga);color:var(--acc)}
.week{display:grid;grid-template-columns:repeat(14,1fr);gap:4px;height:110px;align-items:end;margin:8px 0 22px}.week div{display:flex;flex-direction:column;justify-content:end;height:100%;text-align:center;font-size:13px;color:var(--sub)}.week i{display:block;background:var(--gd);min-height:2px}
.opt{display:grid;gap:6px;margin:14px 0}.opt>span{font-weight:700;font-size:14px}.chips{display:flex;flex-wrap:wrap;gap:6px}.chips button{background:var(--soft);font-size:15px;padding:6px 14px}.chips [aria-pressed=true]{background:var(--nv);color:#fff;font-weight:700;box-shadow:inset 0 0 0 2px light-dark(#001e62,#f1c400)}
#study{position:absolute;inset:0;background:var(--bg);z-index:20;display:none;flex-direction:column}#study.on{display:flex}
.sh{flex:none;background:var(--nv);color:#fff;padding:env(safe-area-inset-top) 6px 0}.sh>div:first-child{display:flex;align-items:center;gap:4px;font-size:14px;padding-right:10px}.sh button{font-size:26px;line-height:1;padding:4px 14px}.sh p{flex:1;font-weight:700}#pn{font:600 20px/1 var(--ga)}.sh .bar{margin:0 -6px;height:5px;border-radius:0;background:#ffffff30}
#stage{flex:1;min-height:0;overflow-y:auto;padding:12px 16px 4px;display:flex;flex-direction:column}
#acts{flex:none;min-height:calc(74px + env(safe-area-inset-bottom));padding:8px 16px calc(12px + env(safe-area-inset-bottom));display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:10px}
#acts button,.sheet .btn{background:var(--soft);font-weight:900;min-height:54px;border-radius:12px}#acts .pri,.sheet .pri{background:var(--rd);color:#fff}#acts .no{background:var(--ngb);color:var(--ng)}#acts .yes{background:var(--okb);color:var(--ok)}#acts .idk{background:none;color:var(--sub);font-weight:500}
.hdw{text-align:center;margin:auto 0;padding:6px 0}.pos{display:inline-flex;gap:5px}.pos i{font:700 13px/1 "Zen Kaku Gothic New",sans-serif;color:#fff;padding:5px 9px;border-radius:5px}
.word{font:800 clamp(34px,12vw,56px)/1.12 Inter,sans-serif;margin:8px 0 4px;overflow-wrap:anywhere;letter-spacing:-.01em}.word.l{font-size:clamp(27px,8.4vw,40px)}
.ipa{display:flex;justify-content:center;align-items:center;gap:10px;flex-wrap:wrap;color:var(--sub);font-size:16px}.spk{border:1.5px solid var(--line);font-size:14px;padding:4px 14px;border-radius:999px;color:var(--ink);font-weight:700}.spk.on{border-color:var(--gd);background:var(--gd);color:#001e62}
.ask{font-size:14px;color:var(--sub);margin-top:8px;min-height:21px}.big{font-size:22px;font-weight:900;line-height:1.4}
.tb{flex:none;height:5px;border-radius:3px;background:var(--soft);margin:6px 0 10px;overflow:hidden}.tb i{display:block;height:100%;width:100%;background:var(--gd)}
.ch{flex:none;display:grid;gap:8px}.ch button{text-align:center;border:1.5px solid var(--line);background:var(--card);min-height:60px;font-size:18px;line-height:1.35;font-weight:700;padding:8px 14px;color:var(--ink);opacity:1;border-radius:12px}
.ch.hid button{visibility:hidden}.ch .ok{border-color:var(--ok);background:var(--okb);color:var(--ok)}.ch .ng{border-color:var(--ng);background:var(--ngb);color:var(--ng)}
.memo{margin:10px 0;padding:.75em .8em;border-left:5px solid var(--gd);background:var(--soft);border-radius:10px;text-align:left;font-size:18px;color:var(--ink)}.memo h4{margin:0 0 6px;font-size:14px;color:var(--sub)}.memo p{margin:0;line-height:1.55;font-weight:500}
.mp{display:flex;flex-wrap:wrap;align-items:center;gap:.3em .35em;margin-bottom:.45em}.mp>span{background:var(--card);border:1.5px solid var(--line);border-radius:.45em;padding:.2em .55em;text-align:center;line-height:1.3}.mp b{display:block;font:800 1.2em/1.2 Inter,sans-serif}.mp small{display:block;font-size:.85em;font-weight:700;color:var(--sub)}.mp i{font-style:normal;font-weight:900;color:var(--sub)}
.memo .mc{font-size:1.15em;font-weight:900;line-height:1.4;margin-top:.2em}.memo .mc::before{content:'→ '}.memo .mn{font-size:.85em;color:var(--sub);margin-top:.35em}
.qz{flex:1;min-height:0;margin:0;padding:0;display:flex;flex-direction:column;align-items:center;justify-content:center}.qz>*{flex:none}.qz .word,.qz .ipa{animation:fi .12s ease-out}.qz .ipa .pos{display:none}
.qz #ask{flex:1 1 0;min-height:0;max-height:250px;width:100%;margin:10px 0 4px;overflow:hidden;display:flex;flex-direction:column;justify-content:center;background:var(--soft);border-left:5px solid var(--gd);border-radius:10px;font-size:16px}
#ask .memo{margin:0;padding:.4em .7em;border:0;background:none;animation:fi .12s ease-out}#ask .memo h4,#ask .mn{display:none}@keyframes fi{from{opacity:0}}@media(prefers-reduced-motion:reduce){#ask .memo,.qz .word,.qz .ipa{animation:none}}
@media(max-height:700px){.qz>.pos,.qz .dots{display:none}.qz .ipa .pos{display:inline-flex}.qz .word{margin-top:0}.qz~.ch{gap:7px}.qz~.ch button{min-height:50px;padding:5px 12px}}
@media(max-height:600px){.qz #ask{margin:6px 0 0}.qz .word{margin-bottom:0}.qz~.tb{margin:5px 0 6px}.qz~.ch{gap:5px}.qz~.ch button{min-height:42px;padding:3px 10px}}
.mean{font-size:22px;font-weight:900;line-height:1.45}.row{border-top:1px solid var(--line);padding:9px 0;text-align:left}.row h4{margin:0 0 2px;font-size:13px;color:var(--sub)}.row p{line-height:1.5}.row .in{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;align-items:center}
.ja{font-size:14px;color:var(--sub)}mark{white-space:nowrap;background:none;color:light-dark(#b32719,#ffd84a);font-weight:700}
.fc{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px 3px;margin-top:6px;text-align:center;font-size:13px;line-height:1.3}.fc div{padding:4px 0;border-radius:6px;background:var(--soft)}.fc b{display:block;font:600 20px/1.1 var(--ga)}.fc .z{opacity:.5}.fc .me{background:var(--gd);color:#001e62;opacity:1}
.back{display:none}.flip .back{display:block}.flip .tip{display:none}.tip{text-align:center;color:var(--sub);font-size:14px}.flip .hdw{margin:0}.card{flex:1;display:flex;flex-direction:column;cursor:pointer;touch-action:pan-y}
.res{text-align:center;padding:12px 0}.res h3{font:800 30px/1.3 var(--mi)}.lg{text-align:left;margin-top:10px}.lg .li{grid-template-columns:22px minmax(0,40%) minmax(0,1fr)}
.sheet{position:absolute;inset:0;background:#00081ecc;z-index:30;display:none;align-items:end}.sheet.on{display:flex}.sheet>div{background:var(--card);width:100%;max-height:90%;overflow:auto;border-radius:18px 18px 0 0;padding:18px 16px calc(14px + env(safe-area-inset-bottom))}
.sheet .btns{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px;margin-top:12px}
.fs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:12px}.fs button{border:1.5px solid var(--line);text-align:left;font:800 17px/1.3 var(--mi);padding:7px 12px}.fs small{display:block;font:500 13px/1.3 "Zen Kaku Gothic New",sans-serif;color:var(--sub)}.fs [aria-pressed=true]{background:var(--nv);color:#fff;border-color:var(--gd)}.fs [aria-pressed=true] small{color:#fff}
.err{background:var(--ngb);padding:14px;border-radius:12px;margin:14px}
#typ{font:700 24px Inter,sans-serif;text-align:center;letter-spacing:.04em;margin-top:10px}
#rot{display:none}@media(orientation:landscape) and (max-height:480px) and (pointer:coarse){#rot{display:grid;place-items:center;position:fixed;inset:0;z-index:50;background:var(--nv);color:#fff;font:700 20px/1.5 var(--mi)}}
@media(max-height:700px){.ch button{min-height:52px;font-size:17px}.go{min-height:62px}.hero{min-height:170px}}
@media(max-height:600px){.word,.word.l{font-size:30px}.ch button{min-height:46px;font-size:16px}.ch{gap:6px}#stage{padding-top:4px}.days b{font-size:40px}.hero{min-height:130px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
'''
IC={'home':'<path d="M4 11 12 4l8 7v9h-5v-6H9v6H4z"/>','map':'<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z"/>','list':'<path d="M5 4h12a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2zM9 9h6M9 13h6"/>','set':'<path d="M5 20v-7h3v7zM10.500 20V9h3v11zM16 20V4h3v16z"/>'}
BODY='''
<div id="app">
<section class="view on" id="v-home">
<div class="hero"><svg id="av" preserveAspectRatio="xMidYMax slice" viewBox="0 0 390 300" role="img" aria-label="銀杏並木。覚えた割合だけ木が黄色くなる"></svg>
<div class="t"><div><h1>最高水準英単語</h1><button id="fac" aria-label="志望学部を変える">商学部</button></div><div class="days" id="days"></div></div></div>
<div class="pg"><div><span id="hk"></span><span id="hp"></span></div><div class="bar"><i id="hbar"></i></div></div>
<div class="dock"><div id="load" class="cnt">単語を読み込んでいます…</div><button class="go" id="goMain" hidden></button><div class="modes" id="modes"></div></div>
</section>
<section class="view" id="v-map"><h2>ステージ</h2><p class="cnt">1ステージ18語。大事な語から順に並んでいます。</p><div id="grid"></div></section>
<section class="view" id="v-list">
<div class="fil"><input id="q" type="search" placeholder="英語・日本語でさがす" aria-label="単語をさがす"><select id="f" aria-label="しぼりこみ"><option value="all">すべて</option><option value="weak">苦手</option><option value="new">未学習</option><option value="ok">覚えた</option></select><select id="so" aria-label="並べ替え"></select></div>
<p class="cnt" id="lc"></p><div id="list"></div>
</section>
<section class="view" id="v-set">
<h2>記録</h2><div class="nums" id="nums"></div>
<p class="cnt">直近14日に解いた数</p><div class="week" id="week"></div>
<h2>設定</h2><div class="opt"><span>志望学部</span><div class="chips"><button id="fac2"></button></div></div><div id="opts"></div>
<p class="cnt" id="sync">記録はこの端末に保存されています。</p>
<p style="margin-top:14px"><button id="reset" style="background:var(--ngb);color:var(--ng)">学習記録をリセット</button></p>
<p class="cnt" style="margin-top:18px">収録語は慶應義塾大学の英語の過去問（商学部 1996〜2026年度、他学部 2006〜2026年度）から抽出。回数は文字の自動読み取りで数えたため、少し誤差があります。フレーズと例文はオリジナルです。大学とは無関係の個人制作。</p>
</section>
<nav><div id="nav">'''+''.join(f'<button data-v="{v}"{" aria-current=true" if v=="home" else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{IC[v]}</svg>{t}</button>' for v,t in [('home','今日'),('map','ステージ'),('list','単語'),('set','記録・設定')])+'''</div></nav>
<div id="study" role="dialog" aria-label="学習"><div class="sh"><div><button id="x" aria-label="閉じる">×</button><p id="lab"></p><span id="pn"></span></div><div class="bar"><i id="pb"></i></div></div><div id="stage"></div><div id="acts"></div></div>
<div class="sheet" id="sheet"><div id="sc"></div></div>
</div><div id="rot">縦向きで使ってください</div>
'''
def r(a,b,n=1):
    global js
    assert js.count(a)>=1,a[:70]
    js=js.replace(a,b) if n==0 else js.replace(a,b,n)
r("EXAM=new Date(2027,1,14),","")
i=js.index('const CH=[');j=js.index('let W=[]')
js=js[:i]+'''const CH=['2回以上出た','1回出た・ほかの学部でも出た','慶應全体で1回だけ出た','ほかの学部で出た関連分野の語'];
const FAC=['商','経済','法','文','総合','環境','医','理工','薬','看護'],FN=['商学部','経済学部','法学部','文学部','総合政策学部','環境情報学部','医学部','理工学部','薬学部','看護医療学部'],FD=[14,13,16,15,17,18,9,12,10,11]; // FD:2027年2月の1次試験日
'''+js[j:]
r("let W=[],BY={}","let W=[],L=[],TI=new Map(),BY={}")
r("const left=()=>Math.round((EXAM-pd(today()))/864e5);","""const facs1=()=>S.fac&&S.fac.length?S.fac:[0];
const left=()=>{const d=facs1().map(f=>Math.round((new Date(2027,1,FD[f])-pd(today()))/864e5)).sort((a,b)=>a-b);return d.find(x=>x>=0)??d[d.length-1]};
const lastLeft=()=>Math.max(...facs1().map(f=>Math.round((new Date(2027,1,FD[f])-pd(today()))/864e5)));
function setFac(){const F=facs1();TI=new Map();W.forEach(w=>{const t=Math.min(...F.map(f=>w.t[f]||9));if(t<9)TI.set(w.id,t)});const n=w=>F.reduce((a,f)=>a+w.by[f],0);
  L=W.filter(w=>TI.has(w.id)).sort((a,b)=>TI.get(a.id)-TI.get(b.id)||n(b)-n(a)||b.nx-a.nx||a.id-b.id)}
const facName=()=>{const F=facs1();return F.length===1?FN[F[0]]:F.length===2?F.map(f=>FAC[f]).join('・')+'学部':`${FAC[F[0]]}ほか${F.length-1}学部`};""")
i=js.index("const nst=");j=js.index("/* ---------- 保存")
js=js[:i]+"""const nst=()=>Math.ceil(L.length/SZ),sids=k=>L.slice(k*SZ,k*SZ+SZ).map(w=>w.id);
const chapOf=k=>TI.get(L[k*SZ].id)-1;
const cleared=k=>sids(k).every(id=>P[id]&&P[id].c>0);          // 18語とも一度は正解した
"""+js[j:]
# 学部の選択も同期
r("for(const[k,v]of Object.entries(m.ST||{}))ST[k]=Math.max(ST[k]||0,v)}","for(const[k,v]of Object.entries(m.ST||{}))ST[k]=Math.max(ST[k]||0,v);\n  if(m.fac&&(m.ft||0)>(S.ft||0)){S.fac=m.fac;S.ft=m.ft;if(W.length)setFac()}}")
r("if((m.rst||0)<RST)return;","if((m.rst||0)<RST){if(m.fac&&(m.ft||0)>(S.ft||0)){S.fac=m.fac;S.ft=m.ft;if(W.length)setFac()}return}")
r("await ref.set({D:ds,ST,rst:RST})","await ref.set({D:ds,ST,rst:RST,fac:S.fac||[0],ft:S.ft||0})")
r("uid=await u.id();await pull();ready=true;","uid=await u.id();await pull();ready=true;if(S.fac&&$('#fgo')&&!FE)closeSheet();")
r("const l=left()-2;return","const l=lastLeft()-2;return") if "const l=left()-2;return" in js else r("l=left()-2;","l=lastLeft()-2;")
r("const due=()=>W.filter(","const due=()=>L.filter(")
r("const forms=w=>new Set([w.w,...w.f.split(', ')]","const forms=w=>new Set([w.w,...(w.f||'').split(', ')]")
r("+row('例文',`","+row('例文',w.e&&`")
r("+row('商学部で出た年度',w.ys.length&&","+row('商学部で出た年度',facs1().includes(0)&&w.ys.length&&")
r("""<div class="${w.by[i]?'':'z'}"><i style="height:${w.by[i]/mx*30}px"></i><b>${w.by[i]}</b>${f}</div>""","""<div class="${facs1().includes(i)?'me':w.by[i]?'':'z'}"><b>${w.by[i]}</b>${f}</div>""")
r("const n=sum(w),mx=Math.max(...w.by);","const n=sum(w);")
i=js.index("const cur=()=>");j=js.index("const LF=")
js=js[:i]+r"""const cur=()=>{for(let k=0;k<nst();k++)if(!cleared(k))return k;return -1};
// 銀杏並木。奥から手前へ10本ずつ左右に並び、覚えた割合だけ黄色くなる
function avenue(q){const T=[];for(let i=0;i<7;i++){const z=1/(1+(6-i)*.62);for(const s of[-1,1])T.push([195+s*178*z,150+118*z,z])}
  const lit=Math.round(q*T.length+(q>0?.49:0)),o=[...T.keys()].reverse(),on=new Set(o.slice(0,lit));
  const tree=([x,y,z],i)=>{const g=on.has(i),a=g?'#f1c400':'#2a51ad',b=g?'#c99a00':'#173a8c',w=74*z,h=190*z;return `<path d="M${x-5*z} ${y}L${x-3*z} ${y-h*.6}h${6*z}L${x+5*z} ${y}z" fill="#000f38"/><path d="M${x} ${y-h*1.12}C${x+w*.5} ${y-h*.95} ${x+w*.9} ${y-h*.5} ${x+w*.72} ${y-h*.24}Q${x} ${y-h*.1} ${x-w*.72} ${y-h*.24}C${x-w*.9} ${y-h*.5} ${x-w*.5} ${y-h*.95} ${x} ${y-h*1.12}z" fill="${a}"/><path d="M${x} ${y-h*1.12}C${x+w*.5} ${y-h*.95} ${x+w*.9} ${y-h*.5} ${x+w*.72} ${y-h*.24}Q${x+w*.3} ${y-h*.14} ${x} ${y-h*.155}C${x+w*.34} ${y-h*.5} ${x+w*.2} ${y-h*.9} ${x} ${y-h*1.12}z" fill="${b}"/>`};
  $('#av').innerHTML=`<path d="M0 176h390v124H0z" fill="#0a2976"/><path d="M160 178v-26h22v-13h26v13h22v26z" fill="#dfe6f7"/><path d="M208 139v39h22v-26h-22z" fill="#aebde0"/><path d="M190 178v-15h10v15z" fill="#001e62"/><path d="M181 178h28L330 300H60z" fill="#eef2fb"/><path d="M181 178h5L128 300H60z" fill="#c4cfe8"/>`+T.map(tree).join('')}
function home(){if(!L.length)return;const kn=L.filter(w=>lv(w.id)>=2).length,l=left(),c=cur(),du=due().length,n=nst(),rest=[...Array(n).keys()].filter(k=>!cleared(k)).length,td=(D[today()]||{n:0}).n;
  $('#fac').textContent=facName();$('#fac2').textContent=facs1().map(f=>FN[f]).join('・')+'（変える）';
  $('#days').innerHTML=l>=0?`入試まで<b>${l}</b>日`:'入試<br>おつかれさま';avenue(kn/L.length);
  $('#hbar').style.width=kn/L.length*100+'%';$('#hk').innerHTML=`覚えた <b>${kn}</b> / ${L.length}語`;
  const pl=l-14,per=pl>0?Math.max(1,Math.ceil(rest/pl)):rest;$('#hp').textContent=!rest?'全ステージクリア':`目安 1日${pl>0?per:'できるだけ'}${pl>0?'ステージ':''}`+(td?`・今日${td}問`:'');
  $('#load').hidden=true;const b=$('#goMain');b.hidden=!du&&c<0;
  const r=Math.min(30,du);b.innerHTML=du?`<span>復習 ${r}語から<small>${c>=0?`続けてステージ${c+1}へ・`:''}約${Math.max(1,Math.round((r*5+(c>=0?240:0))/60))}分</small></span>`:c>=0?`<span>ステージ${c+1}<small>${CH[chapOf(c)]}語・${sids(c).length}語・約4分</small></span>`:'';
  $('#modes').innerHTML=[['syn','言い換え','英→英'],['typ','つづり','書く'],['ej','4択','英→日'],['fl','カード','めくる']].map(([m,a,b])=>`<button data-m="${m}">${a}<small>${b}</small></button>`).join('')}
function map(){const c=cur(),n=nst();$('#grid').innerHTML=CH.map((b,i)=>{const ks=[...Array(n).keys()].filter(k=>chapOf(k)===i);return ks.length?`<div class="chap"><b>${b}</b><span>${ks.filter(cleared).length} / ${ks.length}</span></div><div class="grid">${ks.map(k=>{const x=sids(k),q=x.filter(id=>lv(id)>=2).length/x.length,d=cleared(k);return `<button data-s="${k}" class="${d?'done':''}${k===c?' now':''}" aria-label="ステージ${k+1}${d?' クリア済み':''}"><i style="height:${q*100}%"></i><span>${k+1}</span></button>`}).join('')}</div>`:''}).join('')}
let FE=false,FP=[];
function facSheet(first){FE=!first;FP=[...facs1()];facDraw()}
function facDraw(){const top=$('#sc').scrollTop,n=W.filter(w=>FP.some(f=>w.t[f])).length;openSheet(`<h2>志望学部はどこ？</h2><p class="cnt">選んだ学部の単語帳になります。併願は複数選べます。</p><div class="fs">${FN.map((x,i)=>`<button data-fc="${i}" aria-pressed="${FP.includes(i)}">${x}<small>${W.filter(w=>w.t[i]).length}語・2月${FD[i]}日</small></button>`).join('')}</div><div class="btns"><button class="btn pri" id="fgo"${FP.length?'':' disabled'}>${FP.length?`この${n}語で始める`:'学部を選んでください'}</button></div>`);$('#sc').scrollTop=top}
function facSave(){S.fac=FP.slice().sort((a,b)=>a-b);S.ft=Date.now();setFac();save();closeSheet();go($('#nav [aria-current=true]').dataset.v)}
"""+js[j:]
r("const r=W.filter(w=>f(w.id)","const r=L.filter(w=>f(w.id)")
r('<option value="">ステージ順</option><option value="all">慶應全体で出た回数が多い順</option>','<option value="">大事な順</option><option value="all">慶應全体の回数順</option>')
r("${f}で出た回数が多い順</option>","${f}の回数順</option>")
r("W.forEach(w=>c[lv(w.id)]++)","$('#fac2').textContent=facs1().map(f=>FN[f]).join('・')+'（変える）';L.forEach(w=>c[lv(w.id)]++)")
r("scrollTo(0,0);if(W.length)({home,list,set:sets})[v]()","$('#v-'+v).scrollTop=0;if(L.length)({home,map,list,set:sets})[v]()")
r("let r=W.filter(w=>s==='all'","let r=L.filter(w=>s==='all'")
r("chapOf(Math.floor(W.indexOf(w)/SZ))===+s[1]","TI.get(w.id)-1===+s[1]")
r("['c0','第1章'],['c1','第2章'],['c2','第3章'],['c3','第4章']","['c0','2回以上'],['c1','1回'],['c2','慶應で1回だけ'],['c3','関連語']")
r("function next(){R.i++;ask()}","""function next(){R.i++;ask()}
function showMemo(w){const q=$('#ask');q.innerHTML=memo(w.k);const b=q.firstChild;for(let f=20;f>=13;f--){b.style.fontSize=f+'px';if(q.scrollHeight<=q.clientHeight&&b.offsetHeight<=q.clientHeight)break}}""")
# 覚え方(接頭辞・語根・イメージ)を意味のすぐ下、例文より上に
r("function detail(w){return `<div class=\"mean\">${esc(w.m)}</div>`","""// 覚え方を「部品 / イメージ / 意味 / 補足」に分けて見せる
function memo(k){const T="[A-Za-zÀ-ÿ'()/-]+(?:（[^）]*）)?";let parts=[],m=k.match(new RegExp('^('+T+'(?:＋'+T+')+)([。→]|$)')),r=k;
  if(m){parts=m[1].split('＋').map(x=>{const y=x.match(/^([^（]+)(?:（(.*)）)?$/);return[y[1],y[2]||'']});r=k.slice(m[1].length).replace(/^。/,'')}
  else if(m=k.match(/^([A-Za-zÀ-ÿ/-]+)＝([^。→]+)(。|(?=→))/)){parts=[[m[1],m[2]]];r=k.slice(m[0].length)}
  const i=r.lastIndexOf('→');let a=r,c='',n='';if(i>=0){a=r.slice(0,i);c=r.slice(i+1);const j=c.indexOf('。');if(j>=0){n=c.slice(j+1);c=c.slice(0,j)}}
  return `<div class="memo"><h4>覚え方</h4>${parts.length?`<div class="mp">${parts.map(([x,y])=>`<span><b>${esc(x)}</b>${y?`<small>${esc(y)}</small>`:''}</span>`).join('<i>＋</i>')}</div>`:''}${a?`<p>${esc(a)}</p>`:''}${c?`<p class="mc">${esc(c)}</p>`:''}${n?`<p class="mn">${esc(n)}</p>`:''}</div>`}
function detail(w){return `<div class="mean">${esc(w.m)}</div>${w.k?memo(w.k):''}`""")
r("const os=shuffle([w,...wrongs(w,R.kind)]),syn=R.kind==='syn',lab=x=>syn?syns(x)[0]:first(x.m);","const syn=R.kind==='syn',os=shuffle([w,...(syn||!w.d?wrongs(w,R.kind):shuffle([...w.d]).slice(0,3).map((m,i)=>({id:-2-i,m})))]),lab=x=>syn?syns(x)[0]:first(x.m).replace(/^（[^）]*[A-Za-z][^）]*）/,'');")
r("document.body.style.overflow='hidden'","");r("document.body.style.overflow='';","")
r("let c=W.filter(ok);if(c.length<3)c=W.filter(","let c=L.filter(ok);if(c.length<3)c=W.filter(")
r("const blank=esc(w.e)","const blank=esc(w.e||w.ph)")
# 4択: わからないは下の固定欄、結果は見出し下に出す
r("""${syn?'<p class="ask">いちばん近い意味の語は？</p>':''}</div>""","""<p class="ask" id="ask">${syn?'いちばん近い意味の語は？':''}</p></div>""")
r("""</div><button class="idk" data-c="-1">わからない</button>`);
  setActs([]);""","""</div>`);
  setActs([['わからない','idk',()=>pick(-1)]]);""")
r("const ik=$('.idk');if(ik){ik.disabled=true;ik.textContent=out?'時間切れ':ok?'正解':id<0?'わからない':'不正解'}","showMemo(w)")
r("if(ok)setTimeout(()=>{if(my===qNo&&ph==='a')next()},550);else setActs(","if(ok)setTimeout(()=>{if(my===qNo&&ph==='a'&&!$('#sheet').classList.contains('on'))next()},S.nt*1000);setActs(ok?[]:")
r("+o('voice',","+o('nt','正解のあと次へ進むまで',[[.5,'0.5秒'],[.8,'0.8秒'],[1.2,'1.2秒'],[2,'2秒']])+o('voice',")
r("const head=w=>`${posB(w)}<div","const head=(w,q)=>`${posB(w)}<div");r('<div class="ipa"><span','<div class="ipa">${q?posB(w):""}<span')
r('${head(w)}<p class="ask" id="ask">','${head(w,1)}<p class="ask" id="ask">');r('stage(`<div class="hdw">${head(w,1)}','stage(`<div class="hdw qz">${head(w,1)}');r("S={tl:3,","S={tl:3,nt:.8,")
r("ST[k]=Math.max(ST[k]||0,star);save();","save();")
r("[['閉じる','',closeStudy],...(c>=0?","[['今日はここまで','',closeStudy],...(c>=0?")
r("more?[`続けて復習（${more}）`,'pri',review]:['閉じる','pri',closeStudy]","...(more?[[`続けて復習（${more}）`,'pri',review]]:r.redo&&cur()>=0?[[`ステージ${cur()+1}へ`,'pri',()=>play(cur())]]:[['閉じる','pri',closeStudy]])")
r("[...(r.bad.length?[['苦手をカードで','',","[...(r.redo&&!r.bad.length?[['今日はここまで','',closeStudy]]:[]),...(r.bad.length?[['苦手をカードで','',")
r("""if(t.id==='sheet')closeSheet();else if(t.closest('#cd'))flip();return}""","""if(t.id==='sheet'){if(!$('#fgo')||FE)closeSheet()}else if(t.closest('#cd')){if(Date.now()-SW>400)flip()}else if(ph==='a'&&t.closest('#stage')&&($('#acts .pri')||$('.ch .ok')))next();return}""")
r("else if(b.id==='goRev')review();else if(b.id==='goStage')play(cur());","else if(d.fc){const f=+d.fc;FP=FP.includes(f)?FP.filter(x=>x!==f):[...FP,f];facDraw()}else if(b.id==='fgo')facSave();else if(b.id==='fac'||b.id==='fac2'){if(W.length)facSheet()}\n  else if(b.id==='goMain')due().length?review():play(cur());")
r("ST[k]?`クリア済み。最初のテストの最高は${ST[k]-1}語正解`:CH[chapOf(k)][1]","(cleared(k)?'クリア済み・':'')+CH[chapOf(k)]+'語'")
r("${ST[k]?'もう一度':'はじめる'}","${cleared(k)?'もう一度':'はじめる'}")
r("$('#q').addEventListener","""// カードは左右スワイプでも答えられる（右=覚えた 左=まだ）
let SX=0,SY=0,SW=0;$('#stage').addEventListener('touchstart',e=>{SX=e.changedTouches[0].clientX;SY=e.changedTouches[0].clientY},{passive:true});
$('#stage').addEventListener('touchend',e=>{const x=e.changedTouches[0].clientX-SX,y=e.changedTouches[0].clientY-SY;if(Math.abs(x)<70||Math.abs(y)>50)return;SW=Date.now();if(ph==='cb')cans(x>0);else if(ph==='c')flip()},{passive:true});
$('#q').addEventListener""")
r("e.detail.setRows('#list',W.map(","e.detail.setRows('#list',L.map(")
r("W.forEach(w=>BY[w.id]=w);go('home');connect()","W.forEach(w=>BY[w.id]=w);setFac();go('home');if(!S.fac)facSheet(true);connect()")
r("<p class=\"tip\">タップで意味を見る</p>","<p class=\"tip\">タップで意味。右へ払うと「覚えた」、左で「まだ」</p>")
head=s[:s.index('<style>')]
head=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="claude:search" content="慶應義塾大学を受ける人のための英単語アプリ。志望学部を選ぶと、その学部の過去問に出た難しい語を大事な順に並べた単語帳になる。スマホの縦画面専用で、復習とステージを1つのボタンから始め、4択・言い換え・つづり・カードで覚える。紺と黄と赤、覚えるほど色づく銀杏並木の画面。難単語アプリ、学部別単語帳、フラッシュカード。">',head)
head=re.sub(r'<link href="https://fonts.googleapis.com/css2[^>]*>','<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@600&family=Inter:wght@500;700;800&family=Shippori+Mincho:wght@700;800&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap" rel="stylesheet">',head)
open('index.html','w',encoding='utf8').write(head+'<style>'+CSS+'</style>\n</head>\n<body>'+BODY+'<script>\n'+js+'</script>\n</body>\n</html>\n')
