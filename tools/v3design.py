# 道のりマップ(エリア・ステージ)、オリジナル紋章、福澤諭吉のことば
import re
h=open('index.html').read()
if 'function roadPath' in h: raise SystemExit('already')
emb=open('emblem.svg').read()
def rep(a,b):
    global h
    assert h.count(a)==1,(a[:60],h.count(a)); h=h.replace(a,b)
# hero: 図書館旧館 → 紋章。図書館はゴールへ
m=re.search(r'<svg class="lib".*?</svg>',h,re.S); lib=m.group(0)
h=h.replace(lib,emb,1)
LIB=lib.replace('class="lib"','class="libg"').replace('`','')
# 今日のことば
rep('<div class="wrap">\n<div class="sec"><h2 class="h2">今日の学習</h2>','<div class="wrap">\n<figure class="quote" id="quote"></figure>\n<div class="sec"><h2 class="h2">今日の学習</h2>')
# エリア見出しにことば
rep('<p id="aInfo"></p>','<p id="aInfo"></p><p class="aq" id="aQuote"></p>')
rep('<div class="wrap"><div class="grid" id="tower"></div></div>','<div class="wrap"><div class="spath" id="tower"></div></div>')
rep('<p class="cnt">商学部の1・2年生は日吉キャンパス、3・4年生は三田キャンパスで学びます。日吉の協生館から出発して、三田演説館がゴールです。</p>',
    '<p class="cnt">商学部の1・2年生は日吉、3・4年生は三田で学びます。日吉の協生館から歩き出して、三田演説館がゴール。黄色い道が、ここまで来た道のりです。</p>')
