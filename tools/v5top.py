# トップを「網羅率」「入試まであと何日」中心に。過去問分析ページを追加
import re
h=open('index.html').read()
if 'id="v-ana"' in h: raise SystemExit('already')
def rep(a,b):
    global h
    assert h.count(a)==1,(a[:70],h.count(a)); h=h.replace(a,b)
emb=re.search(r'<svg class="emb".*?</svg>',h,re.S).group(0)
s=h.index('<div class="hero"><div class="wrap">'); e=h.index('<div class="pg"><i id="hbar"',s); e=h.index('</div>',e)+6; e=h.index('</div>',e)+6
oldhero=h[s:e]
newhero='''<div class="hero hero2"><div class="wrap">
<div class="htop">'''+emb.replace('class="emb"','class="emb sm"')+'''<div><small class="ltn">ENTRANCE EXAMINATION 2027</small><h2 id="hgreet">今日も、三田へ一歩。</h2></div></div>
<div class="big2">
<div class="cov"><svg viewBox="0 0 120 120" class="covr" aria-hidden="true"><circle cx="60" cy="60" r="52" class="t"/><circle cx="60" cy="60" r="52" class="v" id="covArc"/></svg><div class="covt"><small>網羅率</small><b id="covP">0<span>%</span></b><em id="covN">0 / 0語</em></div></div>
<div class="dleft"><small>商学部 入試まで</small><b id="dN">0</b><span>日</span><em id="dDate">2027.2.14（日）</em></div>
</div>
<p class="cov2" id="cov2"></p>
<div class="ring" id="ring"></div>
<p id="hsub" class="hsub"></p>
</div><div class="pg"><i id="hbar" style="width:0"></i></div></div>'''
h=h[:s]+newhero+h[e:]
rep("  $('#ring').innerHTML=[[kn,'覚えた語'],[td,'今日の学習'],[streakN()+'<small style=\"font-size:14px\">日</small>','連続']]",
    "  renderHero(kn);\n  $('#ring').innerHTML=[[td,'今日の学習'],[streakN()+'<small style=\"font-size:14px\">日</small>','連続'],[done+'<small style=\"font-size:14px\">/'+NST+'</small>','ステージ']]")
rep("  $('#hsub').textContent=`過去問31年分の全${W.length}語を収録。ステージ ${done}/${NST} クリア。`;",
    "  $('#hsub').textContent=`慶應商の過去問31年分（1996〜2026年度）に出た全${W.length}語を収録。`;")
