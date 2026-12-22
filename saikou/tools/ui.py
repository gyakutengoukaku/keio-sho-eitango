import re
s=open('index_v1.html',encoding='utf8').read()
js=s[s.index('<script>\n{')+9:s.rindex('</script>')]
CSS='''
:root{color-scheme:light dark;--nv:#001e62;--gd:#f1c400;--rd:light-dark(#c63527,#d8483a);--bg:light-dark(#fff,#050d29);--card:light-dark(#fff,#0d1a44);--soft:light-dark(#edf0f7,#14235400);--soft:light-dark(#edf0f7,#142354);--ink:light-dark(#071231,#eef2ff);--sub:light-dark(#54607e,#a9b5d6);--line:light-dark(#d5dbe9,#2a3b70);--acc:light-dark(#001e62,#ffd84a);--ok:light-dark(#00663f,#7fdcae);--okb:light-dark(#dff3e8,#0d3a32);--ng:light-dark(#b32719,#ff9a8f);--ngb:light-dark(#fde9e6,#451a24);--fd:light-dark(#001e62,#0c1b4d);--tile:light-dark(#fff,#1b2c68);--lf:light-dark(#e3e8f3,#1d2f6b);--on:light-dark(#e6b400,#ffd84a);--en:SSerif,Georgia,serif;--ga:SSerifD,Georgia,serif;--mi:ZenM,"Hiragino Mincho ProN",serif;--ja:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP","Noto Sans CJK JP","Yu Gothic UI",sans-serif}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}[hidden]{display:none!important}
html,body{height:100%}
body{margin:0;background:light-dark(#dfe4ef,#02071a);color:var(--ink);font:16px/1.5 var(--ja);-webkit-font-smoothing:antialiased;overflow:hidden;overscroll-behavior:none}
button{font:inherit;color:inherit;cursor:pointer;border:0;background:none;min-height:44px;border-radius:10px;touch-action:manipulation;-webkit-tap-highlight-color:transparent;padding:8px 12px;transition:transform .09s ease-out}button:not(:disabled):active{transform:scale(.97)}
button:disabled{opacity:.45;cursor:default}:focus-visible{outline:3px solid var(--gd);outline-offset:2px}
h1,h2,h3,p{margin:0}h1,h2,h3,.go,.chap b,.fs button,.modes button,nav button{font-feature-settings:"palt"}.en{font-family:var(--en)}
#app{height:100%;max-width:480px;margin:0 auto;background:var(--bg);display:flex;flex-direction:column;position:relative;overflow:hidden}
.view{display:none;flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain;padding:calc(14px + env(safe-area-inset-top)) 16px 20px}.view.on{display:block}
#v-home.on{display:flex;flex-direction:column;padding:0}
.hero{flex:1;min-height:190px;position:relative;background:var(--nv);color:#fff;overflow:hidden}
.hero svg{position:absolute;inset:0;width:100%;height:100%}
.hero .t{position:relative;display:flex;justify-content:space-between;align-items:start;gap:10px;padding:calc(12px + env(safe-area-inset-top)) 16px 0}
h1{font:600 14px/1.4 var(--mi)}#fac{display:flex;align-items:center;gap:10px;padding:0;text-align:left;font:600 clamp(28px,9vw,38px)/1.15 var(--mi);min-height:44px}#fac::after{content:"";flex:none;width:9px;height:9px;border:solid var(--gd);border-width:0 3px 3px 0;transform:rotate(45deg) translate(-3px,-3px)}
.days{text-align:right;font-size:14px;line-height:1.2;white-space:nowrap}.days b{font:600 64px/.82 var(--ga);color:var(--gd);margin:4px 0 2px}
.pg{padding:14px 20px 0}.pg div:first-child{display:flex;justify-content:space-between;align-items:baseline;font-size:14px}.pg b{font:600 32px/1 var(--ga)}
.bar{height:4px;border-radius:2px;background:var(--lf);overflow:hidden;margin-top:6px}.bar i{display:block;height:100%;background:var(--gd);width:0}
.dock{padding:12px 16px 12px}
.go{display:flex;align-items:center;justify-content:space-between;width:100%;text-align:left;background:var(--rd);color:#fff;padding:12px 22px;border-radius:20px;font:600 24px/1.25 var(--mi);min-height:78px}
.go small{display:block;font:400 14px/1.4 var(--ja)}.go::after{content:"";flex:none;border:solid transparent;border-width:11px 0 11px 17px;border-left-color:#fff}
.modes{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:8px}.modes button{font-weight:600;font-size:16px;padding:6px 2px;line-height:1.3;min-height:52px;border-radius:0}.modes button+button{border-left:1px solid var(--line)}.modes small{display:block;font-weight:400;font-size:14px;color:var(--sub)}
h2{font:600 24px/1.3 var(--mi)}.vh{background:var(--fd);color:#fff;margin:calc(-14px - env(safe-area-inset-top)) -16px 0;padding:calc(18px + env(safe-area-inset-top)) 20px 20px;border-radius:0 0 24px 24px;display:flex;justify-content:space-between;align-items:end;gap:12px}.vh p{font-size:14px;color:#cfd8f0;margin-top:2px}.vh b{font:600 52px/.8 var(--ga);color:var(--gd)}.vh span{white-space:nowrap;font-size:14px}
.chap{display:flex;justify-content:space-between;align-items:baseline;margin:26px 4px 10px;gap:8px}.chap b{font:600 16px/1.4 var(--mi)}.chap span{font-size:14px;color:var(--sub);white-space:nowrap}
.grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px 6px}.grid button{padding:0;aspect-ratio:48/44;border-radius:12px;font:600 20px/1 var(--ga);position:relative}
.grid svg{position:absolute;inset:0;width:100%;height:100%}.grid span{position:relative;top:-5%}.grid .done{color:#001e62}.grid .now{color:#fff}
.leaf path:first-child{fill:var(--lf)}.leaf path:last-child{fill:none;stroke:var(--lf);stroke-width:2.6;stroke-linecap:round}.leaf.g path:first-child{fill:var(--gd)}.leaf.g path:last-child{stroke:var(--gd)}.leaf.r path:first-child{fill:var(--rd)}.leaf.r path:last-child{stroke:var(--rd)}
nav{flex:none;background:var(--bg);padding-bottom:env(safe-area-inset-bottom)}
nav div{display:grid;grid-template-columns:repeat(4,1fr)}nav button{border-radius:0;min-height:56px;font-size:14px;line-height:1.2;color:var(--sub);padding:6px 0 4px}
nav svg{display:block;margin:0 auto 2px;width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linejoin:round;stroke-linecap:round}
nav [aria-current=true]{color:var(--acc);font-weight:600}nav [aria-current=true] svg{fill:light-dark(#f1c400,#5e5213)}
input,select{font:inherit;font-size:16px;color:var(--ink);background:var(--card);border:0;border-radius:14px;min-height:46px;padding:8px 12px;width:100%}
.fil{position:sticky;top:calc(-14px - env(safe-area-inset-top));z-index:2;background:var(--fd);border-radius:0 0 24px 24px;margin:calc(-14px - env(safe-area-inset-top)) -16px 14px;padding:calc(16px + env(safe-area-inset-top)) 16px 16px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px}.fil input{grid-column:1/-1}
.cnt{font-size:14px;color:var(--sub)}
.li{display:grid;grid-template-columns:minmax(0,42%) minmax(0,1fr) auto;gap:8px;align-items:center;width:100%;text-align:left;border-bottom:1px solid var(--line);border-radius:0;padding:12px 4px;font-size:16px}.li b{font:600 18px/1.3 var(--en);overflow-wrap:anywhere}
.dots{display:inline-flex;gap:4px}.dots i{width:9px;height:9px;border-radius:50%;background:var(--line)}.dots .on{background:var(--on)}.dots .bad{background:var(--ng)}
.nums{display:grid;grid-template-columns:repeat(3,1fr);margin:20px 0 22px}.nums div{padding:10px 4px;text-align:center;font-size:14px}.nums b{display:block;font:600 50px/1 var(--ga);color:var(--acc)}
.week{display:grid;grid-template-columns:repeat(14,1fr);gap:4px;height:110px;align-items:end;margin:8px 0 22px}.week div{display:flex;flex-direction:column;justify-content:end;height:100%;text-align:center;font-size:14px;color:var(--sub)}.week i{display:block;background:var(--gd);min-height:3px;border-radius:3px}
.opt{display:grid;gap:6px;margin:14px 0}.opt>span{font-weight:600;font-size:14px}.chips{display:flex;flex-wrap:wrap;gap:6px}.chips button{background:var(--soft);font-size:16px;padding:6px 14px}.chips [aria-pressed=true]{background:var(--nv);color:#fff;font-weight:600;box-shadow:inset 0 0 0 2px light-dark(#001e62,#f1c400)}.chips button{border-radius:14px}.dy{display:grid;grid-template-columns:repeat(7,1fr)}.dy button{padding:6px 0;font:600 18px/1 var(--mi)}
#study{position:absolute;inset:0;background:var(--bg);z-index:20;display:none;flex-direction:column}#study.on{display:flex}
.sh{flex:none;padding:env(safe-area-inset-top) 6px 0}.sh>div:first-child{display:flex;align-items:center;gap:2px;font-size:14px;padding-right:14px}.sh button{font-size:26px;line-height:1;padding:4px 14px}.sh p{flex:1;font-weight:600;color:var(--sub)}#pn{font:600 24px/1 var(--ga)}.sh .bar{margin:0 14px}.sh .bar i{transition:width .2s ease-out}.rs .sh{background:var(--fd);color:#fff}.rs .sh p{color:#cfd8f0}.rs .sh .bar{visibility:hidden}
#stage{flex:1;min-height:0;overflow-y:auto;padding:12px 16px 4px;display:flex;flex-direction:column}
#acts{flex:none;min-height:calc(74px + env(safe-area-inset-bottom));padding:8px 16px calc(12px + env(safe-area-inset-bottom));display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:10px;background:var(--fd);border-radius:24px 24px 0 0;padding-top:12px}#stage:has(.low)~#acts{border-radius:0;padding-top:8px}
#acts button,.sheet .btn{background:var(--soft);font-weight:600;min-height:54px;border-radius:16px}#acts button{background:light-dark(#ffffff24,#ffffff1f);color:#fff}#acts .pri,.sheet .pri{background:var(--rd);color:#fff}#acts .yes{background:var(--gd);color:#001e62}#acts .idk{background:none;color:#cfd8f0;font-weight:400}
.hdw{text-align:center;margin:auto 0;padding:6px 0}.pos{display:inline-flex;gap:5px}.pos i{font:600 14px/1 var(--ja);color:#fff;padding:5px 9px;border-radius:5px}
.word{font:600 clamp(40px,14vw,66px)/1.1 var(--ga);margin:8px 0 4px;overflow-wrap:anywhere;letter-spacing:-.012em}.word.l{font-size:clamp(31px,10.4vw,50px)}
.ipa{display:flex;justify-content:center;align-items:center;gap:10px;flex-wrap:wrap;color:var(--sub);font-size:16px}.ipa .en{font-family:var(--ja)}.spk{background:var(--soft);min-height:36px;font-size:14px;padding:4px 14px;border-radius:999px;color:var(--ink);font-weight:600}.spk.on{background:var(--gd);color:#001e62}
.ask{font-size:14px;color:var(--sub);margin-top:8px;min-height:21px}.big{font-size:24px;font-weight:600;line-height:1.4}
.low{flex:none;margin:0 -16px -4px;padding:14px 16px 2px;background:var(--fd);border-radius:24px 24px 0 0}.tb{height:4px;border-radius:2px;background:#ffffff26;margin:0 6px 12px;overflow:hidden}.tb i{display:block;height:100%;width:100%;background:var(--gd)}
.ch{flex:none;display:grid;gap:8px}.ch button{position:relative;text-align:center;background:var(--tile);min-height:60px;font-size:18px;line-height:1.35;font-weight:600;letter-spacing:.02em;padding:8px 14px;color:var(--ink);opacity:1;border-radius:16px;transition:transform .09s ease-out,opacity .12s}
.ch.hid button{visibility:hidden}.ch button:disabled{opacity:.7}.ch .ok:disabled,.ch .ng:disabled{opacity:1}.ch .ok{background:var(--okb);color:var(--ok)}.ch .ng{background:var(--ngb);color:var(--ng)}.ch .ok::after,.ch .ng::after{content:"○";position:absolute;right:16px;top:50%;transform:translateY(-50%);font-weight:600}.ch .ng::after{content:"×"}
.memo{margin:14px 0 18px;text-align:center;font-size:18px;color:var(--ink);text-wrap:balance}.memo h4{display:none}.memo p{margin:0;line-height:1.5;font-weight:400}
.mp{display:flex;flex-wrap:wrap;align-items:start;justify-content:center;gap:.2em .55em;margin-bottom:.4em}.mp>span{line-height:1.3}.mp b{display:inline-block;font:600 1.45em/1.15 var(--ga);padding:0 .15em;background:linear-gradient(transparent 62%,light-dark(#ffe07a,#7a6410) 62%)}.mp small{display:block;font-size:.8em;font-weight:600;color:var(--sub);margin-top:.15em}.mp i{font:600 1.3em/1.3 var(--ga);color:var(--sub)}
#sheet .mc,.back .mc{display:none}.memo .mc{font-size:1.2em;font-weight:600;line-height:1.35;margin-top:.15em}.memo .mn{font-size:.85em;color:var(--sub);margin-top:.35em}
.qz{flex:1;min-height:0;margin:0;padding:0;display:flex;flex-direction:column;align-items:center;justify-content:center}.qz>*{flex:none}.qz .word,.qz .ipa{animation:fi .12s ease-out}.qz .ipa .pos{display:none}
.qz #ask{flex:1 1 0;min-height:0;max-height:250px;width:100%;margin:10px 0 4px;overflow:hidden;display:flex;flex-direction:column;justify-content:center;align-items:center;font-size:16px;position:relative}#ask>.leaf{width:84px;height:77px}
#ask .memo{margin:0;padding:.1em 0;animation:fi .12s ease-out}#ask .mn{display:none}@keyframes fi{from{opacity:0}}@media(prefers-reduced-motion:reduce){#ask .memo,.qz .word,.qz .ipa,.rl .leaf{animation:none}}
@media(max-height:700px){.qz>.pos,.qz .dots{display:none}.qz .ipa .pos{display:inline-flex}.qz .word{margin-top:0}.low .ch{gap:7px}.low .ch button{min-height:49px;padding:5px 12px}}
@media(max-height:600px){.qz #ask{margin:6px 0 0}.qz .word{margin-bottom:5px}.low{padding-top:9px}.low .tb{margin-bottom:8px}.low .ch{gap:5px}.low .ch button{min-height:41px;padding:3px 10px}}
.mean{font-size:24px;font-weight:600;line-height:1.4;text-align:center;text-wrap:balance}.row{border-top:1px solid var(--line);padding:12px 0;text-align:left}.row h4{margin:0 0 2px;font-size:14px;color:var(--sub)}.row p{line-height:1.5}.row .in{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;align-items:center}
.ja{font-size:14px;color:var(--sub)}mark{white-space:nowrap;background:none;color:light-dark(#b32719,#ffd84a);font-weight:600}
.fc{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px 3px;margin-top:6px;text-align:center;font-size:14px;line-height:1.3}.fc div{padding:4px 0;border-radius:10px;background:var(--soft)}.fc b{display:block;font:600 20px/1.1 var(--ga)}.fc .z{opacity:.5}.fc .me{background:var(--gd);color:#001e62;opacity:1}
.back{display:none}.flip .back{display:block}.flip .tip{display:none}.tip{text-align:center;color:var(--sub);font-size:14px}.flip .hdw{margin:0}.card{flex:1;display:flex;flex-direction:column;cursor:pointer;touch-action:pan-y}
.res{text-align:center}.rh{background:var(--fd);color:#fff;margin:-12px -16px 0;padding:10px 20px 24px;border-radius:0 0 24px 24px}.rh .cnt{color:#cfd8f0}.rh h3{font:600 24px/1.35 var(--mi)}.rh h3 b{font:600 84px/.86 var(--ga);color:var(--gd);display:block;margin:2px 0 8px}.rh h3 b small{font-size:.42em;color:#fff}.rl{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;max-width:330px;margin:0 auto 12px}.rl .leaf{width:30px;height:28px;animation:lp .28s cubic-bezier(.2,.9,.3,1.3) backwards;animation-delay:calc(var(--i)*22ms)}.rl .leaf:not(.g){--lf:#35508f}@keyframes lp{from{opacity:0;transform:translateY(-10px) rotate(-14deg)}}.lg{text-align:left;margin-top:8px}.lg .li{grid-template-columns:22px minmax(0,42%) minmax(0,1fr)}
.sheet{position:absolute;inset:0;background:#00081ecc;z-index:30;display:none;align-items:end}.sheet.on{display:flex}.sheet>div{background:var(--card);width:100%;max-height:90%;overflow:auto;border-radius:24px 24px 0 0;padding:22px 18px calc(14px + env(safe-area-inset-bottom))}
.sheet .btns{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px;margin-top:12px}
.fs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:12px}.fs button{background:var(--soft);border-radius:16px;text-align:left;font:600 18px/1.3 var(--mi);padding:7px 12px}.fs small{display:block;font:400 14px/1.3 var(--ja);color:var(--sub)}.fs [aria-pressed=true]{background:var(--nv);color:#fff;box-shadow:inset 0 0 0 2px light-dark(#001e62,#f1c400)}.fs [aria-pressed=true] small{color:#fff}
.err{background:var(--ngb);padding:14px;border-radius:12px;margin:14px}
#typ{font:600 24px var(--en);text-align:center;letter-spacing:.04em;margin-top:10px}
/* 起動の演出: 曜日の漢字にちなんだ7種類(月火水木金土日)。上に学部と入試までの日数、下に曜日の絵 → 絵が動いて銀杏並木が現れる。動かすのは位置・回転・拡大・透明度だけ(スマホで滑らか) */
#op{position:absolute;inset:0;z-index:60;color:#fff;overflow:hidden;cursor:pointer;perspective:900px;--so:cubic-bezier(.16,1,.3,1)}
#op .dr{position:absolute;top:0;bottom:0;width:50.2%;background:linear-gradient(#000d2c,#001a55 46%,#000f35);backface-visibility:hidden}#op .l{left:0;transform-origin:0 50%}#op .r{right:0;transform-origin:100% 50%}
#op .dr::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,#ffffff00 0 26px,#ffffff0d 26px 27px,#00061c66 27px 29px)}#op .dr::after{content:"";position:absolute;top:0;bottom:0;width:46%;opacity:.0;background:linear-gradient(90deg,#f1b82f00,#f1b82f6b);animation:og 1s .55s ease-out both}#op .l::after{right:0}#op .r::after{left:0;transform:scaleX(-1)}
#op .sm{position:absolute;left:50%;top:0;bottom:0;width:2px;margin-left:-1px;background:linear-gradient(#ffd84a00,#ffe9b0 30%,#fff6d8 50%,#ffe9b0 70%,#ffd84a00);animation:os .95s .4s cubic-bezier(.6,0,.2,1) both}
#op .tx{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;padding-top:min(25vh,190px);text-align:center;z-index:5}#op .tx>*{position:relative}
#op .tx::before{content:"";position:absolute;left:50%;top:calc(min(25vh,190px) - 40px);width:340px;height:330px;margin-left:-170px}#op.k5 .tx::before{background:radial-gradient(closest-side,#001a55 55%,#001a5500)}
#op h2{font:600 24px/1.4 var(--mi);letter-spacing:.06em;animation:oc .7s .05s var(--so) both}#op p{font-size:16px;letter-spacing:.1em;color:#cfd8f0;margin-top:6px;animation:oc .7s .15s var(--so) both}
#op b{display:block;font:600 min(148px,20vh)/.92 var(--ga);color:var(--gd);margin-top:min(30px,3.6vh);font-variant-numeric:tabular-nums;position:relative;animation:on .9s .1s var(--so) both}#op b i{position:absolute;left:100%;bottom:.55em;margin-left:8px;font:600 22px/1 var(--mi);color:#fff}#op b.t{font:600 40px/1.4 var(--mi);margin-top:44px;color:#fff}#op small{font:600 18px/1.4 var(--mi);letter-spacing:.1em;margin-top:14px;animation:oc .7s .25s var(--so) both}
#op.out{pointer-events:none}#op.out .tx{animation:oq .24s ease-in forwards}#op.out .sm{animation:ob .34s ease-out forwards}#op.out .l{animation:odl 1.2s .06s cubic-bezier(.5,0,.15,1) forwards}#op.out .r{animation:odr 1.2s .06s cubic-bezier(.5,0,.15,1) forwards}#op.out .dr::after{animation:none;opacity:1}
@keyframes og{to{opacity:1}}@keyframes os{from{opacity:0;transform:scaleY(0)}}@keyframes oc{from{opacity:0;transform:translateY(12px)}}@keyframes on{from{opacity:0;transform:scale(1.14)}}
@keyframes oq{to{opacity:0;transform:scale(1.05)}}@keyframes ob{to{opacity:0;transform:scaleX(26)}}@keyframes odl{to{transform:rotateY(-96deg)}}@keyframes odr{to{transform:rotateY(96deg)}}
#op .bg,#op .lit{position:absolute;inset:0}#op .bg{background:linear-gradient(#000d2c,#001a55 60%,#0a2a78)}#op.out .bg{animation:o0 .7s .2s ease-in-out forwards}@keyframes o0{to{opacity:0}}@keyframes o1{from{opacity:0}}
#op .c{position:absolute;left:50%;top:75%}#op.out :is(.c,.w,.h){animation-delay:0s}
/* 月 */#op .mo{width:150px;height:150px;margin:-75px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#fffdf0,#f6e7b4 62%,#e2c77a);box-shadow:0 0 60px 14px #ffe9b03d;overflow:hidden;animation:m1 1.5s var(--so) both}#op .mo i{position:absolute;border-radius:50%;background:radial-gradient(closest-side,#b8954a55,#b8954a00)}#op .mo u{position:absolute;inset:-4px;border-radius:50%;background:#04174c;animation:m2 1.35s .1s cubic-bezier(.45,0,.2,1) both}
@keyframes m1{from{transform:translateY(70px)}}@keyframes m2{to{transform:translate(-108%,-14%)}}#op.k1.out .mo{animation:m3 1s cubic-bezier(.6,0,.3,1) forwards}@keyframes m3{55%{opacity:1}to{transform:scale(11);opacity:0}}#op.k1.out .bg{animation-delay:.42s;animation-duration:.25s}
/* 火 */#op.k2 .bg{background:linear-gradient(#00091f,#0a1238 55%,#3a1420 88%,#5a1b18)}#op .em{position:absolute;bottom:-12px;border-radius:50%;background:#ffb02e;box-shadow:0 0 10px 3px #ff7a1a88;animation:f1 linear infinite}@keyframes f1{from{transform:translate(0,0) scale(1)}60%{opacity:1}to{transform:translate(var(--x),-62vh) scale(.2);opacity:0}}
#op.k2 .pn,#op.k3 .pn{position:absolute;inset:0;animation:none}#op.k2 .pn svg{position:absolute;left:0;top:calc(100% - 1px);width:100%;height:150px}#op.k2 .hb{animation:f2 1.1s ease-in-out infinite alternate;transform-origin:50% 100%;opacity:.8;position:absolute;left:-20%;right:-20%;bottom:0;height:34vh;background:radial-gradient(50% 100% at 50% 100%,#ff8a1f80,#e0431f40 50%,#e0431f00)}@keyframes f2{from{transform:scale(1,.86)}to{transform:scale(1.06,1.08)}}
#op.k2.out .pn{animation:f3 1.15s cubic-bezier(.55,0,.35,1) forwards}#op.k2.out .hb{animation:o0 .22s forwards}#op.k2.out .bg,#op.k3.out .bg{animation:none}@keyframes f3{to{transform:translateY(calc(-100% - 160px))}}
/* 水 */#op.k3 .bg{background:linear-gradient(#000f33,#00256b 68%,#0b4a9c 68.2%,#052a6a)}#op .dp{width:12px;height:18px;margin:-18px -6px;background:linear-gradient(#cfe6ff,#fff);border-radius:50% 50% 50% 50%/70% 70% 34% 34%;animation:w1 .5s .12s cubic-bezier(.6,0,.9,.5) both}@keyframes w1{from{transform:translateY(-15vh) scale(.7,1.2);opacity:0}30%{opacity:1}98%{opacity:1}to{opacity:0}}
#op .rg{width:320px;height:84px;margin:-42px -160px;border:2px solid #dcebff;border-radius:50%;animation:w2 1.5s calc(.6s + var(--i)*.2s) cubic-bezier(.15,.6,.4,1) both}@keyframes w2{from{transform:scale(.02);opacity:0}8%{opacity:1}to{transform:scale(1.25);opacity:0}}#op.k3 .pn svg{position:absolute;left:-60%;bottom:calc(100% - 1px);width:220%;height:34px}
#op.k3.out .p2{animation:w3 1.2s cubic-bezier(.5,0,.25,1) forwards}#op.k3.out .p1{animation:w3 1.2s .07s cubic-bezier(.5,0,.25,1) forwards}@keyframes w3{to{transform:translate(0,calc(100% + 80px))}}#op.k3.out :is(.rg,.dp){animation:o0 .15s forwards}
/* 木 */#op .lf{width:150px;height:138px;margin:-69px -75px;overflow:visible;animation:t1 1.4s var(--so) both}#op .lf path{fill:none;stroke:#ffd84a;stroke-width:.7;stroke-linecap:round;stroke-dasharray:1;animation:t2 .85s cubic-bezier(.5,0,.2,1) both}#op .lf .f{fill:#f1c400;stroke:none;animation:o1 .5s .55s ease-out both}#op .lf .v{stroke:#d39f00;stroke-width:.32;animation:t2 .5s .7s ease-out both}@keyframes t1{from{transform:translateY(-30px) rotate(-22deg)}}@keyframes t2{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
#op.k4.out .lf{animation:t3 .95s cubic-bezier(.6,0,.4,1) forwards}#op.k4.out .lf *{animation:none}@keyframes t3{50%{opacity:1}to{transform:translateY(-22vh) scale(9) rotate(24deg);opacity:0}}#op.k4.out .bg{animation-delay:.3s;animation-duration:.45s}
/* 土 */#op.k6 .bg{background:linear-gradient(#000d2c,#0b2a78 48%,#8a6a7a 72%,#ffcf86 86%)}#op .h{position:absolute;left:-4%;width:108%;height:34vh;bottom:-2vh;animation:g1 1.3s calc(var(--i)*.09s) var(--so) both}@keyframes g1{from{transform:translateY(60%)}}#op.k6.out .h{animation:g2 1s calc((3 - var(--i))*.09s) cubic-bezier(.6,0,.4,1) forwards}@keyframes g2{to{transform:translateY(125%)}}#op.k6.out .bg{animation-delay:.42s;animation-duration:.6s}
/* 日 */#op .hf{position:absolute;left:0;right:0;overflow:hidden}#op .up{top:0;height:75.1%;background:linear-gradient(#000d2c,#0b2f86 58%,#c98a5a 90%,#ffd98f)}#op .dn{top:75%;bottom:0;background:linear-gradient(#0d2f7c,#000f35)}#op .dn{border-top:1px solid #ffe9b0}#op .dn i{position:absolute;left:50%;height:2px;border-radius:2px;background:#ffdf9a;animation:s5 .9s calc(.35s + var(--i)*.06s) var(--so) both}@keyframes s5{from{transform:scaleX(0);opacity:0}}
#op .sn{position:absolute;left:50%;top:100%;width:170px;height:170px;margin:-85px;border-radius:50%;background:radial-gradient(#fff8dd 40%,#ffe08a);box-shadow:0 0 70px 26px #ffd98f80;animation:s1 1.35s cubic-bezier(.2,.7,.2,1) both}@keyframes s1{from{transform:translateY(110px)}}#op .ry{position:absolute;left:50%;top:100%;width:900px;height:900px;margin:-450px;background:radial-gradient(closest-side,#ffd98fa0,#ffb86b40 42%,#ffb86b00);animation:s2 1.5s ease-out both}@keyframes s2{from{opacity:0;transform:scale(.5)}}
#op.k0.out .up{animation:s3 1.1s cubic-bezier(.55,0,.2,1) forwards}#op.k0.out .dn{animation:s4 1.1s cubic-bezier(.55,0,.2,1) forwards}@keyframes s3{to{transform:translateY(-101%)}}@keyframes s4{to{transform:translateY(101%)}}
.hero::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 70%,#fff3cf,#ffe2a0aa 30%,#ffe2a000 75%);opacity:0;pointer-events:none}.in .hero::after{animation:ofs 1.25s .1s ease-out}@keyframes ofs{from{opacity:1}to{opacity:0}}
.in #av{animation:oa 1.9s cubic-bezier(.16,1,.3,1) both}@keyframes oa{from{transform:scale(1.34)}}.in :is(.hero .t,.pg,.go,.modes,nav){animation:ou .8s var(--d) cubic-bezier(.16,1,.3,1) both}.in .hero .t{--d:.5s}.in .pg{--d:.56s}.in .go{--d:.62s}.in .modes{--d:.68s}.in nav{--d:.74s}@keyframes ou{from{opacity:0;transform:translateY(26px)}}
#av{transform-origin:50% 70%}.fl{position:absolute;inset:0;pointer-events:none;overflow:hidden}.fl svg{position:absolute;top:24%;animation:ofl linear both}@keyframes ofl{0%{opacity:0;transform:translate(0,0) rotate(0)}12%{opacity:1}80%{opacity:1}to{opacity:0;transform:translate(var(--x),var(--y)) rotate(var(--r))}}
@media(prefers-reduced-motion:reduce){#op,.fl{display:none}.in *{animation:none!important}}
#rot{display:none}@media(orientation:landscape) and (max-height:480px) and (pointer:coarse){#rot{display:grid;place-items:center;position:fixed;inset:0;z-index:50;background:var(--nv);color:#fff;font:600 20px/1.5 var(--mi)}}
@media(max-height:700px){.ch button{min-height:52px;font-size:18px}.go{min-height:68px}.hero{min-height:170px}}
@media(max-height:600px){.word,.word.l{font-size:33px}.ch button{min-height:46px;font-size:16px}.ch{gap:6px}.rh h3 b{font-size:58px}#stage{padding-top:4px}.days b{font-size:46px}.hero{min-height:130px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
'''
IC={'home':'<path d="M4 11 12 4l8 7v9h-5v-6H9v6H4z"/>','map':'<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z"/>','list':'<path d="M5 4h12a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2zM9 9h6M9 13h6"/>','set':'<path d="M5 20v-7h3v7zM10.500 20V9h3v11zM16 20V4h3v16z"/>'}
BODY='''
<div id="app">
<div id="op" aria-hidden="true" style="background:#000d2c"></div>
<section class="view on" id="v-home">
<div class="hero"><svg id="av" preserveAspectRatio="xMidYMax slice" viewBox="0 0 390 420" role="img" aria-label="銀杏並木。覚えた割合だけ木が黄色くなる"></svg>
<div class="t"><div><h1>最高水準英単語</h1><button id="fac" aria-label="志望学部を変える">商学部</button></div><div class="days" id="days"></div></div></div>
<div class="pg"><div><span id="hk"></span><span id="hp"></span></div><div class="bar"><i id="hbar"></i></div></div>
<div class="dock"><div id="load" class="cnt">単語を読み込んでいます…</div><button class="go" id="goMain" hidden></button><div class="modes" id="modes"></div></div>
</section>
<section class="view" id="v-map"><header class="vh"><div><h2>ステージ</h2><p>1ステージ18語、大事な語から順</p></div><span id="mh"></span></header><div id="grid"></div></section>
<section class="view" id="v-list">
<div class="fil"><input id="q" type="search" placeholder="英語・日本語でさがす" aria-label="単語をさがす"><select id="f" aria-label="しぼりこみ"><option value="all">すべて</option><option value="weak">苦手</option><option value="new">未学習</option><option value="ok">覚えた</option></select><select id="so" aria-label="並べ替え"></select></div>
<p class="cnt" id="lc"></p><div id="list"></div>
</section>
<section class="view" id="v-set">
<header class="vh"><div><h2>記録</h2><p>覚えた語が増えるほど、ホームの銀杏が色づきます</p></div></header><div class="nums" id="nums"></div>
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
// 設定から、選んだ曜日の演出を見る
function replay(d){$('#op')?.remove();$('#app').classList.remove('in');go('home');const o=document.createElement('div');o.id='op';$('#app').prepend(o);T0=performance.now();opening(d,true);clearTimeout(OPT);OPT=setTimeout(openUp,1450)}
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
r("+o('voice',","+o('nt','正解のあと次へ進むまで',[[.5,'0.5秒'],[.8,'0.8秒'],[1.2,'1.2秒'],[2,'2秒']])+o('se','正解・不正解の音',[['a','きらめき'],['b','やわらか'],['c','レトロ'],[0,'なし']])+o('voice',")
r("const head=w=>`${posB(w)}<div","const head=(w,q)=>`${posB(w)}<div");r('<div class="ipa"><span','<div class="ipa">${q?posB(w):""}<span')
r('${head(w)}<p class="ask" id="ask">','${head(w,1)}<p class="ask" id="ask">');r('stage(`<div class="hdw">${head(w,1)}','stage(`<div class="hdw qz">${head(w,1)}');r("S={tl:3,","S={tl:3,nt:.8,")
r("ST[k]=Math.max(ST[k]||0,star);save();","save();")
r("[['閉じる','',closeStudy],...(c>=0?","[['今日はここまで','',closeStudy],...(c>=0?")
r("more?[`続けて復習（${more}）`,'pri',review]:['閉じる','pri',closeStudy]","...(more?[[`続けて復習（${more}）`,'pri',review]]:r.redo&&cur()>=0?[[`ステージ${cur()+1}へ`,'pri',()=>play(cur())]]:[['閉じる','pri',closeStudy]])")
r("[...(r.bad.length?[['苦手をカードで','',","[...(r.redo&&!r.bad.length?[['今日はここまで','',closeStudy]]:[]),...(r.bad.length?[['苦手をカードで','',")
r("""if(t.id==='sheet')closeSheet();else if(t.closest('#cd'))flip();return}""","""if(t.id==='sheet'){if(!$('#fgo')||FE)closeSheet()}else if(t.closest('#cd')){if(Date.now()-SW>400)flip()}else if(ph==='a'&&t.closest('#stage')&&($('#acts .pri')||$('.ch .ok')))next();return}""")
r("else if(b.id==='goRev')review();else if(b.id==='goStage')play(cur());","else if(d.dy)replay(+d.dy);else if(d.fc){const f=+d.fc;FP=FP.includes(f)?FP.filter(x=>x!==f):[...FP,f];facDraw()}else if(b.id==='fgo')facSave();else if(b.id==='fac'||b.id==='fac2'){if(W.length)facSheet()}\n  else if(b.id==='goMain')due().length?review():play(cur());")
r("ST[k]?`クリア済み。最初のテストの最高は${ST[k]-1}語正解`:CH[chapOf(k)][1]","(cleared(k)?'クリア済み・':'')+CH[chapOf(k)]+'語'")
r("${ST[k]?'もう一度':'はじめる'}","${cleared(k)?'もう一度':'はじめる'}")
r("$('#q').addEventListener","""// カードは左右スワイプでも答えられる（右=覚えた 左=まだ）
let SX=0,SY=0,SW=0;$('#stage').addEventListener('touchstart',e=>{SX=e.changedTouches[0].clientX;SY=e.changedTouches[0].clientY},{passive:true});
$('#stage').addEventListener('touchend',e=>{const x=e.changedTouches[0].clientX-SX,y=e.changedTouches[0].clientY-SY;if(Math.abs(x)<70||Math.abs(y)>50)return;SW=Date.now();if(ph==='cb')cans(x>0);else if(ph==='c')flip()},{passive:true});
$('#q').addEventListener""")
r("e.detail.setRows('#list',W.map(","e.detail.setRows('#list',L.map(")
r("W.forEach(w=>BY[w.id]=w);go('home');connect()","W.forEach(w=>BY[w.id]=w);setFac();go('home');if(!S.fac)facSheet(true);connect()")
r("<p class=\"tip\">タップで意味を見る</p>","<p class=\"tip\">タップで意味。右へ払うと「覚えた」、左で「まだ」</p>")
r("`入試まで<b>${l}</b>日`","`入試まで<br><b>${l}</b> 日`")
# ---- 正解音: 音源ファイルは使わず、その場でシンセサイザーの波形を合成する
r("async function say(","""// [波形, 音の高さ(Hz)の並び, 間隔(秒), 余韻(秒), 音量, フィルター(開始Hz, 終わりHz)]
const TONE={a:['sawtooth',[659.26,987.77,1318.51],.055,.34,.25,[7000,900]],b:['triangle',[392,587.33,783.99],.07,.42,.24,[3200,900]],c:['square',[783.99,1046.5,1567.98],.05,.2,.22,[9000,3500]],
  // 不正解は低い2音で下がる。1文字目が同じ組どうしで対になる
  ax:['sawtooth',[311.13,233.08],.11,.3,.3,[2400,500]],bx:['triangle',[329.63,246.94],.12,.36,.3,[1800,600]],cx:['square',[261.63,196],.09,.2,.24,[3000,1200]]};
function synth(c,k,t){const [ty,fs,gap,dec,vol,[f0,f1]]=TONE[k],out=c.createGain(),lp=c.createBiquadFilter(),end=t+gap*(fs.length-1)+dec;
  lp.type='lowpass';lp.Q.value=k==='a'?4:1;lp.frequency.setValueAtTime(f0,t);lp.frequency.exponentialRampToValueAtTime(f1,end);lp.connect(out);out.connect(c.destination);
  k=k[0];const d=c.createDelay(.3),g=c.createGain();d.delayTime.value=.11;g.gain.value=k==='c'?.12:.24;out.connect(d);d.connect(g);g.connect(c.destination);   // 軽いこだま
  fs.forEach((f,i)=>{const s=t+i*gap,e=c.createGain();e.gain.setValueAtTime(.0001,s);e.gain.exponentialRampToValueAtTime(vol,s+.008);e.gain.exponentialRampToValueAtTime(.0001,s+dec);e.connect(lp);
    for(const det of k==='c'?[0]:[-7,7]){const o=c.createOscillator();o.type=ty;o.frequency.value=f;o.detune.value=det;o.connect(e);o.start(s);o.stop(s+dec+.02)}})}
const ding=(ok=true,wait=0)=>{if(!S.se)return;const c=ac();if(c)try{synth(c,S.se+(ok?'':'x'),c.currentTime+.005+wait)}catch(e){}};
async function say(""")
r("S={tl:3,","S={tl:3,se:'a',")
r("showMemo(w)\n","showMemo(w);ding(ok);\n")
r("ph='a';mark(w,ok,0);","ph='a';mark(w,ok,0);ding(ok);")
r("else if(d.o){S[d.o]=JSON.parse(d.val);saveLocal();sets()}","else if(d.o){S[d.o]=JSON.parse(d.val);saveLocal();sets();if(d.o==='se'){ding();ding(false,.7)}}")
# ---- 銀杏の葉(全画面で使う印)と、夕暮れの並木
i=js.index("// 銀杏並木。");j=js.index("function home()")
js=js[:i]+"""const leaf=(c='',st='',p)=>`<svg class="leaf ${c}" style="${st}" viewBox="0 0 48 44" aria-hidden="true">${p?`<defs><linearGradient id="${p[0]}" x1="0" y1="1" x2="0" y2="0"><stop offset="${p[1]}" stop-color="#f1c400"/><stop offset="${p[1]}" stop-color="transparent"/></linearGradient></defs>`:''}<path d="M24 32C17 30 7 28 1.500 17C4 8 13 2.500 22 3Q23 5 24 9Q25 5 26 3C35 2.500 44 8 46.500 17C41 28 31 30 24 32z"/>${p?`<path style="fill:url(#${p[0]});stroke:none" d="M24 32C17 30 7 28 1.500 17C4 8 13 2.500 22 3Q23 5 24 9Q25 5 26 3C35 2.500 44 8 46.500 17C41 28 31 30 24 32z"/>`:''}<path d="M24 31Q24 38 28 42"/></svg>`;
// 銀杏並木。夕日へ向かう道に10本ずつ並び、覚えた割合だけ手前から黄色くなる。遠い木ほど空の色に近づける
const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.substr(i,2),16)*(1-t)+parseInt(b.substr(i,2),16)*t).toString(16).padStart(2,'0')).join('');
function avenue(q){const T=[],H=296;for(let i=0;i<10;i++){const z=1/(1+(9-i)*.5);for(const s of[-1,1])T.push([195+s*186*z,H+104*z,z,s])}
  const lit=Math.round(q*T.length+(q>0?.49:0)),on=new Set([...T.keys()].reverse().slice(0,lit));
  let Q=11;const rq=()=>(Q=Q*16807%2147483647)/2147483647;
  // 円錐形の葉むら: 高さtでの幅に沿って小さな葉のかたまりを重ね、夕日側ほど明るくする
  const tree=([x,y,z,s],i)=>{const g=on.has(i),far=Math.max(0,.62-z*1.1),C=(g?['#bd8100','#dfa600','#f1c400','#ffe071']:['#04174c','#0b2568','#163781','#2f54a8']).map(k=>mix(k,g?'#f3c65a':'#7f93cc',far)),w=78*z,h=262*z,by=y-h*.13,n=.5+z*2.4;
    const wd=t=>w*Math.min(1,(1-t)*1.25+.06)*(t<.12?.7+t*2.5:1);
    const lay=(k,sz,f,dx,lo)=>{let d='';for(let m=0;m<k*n;m++){const t=lo+(1-lo)*rq()**1.15,a=(rq()*2-1),q=wd(t),R=sz*w*(.75+.5*rq())*(1-t*.45)/(n**.5),X=x+a*q*.86+dx*q,Y=by-t*h*.9;d+=`M${(X-R).toFixed(1)} ${Y.toFixed(1)}a${R.toFixed(1)} ${(R*.8).toFixed(1)} 0 1 0 ${(2*R).toFixed(1)} 0a${R.toFixed(1)} ${(R*.8).toFixed(1)} 0 1 0 ${(-2*R).toFixed(1)} 0`}return `<path d="${d}" fill="${f}"/>`};
    const pt=[...Array(9)].map((_,k)=>k/8),env=`<path d="M${pt.map(t=>`${(x-wd(t)*.92).toFixed(1)} ${(by-t*h*.93).toFixed(1)}`).concat(pt.reverse().map(t=>`${(x+wd(t)*.92).toFixed(1)} ${(by-t*h*.93).toFixed(1)}`)).join('L')}z" fill="${C[0]}"/>`;
    return `<path d="M${x-4*z} ${y}L${x-3*z} ${y-h*.4}h${6*z}L${x+5*z} ${y}z" fill="${mix('#000b2e','#5a6fae',far)}"/>`+env+lay(46,.2,C[0],0,0)+lay(44,.17,C[1],-s*.08,.02)+lay(34,.12,C[2],-s*.24,.05)+lay(26,.065,C[3],-s*.4,.08)};
  const sh=([x,y,z,s])=>`<path d="M${x-5*z} ${y}h${10*z}L${x+s*70*z+34*z} ${y+90*z}H${x+s*70*z-44*z}z" fill="#04164a" opacity=".34"/>`;
  let R=7;const rnd=()=>(R=R*16807%2147483647)/2147483647,fall=[...Array(Math.round(q*90))].map(()=>{const t=rnd()**.6,y=H+8+t*118,z=.15+t*.85,x=195+(rnd()*2-1)*200*z*1.1;return `<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="${(4.6*z).toFixed(1)}" ry="${(1.8*z).toFixed(1)}" fill="${rnd()<.5?'#f1c400':'#ffdd66'}"/>`}).join('');
  $('#av').innerHTML=`<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#001e62"/><stop offset=".45" stop-color="#0d3288"/><stop offset=".78" stop-color="#5a7ccb"/><stop offset="1" stop-color="#ffe2a0"/></linearGradient><radialGradient id="su"><stop offset="0" stop-color="#fff6d8"/><stop offset=".25" stop-color="#ffe6a6" stop-opacity=".8"/><stop offset=".6" stop-color="#ffdb8a" stop-opacity=".25"/><stop offset="1" stop-color="#ffdb8a" stop-opacity="0"/></radialGradient><linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6d83bf"/><stop offset=".4" stop-color="#17367f"/><stop offset="1" stop-color="#061c57"/></linearGradient><linearGradient id="pa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0c4"/><stop offset=".35" stop-color="#c9d3ec"/><stop offset="1" stop-color="#8fa3d3"/></linearGradient></defs><path d="M0 0h390v${H}H0z" fill="url(#sk)"/><circle cx="195" cy="${H-14}" r="165" fill="url(#su)"/><path d="M0 ${H}h390v128H0z" fill="url(#gr)"/><path d="M176 ${H}v-17h7v-8l12-9 12 9v8h7v17h-13v-9a6 6 0 0 0-12 0v9z" fill="#2b4590"/><path d="M188 ${H}h14L322 420H68z" fill="url(#pa)"/><path d="M193.500 ${H}h3L221 420h-52z" fill="#fff" opacity=".28"/>`+T.map(sh).join('')+fall+T.map(tree).join('')}
"""+js[j:]
r("`${CH[chapOf(c)]}語・${sids(c).length}語・約4分`" if "`${CH[chapOf(c)]}語・" in js else "<small>${CH[chapOf(c)]}語・${sids(c).length}語・約4分</small>","<small>${(x=>x<sids(c).length?`あと${x}語でクリア`:`${CH[chapOf(c)]}語・${x}語`)(sids(c).filter(id=>!(P[id]&&P[id].c>0)).length)}・約4分</small>")
r("function map(){const c=cur(),n=nst();","function map(){const c=cur(),n=nst();$('#mh').innerHTML=`<b>${[...Array(n).keys()].filter(cleared).length}</b> / ${n}`;")
r('<i style="height:${q*100}%"></i><span>',"${leaf(d?'g':k===c?'r':'','',!d&&k!==c&&q>0?['p'+k,q]:0)}<span>")
r('<div class="tb"><i></i></div><div class="ch${S.hide','<div class="low"><div class="tb"><i></i></div><div class="ch${S.hide')
r("</button>`).join('')}</div>`);\n  setActs([['わからない'","</button>`).join('')}</div></div>`);\n  setActs([['わからない'")
r("いちばん近い意味の語は？':''}","いちばん近い意味の語は？':leaf()}")
r("const stage=h=>{","const stage=h=>{$('#study').classList.toggle('rs',h.startsWith('<div class=\"res\"'));")
r("function screen(h,b){ph='res';prog('結果',1,0);stage(`<div class=\"res\">${h}</div>`)","""function screen(h,b){ph='res';prog('結果',1,0);const i=h.indexOf('<div class="lg"'),t=i<0?h:h.slice(0,i);
  stage(`<div class="res"><div class="rh">${i<0?'':`<div class="rl">${LG.map((ok,i)=>leaf(ok?'g':'','--i:'+i)).join('')}</div>`}${t}</div>${i<0?'':h.slice(i)}</div>`)""")
r("const logH=log=>{const m=new Map();log.forEach(([id,ok])=>m.set(id,(m.get(id)??true)&&ok));","let LG=[];const logH=log=>{const m=new Map();log.forEach(([id,ok])=>m.set(id,(m.get(id)??true)&&ok));LG=[...m.values()].sort((a,b)=>b-a);")
r("<h3>わかった語 ${ids.length-r.bad.length} / ${ids.length}</h3>","<h3>わかった語<b>${ids.length-r.bad.length}<small> / ${ids.length}</small></b></h3>")
r("<h3>${ok} / ${n} 正解</h3>","<h3>正解<b>${ok}<small> / ${n}</small></b></h3>")
r("<h3>あと${r.bad.length}語</h3>","<h3>クリアまで<b>${r.bad.length}<small> 語</small></b></h3>")
r("$('#q').addEventListener","document.addEventListener('touchstart',()=>{},{passive:true});   // iOSで:active(押した反応)を効かせる\n$('#q').addEventListener")
# ---- 起動の演出
r("function setFac()","""let OPT=0,T0=performance.now();
const LFP='M28 42Q24 38 24 32C17 30 7 28 1.500 17C4 8 13 2.500 22 3Q23 5 24 9Q25 5 26 3C35 2.500 44 8 46.500 17C41 28 31 30 24 32';
const WV=c=>`<svg viewBox="0 0 440 40" preserveAspectRatio="none"><path d="M0 40V22${[0,1,2,3].map(i=>`q27.500 -30 55 0t55 0`).join('')}V40z" fill="${c}"/><path d="M0 22${[0,1,2,3].map(i=>`q27.500 -30 55 0t55 0`).join('')}" fill="none" stroke="#bcd9ff" stroke-width="1.500" vector-effect="non-scaling-stroke"/></svg>`;
// 0日 1月 2火 3水 4木 5金 6土
const SCENE=[()=>'<div class="hf up"><div class="ry"></div><div class="sn"></div></div><div class="hf dn">'+[128,96,140,84,108,60,76,40,50,26].map((w,i)=>`<i style="--i:${i};width:${w}px;margin-left:${-w/2+(i%3-1)*7}px;top:${6+i*9+i*i}px;opacity:${1-i*.08}"></i>`).join('')+'</div>',
()=>`<div class="bg">${[...Array(26)].map((_,i)=>`<i style="position:absolute;left:${(Math.sin(i*12.9)*4375%1+1)%1*100}%;top:${(Math.sin(i*78.2+1)*4375%1+1)%1*100}%;width:${1+i%3}px;height:${1+i%3}px;border-radius:50%;background:#fff;opacity:${.25+i%4*.15}"></i>`).join('')}</div><div class="c mo"><i style="left:6%;top:10%;width:88px;height:74px"></i><i style="left:38%;top:16%;width:70px;height:46px"></i><i style="left:62%;top:36%;width:44px;height:56px"></i><i style="left:20%;top:44%;width:52px;height:30px"></i><u></u></div>`,
()=>`<div class="pn"><div class="bg"></div><svg viewBox="0 0 390 150" preserveAspectRatio="none">${(()=>{let e='';for(let i=0;i<=65;i++)e+=`L${i*6} ${(26+13*Math.sin(i*.31)+7*Math.sin(i*.83+1)+4*Math.sin(i*2.3)).toFixed(1)}`;return `<path fill="url(#fg)" d="M0 0${e.replace(/ ([\\d.]+)/g,(m,y)=>' '+(+y+85))}V0z"/><path fill="#5a1b18" d="M0 0${e}V0z"/><path fill="none" stroke="#ff7a1a" stroke-width="7" opacity=".55" d="M${e.slice(1)}"/><path fill="none" stroke="#fff0c0" stroke-width="2" d="M${e.slice(1)}"/>`})()}<defs><linearGradient id="fg" x2="0" y2="1"><stop offset=".2" stop-color="#ffb347"/><stop offset=".42" stop-color="#f0621f" stop-opacity=".5"/><stop offset=".7" stop-color="#e0431f" stop-opacity="0"/></linearGradient></defs></svg><div class="hb"></div>${[...Array(20)].map((_,i)=>`<i class="em" style="left:${(i*53+7)%100}%;width:${3+i%4}px;height:${3+i%4}px;--x:${(i*47%90)-45}px;animation-duration:${1.3+i%5*.32}s;animation-delay:-${i*.27%2}s"></i>`).join('')}</div>`,
()=>`<div class="pn p1" style="background:#0b4a9c">${WV('#0b4a9c')}</div><div class="pn p2">${WV('#000f33')}<div class="bg"></div>${[0,1,2,3].map(i=>`<div class="c rg" style="--i:${i}"></div>`).join('')}<div class="c dp"></div></div>`,
()=>`<div class="bg"></div><svg class="c lf" viewBox="0 0 48 44"><path class="f" d="${LFP}z"/><path pathLength="1" d="${LFP}"/>${[[5,16],[10,10],[16,6.5],[21,6],[27,6],[32,6.5],[38,10],[43,16]].map(([x,y])=>`<path class="v" pathLength="1" d="M24 31Q${(24+x)/2} ${(31+y)/2+3} ${x} ${y}"/>`).join('')}</svg>`,
()=>'<div class="dr l"></div><div class="dr r"></div><div class="sm"></div>',
()=>`<div class="bg"></div>${[['#5d5a8c','M0 100V44Q60 8 130 34T260 22T400 40V100z'],['#33458a','M0 100V56Q80 24 170 50T330 36T400 52V100z'],['#152f78','M0 100V70Q90 44 200 66T400 58V100z'],['#04174c','M0 100V84Q120 64 230 80T400 76V100z']].map(([c,d],i)=>`<svg class="h" style="--i:${i}" viewBox="0 0 400 100" preserveAspectRatio="none"><path fill="${c}" d="${d}"/></svg>`).join('')}`];
// 門の前の文字。受験する学部・試験日・残り日数。数字は大きい方から数え下ろして、残り日数で止める
function opening(day=new Date().getDay(),force){const o=$('#op');if(!force&&(!S.op||matchMedia('(prefers-reduced-motion:reduce)').matches)){o.remove();return}
  o.className='k'+day;o.innerHTML=SCENE[day]()+'<div class="tx" id="opt"></div>';
  const l=S.fac&&S.fac.length?left():-1,f=l>=0&&facs1().find(f=>Math.round((new Date(2027,1,FD[f])-pd(today()))/864e5)===l);o.onclick=()=>openUp(true);
  if(l<0){$('#opt').innerHTML='<b class="t">最高水準英単語</b><small>慶應合格のための単語帳</small>';return}
  $('#opt').innerHTML=`<h2>慶應義塾大学 ${FN[f]}</h2><p>2027年2月${FD[f]}日の入試${l?'まで':'当日'}</p><b><span>${l}</span><i>日</i></b>`;
  const b=$('#opt b span'),n=Math.min(45,Math.max(8,l)),t0=T0+120;const st=()=>{if(!b.isConnected)return;const q=Math.min(1,Math.max(0,(performance.now()-t0)/850));b.textContent=l+Math.round(n*(1-q)**3);if(q<1)requestAnimationFrame(st)};st()}
function openUp(now){const o=$('#op');if(!o||o.classList.contains('out')||(!L.length&&!now))return;clearTimeout(OPT);if(now&&!L.length){o.remove();return}
  o.classList.add('out');const a=$('#app');a.classList.add('in');
  const f=document.createElement('div');f.className='fl';f.innerHTML=[...Array(9)].map((_,i)=>{const s=12+Math.random()*13;return leaf('g',`left:${5+i*10+Math.random()*6}%;width:${s}px;height:${s*.92}px;--x:${(Math.random()*90-45)|0}px;--y:${(260+Math.random()*170)|0}px;--r:${(Math.random()*560-280)|0}deg;animation-duration:${(2.2+Math.random()*1.5).toFixed(2)}s;animation-delay:${(.25+Math.random()*.7).toFixed(2)}s`)}).join('');$('.hero').append(f);
  setTimeout(()=>o.remove(),1300);setTimeout(()=>a.classList.remove('in'),2400);setTimeout(()=>f.remove(),4800)}
function setFac()""")
r("setFac();go('home');if(!S.fac)facSheet(true);","setFac();go('home');if(!S.fac)facSheet(true);if($('#op')){clearTimeout(OPT);OPT=setTimeout(openUp,Math.max(0,1450-performance.now()+T0))}")
r("loadLocal();\nfetch","loadLocal();opening();\nfetch")
r("+o('voice',",'''+o('op','起動の演出（曜日で変わる）',[[1,'あり'],[0,'なし']])+`<div class="opt"><span>演出を見る</span><div class="chips dy">${[1,2,3,4,5,6,0].map(d=>`<button data-dy="${d}">${'日月火水木金土'[d]}</button>`).join('')}</div></div>`+o('voice',''')
r("S={tl:3,","S={tl:3,op:1,")
head=s[:s.index('<style>')]
head=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="claude:search" content="慶應義塾大学を受ける人のための英単語アプリ。志望学部を選ぶと、その学部の過去問に出た難しい語を大事な順に並べた単語帳になる。スマホの縦画面専用で、復習とステージを1つのボタンから始め、4択・言い換え・つづり・カードで覚える。紺と黄と赤、覚えるほど色づく銀杏並木の画面。難単語アプリ、学部別単語帳、フラッシュカード。">',head)
head=re.sub(r'<link[^>]*fonts\.g[^>]*>\n?','',head)   # フォントは外から取らず、下で中に埋め込む
import base64
b64=lambda n:base64.b64encode(open(f'fonts/{n}.woff2','rb').read()).decode()
CSS=''.join(f'@font-face{{font-family:{f};font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{b64(n)}) format("woff2")}}\n' for f,w,n in [('SSerifD',600,'ss-d'),('SSerif',400,'ss-r'),('SSerif',600,'ss-b'),('ZenM',600,'zen')])+CSS
open('index.html','w',encoding='utf8').write(head+'<style>'+CSS+'</style>\n</head>\n<body>'+BODY+'<script>\n'+js+'</script>\n</body>\n</html>\n')
