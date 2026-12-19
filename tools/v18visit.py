# v18: 「開いた人」カウンター（アーティファクト版のみ動く。持ち主だけに人数と一覧を表示）
# db: visits/<userId> に {n, first, last, own, devs:{端末:{n,first,last}}}。名前・メールは保存せず、表示時に profiles() で引く
p='/home/user/keio/index.html'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
rep('<div class="cd" id="count"></div>','<div class="cdw"><button class="vcb" id="vcb" hidden></button><div class="cd" id="count"></div></div>')
rep('</head>','''<style>
.cdw{display:flex;flex-direction:column;align-items:flex-end;gap:2px}
.vcb{font:600 10px/1.3 sans-serif;color:#c9d2ea;background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.22);border-radius:999px;padding:2px 8px;white-space:nowrap}
.vcb.ot{background:#F1C400;color:#001E62;border-color:#F1C400;font-weight:800}
.vtbl{width:100%;border-collapse:collapse;font-size:13px;margin-top:8px}
.vtbl th{text-align:left;font-weight:700;color:var(--sub);font-size:11px;padding:4px 4px;border-bottom:1px solid var(--line)}
.vtbl td{padding:7px 4px;border-bottom:1px solid var(--line);vertical-align:top}
.vtbl td.n{text-align:right;font:700 14px Inter,sans-serif}
.vtbl small{display:block;color:var(--sub);font-size:11px;word-break:break-all}
.vtbl tr.me td{background:color-mix(in srgb,var(--B) 12%,transparent)}
.vnote{font-size:12px;color:var(--sub);margin:8px 0 0}
</style>
</head>''')
JS=r'''
/* ---------- v18 開いた人カウンター ---------- */
let VC={db:null,user:null,owner:false,me:'',rows:[]};
const devType=()=>{const u=navigator.userAgent;if(/iPad/.test(u)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1))return 'iPad';if(/iPhone|iPod/.test(u))return 'iPhone';if(/Android/.test(u))return /Mobile/.test(u)?'Androidスマホ':'Androidタブレット';return 'パソコン'};
const jst=t=>t?new Date(t).toLocaleString('ja-JP',{timeZone:'Asia/Tokyo',year:'numeric',month:'numeric',day:'numeric',hour:'2-digit',minute:'2-digit'}):'—';
function devId(){try{let d=localStorage.getItem('keiosho_devid');if(!d){d='dev_'+(crypto.randomUUID?crypto.randomUUID():Date.now().toString(36)+Math.random().toString(36).slice(2));localStorage.setItem('keiosho_devid',d)}return d}catch(e){return 'dev_unknown'}}
async function visitLog(){
  let db=null,user=null;try{db=await claude.use('db');user=await claude.use('user')}catch(e){return}
  if(!db)return; VC.db=db;VC.user=user;
  let owner=false,id='';try{owner=user?!!(await user.isOwner()):false}catch(e){}
  try{id=user?await user.id():''}catch(e){}
  const dt=devType(), now=Date.now(); VC.owner=owner;
  const path=id?'visits/'+id:'visits_dev/'+devId(); VC.me=path;
  try{let o;if(id){const sn=await db.doc(path).get();o=sn.exists?{...sn.data()}:{n:0,first:now,devs:{}}}else{try{o=JSON.parse(localStorage.getItem('keiosho_vrec')||'null')}catch(_){}o=o||{n:0,first:now,devs:{}}}
    o.n=(o.n||0)+1;o.first=o.first||now;o.last=now;o.own=owner;o.acct=!!id;
    const dv={...(o.devs||{})};const d0=dv[dt]||{n:0,first:now};dv[dt]={n:(d0.n||0)+1,first:d0.first||now,last:now};o.devs=dv;
    if(!id){try{localStorage.setItem('keiosho_vrec',JSON.stringify(o))}catch(_){}}
    await db.doc(path).set(o)}catch(e){}
  if(!owner){try{if(!localStorage.getItem('keiosho_vnote')){localStorage.setItem('keiosho_vnote','1');setTimeout(()=>toast('このアプリは、開いた記録（アカウントと端末の種類）を持ち主に残します'),2500)}}catch(e){}return}
  visitLoad();
}
async function visitLoad(){if(!VC.owner||!VC.db)return;const rows=[];
  for(const c of ['visits','visits_dev']){try{const q=await VC.db.collection(c).get();q.docs.forEach(d=>rows.push({path:c+'/'+d.id,id:d.id,acct:c==='visits',...d.data()}))}catch(e){}}
  VC.rows=rows.sort((a,b)=>(b.last||0)-(a.last||0));visitBadge()}
function visitBadge(){const b=$('#vcb');if(!b)return;if(!VC.owner){b.hidden=true;return}
  const others=VC.rows.filter(r=>!r.own).length;b.hidden=false;
  b.textContent=others?`あなた以外 ${others}人`:`開いた人 ${VC.rows.length||1}人（あなただけ）`;b.classList.toggle('ot',!!others)}
async function visitSheet(){if(!VC.owner)return;await visitLoad();
  let ps={};try{const ids=VC.rows.filter(r=>r.acct).map(r=>r.id);if(ids.length&&VC.user&&VC.user.profiles)ps=await VC.user.profiles(ids)||{}}catch(e){}
  const others=VC.rows.filter(r=>!r.own).length;
  const tr=VC.rows.map(r=>{const p=ps[r.id]||{};const who=r.own?'あなた':r.acct?(p.name||'名前のわからない人'):'アカウント不明の端末';const mail=r.acct&&!r.own&&p.email?p.email:'';
    const dv=Object.entries(r.devs||{}).sort((a,b)=>(b[1].last||0)-(a[1].last||0)).map(([k,v])=>`${esc(k)} ${v.n}回`).join('<br>');
    return `<tr class="${r.own?'me':''}"><td>${esc(who)}${mail?`<small>${esc(mail)}</small>`:''}</td><td>${dv||'—'}</td><td class="n">${r.n||0}</td><td>${esc(jst(r.first))}</td><td>${esc(jst(r.last))}</td></tr>`}).join('');
  $('#sheetCard').innerHTML=`<div class="shh"><small>あなたにだけ見えています</small><h3>開いた人 ${VC.rows.length}人${others?`（あなた以外 ${others}人）`:'（あなただけ）'}</h3></div>
  <div style="overflow-x:auto"><table class="vtbl"><thead><tr><th>だれ</th><th>端末</th><th style="text-align:right">回数</th><th>はじめて</th><th>さいご</th></tr></thead><tbody>${tr||'<tr><td colspan="5">まだ記録がありません</td></tr>'}</tbody></table></div>
  <p class="vnote">時刻は日本時間。同じアカウントなら端末が違っても1人として数えます。</p>
  <div class="sbtns" style="margin-top:12px"><button class="pri" id="closeSheet">閉じる</button></div>`;
  $('#sheet').classList.add('on')}
document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('#vcb')){e.stopPropagation();visitSheet()}},true);
setTimeout(()=>{try{visitLog()}catch(e){}},300);
'''
rep('async function connect(){',JS+'\nasync function connect(){')
open(p,'w').write(s); print('ok')
