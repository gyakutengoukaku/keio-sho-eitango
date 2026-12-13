# v15: 過去問演習タブ（年度一覧・得点記録・90分タイマー・詰まった単語の登録・その年度の単語で予習）
# 1) words.json に yb（出題年度のビット列, bit i = 1996+i）を追加  2) index.html に画面とJSを追加
import json,sys
A=json.load(open('/home/user/keio/allrows.json'))
L={}
for r in A:
    ys=[int(y) for y in str(r[7]).split(', ') if y.strip().isdigit()]
    L.setdefault(str(r[1]).lower(),set()).update(ys)
def yb_of(w):
    k=w['w'].lower(); s=L.get(k) or L.get(k.rstrip('s')) or set()
    if not s and w.get('ky','').isdigit(): s={int(w['ky'])}
    return sum(1<<(y-1996) for y in s if 1996<=y<=2026)
for p in sys.argv[1:]:
    W=json.load(open(p))
    for w in W: w['yb']=yb_of(w)
    json.dump(W,open(p,'w'),ensure_ascii=False,separators=(',',':'))
    print(p,sum(1 for w in W if w['yb']),len(W))

p='/home/user/keio/index.html'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)

# nav: 6 tabs
rep('.tabs .in{display:grid;grid-template-columns:repeat(5,minmax(0,1fr))','.tabs .in{display:grid;grid-template-columns:repeat(6,minmax(0,1fr))')
rep('<button data-v="miss">','<button data-v="kako"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/><path d="M9 12h7M9 16h5"/></svg>過去問</button>\n<button data-v="miss">')