css='''
.emb{width:118px;height:118px;display:block;filter:drop-shadow(0 6px 14px rgba(0,0,0,.35))}
.hero .wrap:not(.wr2){grid-template-columns:minmax(0,1fr) 118px!important;align-items:center!important}
.quote{margin:16px 0 0;padding:14px 16px 12px 18px;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--ky);border-radius:14px}
.quote blockquote{margin:0;font:700 17px/1.6 "Shippori Mincho B1",serif}
.quote figcaption{margin-top:6px;font-size:12px;color:var(--sub)}
.quote small{display:block;font:700 11px/1 Inter,sans-serif;letter-spacing:.14em;color:var(--kr);margin-bottom:6px}
.aq{margin:10px 0 0!important;padding-top:10px;border-top:1px solid rgba(255,255,255,.18);font:600 14px/1.6 "Shippori Mincho B1",serif!important;opacity:.95!important}
.aq small{display:block;font:400 11px "Zen Kaku Gothic New",sans-serif;opacity:.7;margin-top:2px}
#areas{position:relative;margin:8px 0 30px}
.road{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}
.road .base{fill:none;stroke:var(--line);stroke-width:14;stroke-linecap:round}
.road .dash{fill:none;stroke:var(--card);stroke-width:2;stroke-dasharray:2 10;stroke-linecap:round}
.road .prog{fill:none;stroke:var(--ky);stroke-width:14;stroke-linecap:round}
.rband{position:absolute;left:0;right:0;text-align:center;z-index:2}
.rband div{display:inline-block;background:var(--kb);color:#fff;border-radius:12px;padding:8px 16px;box-shadow:0 4px 14px rgba(0,30,98,.25);border-bottom:3px solid var(--ky)}
.rband b{display:block;font:800 17px/1.2 "Shippori Mincho B1",serif}.rband small{font-size:11px;opacity:.85}
.rn{position:absolute;transform:translate(-50%,-50%);z-index:3;width:58px;height:58px;min-height:58px;border-radius:50%;padding:0;display:grid;place-items:center;background:var(--card);border:3px solid var(--N);font:700 22px/1 "EB Garamond",serif;color:var(--sub);box-shadow:0 3px 8px rgba(0,0,0,.12)}
.rn.part{border-color:var(--kb);color:var(--kb)}
.rn.done{background:var(--kb);border-color:var(--ky);color:var(--ky)}
.rn.here{background:var(--ky);border-color:var(--kb);color:var(--kb);animation:pulse 1.6s ease-in-out infinite}
.rn.here::before{content:'いまここ';position:absolute;top:-24px;left:50%;transform:translateX(-50%);background:var(--kr);color:#fff;font:800 11px/1 'Zen Kaku Gothic New',sans-serif;padding:4px 7px;border-radius:7px;white-space:nowrap}
.rn svg{width:18px;height:18px;opacity:.55}
.rl{position:absolute;transform:translateY(-50%);z-index:3;max-width:44%;text-align:left;background:color-mix(in srgb,var(--bg) 85%,transparent);border-radius:10px;padding:4px 8px}
.rl.r{text-align:right}
.rl b{display:block;font:800 15px/1.3 "Shippori Mincho B1",serif}
.rl span{display:block;font-size:11.5px;color:var(--sub);line-height:1.4}
.rl i{display:block;height:4px;border-radius:2px;background:var(--line);margin-top:4px;overflow:hidden}.rl i em{display:block;height:100%;background:var(--ky)}
.rgoal{position:absolute;left:0;right:0;text-align:center;z-index:2}
.libg{width:150px;height:auto;display:block;margin:0 auto}
.rgoal b{display:block;font:800 20px/1.3 "Shippori Mincho B1",serif;margin-top:6px}.rgoal small{font-size:12px;color:var(--sub)}
.spath{position:relative;margin:18px 0 40px}
.spath .stg{position:absolute;transform:translate(-50%,-50%);margin:0;z-index:2;border-radius:50%;width:62px;height:62px;min-height:62px}
.spath .stg i{bottom:-18px}
.spath .stg.done{border-color:var(--ky)}
.sflag{position:absolute;left:0;right:0;text-align:center;font:700 12px 'Zen Kaku Gothic New',sans-serif;color:var(--sub)}
.sflag b{display:block;font:800 16px "Shippori Mincho B1",serif;color:var(--ink)}
'''
rep('</style>\n</body>',css+'</style>\n</body>')
js=r'''
const QUOTES=[
 ['天は人の上に人を造らず人の下に人を造らずと言えり。','福澤諭吉『学問のすゝめ』初編'],
 ['賢人と愚人との別は、学ぶと学ばざるとに由って出来るものなり。','福澤諭吉『学問のすゝめ』初編'],
 ['一身独立して一国独立す。','福澤諭吉『学問のすゝめ』三編'],
 ['信の世界に偽詐多く、疑の世界に真理多し。','福澤諭吉『学問のすゝめ』十五編'],
 ['独立自尊','福澤諭吉が晩年に掲げた言葉'],
 ['進まざる者は必ず退き、退かざる者は必ず進む。','福澤諭吉'],
 ['学問の要は活用に在るのみ。','福澤諭吉'],
 ['自由在不自由中','福澤諭吉'],
];
function renderQuote(){const d=Math.floor(Date.now()/864e5),q=QUOTES[d%QUOTES.length];const el=$('#quote');if(el)el.innerHTML=`<small>TODAY'S WORDS</small><blockquote>${esc(q[0])}</blockquote><figcaption>${esc(q[1])}</figcaption>`}
function roadPath(pts){if(!pts.length)return'';let d=`M${pts[0][0]},${pts[0][1]}`;for(let i=0;i<pts.length-1;i++){const p0=pts[i-1]||pts[i],p1=pts[i],p2=pts[i+1],p3=pts[i+2]||p2;d+=` C${p1[0]+(p2[0]-p0[0])/6},${p1[1]+(p2[1]-p0[1])/6} ${p2[0]-(p3[0]-p1[0])/6},${p2[1]-(p3[1]-p1[1])/6} ${p2[0]},${p2[1]}`}return d}
const LIBG=`__LIB__`;
function renderAreas(){
  const cur=curStage(),box=$('#areas'),Wd=Math.max(300,Math.min(box.clientWidth||360,760));
  let y=10,html='',pts=[],prog=0;
  const band=(t,s)=>{html+=`<div class="rband" style="top:${y}px"><div><b>${t}</b><small>${s}</small></div></div>`;pts.push([Wd/2,y+30]);y+=96};
  band('日吉キャンパス','1・2年生 ここから出発');
  for(let f=0;f<FLOORS;f++){
    if(f===MITA)band('三田キャンパスへ','3・4年生 日吉から三田へ移ります');
    const ks=floorStages(f);if(!ks.length)continue;
    const c=ks.filter(k=>ST.stages[k]).length,here=ks.includes(cur),all=c===ks.length;
    const x=Wd/2+Math.sin(f*1.05+.6)*Wd*.27,cy=y+40;pts.push([x,cy]);if(c||here)prog=pts.length;
    const right=x<Wd/2;const lp=right?`left:${x+40}px`:`right:${Wd-x+40}px`;
    html+=`<button class="rn${here?' here':all?' done':c?' part':''}" data-area="${f}" style="left:${x}px;top:${cy}px" aria-label="${esc(an(f))}">${all?'✓':(!c&&!here&&ks[0]>cur)?LOCK:f+1}</button>`;
    html+=`<div class="rl${right?'':' r'}" style="${lp};top:${cy}px"><b>${esc(an(f))}</b><span>ステージ${ks[0]+1}〜${ks[ks.length-1]+1}・${c}/${ks.length}</span><i><em style="width:${c/ks.length*100}%"></em></i></div>`;
    y+=112;
  }
  pts.push([Wd/2,y+20]);
  html+=`<div class="rgoal" style="top:${y+10}px">${LIBG}<b>ゴール：三田演説館</b><small>全${NST}ステージ・${W.length}語</small></div>`;y+=230;
  const done=cur>=NST;const pp=pts.slice(0,done?pts.length:Math.max(1,prog));
  box.style.height=y+'px';
  box.innerHTML=`<svg class="road" width="${Wd}" height="${y}" viewBox="0 0 ${Wd} ${y}"><path class="base" d="${roadPath(pts)}"/><path class="prog" d="${roadPath(pp)}"/><path class="dash" d="${roadPath(pts)}"/></svg>`+html;
}
'''.replace('__LIB__',LIB)
# 置き換え: 既存 renderAreas
s=h.index('function renderAreas(){'); e=h.index('function renderArea(f){')
h=h[:s]+js.strip()+'\n'+h[e:]
# renderArea のタワー → 道
old=re.search(r"  \$\('#tower'\)\.innerHTML=ks\.map\(k=>\{.*?\}\)\.join\(''\);\n",h,re.S).group(0)
new=r'''  {const box=$('#tower'),Wd=Math.max(300,Math.min(box.clientWidth||360,760));let html='',pts=[],prog=0,y=50;
   html+=`<div class="sflag" style="top:0">START</div>`;
   ks.forEach((k,i)=>{const s=ST.stages[k]||0, st2=s?'done':k===cur?'now':ST.stages[k-1]?'open':'lock';const sk=s===1&&ST.skip[k];
     const x=Wd/2+Math.sin(i*.85)*Wd*.26,cy=y+40;pts.push([x,cy]);if(s||k===cur)prog=pts.length;
     html+=`<button class="stg ${st2}${sk?' skip':''}" data-st="${k}" style="left:${x}px;top:${cy}px" aria-label="ステージ${k+1}${sk?' 飛び級':s?` 星${s}`:st2==='lock'?' 未開放':''}">${st2==='lock'?LOCK:k+1}${s?`<i>${sk?'飛び級':starTxt(s)}</i>`:''}</button>`;y+=92});
   const nx=f+1<FLOORS?an(f+1):'';y+=40;html+=`<div class="sflag" style="top:${y}px">${nx?`次のエリア<b>${esc(nx)}</b>`:'<b>ゴール</b>'}</div>`;pts.push([Wd/2,y]);y+=60;
   box.style.height=y+'px';
   box.innerHTML=`<svg class="road" width="${Wd}" height="${y}" viewBox="0 0 ${Wd} ${y}"><path class="base" d="${roadPath(pts)}"/><path class="prog" d="${roadPath(pts.slice(0,Math.max(1,prog)))}"/><path class="dash" d="${roadPath(pts)}"/></svg>`+html;}
  {const q=QUOTES[f%QUOTES.length];$('#aQuote').innerHTML=`「${esc(q[0])}」<small>${esc(q[1])}</small>`}
'''
h=h.replace(old,new,1)
# ホーム描画時にことば
rep("function go(v){","function go(v){renderQuote();")
rep('function render(){','function render(){renderQuote();')
rep("if(v==='areas')renderAreas();","if(v==='areas'){renderAreas();setTimeout(()=>{const n=$('.rn.here');if(n)n.scrollIntoView({block:'center'})},50)}")
open('index.html','w').write(h);print('ok')
