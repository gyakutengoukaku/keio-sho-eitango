import sys
s=open('index_v2_partial.html',encoding='utf-8').read()
def R(a,b):
  global s
  if s.count(a)!=1: print('COUNT',s.count(a),a[:90]); sys.exit(1)
  s=s.replace(a,b)
s=s.replace('class="back" data-v=','class="bk" data-v=').replace('.back{display:inline-flex;','.bk{display:inline-flex;')
# replace tower/render/scrollToNow block
i=s.index('function towerSVG(top){return top'); j=s.index('/* ---------- card / test ---------- */')
NEW=r'''let AF=0;
const known=()=>W.filter(w=>{const r=st(w.id).r;return r==='A'||r==='B'}).length;
function streakN(){const t=today();let n=0;const d=parse(t);if(!ST.days[t])d.setDate(d.getDate()-1);while(ST.days[fmt(d)]){n++;d.setDate(d.getDate()-1)}return n}
function render(){
  countdown();
  if(!W.length)return;
  const cur=curStage(), done=Object.keys(ST.stages).length, kn=known(), td=(ST.days[today()]||{n:0}).n;
  $('#ring').innerHTML=[[kn,'覚えた語'],[td,'今日の学習'],[streakN()+'<small style="font-size:14px">日</small>','連続']].map(([b,l])=>`<div><b>${b}</b><span>${l}</span></div>`).join('');
  $('#hbar').style.width=(kn/W.length*100)+'%';
  $('#hsub').textContent=`過去問31年分の全${W.length}語を収録。ステージ ${done}/${NST} クリア。`;
  const cf=cur<NST?floorOf(cur):FLOORS-1;
  $('#goStage').innerHTML=cur>=NST?`<b>全ステージ制覇</b><span>三田演説館に到着。星3つを集めよう</span><em>★</em>`:`<b>続きから：ステージ ${cur+1}</b><span>${ac(cf)}・${esc(an(cf))}（エリア ${cf+1}/${FLOORS}）・20語</span><em>→</em>`;
  const pl=plan(), rv=$('#goRev'); rv.disabled=!pl.due.length;
  rv.innerHTML=pl.due.length?`<b>復習</b><span>忘れかけの単語。いま解くと記憶が長持ちします</span><em>${pl.due.length}</em>`:`<b>復習なし</b><span>明日 ${pl.tomorrow}語の予定</span><em>0</em>`;
  $$('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===S.mode));
  $$('[data-tg]').forEach(b=>b.setAttribute('aria-pressed',!!S[b.dataset.tg]));
  $$('[data-tgv]').forEach(b=>{const [k,v]=b.dataset.tgv.split(':');b.setAttribute('aria-pressed',!!S[k]===!!+v)});
  if($('#v-areas').classList.contains('on'))renderAreas();
  if($('#v-area').classList.contains('on'))renderArea(AF);
  if($('#v-miss').classList.contains('on'))missView();
}
function renderAreas(){
  const cur=curStage(); let h='';
  for(let f=0;f<FLOORS;f++){
    if(f===0)h+=`<div class="camp">日吉キャンパス<small>1・2年生</small></div><div class="areas">`;
    if(f===MITA)h+=`</div><div class="camp">三田キャンパス<small>3・4年生</small></div><div class="areas">`;
    const ks=floorStages(f); if(!ks.length)continue;
    const c=ks.filter(k=>ST.stages[k]).length, here=ks.includes(cur), all=c===ks.length, lock=!c&&ks[0]>cur&&!here;
    const mix=lvMix(ks.flatMap(stageIds)).slice(0,1).map(([l])=>LV[l]).join('');
    h+=`<button class="ar${here?' here':''}${all?' done':''}${lock?' lock':''}" data-area="${f}"><span class="no">${f+1}</span><b>${esc(an(f))}${f===FLOORS-1?'（ゴール）':''}</b><span class="meta">ステージ ${ks[0]+1}〜${ks[ks.length-1]+1}・${mix}${here?'・いまここ':''}</span><span class="pc">${c}/${ks.length}</span><span class="bar2"><i style="width:${c/ks.length*100}%"></i></span></button>`;
  }
  $('#areas').innerHTML=h+'</div>';
}
function renderArea(f){
  const cur=curStage(), ks=floorStages(f), ids=ks.flatMap(stageIds), c=ks.filter(k=>ST.stages[k]).length;
  $('#aCamp').textContent=`${ac(f)}キャンパス・エリア ${f+1}/${FLOORS}`;
  $('#aName').textContent=an(f);
  $('#aInfo').textContent=`${ks.length}ステージ・${ids.length}語・クリア ${c}/${ks.length}。${lvMix(ids).map(([l,n])=>`${LV[l]} ${n}`).join('・')}`;
  $('#tower').innerHTML=ks.map(k=>{const s=ST.stages[k]||0, st2=s?'done':k===cur?'now':ST.stages[k-1]?'open':'lock';const sk=s===1&&ST.skip[k];return `<button class="stg ${st2}${sk?' skip':''}" data-st="${k}" aria-label="ステージ${k+1}${sk?' 飛び級':s?` 星${s}`:st2==='lock'?' 未開放':''}">${st2==='lock'?LOCK:k+1}${s?`<i>${sk?'飛び級':starTxt(s)}</i>`:''}</button>`}).join('');
  const eb=$('#goExam'), left=ks.filter(k=>!ST.stages[k]).length; eb.hidden=!left;
  if(left){eb.innerHTML=`このエリアの飛び級試験を受ける<small>残り${left}ステージから3語ずつ。全問正解したステージは飛ばせます</small>`;eb.dataset.exam=f}
}
function go(v){
  $$('.view').forEach(x=>x.classList.toggle('on',x.id==='v-'+v));
  const tab=v==='areas'||v==='area'?'home':v; $$('#nav button').forEach(b=>b.setAttribute('aria-current',b.dataset.v===tab));
  window.scrollTo(0,0);
  if(v==='list')list(); if(v==='stats')stats(); if(v==='miss')missView(); if(v==='areas')renderAreas(); if(v==='area'){renderArea(AF);setTimeout(()=>{const n=$('.stg.now');if(n)n.scrollIntoView({block:'center'})},50)}
}

/* ---------- range sheet (flash / quiz) ---------- */
function bands(){const n=W.length,b=[[0,500],[500,1000],[1000,2000],[2000,3000],[3000,4500],[4500,n]].filter(([a])=>a<n);return b.map(([a,z])=>[a,Math.min(z,n)])}
function rangeIds(){
  const g=S.rg, sel=g.sel||'b0'; let ids;
  if(sel==='all')ids=W.map(w=>w.id);
  else if(sel[0]==='b'){const [a,z]=bands()[+sel.slice(1)]||[0,W.length];ids=W.slice(a,z).map(w=>w.id)}
  else ids=floorStages(+sel.slice(1)).flatMap(stageIds);
  const ms=new Set(ST.miss.map(m=>m.id));
  ids=ids.filter(id=>{const r=st(id).r;return g.tgt==='new'?r==='N':g.tgt==='weak'?(r==='C'||ms.has(id)):g.tgt==='known'?(r==='A'||r==='B'):true});
  return ids;
}
function rangeSheet(mode){
  S.rg=Object.assign({sel:'b0',tgt:'all',n:'20',ord:'rand',dir:'ej'},S.rg||{}); const g=S.rg;
  const chips=(k,opts)=>`<div class="chips">${opts.map(([v,l])=>`<button data-rg="${k}:${v}" aria-pressed="${g[k]===v}">${l}</button>`).join('')}</div>`;
  const ids=rangeIds(), cnt=g.n==='all'?ids.length:Math.min(+g.n,ids.length);
  $('#sheetCard').innerHTML=`<div class="shh"><small>${mode==='flash'?'めくって覚える':'4択で確かめる'}</small><h3>${mode==='flash'?'フラッシュカード':'4択テスト'}</h3></div>
  <label class="opt"><span>範囲</span><select id="rgSel"><optgroup label="出題回数の多い順">${bands().map(([a,z],i)=>`<option value="b${i}"${g.sel==='b'+i?' selected':''}>${a+1}〜${z}位</option>`).join('')}<option value="all"${g.sel==='all'?' selected':''}>全${W.length}語</option></optgroup><optgroup label="エリアで選ぶ">${AREA.map((x,f)=>`<option value="a${f}"${g.sel==='a'+f?' selected':''}>${f+1}. ${x[0]}・${x[1]}</option>`).join('')}</optgroup></select></label>
  <div class="opt"><span>対象</span>${chips('tgt',[['all','すべて'],['new','未学習'],['weak','苦手（C・ミス帳）'],['known','覚えた語']])}</div>
  <div class="opt"><span>${mode==='flash'?'枚数':'問題数'}</span>${chips('n',[['10','10'],['20','20'],['50','50'],['100','100'],...(mode==='flash'?[['all','全部']]:[])])}</div>
  <div class="opt"><span>順番</span>${chips('ord',[['rand','ランダム'],['freq','出題回数順']])}</div>
  ${mode==='flash'?`<div class="opt"><span>向き</span>${chips('dir',[['ej','英語→意味'],['je','意味→英語']])}</div>`:''}
  <p class="cnt">該当 ${ids.length}語 → ${cnt}${mode==='flash'?'枚':'問'}で始めます</p>
  <div class="sbtns"><button class="gold" data-start="${mode}"${cnt?'':' disabled'}>はじめる</button><button class="ghost" id="closeSheet">閉じる</button></div>`;
  $('#sheet').classList.add('on'); $('#sheet').dataset.mode=mode;
  $('#rgSel').addEventListener('change',e=>{S.rg.sel=e.target.value;saveMeta();rangeSheet(mode)});
}
function startRange(mode){
  const g=S.rg; let ids=rangeIds(); if(g.ord==='rand')ids=shuffle(ids); if(g.n!=='all')ids=ids.slice(0,+g.n);
  $('#sheet').classList.remove('on'); if(!ids.length)return;
  if(mode==='flash')flash(ids); else quiz(ids,'free','4択テスト',r=>afterTest(r,'テスト',null));
}

/* ---------- flashcards ---------- */
let FL=null;
function flash(ids){FL={q:[...ids],i:0,ok:[],ng:[],all:[...ids]};phase='flash';open();showFlash()}
function flashHTML(w,flip){
  const je=S.rg&&S.rg.dir==='je';
  const front=je?`${tags(w)}<div class="mean" style="margin-top:28px;font-size:26px;text-align:center">${esc(w.m)}</div>`:head(w);
  const back=je?`${head(w)}${backHTML(w,S.mode).replace(/^<div class="mean">.*?<\/div>/,'')}`:backHTML(w,S.mode);
  return `<div class="card fc ${S.mode}${flip?' flip':''}" id="fcard">${front}<div class="reveal">タップでめくる・左右にスワイプ</div><div class="back">${back}</div></div>`;
}
function showFlash(){
  if(FL.i>=FL.q.length)return flashEnd();
  const w=RAW[FL.q[FL.i]]; phase='flash'; progress(FL.i,FL.q.length,`カード（覚えた ${FL.ok.length}・まだ ${FL.ng.length}）`);
  $('#stage').innerHTML=flashHTML(w,false);
  $('#acts').innerHTML=`<button class="no" id="fNo">まだ</button><button class="yes" id="fYes">覚えた</button><p class="keys">スペース：めくる／← まだ　→ 覚えた</p>`;
  if(S.voice==='auto'&&!(S.rg&&S.rg.dir==='je'))say(w.w);
}
function flipFlash(){const c=$('#fcard');if(!c)return;c.classList.toggle('flip');if(c.classList.contains('flip')&&S.voice==='auto'&&S.rg&&S.rg.dir==='je')say(RAW[FL.q[FL.i]].w)}
function flashAnswer(ok){
  if(!FL||FL.i>=FL.q.length)return; const id=FL.q[FL.i]; (ok?FL.ok:FL.ng).push(id); record(id,ok,2500); FL.i++; showFlash();
}
function flashEnd(){
  const ng=[...FL.ng], all=[...FL.all];
  screen(`<div class="res"><div class="clr"><small>FLASHCARDS</small><h3>${ng.length?'おつかれさま':'全部覚えた'}</h3><p style="margin:8px 0 0;opacity:.85;font-size:14px">「まだ」の語は苦手（C）として記録し、明日の復習に出します。</p></div><div class="nums"><div><b>${FL.q.length}</b><span>枚</span></div><div><b>${FL.ok.length}</b><span>覚えた</span></div><div><b style="color:var(--C)">${ng.length}</b><span>まだ</span></div></div>${wlist(ng)}</div>`,
    [...(ng.length?[[`「まだ」の${ng.length}語をもう一度`,'gold',()=>flash(shuffle(ng))]]:[]),[`この${all.length}語を4択で確認`,'ghost',()=>quiz(all.slice(0,100),'free','4択テスト',r=>afterTest(r,'テスト',null))],['閉じる','ghost',close]]);
}
'''
s=s[:i]+NEW+s[j:]
# close(): reset FL
R("function close(){$('#study').classList.remove('on');document.body.style.overflow='';phase='';FLOW=null;render();if($('#v-stats').classList.contains('on'))stats()}",
  "function close(){$('#study').classList.remove('on');document.body.style.overflow='';phase='';FLOW=null;FL=null;render();if($('#v-stats').classList.contains('on'))stats()}")
