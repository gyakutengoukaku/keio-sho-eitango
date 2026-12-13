# v12: 品詞を色分けして単語の横に表示／不正解時は正解の選択肢だけ示す（解説パネルなし）／テスト後に解いた単語の一覧（×だけ絞り込み・タップで詳細）
p='index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b,1)
# 品詞バッジ
rep("function head(w){return `${tags(w)}<div class=\"word en${w.w.length>=15?' xl':w.w.length>=11?' lw':''}\">${esc(w.w)}</div>",
"""const POSC={名:'#1f5fbf',動:'#c63527',形:'#2e8b57',副:'#b8860b',前:'#6b5b95',接:'#6b5b95',代:'#5f6b7a',助動:'#c63527',数:'#5f6b7a',冠:'#5f6b7a',間:'#5f6b7a'};
function posB(w){return (w.pos||'').split('・').filter(Boolean).map(x=>`<i style="background:${POSC[x]||'#5f6b7a'}">${esc(x)}</i>`).join('')}
function head(w){return `${tags(w)}<div class="wrow"><div class="word en${w.w.length>=15?' xl':w.w.length>=11?' lw':''}">${esc(w.w)}</div><span class="posb">${posB(w)}</span></div>""")
rep("<span>${esc(w.pos||'')}</span><span>${LV[w.lv]||''}</span>","<span>${LV[w.lv]||''}</span>")
# 不正解時は正解の選択肢を示すだけ
rep("  if(ok&&S.mode==='fast'){setTimeout(()=>{RUN.i++;showQ()},550)}\n  else{",
"  if(ok&&S.mode==='fast'){setTimeout(()=>{RUN.i++;showQ()},550)}\n  else if(!ok){$('#stage').querySelector('.card').classList.add('ans','ng1');$('#acts').innerHTML=`<button class=\"pri full\" id=\"nextQ\">次へ</button>`}\n  else{")
rep("const f=$('.tcard .fb');if(f)f.insertAdjacentHTML('afterbegin',","const f=$('.tcard .choices');if(f)f.insertAdjacentHTML('beforebegin',")
# 解いた記録
rep("  record(w.id,ok,ms);\n","  record(w.id,ok,ms); (RUN.log=RUN.log||[]).push([w.id,ok]);\n")
rep("  if(RUN.i>=RUN.ids.length){RUN.done(RUN);return}",
"  if(RUN.i>=RUN.ids.length){const r=RUN;r.done(r);if(phase==='res'&&RUN===r)addLog(r);return}")
rep("function revealChoices(){","""function addLog(r){const L=r.log||[];if(!L.length)return;const seen=new Map();L.forEach(([id,ok])=>{seen.set(id,(seen.get(id)??true)&&ok)});
  const rows=[...seen].map(([id,ok])=>`<button class="lgi ${ok?'o':'x'}" data-det="${id}"><b>${ok?'○':'×'}</b><span class="en">${esc(RAW[id].w)}</span><em>${esc(first(RAW[id].m))}</em></button>`).join('');
  const nx=[...seen.values()].filter(v=>!v).length;
  $('#stage').insertAdjacentHTML('beforeend',`<div class="lg" id="lg"><div class="lgh"><b>解いた単語 ${seen.size}語</b><span><button class="on" data-lgf="all">すべて</button><button data-lgf="x">×だけ（${nx}）</button></span></div><div class="lgl">${rows}</div><p class="cnt">単語をタップすると詳しい説明が出ます</p></div>`)}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-lgf]');if(!b)return;const g=$('#lg');g.classList.toggle('onlyx',b.dataset.lgf==='x');g.querySelectorAll('[data-lgf]').forEach(x=>x.classList.toggle('on',x===b))});
function revealChoices(){""")
rep('</style>\n</body>','''
/* v12 */
.wrow{display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:wrap}
.wrow .word{margin-left:0!important;margin-right:0!important}
.posb{display:inline-flex;gap:4px}
.posb i{font-style:normal;color:#fff;font:700 13px/1 'Zen Kaku Gothic New',sans-serif;padding:5px 7px;border-radius:7px}
.tcard.ng1 .choices button.ok{animation:okp .6s ease 2}
@keyframes okp{50%{transform:scale(1.03)}}
.lg{margin-top:14px;text-align:left}
.lgh{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}
.lgh span{display:flex;gap:6px}.lgh button{border:1px solid var(--line);background:var(--card);border-radius:20px;padding:4px 10px;font-size:12px;min-height:32px}
.lgh button.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.lgl{display:grid;gap:6px}
.lgi{display:grid;grid-template-columns:24px auto 1fr;gap:8px;align-items:center;text-align:left;width:100%;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:8px 12px;min-height:44px}
.lgi b{font-size:16px;color:var(--ok,#1a8a5a)}.lgi.x b{color:var(--kr)}.lgi.x{border-left:4px solid var(--kr)}
.lgi span{font:600 17px "EB Garamond",serif}.lgi em{font-style:normal;font-size:13px;color:var(--sub);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.lg.onlyx .lgi.o{display:none}
''' + '</style>\n</body>')
open(p,'w',encoding='utf-8').write(s)
