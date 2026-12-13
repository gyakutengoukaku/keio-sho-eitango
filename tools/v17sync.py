# v17: 端末間同期（公開版向け）。本人のGitHubの非公開Gistに学習記録を置き、スマホとiPadで同じトークンを入れるだけで同期
# アーティファクト版は Claude のクラウド保存(db)で既に同期されるので、こちらはdbが使えないときだけ表示・動作
p='/home/user/keio/index.html'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)

UI='''<div class="grp" id="ghGrp" hidden>スマホとiPadで同期<span id="ghInfo">GitHubの非公開メモ（Gist）に学習記録を置いて、どの端末でも同じ記録で続けられます。最初に1回だけ「同期用のキー」を作って、使う端末すべてに同じキーを貼りつけます。</span>
<div id="ghOff"><ol class="ghs"><li><a href="https://github.com/settings/tokens/new?scopes=gist&amp;description=keiosho-sync" target="_blank" rel="noopener">キーを作るページを開く</a>（GitHubにログイン）</li><li>「Expiration」を <b>No expiration</b> にして、一番下の緑の「Generate token」を押す</li><li>出てきた <b>ghp_</b> で始まる文字をコピーして、下に貼る</li></ol>
<input id="ghTok" class="ghin" type="password" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="ghp_… を貼りつけ"><div class="bkup"><button id="ghOn">同期を始める</button></div></div>
<div id="ghOnBox" hidden><p class="ghst" id="ghSt"></p><div class="bkup"><button id="ghNow">今すぐ同期</button><button id="ghStop">この端末の同期をやめる</button></div></div></div>
<div class="grp">記録のバックアップ'''
rep('<div class="grp">記録のバックアップ',UI)
rep('.bkup{display:grid;grid-template-columns:1fr 1fr;gap:8px}','.bkup{display:grid;grid-template-columns:1fr 1fr;gap:8px}\n.ghs{margin:2px 0 8px;padding-left:1.3em;font-weight:400;font-size:14px;line-height:1.7}.ghs a{color:var(--kb);font-weight:700;text-decoration:underline}\n.ghin{width:100%;min-height:46px;border:1.5px solid var(--line);border-radius:12px;padding:0 12px;font-size:16px;background:var(--bg);color:var(--ink);box-sizing:border-box;margin-bottom:8px}\n.ghst{margin:0 0 8px;font-weight:400;font-size:14px;color:var(--sub)}\n#ghOnBox .bkup,#ghOff .bkup{grid-template-columns:1fr 1fr}#ghOff .bkup{grid-template-columns:1fr}')