s=s.replace("['マップへ','ghost',close]","['閉じる','ghost',close]").replace("['マップへ','gold',close]","['閉じる','gold',close]")
# events
R("if(t.dataset.v){$$('#nav button').forEach(b=>b.setAttribute('aria-current',b===t));$$('.view').forEach(v=>v.classList.toggle('on',v.id==='v-'+t.dataset.v));window.scrollTo(0,0);if(t.dataset.v==='list')list();if(t.dataset.v==='stats')stats();if(t.dataset.v==='miss')missView();if(t.dataset.v==='map')setTimeout(scrollToNow,50);return}",
  """if(t.dataset.v){go(t.dataset.v);return}
  if(t.dataset.go){go(t.dataset.go);return}
  if(t.dataset.area!==undefined){AF=+t.dataset.area;go('area');return}
  if(t.dataset.mode){rangeSheet(t.dataset.mode);return}
  if(t.dataset.rg){const [k,v]=t.dataset.rg.split(':');S.rg[k]=v;saveMeta();rangeSheet($('#sheet').dataset.mode);return}
  if(t.dataset.start){startRange(t.dataset.start);return}
  if(t.id==='fcard'&&phase==='flash'){flipFlash();return}""")
R("goRev:review,goStage:()=>{const c=curStage();if(c<NST)stageSheet(c)},",
  "goRev:review,goStage:()=>{const c=curStage();if(c<NST){AF=floorOf(c);go('area');stageSheet(c)}},fNo:()=>flashAnswer(false),fYes:()=>flashAnswer(true),\n    missTest2:()=>{const ms=ST.miss.filter(m=>RAW[m.id]).map(m=>m.id),cs=W.filter(w=>st(w.id).r==='C').map(w=>w.id);const ids=shuffle([...new Set([...ms,...cs])]).slice(0,30);if(ids.length)quiz(ids,'miss','苦手つぶし',r=>afterTest(r,'苦手',null));else toast('まだ苦手な語はありません')},")
