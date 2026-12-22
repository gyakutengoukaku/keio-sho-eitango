# v26: 復習の量を本人が設定で変えられるように（2026-12-23 本人「慶應商学部の復習多いから、自分で設定で変えれるようにして」）
# 設定の先頭に「復習の量」: とても少なめ/少なめ/ふつう/しっかり の4段（目標の記憶率＋1日の上限をまとめて変える）
# 細かく: 目標の記憶率(80〜95%)・1日の上限(20〜無制限)・1回の問題数(10/20/30/50)。今日と明日の復習数をその場で表示
# 修正: これまで「1日の上限」は今ある分を切るだけで、解き終えると次の分が出て実質上限が効いていなかった
#       → 復習で解いた語に P[id].rd=今日 を付け、今日解いた数を上限から引く（P と一緒に端末間で同期される）
p='index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)

# 上限を「今日すでに解いた復習の数」込みで効かせる
r("  const due=all.slice(0,+S.maxRev||200);",
  "  const cap=+S.maxRev||200, dn=revDoneToday(t);\n  const due=all.slice(0,Math.max(0,cap-dn));")
r("  return {due,over:all.length-due.length,tomorrow:Math.max(0,tomorrow),avg};",
  "  return {due,over:all.length-due.length,tomorrow:Math.max(0,Math.min(tomorrow,cap)),avg,dn,cap};")
r("function plan(){",
  "function revDoneToday(t){let n=0;for(const k in P){const p=P[k];if(p&&p.rd===t)n++}return n}\nfunction plan(){")
# 復習で最初に答えた語に印（間違えて同じ回で出し直す分は数えない）
r("  record(w.id,ok,ms); (RUN.log=RUN.log||[]).push([w.id,ok]);",
  "  record(w.id,ok,ms); (RUN.log=RUN.log||[]).push([w.id,ok]);\n  if(RUN.kind==='rev'&&!(RUN.rq&&RUN.rq.has(w.id))&&P[w.id]){P[w.id].rd=today();markDirty(w.id)}")
# 1回の問題数
r("  const part=pl.due.slice(0,30);", "  const part=pl.due.slice(0,+S.rvPer||30);")
# ホームの「まず復習」の文言: 上限に達したら言う
r("`<b>復習なし</b><span>明日 ${pl.tomorrow}語の予定</span><em>0</em>`",
  "`<b>復習なし</b><span>${pl.dn&&pl.dn>=pl.cap&&pl.over?`今日の上限${pl.cap}語に達しました。残り${pl.over}語は明日以降に回します`:`明日 ${pl.tomorrow}語の予定`}</span><em>0</em>`")

# 設定画面: 旧の2項目を外し、先頭に「復習の量」
r('<label>目標の記憶率<span>単語ごとの記憶率がこの割合を下回る頃に復習を出します。</span><select id="sTarget"><option value="0.85">85%（復習少なめ）</option><option value="0.9">90%（おすすめ）</option><option value="0.95">95%（直前期・確実に）</option></select></label>','')
r('<label>1日の復習の上限<span>こえた分は、忘れかけの度合いが軽い語から明日以降に回します。</span><input type="number" id="sMax" min="20" max="1000" step="10" value="200"></label>','')
r('<section class="view" id="v-set"><div class="wrap"><div class="fs">',
'''<section class="view" id="v-set"><div class="wrap"><div class="fs">
<div class="grp" id="rvg">復習の量<span>多いと感じたら少なめに。少なめほど1語あたりの復習の間隔が長くなり、1日に出す数にも上限がかかります。</span>
<div class="seg rv4" id="rvSeg"><button data-rvp="0">最少</button><button data-rvp="1">少なめ</button><button data-rvp="2">ふつう</button><button data-rvp="3">しっかり</button></div>
<p class="rvPrev" id="rvPrev"></p>
<details class="rvd"><summary>細かく決める</summary>
<label>目標の記憶率<span>この割合まで忘れかけた頃に復習を出します。低いほど復習は少なく、間隔は長くなります。</span><select id="sTarget"><option value="0.8">80%（かなり少なめ）</option><option value="0.85">85%（少なめ）</option><option value="0.9">90%（ふつう）</option><option value="0.95">95%（直前期・確実に）</option></select></label>
<label>1日の復習の上限<span>今日解いた復習がこの数に届いたら、その日はもう出しません。残りは忘れかけの度合いが強い語から翌日以降に回します。</span><select id="sMax"><option value="20">20語</option><option value="30">30語</option><option value="50">50語</option><option value="80">80語</option><option value="100">100語</option><option value="150">150語</option><option value="200">200語</option><option value="300">300語</option><option value="9999">上限なし</option></select></label>
<label>1回の問題数<span>「復習」を押したときに続けて出す数です。</span><select id="sPer"><option value="10">10語</option><option value="20">20語</option><option value="30">30語</option><option value="50">50語</option></select></label>
</details></div>''')
r("['sMax','maxRev',v=>Math.max(20,Math.min(1000,+v||200))]",
  "['sMax','maxRev',v=>Math.max(20,Math.min(9999,+v||200))],['sPer','rvPer',v=>+v||30]")