JS=r'''
/* ---------- v17 端末間同期（GitHub Gist） ---------- */
const GHT='keiosho_ghtok',GHI='keiosho_ghid',GHD='keiosho-sync (慶應商 英単語の学習記録)',GHF='keiosho.json';
let ghBusy=false,ghTimer=null,ghLast=0,ghUse=false;
const ghTok=()=>{try{return localStorage.getItem(GHT)||''}catch(e){return ''}};
async function gh(path,opt){opt=opt||{};const r=await fetch('https://api.github.com'+path,{method:opt.method||'GET',cache:'no-store',headers:Object.assign({Authorization:'Bearer '+ghTok(),Accept:'application/vnd.github+json'},opt.body?{'Content-Type':'application/json'}:{}),body:opt.body});if(!r.ok){const e=new Error('gh '+r.status);e.status=r.status;throw e}return r.json()}
function ghPack(){return {app:LS,v:1,at:Date.now(),P,S,ST:{days:ST.days,bins:ST.bins,g:ST.g,stages:ST.stages,skip:ST.skip,miss:ST.miss,fb:ST.fb||null,diag:ST.diag||null,ord:ST.ord||0,kako:ST.kako||{},rst:ST.rst||0}}}
function ghMerge(o){if(!o||o.app!==LS)return;const m=o.ST||{};const rl=ST.rst||0,rr=m.rst||0;
  if(rr>rl){for(const k of Object.keys(P))if((P[k].t||0)<rr)delete P[k];ST.days={};ST.bins={};ST.g=1;ST.stages={};ST.skip={};ST.miss=[];ST.fb=null;ST.diag=null;ST.rst=rr}
  const R=Math.max(rl,rr);
  for(const [k,v] of Object.entries(o.P||{})){if(!v||(v.t||0)<R)continue;const l=P[k];if(!l||(v.t||0)>(l.t||0))P[k]=v}
  if(rr>=rl){for(const [d,v] of Object.entries(m.days||{})){const l=ST.days[d];if(!l||(v.n||0)>(l.n||0))ST.days[d]=v}
    let n1=0,n2=0;for(const v of Object.values(ST.bins||{}))n1+=v.n||0;for(const v of Object.values(m.bins||{}))n2+=v.n||0;if(n2>n1){ST.bins=m.bins;ST.g=m.g||ST.g}
    if((m.ord||0)===(ST.ord||0)){for(const [k,v] of Object.entries(m.stages||{}))ST.stages[k]=Math.max(ST.stages[k]||0,v);Object.assign(ST.skip,m.skip||{})}
    const mm=new Map();[...(m.miss||[]),...ST.miss].forEach(x=>{const q=mm.get(x.id);if(!q||(x.d||'')>(q.d||'')||((x.d||'')===(q.d||'')&&(x.n||0)>(q.n||0)))mm.set(x.id,x)});
    ST.miss=[...mm.values()].sort((a,b)=>(b.d||'').localeCompare(a.d||'')).slice(0,300);
    if(m.diag&&(!ST.diag||m.diag>ST.diag))ST.diag=m.diag;
  }
  ST.kako=ST.kako||{};for(const [y,v] of Object.entries(m.kako||{})){if(!ST.kako[y]||(v.at||0)>(ST.kako[y].at||0))ST.kako[y]=v}
  if(o.S&&(o.S.mt||0)>(S.mt||0)){const keep={kt:S.kt};Object.assign(S,o.S);if(keep.kt)S.kt=keep.kt}
}
async function ghFind(){let id='';try{id=localStorage.getItem(GHI)||''}catch(e){}if(id)return id;
  for(let pg=1;pg<=10;pg++){const L=await gh('/gists?per_page=100&page='+pg);const g=L.find(x=>x.description===GHD&&x.files&&x.files[GHF]);if(g){id=g.id;break}if(L.length<100)break}
  if(!id){const g=await gh('/gists',{method:'POST',body:JSON.stringify({description:GHD,public:false,files:{[GHF]:{content:JSON.stringify(ghPack())}}})});id=g.id}
  try{localStorage.setItem(GHI,id)}catch(e){}return id}
async function ghSync(why){if(!ghTok()||ghBusy||!W.length)return;ghBusy=true;ghStatus('同期中…');
  try{const id=await ghFind();const g=await gh('/gists/'+id);const f=g.files&&g.files[GHF];
    if(f){const txt=f.truncated?await (await fetch(f.raw_url,{cache:'no-store'})).text():f.content;try{ghMerge(JSON.parse(txt))}catch(e){}}
    migrate();initStages();saveLocal();
    await gh('/gists/'+id,{method:'PATCH',body:JSON.stringify({files:{[GHF]:{content:JSON.stringify(ghPack())}}})});
    ghLast=Date.now();try{localStorage.setItem('keiosho_ghlast',String(ghLast))}catch(e){}
    ghStatus();if(why!=='bg'&&!$('#study').classList.contains('on'))render();
  }catch(e){if(e.status===404){try{localStorage.removeItem(GHI)}catch(_){}}ghStatus(e.status===401?'キーが無効になっています。作り直して貼り直してください':'同期できませんでした（電波を確認）。この端末には保存済みです')}
  ghBusy=false}
function ghStatus(msg){const on=!!ghTok();const st=$('#ghSt');
  if(!msg){const t=ghLast||+(localStorage.getItem('keiosho_ghlast')||0);msg=t?`同期オン。最後に同期：${new Date(t).toLocaleString('ja-JP',{month:'numeric',day:'numeric',hour:'2-digit',minute:'2-digit'})}`:'同期オン'}
  if(st)st.textContent=msg; if(ghUse&&on)setSync(msg.startsWith('同期オン')?'記録はスマホ・iPadと同期されます':msg)}
function ghUI(){const g=$('#ghGrp');if(!g)return;g.hidden=!ghUse;const on=!!ghTok();$('#ghOff').hidden=on;$('#ghOnBox').hidden=!on;if(on)ghStatus()}
function ghSoon(){if(!ghUse||!ghTok())return;clearTimeout(ghTimer);ghTimer=setTimeout(()=>ghSync('bg'),20000)}
function ghStart(){ghUse=true;ghUI();if(ghTok())ghSync()}
document.addEventListener('visibilitychange',()=>{if(!ghUse||!ghTok())return;if(document.visibilityState==='hidden'){clearTimeout(ghTimer);ghSync('bg')}else if(Date.now()-ghLast>30000)ghSync()});
document.addEventListener('click',e=>{const t=e.target.closest&&e.target.closest('#ghOn,#ghNow,#ghStop');if(!t)return;
  if(t.id==='ghOn'){const v=($('#ghTok').value||'').trim();if(!/^(ghp_|github_pat_)[A-Za-z0-9_]{20,}$/.test(v)){toast('ghp_ で始まるキーを貼りつけてください');return}
    try{localStorage.setItem(GHT,v);localStorage.removeItem(GHI)}catch(_){}$('#ghTok').value='';ghUI();ghSync().then(()=>{if(ghTok()&&ghLast)toast('同期を始めました。ほかの端末にも同じキーを貼ってください')});return}
  if(t.id==='ghNow'){ghSync();return}
  if(t.id==='ghStop'){try{localStorage.removeItem(GHT);localStorage.removeItem(GHI)}catch(_){}ghUI();setSync('この端末にだけ保存しています');toast('この端末の同期をやめました（記録はこの端末に残ります）');return}
});
'''
rep('async function connect(){',JS+'\nasync function connect(){')
# dbが使えないときだけGist同期を使う
rep("if(!db||!user){setSync('この画面ではクラウド保存が使えないため、この端末にだけ保存します');return}","if(!db||!user){setSync('この画面ではクラウド保存が使えないため、この端末にだけ保存します');ghStart();return}")
rep("}catch(e){setSync('この端末にだけ保存しています')}\n}","}catch(e){setSync('この端末にだけ保存しています');ghStart()}\n}")
# 変更のたびに少し待ってから同期
rep("function saveLocal(){try{localStorage.setItem(LS,JSON.stringify({P,S,ST}))}catch(e){}}","function saveLocal(){try{localStorage.setItem(LS,JSON.stringify({P,S,ST}))}catch(e){}try{ghSoon()}catch(e){}}")
# リセットを他端末にも伝える
rep("reset:()=>{const b=$('#reset');if(b.dataset.c){P={};","reset:()=>{const b=$('#reset');if(b.dataset.c){P={};ST.rst=Date.now();")
open(p,'w').write(s); print('ok')