CSS='''<style>
.ktm{margin-top:14px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px}
.ktm .tt{display:flex;align-items:baseline;justify-content:space-between;gap:8px}
.ktm .tt b{font:800 34px Inter,sans-serif;letter-spacing:.02em;color:var(--ink)}
.ktm .tt b.ov{color:var(--kr)}
.ktm .tt small{color:var(--sub);font-size:13px}
.ktm .bb{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.ktm .bb button,.kbtn{min-height:40px;padding:0 14px;border-radius:12px;font-weight:800;background:var(--navy);color:#fff;font-size:14px}
.ktm .bb button.sub,.kbtn.sub{background:var(--card);color:var(--ink);border:1px solid var(--line);font-weight:700}
.ksum{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:12px}
.ksum div{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 12px}
.ksum b{display:block;font:800 22px Inter,sans-serif}.ksum span{font-size:12px;color:var(--sub)}
.klist{list-style:none;margin:14px 0 0;padding:0}
.klist li{display:grid;grid-template-columns:64px minmax(0,1fr) auto;gap:2px 12px;align-items:center;padding:11px 4px;border-bottom:1px solid var(--line);cursor:pointer}
.klist .y{font:800 20px Inter,sans-serif;grid-row:1/span 2}
.klist .y small{display:block;font:600 11px sans-serif;color:var(--sub)}
.klist .i{font-size:13px;color:var(--sub)}
.klist .bar{height:5px;background:var(--line);border-radius:3px;overflow:hidden}.klist .bar i{display:block;height:100%;background:var(--B)}
.klist .ks{grid-row:1/span 2;grid-column:3;text-align:right;font:800 18px Inter,sans-serif}
.klist .ks.k0{font:600 12px sans-serif;color:var(--sub)}
.klist .ks small{display:block;font:600 11px sans-serif;color:var(--sub)}
.kh{margin:6px 0 2px}.kh h2{margin:0;font-size:26px}.kh p{margin:2px 0 0;color:var(--sub);font-size:13px}
.kbox{margin-top:14px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px}
.kbox h3{margin:0 0 8px;font-size:16px}
.kbox .note{color:var(--sub);font-size:13px;margin:0 0 10px}
.kf{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.kf label{display:grid;gap:3px;font-size:12px;color:var(--sub)}
.kf input,.kq,.kmemo,.kcm{width:100%;min-height:42px;border:1px solid var(--line);border-radius:10px;padding:0 10px;font-size:16px;background:var(--bg);color:var(--ink);box-sizing:border-box}
.kmemo{min-height:60px;padding:8px 10px;margin-top:8px;font-family:inherit}
.katt{list-style:none;margin:10px 0 0;padding:0;font-size:14px}
.katt li{display:flex;gap:10px;align-items:center;padding:6px 0;border-top:1px solid var(--line)}
.katt li b{font:800 16px Inter,sans-serif}.katt li span{color:var(--sub);flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.kx{min-width:32px;min-height:32px;border-radius:8px;color:var(--sub);background:transparent;font-size:16px}
.kres{list-style:none;margin:6px 0 0;padding:0}
.kres li{display:flex;align-items:center;gap:10px;padding:8px 2px;border-bottom:1px solid var(--line)}
.kres li .w{font:700 17px Inter,sans-serif}.kres li .m{color:var(--sub);font-size:14px;flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.kres li button{min-height:34px;padding:0 12px;border-radius:10px;background:var(--kr);color:#fff;font-weight:800;font-size:13px}
.kres li.on button{background:var(--line);color:var(--sub)}
.kreg li{cursor:pointer}.kres li button.kx{background:transparent;color:var(--sub);padding:0 6px;font-weight:600;font-size:18px}.kreg li .src{font-size:11px;color:var(--sub)}
.kbb{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.kwc{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px;max-height:260px;overflow:auto}
.kwc button{padding:4px 9px;border-radius:9px;border:1px solid var(--line);background:var(--bg);font:600 14px Inter,sans-serif;color:var(--ink)}
.kwc button.k{background:color-mix(in srgb,var(--B) 22%,transparent)}.kwc button.x{background:color-mix(in srgb,var(--C) 22%,transparent)}
.ktp{position:fixed;bottom:calc(env(safe-area-inset-bottom) + 68px);right:10px;z-index:16;background:var(--navy);color:#fff;border-radius:999px;padding:6px 12px;font:800 14px Inter,sans-serif;box-shadow:0 4px 14px rgba(0,0,0,.25);display:none}
.ktp.on{display:block}.ktp.ov{background:var(--kr)}
.study.on~.ktp{display:none}
</style>
<button class="ktp" id="ktp" aria-label="過去問タイマー"></button>
<section class="view" id="v-kako"><div class="wrap" style="padding-bottom:80px">
<div class="sec"><h2>過去問演習</h2><p style="margin:0;color:var(--sub);font-size:14px">年度を選んで、時間を計って解く → 得点を記録 → 詰まった単語をその場で登録。登録した語はミス帳と復習に入ります。</p></div>
<div class="ksum" id="ksum"></div>
<ul class="klist" id="klist"></ul>
</div></section>
<section class="view" id="v-ky"><div class="wrap" style="padding-bottom:80px" id="kyBody"></div></section>
'''
rep('<section class="view" id="v-miss">',CSS+'<section class="view" id="v-miss">')