r('</head>','''<style id="rvcss">.rv4{grid-template-columns:repeat(4,minmax(0,1fr))!important}.rv4 button{min-height:48px;font-size:13px!important}
.rvPrev{margin:4px 2px 0;font-size:13px;color:var(--sub);font-weight:400}.rvPrev b{color:var(--ink,inherit);font-weight:600}
.rvd{margin-top:4px}.rvd summary{cursor:pointer;font-size:14px;color:var(--sub);font-weight:400;padding:8px 0;min-height:44px;display:flex;align-items:center}
.rvd label{margin-top:12px}</style>
</head>''')
JS='''
const RVP=[{target:.8,maxRev:30},{target:.85,maxRev:60},{target:.9,maxRev:200},{target:.95,maxRev:9999}];
function rvLevel(){const i=RVP.findIndex(o=>+S.target===o.target&&+S.maxRev===o.maxRev);return i}
function renderRev(){const seg=document.getElementById('rvSeg');if(!seg)return;const lv=rvLevel();
  seg.querySelectorAll('[data-rvp]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.rvp===lv));
  if(!W.length)return;const pl=plan(),cap=+S.maxRev>=9999?'上限なし':`1日${S.maxRev}語まで`;
  document.getElementById('rvPrev').innerHTML=`記憶率${Math.round(S.target*100)}%・${cap}${lv<0?'（細かく設定中）':''}<br>今日の復習 <b>あと${pl.due.length}語</b>${pl.dn?`（解いた${pl.dn}語）`:''}・明日の予定 <b>${pl.tomorrow}語</b>`}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-rvp]');if(!b)return;
  const o=RVP[+b.dataset.rvp];S.target=o.target;S.maxRev=o.maxRev;S.mt=Date.now();saveMeta();syncControls();render();$('#setMsg').textContent='保存しました。'});
'''
r("function syncControls(){CTL.forEach(([id,k])=>{$('#'+id).value=S[k]})}",
  "function syncControls(){CTL.forEach(([id,k])=>{$('#'+id).value=S[k]});renderRev()}"+JS)
r("function render(){setExam();setDone();","function render(){setExam();setDone();if(document.getElementById('rvSeg'))setTimeout(renderRev,0);")
# 既定値
r("target:.9,maxRev:200,","target:.9,maxRev:200,rvPer:30,")
open(p,'w',encoding='utf8').write(s);print('ok')

# 中学英単語も外せるように（2026-12-23 本人「中学英単語も消せるようにして」）: このアプリの「中学基本」レベル(lv A, 809語)を、終えた単語帳の先頭に1冊として出す
s=open(p,encoding='utf8').read()
r("function setDone(){DONE=new Set();",
  "function setDone(){if(W.length&&!BOOKS.jh){BOOKS={jh:{n:'中学英単語（このアプリの中学基本レベル）',ids:W.filter(w=>w.lv==='A').map(w=>w.id)},...BOOKS};setTimeout(()=>typeof renderBooks==='function'&&renderBooks(),0)}DONE=new Set();")
r("fetch('books.json').then(r=>r.ok?r.json():{}).then(j=>{BOOKS=j||{};",
  "fetch('books.json').then(r=>r.ok?r.json():{}).then(j=>{BOOKS={...(BOOKS.jh?{jh:BOOKS.jh}:{}),...(j||{})};")
open(p,'w',encoding='utf8').write(s);print('ok2')