# 分析ページへのモード
rep('<button class="mode" id="missTest2">','<button class="mode wide" data-go="ana"><svg class="ico" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 29h24"/><rect x="7" y="17" width="5" height="12" fill="var(--ky)" stroke="var(--ky)"/><rect x="15" y="10" width="5" height="19"/><rect x="23" y="5" width="5" height="24"/></svg><b>慶應商の英語を分析</b><span>出題形式・語彙レベル・何語覚えれば何%読めるか</span></button>\n<button class="mode" id="missTest2">')
ana='''<section class="view" id="v-ana"><div class="wrap" style="padding-bottom:70px">
<button class="bk" data-v="home">← ホーム</button>
<div class="anah"><small class="ltn">ANALYSIS</small><h2>慶應商の英語を知る</h2><p>商学部の英語（A・B方式共通、90分）を、過去問31年分の単語集計と出題形式から分析しました。</p></div>
<div class="sec"><h2 class="h2">何語覚えれば何%読めるか<small>過去問に出た単語の延べ回数に対する割合</small></h2><div id="anaCov"></div></div>
<div class="sec"><h2 class="h2">あなたの到達度</h2><div id="anaMe"></div></div>
<div class="sec"><h2 class="h2">出題形式（2019〜2026年度）<small>大問8題で固定</small></h2>
<ol class="anal">
<li><b>I〜III 長文読解</b><span>3題。内容一致・空所補充などの4択。語彙の量がそのまま得点に直結します。</span></li>
<li><b>IV 文法・語法</b><span>7問。語法やコロケーションの知識を問う4択。フレーズで覚えるのが近道。</span></li>
<li><b>V 語彙の空所補充</b><span>文脈に合う語を選ぶ。意味だけでなく品詞と使い方まで。</span></li>
<li><b>VI 短文4題</b><span>短い英文の読み取り。</span></li>
<li><b>VII 動詞の語形（記述）</b><span>文脈に合わせて動詞を正しい形で書く。時制・態・分詞。</span></li>
<li><b>VIII 名詞化（記述）</b><span>動詞・形容詞を名詞形にして書く。「派生語まで」モードで関連語を必ず確認。</span></li>
</ol>
<p class="cnt">2017・18年度は7大問。会話文は2014年度以降出ていません。</p></div>
<div class="sec"><h2 class="h2">語彙のレベル<small>2026年度の本文の語彙</small></h2>
<div class="lvbar"><i style="width:81%;background:var(--kb)">基礎＋標準 81%</i><i style="width:17%;background:var(--B)">17%</i><i style="width:2%;background:var(--C)"></i></div>
<p class="cnt">基礎・標準が約8割、発展が約17%、難関が約2%。まず基礎〜標準を取りこぼさないことが合格点への最短ルートです。</p><div id="anaLv"></div></div>
<div class="sec"><h2 class="h2">頻出の難しめの語<small>入試標準・難関レベルで出題回数の多い順</small></h2><div id="anaHard"></div></div>
</div></section>
'''
rep('<section class="view" id="v-stats">',ana+'<section class="view" id="v-stats">')
css='''
/* v5 top */
.hero2{background:radial-gradient(120% 90% at 85% 0%,#0a2f86 0%,#001E62 55%,#00133f 100%);position:relative}
.hero2::before{content:'';position:absolute;inset:8px 8px 0;border:1px solid rgba(241,196,0,.35);border-bottom:0;border-radius:14px 14px 0 0;pointer-events:none}
.hero2 .wrap{display:block!important;position:relative;padding-top:12px}
.htop{display:flex;align-items:center;gap:12px}
.emb.sm{width:52px;height:52px;flex:none;filter:none}
.ltn{display:block;font:600 11px/1 "EB Garamond",serif;letter-spacing:.22em;color:var(--ky)}
.htop h2{margin:4px 0 0!important;font-size:clamp(20px,5.6vw,26px)!important}
.big2{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0 6px;align-items:center}
.cov{position:relative;aspect-ratio:1;max-width:200px;width:100%;justify-self:center}
.covr{width:100%;height:100%;transform:rotate(-90deg)}
.covr circle{fill:none;stroke-width:9}.covr .t{stroke:rgba(255,255,255,.14)}.covr .v{stroke:var(--ky);stroke-linecap:round;stroke-dasharray:0 400;transition:stroke-dasharray .8s}
.covt{position:absolute;inset:0;display:grid;place-content:center;text-align:center}
.covt small{font-size:12px;opacity:.85;letter-spacing:.1em}
.covt b{font:700 clamp(40px,12vw,56px)/1 "EB Garamond",serif;color:#fff}.covt b span{font-size:.45em;margin-left:2px}
.covt em{font-style:normal;font-size:11px;opacity:.8;margin-top:4px}
.dleft{text-align:center;border-left:1px solid rgba(241,196,0,.35);padding-left:8px}
.dleft small{display:block;font-size:13px;opacity:.9;letter-spacing:.08em}
.dleft b{font:700 clamp(64px,20vw,96px)/1 "EB Garamond",serif;color:var(--ky);display:inline-block;margin-top:2px}
.dleft span{font:700 20px "Shippori Mincho B1",serif;margin-left:4px}
.dleft em{display:block;font-style:normal;font-size:12px;opacity:.8;margin-top:4px}
.cov2{margin:6px 0 12px!important;text-align:center;font-size:13px!important;opacity:.95!important}
.cov2 b{color:var(--ky);font:700 18px "EB Garamond",serif}
.hsub{font-size:11px!important;opacity:.65!important;text-align:center;margin:-8px 0 12px!important}
.mode.wide{grid-column:1/-1}
body:has(#v-home.on) #count{visibility:hidden}
.anah{background:var(--deep);color:#fff;border-radius:18px;padding:18px;margin:8px 0 4px;border-bottom:3px solid var(--ky)}
.anah h2{margin:6px 0;font:800 24px "Shippori Mincho B1",serif}.anah p{margin:0;font-size:13px;opacity:.85}
.anal{margin:0;padding:0;list-style:none;display:grid;gap:8px}
.anal li{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--kb);border-radius:12px;padding:10px 12px}
.anal b{display:block;font:800 15px "Shippori Mincho B1",serif}.anal span{font-size:13px;color:var(--sub);line-height:1.6}
.lvbar{display:flex;height:30px;border-radius:10px;overflow:hidden;margin:6px 0}
.lvbar i{display:grid;place-items:center;color:#fff;font:700 12px/1 'Zen Kaku Gothic New',sans-serif;font-style:normal;white-space:nowrap;overflow:hidden}
.covtab{display:grid;gap:6px}
.covtab div{display:grid;grid-template-columns:76px 1fr 52px;gap:8px;align-items:center;font-size:13px}
.covtab .b{height:12px;background:var(--line);border-radius:6px;overflow:hidden}.covtab .b i{display:block;height:100%;background:var(--kb)}
.covtab div.me .b i{background:var(--ky)}
.covtab em{font:700 15px "EB Garamond",serif;font-style:normal;text-align:right}
.hardl{display:flex;flex-wrap:wrap;gap:6px}.hardl button{border:1px solid var(--line);background:var(--card);border-radius:10px;padding:4px 10px;min-height:36px;font:600 16px "EB Garamond",serif}
.hardl button small{font:400 11px 'Zen Kaku Gothic New',sans-serif;color:var(--sub);margin-left:4px}
'''
rep('</style>\n</body>',css+'</style>\n</body>')
js=r'''
const TOT=()=>W.reduce((a,w)=>a+(w.t||0),0);
function covOf(ids){const T=TOT();return T?ids.reduce((a,id)=>a+(RAW[id].t||0),0)/T:0}
function knownIds(){return W.filter(w=>{const r=st(w.id).r;return r==='A'||r==='B'}).map(w=>w.id)}
function renderHero(kn){
  const p=W.length?kn/W.length:0,pc=(p*100);
  $('#covP').innerHTML=(pc<10&&pc>0?pc.toFixed(1):Math.round(pc))+'<span>%</span>';
  $('#covN').textContent=`${kn.toLocaleString()} / ${W.length.toLocaleString()}語`;
  $('#covArc').style.strokeDasharray=`${2*Math.PI*52*p} 400`;
  const a=Math.round((new Date(...EXAM)-parse(today()))/864e5);$('#dN').textContent=Math.max(0,a);
  const left=W.length-kn, per=a>0?Math.ceil(left/a):left;
  const c=covOf(knownIds());
  $('#cov2').innerHTML=a>0?`過去問の英文に出る単語の <b>${Math.round(c*1000)/10}%</b> をカバー<br>全語まで <b style="white-space:nowrap">1日${per}語</b>`:`過去問の英文に出る単語の <b>${Math.round(c*1000)/10}%</b> をカバー`;
}
function renderAna(){
  const byT=[...W].sort((a,b)=>(b.t||0)-(a.t||0)).map(w=>w.id), T=TOT();
  const rows=[500,1000,2000,3000,4000,W.length].map(n=>[n,covOf(byT.slice(0,n))]);
  const me=covOf(knownIds()), kn=known();
  $('#anaCov').innerHTML=`<div class="covtab">${rows.map(([n,c])=>`<div><span>上位${n===W.length?'全':n.toLocaleString()}語</span><span class="b"><i style="width:${c*100}%"></i></span><em>${Math.round(c*100)}%</em></div>`).join('')}</div><p class="cnt">出題回数の多い順に覚えると、少ない語数でも英文の大部分が読めるようになります。このアプリのステージはこの順番です。</p>`;
  $('#anaMe').innerHTML=`<div class="covtab"><div class="me"><span>あなた ${kn.toLocaleString()}語</span><span class="b"><i style="width:${me*100}%"></i></span><em>${Math.round(me*100)}%</em></div></div><p class="cnt">覚えた語（ランクA・B）が、過去問の英文に出る単語の延べ何%にあたるか。</p>`;
  const lv={};W.forEach(w=>{lv[w.lv]=(lv[w.lv]||0)+1});
  $('#anaLv').innerHTML=`<p class="cnt">このアプリの収録語：${Object.keys(LV).map(k=>`${LV[k]} ${(lv[k]||0).toLocaleString()}語`).join('・')}</p>`;
  const hard=W.filter(w=>w.lv==='C'||w.lv==='D').sort((a,b)=>(b.t||0)-(a.t||0)).slice(0,24);
  $('#anaHard').innerHTML=`<div class="hardl">${hard.map(w=>`<button data-det="${w.id}">${esc(w.w)}<small>${w.t}回</small></button>`).join('')}</div>`;
}
'''
rep('const QUOTES=[',js.strip()+'\nconst QUOTES=[')
rep("if(v==='areas'){","if(v==='ana')renderAna(); if(v==='areas'){")
rep("  if(t.dataset.go){go(t.dataset.go);return}","  if(t.dataset.det){detail(+t.dataset.det);return}\n  if(t.dataset.go){go(t.dataset.go);return}")
open('index.html','w').write(h);print('ok')