JS=r'''
/* ---------- v15 過去問演習 ---------- */
const KY0=1996,KY1=2026;
const kyr=y=>{ST.kako=ST.kako||{};return ST.kako[y]||(ST.kako[y]={att:[],ids:[],cw:[],at:0})};
const kTouch=y=>{kyr(y).at=Date.now();saveMeta()};
const kInY=(w,y)=>w&&w.yb&&((w.yb/Math.pow(2,y-KY0))|0)%2===1;
function kForm(y){return y>=2019?'8大問（長文3題・文法・語彙・短文・語形・名詞化）＝今と同じ形式':y>=2017?'7大問':''}
function kWords(y,all){return W.filter(w=>kInY(w,y)&&(all||w.lv==='C'||w.lv==='D'))}
const kKnown=id=>{const r=st(id).r;return r==='A'||r==='B'};
function kBest(R){if(!R.att.length)return null;return R.att.reduce((a,b)=>(b.sc/b.mx)>(a.sc/a.mx)?b:a)}
let KFORM=null;
function kForms(){if(KFORM)return KFORM;KFORM=new Map();RAW.forEach(w=>{if(!w)return;const k=w.w.toLowerCase();if(!KFORM.has(k)||KFORM.get(k)!==w.id&&RAW[KFORM.get(k)].w.toLowerCase()!==k)KFORM.set(k,w.id);(w.f||'').split(', ').forEach(f=>{f=f.trim().toLowerCase();if(f&&!KFORM.has(f))KFORM.set(f,w.id)})});return KFORM}
function kSearch(q){q=q.trim().toLowerCase().replace(/[^a-z\-' ]/g,'');if(!q)return[];const F=kForms(),out=[];const add=id=>{if(id!=null&&!out.includes(id))out.push(id)};
  add(F.get(q));
  [[/ies$/,'y'],[/ied$/,'y'],[/es$/,''],[/s$/,''],[/ed$/,''],[/ed$/,'e'],[/d$/,''],[/ing$/,''],[/ing$/,'e'],[/ly$/,''],[/ily$/,'y'],[/er$/,''],[/est$/,'']].forEach(([r,t])=>{if(r.test(q))add(F.get(q.replace(r,t)))});
  if(q.length>=2)for(const w of W){if(out.length>=8)break;if(w.w.toLowerCase().startsWith(q))add(w.id)}
  return out.slice(0,8)}
/* タイマー */
const kEl=()=>{const t=S.kt;return t?(t.acc||0)+(t.st?Date.now()-t.st:0):0};
const mmss=ms=>{const s=Math.floor(Math.abs(ms)/1000);return (ms<0?'+':'')+Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
function kTick(){const t=S.kt,p=$('#ktp');if(!p)return;const vis=t&&(t.st||t.acc);
  if(vis){const rem=t.lim*60000-kEl();p.textContent=`⏱ ${t.y} ${t.st?'':'⏸ '}${mmss(rem)}`;p.classList.toggle('ov',rem<0);
    if(t.st&&rem<=0&&!t.rang){t.rang=1;saveLocal();try{navigator.vibrate&&navigator.vibrate([300,150,300])}catch(e){}toast('90分たちました')}}
  p.classList.toggle('on',!!vis&&!$('#v-ky').classList.contains('on'));
  const b=$('#ktBig');if(b&&t){const rem=t.lim*60000-kEl();b.textContent=mmss(rem);b.classList.toggle('ov',rem<0)}}
setInterval(kTick,1000);
function kTimer(op,y){const t=S.kt;
  if(op==='start'){S.kt={y,st:Date.now(),acc:0,lim:90}}
  else if(op==='pause'&&t&&t.st){t.acc+=Date.now()-t.st;t.st=0}
  else if(op==='resume'&&t&&!t.st){t.st=Date.now()}
  else if(op==='reset'){S.kt=null}
  saveLocal();kyear(KYV);kTick()}
/* 一覧 */
function kakoView(){
  const ys=[];for(let y=KY1;y>=KY0;y--)ys.push(y);
  const K=ST.kako||{};const done=ys.filter(y=>K[y]&&K[y].att&&K[y].att.length);
  const pct=done.map(y=>{const b=kBest(K[y]);return b.sc/b.mx*100});
  const reg=ys.reduce((a,y)=>a+(K[y]?(K[y].ids.length+K[y].cw.length):0),0);
  $('#ksum').innerHTML=`<div><b>${done.length}<small style="font-size:13px">/31</small></b><span>解いた年度</span></div><div><b>${pct.length?Math.round(pct.reduce((a,b)=>a+b,0)/pct.length)+'<small style="font-size:13px">%</small>':'—'}</b><span>平均得点率</span></div><div><b>${reg}</b><span>登録語</span></div>`;
  $('#klist').innerHTML=ys.map(y=>{const R=K[y],b=R&&kBest(R),ws=kWords(y),kn=ws.filter(w=>kKnown(w.id)).length,n=R?R.ids.length+R.cw.length:0;
    return `<li data-ky="${y}"><span class="y">${y}<small>${y>=2019?'現行形式':''}</small></span><span class="i">重要語 ${kn}/${ws.length} 覚えた${n?` ・ 登録 ${n}語`:''}</span><span class="bar"><i style="width:${ws.length?kn/ws.length*100:0}%"></i></span><span class="ks${b?'':' k0'}">${b?`${Math.round(b.sc/b.mx*100)}%<small>${b.sc}/${b.mx}点</small>`:'未'}</span></li>`}).join('');
}
/* 年度ページ */
let KYV=KY1, KOPT={all:0,unk:1};
function kyear(y){KYV=y;if(!$('#v-ky').classList.contains('on'))return;const R=kyr(y),t=S.kt;
  const mine=t&&t.y===y&&(t.st||t.acc), other=t&&t.y!==y&&(t.st||t.acc);
  const tm=mine?`<div class="tt"><b id="ktBig"></b><small>${t.st?'計測中':'一時停止中'}・90分</small></div><div class="bb">${t.st?'<button data-kt="pause">一時停止</button>':'<button data-kt="resume">再開</button>'}<button class="sub" data-kt="fill">終了して記録へ</button><button class="sub" data-kt="reset">リセット</button></div>`
    :`<div class="tt"><b>90:00</b><small>本番は90分</small></div><div class="bb"><button data-kt="start">タイマー開始</button></div>${other?`<p class="note" style="margin:8px 0 0">いま ${t.y}年度 のタイマーが動いています。開始すると置きかわります。</p>`:''}`;
  const ws=kWords(y,KOPT.all), tgt=ws.filter(w=>!KOPT.unk||!kKnown(w.id)), kn=ws.filter(w=>kKnown(w.id)).length;
  const regIds=R.ids.filter(id=>RAW[id]);
  $('#kyBody').innerHTML=`<button class="bk" data-v="kako">← 年度一覧</button>
  <div class="kh"><h2>${y}年度</h2><p>商学部 英語・90分・200点${kForm(y)?' ・ '+kForm(y):''}</p></div>
  <div class="ktm">${tm}</div>
  <div class="kbox"><h3>詰まった単語を登録</h3><p class="note">解きながら、わからなかった語を打ちこむだけ。変化形（went, studies など）でも見つかります。登録した語はミス帳に入り、明日から復習に出ます。</p>
    <input class="kq" id="kq" type="search" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="英単語を入力" aria-label="詰まった単語">
    <ul class="kres" id="kres"></ul>
    ${regIds.length||R.cw.length?`<h3 style="margin-top:14px">この年度で登録した語（${regIds.length+R.cw.length}）</h3><ul class="kres kreg">${regIds.map(id=>`<li data-det="${id}"><span class="w">${esc(RAW[id].w)}</span><span class="m">${esc(first(RAW[id].m))}</span><button class="kx" data-kdel="${id}" aria-label="登録を外す">×</button></li>`).join('')}${R.cw.map((c,i)=>`<li><span class="w">${esc(c.w)}</span><span class="m">${esc(c.m||'')} <span class="src">（自分で追加）</span></span><button class="kx" data-kcdel="${i}" aria-label="登録を外す">×</button></li>`).join('')}</ul>
    ${regIds.length?`<div class="kbb"><button class="kbtn" data-kgo="reg:flash">カードで覚える</button><button class="kbtn sub" data-kgo="reg:quiz">4択テスト</button></div>`:''}`:''}
  </div>
  <div class="kbox"><h3>得点を記録</h3>
    <div class="kf"><label>得点<input id="kSc" type="number" inputmode="numeric" min="0" max="999"></label><label>満点<input id="kMx" type="number" inputmode="numeric" value="200"></label><label>時間（分）<input id="kMin" type="number" inputmode="numeric" value="${mine?Math.round(kEl()/60000)||'':''}"></label></div>
    <textarea class="kmemo" id="kMemo" placeholder="メモ（例：長文IIで時間切れ、VIIの語形が弱い）"></textarea>
    <div class="kbb"><button class="kbtn" data-kgo="save">記録する</button></div>
    ${R.att.length?`<ul class="katt">${R.att.map((a,i)=>`<li><b>${a.sc}/${a.mx}</b><span>${Math.round(a.sc/a.mx*100)}%・${esc(a.d.slice(5).replace('-','/'))}${a.min?'・'+a.min+'分':''}${a.memo?'・'+esc(a.memo):''}</span><button class="kx" data-kadel="${i}" aria-label="記録を消す">×</button></li>`).join('')}</ul>`:''}
  </div>
  <div class="kbox"><h3>この年度に出た単語</h3><p class="note">${KOPT.all?'全レベル':'入試標準・難関'} ${ws.length}語のうち、覚えた語 ${kn}語。解く前の予習にも、解いた後の確認にも。</p>
    <div class="chips"><button data-kopt="all:0" aria-pressed="${!KOPT.all}">標準・難関</button><button data-kopt="all:1" aria-pressed="${!!KOPT.all}">全レベル</button><button data-kopt="unk:1" aria-pressed="${!!KOPT.unk}">まだの語だけ</button><button data-kopt="unk:0" aria-pressed="${!KOPT.unk}">すべて</button></div>
    <div class="kbb"><button class="kbtn" data-kgo="yr:quiz"${tgt.length?'':' disabled'}>4択テスト（${Math.min(20,tgt.length)}問）</button><button class="kbtn sub" data-kgo="yr:flash"${tgt.length?'':' disabled'}>カード（${Math.min(50,tgt.length)}枚）</button></div>
    <div class="kwc">${tgt.slice(0,400).map(w=>{const r=st(w.id).r;return `<button data-det="${w.id}" class="${r==='A'||r==='B'?'k':r==='C'?'x':''}">${esc(w.w)}</button>`}).join('')}</div>
  </div>`;
  kTick();
}
function kRes(){const el=$('#kres'),q=$('#kq');if(!el||!q)return;const v=q.value.trim();if(!v){el.innerHTML='';return}
  const R=kyr(KYV),ids=kSearch(v);
  el.innerHTML=ids.map(id=>{const on=R.ids.includes(id);return `<li class="${on?'on':''}"><span class="w">${esc(RAW[id].w)}</span><span class="m">${esc(first(RAW[id].m))}</span><button data-kadd="${id}"${on?' disabled':''}>${on?'登録済み':'登録'}</button></li>`}).join('')
   +(/^[a-zA-Z][a-zA-Z\-' ]*$/.test(v)&&!ids.some(id=>RAW[id].w.toLowerCase()===v.toLowerCase())?`<li style="flex-wrap:wrap"><span class="m" style="flex-basis:100%">アプリにない語として「${esc(v)}」を登録</span><input class="kcm" id="kcm" placeholder="意味（あとで書いてもOK）" style="flex:1"><button data-kcadd="1">登録</button></li>`:'')}
function kAdd(id){const R=kyr(KYV);if(!R.ids.includes(id))R.ids.unshift(id);
  logMiss(id,-1,'ej');ST.miss[0].y=KYV;
  const t=today(),p={...st(id)};p.r='C';p.s=1;p.l=t;p.t=Date.now();p.v=2;if(!p.f)p.f=t;P[id]=p;markDirty(id);
  kTouch(KYV);toast(`${RAW[id].w} を登録（ミス帳・復習へ）`);const q=$('#kq');kyear(KYV);const q2=$('#kq');if(q2){q2.focus()}}
document.addEventListener('input',e=>{if(e.target.id==='kq')kRes()});
document.addEventListener('keydown',e=>{if(e.target.id==='kq'&&e.key==='Enter'){e.preventDefault();const b=$('#kres [data-kadd]:not([disabled])');if(b)b.click()}});
document.addEventListener('click',e=>{const t=e.target.closest&&e.target.closest('[data-ky],[data-kt],[data-kadd],[data-kdel],[data-kcadd],[data-kcdel],[data-kadel],[data-kgo],[data-kopt],#ktp');if(!t)return;
  const d=t.dataset;
  if(t.id==='ktp'){if(S.kt){KYV=S.kt.y;go('ky')}return}
  if(d.ky){KYV=+d.ky;go('ky');return}
  if(d.kt){if(d.kt==='fill'){kTimer('pause');const m=$('#kMin');if(m){m.value=Math.round(kEl()/60000);$('#kSc').focus()}return}kTimer(d.kt,KYV);return}
  if(d.kadd){e.stopPropagation();kAdd(+d.kadd);return}
  if(d.kdel){e.stopPropagation();const R=kyr(KYV);R.ids=R.ids.filter(x=>x!==+d.kdel);kTouch(KYV);kyear(KYV);return}
  if(d.kcadd){const v=$('#kq').value.trim(),R=kyr(KYV);if(v&&!R.cw.some(c=>c.w===v))R.cw.unshift({w:v,m:($('#kcm')||{}).value||''});kTouch(KYV);toast(`${v} を登録`);kyear(KYV);return}
  if(d.kcdel){const R=kyr(KYV);R.cw.splice(+d.kcdel,1);kTouch(KYV);kyear(KYV);return}
  if(d.kadel){const R=kyr(KYV);R.att.splice(+d.kadel,1);kTouch(KYV);kyear(KYV);return}
  if(d.kopt){const [k,v]=d.kopt.split(':');KOPT[k]=+v;kyear(KYV);return}
  if(d.kgo==='save'){const sc=+$('#kSc').value,mx=+$('#kMx').value||200,mn=+$('#kMin').value||0;if(!$('#kSc').value||sc<0||sc>mx){toast('得点を入れてください');return}
    const R=kyr(KYV);R.att.unshift({d:today(),sc,mx,min:mn,memo:$('#kMemo').value.trim().slice(0,200)});if(S.kt&&S.kt.y===KYV)S.kt=null;kTouch(KYV);toast(`${KYV}年度 ${sc}/${mx}点を記録しました`);kyear(KYV);return}
  if(d.kgo){const [src,mode]=d.kgo.split(':');let ids;
    if(src==='reg')ids=kyr(KYV).ids.filter(id=>RAW[id]);
    else ids=kWords(KYV,KOPT.all).filter(w=>!KOPT.unk||!kKnown(w.id)).map(w=>w.id);
    ids=shuffle(ids);if(!ids.length)return;
    if(mode==='flash')flash(ids.slice(0,50));else quiz(ids.slice(0,20),'free',`${KYV}年度の単語`,r=>afterTest(r,'テスト',null));}
});
'''
rep('/* ---------- miss view ---------- */',JS+'\n/* ---------- miss view ---------- */')

