# iPhone対応: safe-area / ホーム画面追加 / 読み上げ解除 / 記録のバックアップ
h=open('index.html').read()
if 'viewport-fit=cover' in h: raise SystemExit('already')
def rep(a,b,n=1):
    global h
    assert h.count(a)==n,(a,h.count(a)); h=h.replace(a,b)
rep('content="width=device-width,initial-scale=1">','''content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#001E62">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="慶應商英単語">
<meta name="format-detection" content="telephone=no">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" type="image/png" href="icon-180.png">''')
rep('</body>','''<style>
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
body{-webkit-tap-highlight-color:transparent;overscroll-behavior-y:none;padding-left:env(safe-area-inset-left);padding-right:env(safe-area-inset-right)}
button,a,label,select{touch-action:manipulation}
.study{padding-top:env(safe-area-inset-top)}
header{padding-top:env(safe-area-inset-top)}
.toast{top:calc(16px + env(safe-area-inset-top))!important}
.sheet .card{max-height:calc(100dvh - 40px - env(safe-area-inset-top))!important}
.bkup{display:grid;grid-template-columns:1fr 1fr;gap:8px}\n.bkup button{min-height:48px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);border-radius:12px;font-weight:700;font-size:15px}
</style>
</body>''')
rep('<button class="danger" id="reset">','''<div class="grp">記録のバックアップ<span>機種変更やブラウザのデータ削除に備えて、学習記録をファイルに保存・復元できます。</span><div class="bkup"><button id="bkOut">ファイルに保存</button><button id="bkIn">ファイルから復元</button></div><input type="file" id="bkFile" accept="application/json,.json" hidden></div>
<button class="danger" id="reset">''')
rep('for(let i=0;i<40;i++)dirty.add','for(let i=0;i<Math.ceil(RAW.length/100);i++)dirty.add')
rep('document.addEventListener(\'keydown\',e=>{','''// iPhone: 最初のタップで読み上げを有効化（iOSは操作なしの発話を止めるため）
(function(){let u=false;const f=()=>{if(u)return;u=true;try{const x=new SpeechSynthesisUtterance(' ');x.volume=0;speechSynthesis.speak(x)}catch(e){}};document.addEventListener('touchend',f,{once:true,passive:true});document.addEventListener('click',f,{once:true})})();
// 記録のバックアップ
document.addEventListener('click',e=>{
  const t=e.target.closest('#bkOut,#bkIn');if(!t)return;
  if(t.id==='bkIn'){$('#bkFile').click();return}
  const blob=new Blob([JSON.stringify({app:LS,at:new Date().toISOString(),P,S,ST})],{type:'application/json'});
  const name='keiosho_backup_'+new Date().toISOString().slice(0,10)+'.json';
  const file=new File([blob],name,{type:'application/json'});
  if(window.claude&&claude.use){claude.use('downloads').then(dl=>{if(dl)return dl.save({filename:name,data:blob}).then(()=>{$('#setMsg').textContent='保存しました。'},()=>{});throw 0}).catch(()=>{$('#setMsg').textContent='この画面ではファイル保存が使えません（クラウドに自動保存されています）。'});return}
  if(navigator.canShare&&navigator.canShare({files:[file]})){navigator.share({files:[file],title:name}).catch(()=>{});return}
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000);
});
document.addEventListener('change',e=>{
  if(e.target.id!=='bkFile'||!e.target.files[0])return;
  e.target.files[0].text().then(tx=>{const o=JSON.parse(tx);if(!o||o.app!==LS||!o.P)throw 0;
    P=o.P;Object.assign(S,o.S||{});Object.assign(ST,o.ST||{});S.mt=Date.now();
    for(let i=0;i<Math.ceil(RAW.length/100);i++)dirty.add('c'+pad(i));saveMeta();$('#setMsg').textContent='記録を復元しました。';render()})
  .catch(()=>{$('#setMsg').textContent='このファイルは読み込めませんでした。'});e.target.value='';
});
document.addEventListener('keydown',e=>{''')
open('index.html','w').write(h)
print('ok')
