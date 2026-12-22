# v24: 終えた単語帳の語を外す（2026-12-22 本人「すでに終えた単語帳を入れて、その単語を除去できる仕組み」）
# books.json = {key:{n:書名, ids:[このアプリの語id]}}（ukaru-eigo.com の一覧・manabitagari の EX 一覧と、つづりの完全一致で照合。語順・意味は持たない）
# 設定「終えた単語帳」でチェック → S.done=[key]。その語は覚えた扱い(網羅率に入る)・新しく出さない・復習にも出さない。ミス帳と過去問で登録した語は除外しない
p='index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)

r("const st=id=>P[id]||{r:'N'};","""let BOOKS={},DONE=new Set();const DONEP={r:'A',s:9999,l:'2999-01-01',f:'2999-01-01',dn:1};
function setDone(){DONE=new Set();(S.done||[]).forEach(k=>((BOOKS[k]||{}).ids||[]).forEach(i=>DONE.add(i)))}
const st=id=>DONE.has(id)?DONEP:(P[id]||{r:'N'});""")
r("W.filter(w=>{const p=P[w.id];return p&&p.r!=='N'&&p.l&&p.l!==t&&","W.filter(w=>{const p=P[w.id];return p&&!DONE.has(w.id)&&p.r!=='N'&&p.l&&p.l!==t&&")
r("W.filter(w=>{const p=P[w.id];return p&&p.r!=='N'&&p.l&&daysBetween(p.l,tm)","W.filter(w=>{const p=P[w.id];return p&&!DONE.has(w.id)&&p.r!=='N'&&p.l&&daysBetween(p.l,tm)")
r("stageIds(k).every(id=>P[id]&&P[id].r!=='N'&&P[id].l))ST.stages[k]=1}","stageIds(k).every(id=>{const q=st(id);return q.r!=='N'&&q.l}))ST.stages[k]=1}")
r("function quiz(ids,kind,label,done){preIds(ids);","function quiz(ids,kind,label,done){if(DONE.size&&/^(diag|free|stage|exam)$/.test(kind)){ids=ids.filter(id=>!DONE.has(id));if(!ids.length){toast('終えた単語帳の語だけなので、出す語がありません');return}}preIds(ids);")
r("function flash(ids){preIds(ids);","function flash(ids){if(DONE.size){ids=ids.filter(id=>!DONE.has(id));if(!ids.length){toast('終えた単語帳の語だけなので、出す語がありません');return}}preIds(ids);")
r("  const ids=stageIds(k); FLOW={k,first:null,","  if(DONE.size&&stageIds(k).every(id=>DONE.has(id))){ST.stages[k]=ST.stages[k]||1;ST.skip[k]=1;saveMeta();render();toast('このステージは終えた単語帳の語だけなので、クリア済みにしました');return}\n  const ids=stageIds(k).filter(id=>!DONE.has(id)); FLOW={k,first:null,")
r("function render(){setExam();","function render(){setExam();setDone();")
# 設定画面
r('<label>学年<span>','''<div class="grp" id="bkg">終えた単語帳<span>チェックした単語帳に載っている語は、覚えた語として扱い、新しく出したり復習に出したりしません（網羅率には入ります）。ミス帳と過去問で登録した語は出ます。</span><div id="bkl" class="bkl"></div></div>
<label>学年<span>''')
r('</head>','''<style id="bkcss">.bkl{display:grid;gap:6px;margin-top:8px}.bkl label{display:flex!important;align-items:center;gap:10px;min-height:48px;padding:0 12px;border:1px solid var(--line);border-radius:12px;background:var(--card);font-size:15px;font-weight:600;flex-direction:row!important}
.bkl input{width:22px;height:22px;accent-color:var(--kb);flex:none;margin:0}.bkl em{margin-left:auto;font-style:normal;font-weight:400;font-size:12px;color:var(--sub);white-space:nowrap}.bkn{font-size:13px;color:var(--sub);margin:6px 2px 0}</style>
</head>''')
JS='''
function renderBooks(){const el=document.getElementById('bkl');if(!el)return;const on=new Set(S.done||[]);
  el.innerHTML=Object.entries(BOOKS).map(([k,b])=>`<label><input type="checkbox" data-bk="${k}"${on.has(k)?' checked':''}><span>${esc(b.n)}</span><em>このアプリの${b.ids.length.toLocaleString()}語</em></label>`).join('')+`<p class="bkn" id="bkn"></p>`;
  const n=DONE.size;$('#bkn').textContent=n?`合わせて ${n.toLocaleString()}語 を外しています（全${W.length.toLocaleString()}語中）`:'単語帳のつづりと完全に一致する語だけを外します。'}
document.addEventListener('change',e=>{const c=e.target.closest&&e.target.closest('[data-bk]');if(!c)return;
  const v=[...document.querySelectorAll('[data-bk]:checked')].map(x=>x.dataset.bk);S.done=v;S.mt=Date.now();setDone();initStages();saveMeta();render();renderBooks()});
fetch('books.json').then(r=>r.ok?r.json():{}).then(j=>{BOOKS=j||{};setDone();if(W.length){initStages();render()}renderBooks()}).catch(()=>{});
'''
r("/* ---------- boot ---------- */",JS+"/* ---------- boot ---------- */")
r("  setSync(`${W.length}語・${NST}ステージを読み込みました`); connect();","  setDone(); initStages(); render(); renderBooks();\n  setSync(`${W.length}語・${NST}ステージを読み込みました`); connect();")
open(p,'w',encoding='utf8').write(s);print('ok')