# go(): views
rep("const tab=v==='areas'||v==='area'?'home':v;","const tab=v==='areas'||v==='area'?'home':v==='ky'?'kako':v;")
rep("if(v==='list')list();","if(v==='kako')kakoView(); if(v==='ky')kyear(KYV); if(v==='list')list();")
# render(): refresh
rep("  if($('#v-miss').classList.contains('on'))missView();\n}","  if($('#v-miss').classList.contains('on'))missView();\n  if($('#v-kako').classList.contains('on'))kakoView();\n  if($('#v-ky').classList.contains('on')&&!(document.activeElement&&/^(kq|kSc|kMx|kMin|kMemo|kcm)$/.test(document.activeElement.id)))kyear(KYV);\n}")
# ミス帳の表示
rep("<span class=\"x\">${pk?","<span class=\"x\">${m.y?`${m.y}年度の過去問で登録`:pk?")
# cloud sync
rep("diag:ST.diag||null,ord:ST.ord||0}","diag:ST.diag||null,ord:ST.ord||0,kako:ST.kako||{}}")
rep("if(m.fb&&(!ST.fb||m.fb.d>ST.fb.d))ST.fb=m.fb;","ST.kako=ST.kako||{};for(const [y,v] of Object.entries(m.kako||{})){if(!ST.kako[y]||(v.at||0)>(ST.kako[y].at||0))ST.kako[y]=v}\n        if(m.fb&&(!ST.fb||m.fb.d>ST.fb.d))ST.fb=m.fb;")
open(p,'w').write(s); print('ok')