R("  if(phase==='card'){if(e.key===' '||e.key==='Enter')","  if(phase==='flash'){if(e.key===' '||e.key==='Enter'){e.preventDefault();flipFlash()}if(e.key==='ArrowLeft')flashAnswer(false);if(e.key==='ArrowRight')flashAnswer(true)}\n  if(phase==='card'){if(e.key===' '||e.key==='Enter')")
R("let tx=null;document.addEventListener('touchstart',e=>{if(e.target.closest('#card'))tx=e.touches[0].clientX},{passive:true});",
  "let tx=null;document.addEventListener('touchstart',e=>{if(e.target.closest('#card,#fcard'))tx=e.touches[0].clientX},{passive:true});")
R("document.addEventListener('touchend',e=>{if(tx===null||phase!=='card')return;",
  "document.addEventListener('touchend',e=>{if(tx!==null&&phase==='flash'){const dx=e.changedTouches[0].clientX-tx;tx=null;if(Math.abs(dx)>=60)flashAnswer(dx>0);return}if(tx===null||phase!=='card')return;")
R("NST=Math.ceil(W.length/SZ); initStages(); render(); setTimeout(scrollToNow,60);","NST=Math.ceil(W.length/SZ); initStages(); render();")
R("const SZ=20;","const SZ=20;")
R("let W=[], RAW=[], P={}, S={order:'freq',","let W=[], RAW=[], P={}, S={rg:{sel:'b0',tgt:'all',n:'20',ord:'rand',dir:'ej'},order:'freq',")
# countdown text style
R("$('#count').innerHTML=a>=0?`商学部 2/14 まで<br><b>${a}</b> 日`:'入試おつかれさま'","$('#count').innerHTML=a>=0?`商学部 2/14 まで<br><b>${a}</b> 日`:'入試おつかれさま'")
open('index.html','w',encoding='utf-8').write(s)
print('ok')
s=open('index.html',encoding='utf-8').read()
def R(a,b):
  global s
  if s.count(a)!=1: print('COUNT',s.count(a),a[:90]); sys.exit(1)
  s=s.replace(a,b)
R('<div class="sec"><h2 class="h2">今日の学習</h2>','<div class="sec"><h2 class="h2">今日の学習</h2>\n<button class="go" id="goDiag"><b>実力診断</b><span>読み込み中</span><em>?</em></button>')
R("  const pl=plan(), rv=$('#goRev'); rv.disabled=!pl.due.length;",
"""  const dg=$('#goDiag'); dg.classList.toggle('main',!ST.diag&&!done); $('#goStage').classList.toggle('main',!!(ST.diag||done));
  dg.innerHTML=ST.diag?`<b>実力診断をやり直す</b><span>前回 ${ST.diag.slice(5).replace('-','/')}。エリアごとに5問、できるエリアは飛ばします</span><em>?</em>`:`<b>まず実力診断</b><span>エリアごとに5問。4問以上正解のエリアはまとめて飛ばして、つまずいた所から始めます</span><em>→</em>`;
  const pl=plan(), rv=$('#goRev'); rv.disabled=!pl.due.length;""")
NEWD=r'''
/* ---------- placement test ---------- */
let DG=null;
function diag(){DG={f:0,pass:[],res:[],ok:0,n:0};diagArea()}
function diagArea(){
  if(DG.f>=FLOORS)return diagEnd();
  const ids=shuffle(floorStages(DG.f).flatMap(stageIds)).slice(0,5);
  quiz(ids,'diag',`実力診断 ${DG.f+1}/${FLOORS}「${an(DG.f)}」`,r=>{
    DG.res.push([DG.f,r.ok,r.ids.length]); DG.ok+=r.ok; DG.n+=r.ids.length;
    if(r.ok>=r.ids.length-1){DG.pass.push(DG.f);DG.f++;diagArea()} else diagEnd();
  });
}
function diagEnd(){
  const t=today(); let words=0;
  DG.pass.forEach(f=>floorStages(f).forEach(k=>{if(!ST.stages[k]){ST.stages[k]=1;ST.skip[k]=1}stageIds(k).forEach(id=>{const p=P[id];if(!p||p.r==='N'){P[id]={r:'A',s:14+Math.floor(Math.random()*14),l:t,f:t,t:Date.now(),v:2,sk:1};dirty.add(chunkOf(id));words++}})}));
  ST.diag=t; saveMeta();
  const start=Math.min(DG.f,FLOORS-1), last=DG.pass.length?DG.pass[DG.pass.length-1]:-1;
  screen(`<div class="res"><div class="clr"><small>PLACEMENT</small><h3>${last<0?'協生館から始めよう':DG.f>=FLOORS?'全エリア突破':`${esc(an(last))}まで突破`}</h3><p style="margin:8px 0 0;opacity:.85;font-size:14px">${last<0?'最初のエリアから1ステージずつ進めるのが近道です。':`${DG.pass.length}エリア・${words}語を「知っている語」として登録しました。2〜4週間後の復習で本当に覚えているか確かめます。`}</p></div>
  <div class="nums"><div><b>${DG.n}</b><span>出題</span></div><div><b>${DG.ok}</b><span>正解</span></div><div><b style="color:var(--B)">${DG.pass.length}</b><span>飛ばしたエリア</span></div></div>
  <table class="tbl" style="margin-top:14px">${DG.res.map(([f,ok,n])=>`<tr><td>${f+1}. ${esc(an(f))}</td><td>${ok}/${n} ${ok>=n-1?'突破':'ここから'}</td></tr>`).join('')}</table></div>`,
  DG.f>=FLOORS?[['閉じる','gold',close]]:[['閉じる','ghost',close],[`${esc(an(start))}から始める`,'gold',()=>{close();AF=start;go('area')}]]);
}
'''
R("/* ---------- flashcards ---------- */",NEWD+"\n/* ---------- flashcards ---------- */")
R("if(ok&&(RUN.kind==='stage'||RUN.kind==='exam')&&ms<4000)","if(ok&&(RUN.kind==='stage'||RUN.kind==='exam'||RUN.kind==='diag')&&ms<4000)")
R("fNo:()=>flashAnswer(false),","fNo:()=>flashAnswer(false),goDiag:diag,")
R("skip:ST.skip,miss:ST.miss.slice(0,300),fb:ST.fb||null}","skip:ST.skip,miss:ST.miss.slice(0,300),fb:ST.fb||null,diag:ST.diag||null}")
R("if(m.fb&&(!ST.fb||m.fb.d>ST.fb.d))ST.fb=m.fb;","if(m.fb&&(!ST.fb||m.fb.d>ST.fb.d))ST.fb=m.fb;if(m.diag&&(!ST.diag||m.diag>ST.diag))ST.diag=m.diag;")
R("P={};ST.days={};ST.bins={};ST.g=1;ST.stages={};ST.skip={};ST.miss=[];ST.fb=null;","P={};ST.days={};ST.bins={};ST.g=1;ST.stages={};ST.skip={};ST.miss=[];ST.fb=null;ST.diag=null;")
open('index.html','w',encoding='utf-8').write(s)
print('diag ok')
s=open('index.html',encoding='utf-8').read()
s=s.replace('<span class="no">${f+1}</span>','<span class="anum">${f+1}</span>').replace('.ar .no{','.ar .anum{').replace('.ar.here .no{','.ar.here .anum{').replace('.ar.done .no{','.ar.done .anum{')
R('<main>\n<div id="sync">データを読み込み中…</div>','<main>')
R('<div class="msg" id="setMsg"></div>','<div class="msg" id="setMsg"></div>\n<p id="sync" style="margin:0">データを読み込み中…</p>')
R('#sync{font-size:11px;color:var(--sub);max-width:760px;margin:8px auto 0;padding:0 16px}','#sync{font-size:13px;color:var(--sub)}')
R('<div class="wrap"><div class="ring" id="ring"></div></div>','<div class="wrap wr2"><div class="ring" id="ring"></div></div>')
R('.hero .wrap{display:grid;','.hero .wrap:not(.wr2){display:grid;')
R('.bk{display:inline-flex;','.bk{display:flex;')
R('.ahead small{font-size:12px;opacity:.8}','.ahead small{display:block;font-size:12px;opacity:.8}')
open('index.html','w',encoding='utf-8').write(s)
print('fix ok')
