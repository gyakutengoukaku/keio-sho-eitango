# v19: 「最高水準英単語」の書体とデザインの決まりを移す＋「覚え方」を4択と詳細に出す（本人希望 2026-12-22）
# 書体: 英単語・数字=Source Serif 4 / 見出し=Zen Old Mincho / 本文=端末標準。太さは400と600だけ。Google Fontsはやめて埋め込み
# 覚え方: words.json の k。4択では単語と選択肢の間の固定欄(#ask)に出す。答える前後で選択肢は動かさない。正解は0.8秒で次へ(タップで即)
import re,base64,sys
p='/home/user/keio/index.html'; s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# 1) Google Fonts をやめる
s=re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\n?','',s)
s=re.sub(r'<link rel="preconnect" href="https://fonts\.gstatic\.com"[^>]*>\n?','',s)
s=re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^"]*" rel="stylesheet">\n?','',s)
assert 'fonts.googleapis' not in s
# 2) 書体の置きかえ
for a,b in [('"Shippori Mincho B1",serif','var(--mi)'),("'Shippori Mincho B1',serif",'var(--mi)'),
            ('"EB Garamond",Garamond,serif','var(--ga)'),('"EB Garamond",serif','var(--ga)'),("'EB Garamond',serif",'var(--ga)'),
            ('Inter,system-ui,sans-serif','var(--en)'),('Inter,sans-serif','var(--en)'),
            ('"Zen Kaku Gothic New","Hiragino Sans",sans-serif','var(--ja)'),("'Zen Kaku Gothic New',sans-serif",'var(--ja)'),('"Zen Kaku Gothic New",sans-serif','var(--ja)'),
            ('-apple-system,BlinkMacSystemFont,"Helvetica Neue","Segoe UI",Arial,sans-serif!important','var(--en)!important'),
            ('-apple-system,Arial,sans-serif','var(--en)'),('font-family="EB Garamond,serif"','font-family="SSerifD,Georgia,serif"')]:
    s=s.replace(a,b)
for bad in ['Shippori','EB Garamond','Zen Kaku','Inter,']:
    assert bad not in s,bad
# 3) 太さは400と600だけ
s=re.sub(r'font-weight:(700|800|900)','font-weight:600',s)
s=re.sub(r'font-weight:500','font-weight:400',s)
s=re.sub(r'font:(700|800|900)( )','font:600\\2',s)
s=re.sub(r'font:500( )','font:400\\1',s)
# 4) 書体の定義（埋め込み）
D='/home/user/keio/fonts/'
b64=lambda n:base64.b64encode(open(D+n+'.woff2','rb').read()).decode()
FACE=''.join(f'@font-face{{font-family:{f};font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{b64(n)}) format("woff2")}}\n' for f,w,n in [('SSerifD',600,'ss-d'),('SSerif',400,'ss-r'),('SSerif',600,'ss-b'),('ZenM',600,'zen')])
CSS='''<style id="v19">
'''+FACE+''':root{--en:SSerif,Georgia,serif;--ga:SSerifD,Georgia,serif;--mi:ZenM,"Hiragino Mincho ProN","Yu Mincho",serif;--ja:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP","Yu Gothic UI",sans-serif}
body{-webkit-font-smoothing:antialiased}
h1,h2,h3{font-feature-settings:"palt"}
.word{font-family:var(--en)!important;font-weight:600!important;letter-spacing:0!important}
b,strong{font-weight:600}
/* 覚え方 */
.memo{margin:14px 0 18px;text-align:center;font-size:18px;color:var(--ink);text-wrap:balance}.memo h4{display:none}.memo p{margin:0;line-height:1.5;font-weight:400}
.mp{display:flex;flex-wrap:wrap;align-items:start;justify-content:center;gap:.2em .55em;margin-bottom:.4em}.mp>span{line-height:1.3}.mp b{display:inline-block;font:600 1.45em/1.15 var(--ga);padding:0 .15em;background:linear-gradient(transparent 62%,light-dark(#ffe07a,#7a6410) 62%)}.mp small{display:block;font-size:.8em;font-weight:600;color:var(--sub);margin-top:.15em}.mp i{font:600 1.3em/1.3 var(--ga);color:var(--sub)}
#sheet .mcc,.back .mcc{display:none}.memo .mcc{font-size:1.2em;font-weight:600;line-height:1.35;margin-top:.15em}.memo .mn{font-size:.85em;color:var(--sub);margin-top:.35em}
.back .memo{margin:8px 0 12px}
/* 4択：覚え方の欄は最初から確保。答える前後で選択肢・ボタンを動かさない */
.tcard .word{margin-top:6px!important}
/* 答えたら品詞と発音記号の段をたたんで、覚え方の欄を広げる（下の選択肢の位置は変わらない） */
.tcard.ans .posb,.tcard.ans .ipa{display:none!important}
.tcard .choices{gap:6px!important}
.tcard .ask{flex:1 1 0;min-height:0;width:100%;margin:4px 0 6px;overflow:hidden;display:flex;flex-direction:column;justify-content:safe center;align-items:center;font-size:16px}
.tcard .ask .q{margin:0}
.tcard .ask .memo{margin:0;padding:.1em 0;animation:fi .12s ease-out}.tcard .ask .mn{display:none}
.tcard .ask .fbx{width:100%;max-height:100%;overflow:auto;text-align:left}.tcard .ask .fbx .mean{font-size:19px;text-align:center}
@keyframes fi{from{opacity:0}}@media(prefers-reduced-motion:reduce){.tcard .ask .memo{animation:none}}
.tcard.ans .choices,.tcard.ng1 .choices{margin-top:0!important}
.tcard .choices{margin-top:0!important}
.tcard.ans .choices button:not(.ok):not(.ng){display:flex!important;opacity:1!important;color:var(--ink)}
.tcard .choices button,.tcard.ans .choices button,.tcard.ng1 .choices button{min-height:44px!important}
#study[data-ph="test"] #acts{min-height:64px}
.tcard.ans .idk{display:block!important;visibility:hidden}
.tcard.ans .tbar{display:block!important;visibility:hidden}
.tcard.ans .q{display:block}
@media(max-height:620px){.tcard .choices button,.tcard.ans .choices button,.tcard.ng1 .choices button{min-height:39px!important;padding-top:4px!important;padding-bottom:4px!important}.tcard .choices{gap:5px!important}.tcard .idk{margin-top:4px!important}.tcard .idk button{min-height:32px!important}.tcard .word{font-size:34px!important;margin:2px 0 0!important}.tcard .ipa{font-size:13px}.tcard .spk.pill{height:26px}.tcard .posb{margin:0!important}}
</style>
'''
rep('</head>',CSS+'</head>')
# 5) 覚え方の表示
JS=r'''
// 覚え方を「部品 / イメージ / 意味 / 補足」に分けて見せる（最高水準英単語と同じ）
function memo(k){const T="[A-Za-zÀ-ÿ'()/-]+(?:（[^）]*）)?";let parts=[],m=k.match(new RegExp('^('+T+'(?:＋'+T+')+)([。→]|$)')),r=k;
  if(m){parts=m[1].split('＋').map(x=>{const y=x.match(/^([^（]+)(?:（(.*)）)?$/);return[y[1],y[2]||'']});r=k.slice(m[1].length).replace(/^。/,'')}
  else if(m=k.match(/^([A-Za-zÀ-ÿ/-]+)＝([^。→]+)(。|(?=→))/)){parts=[[m[1],m[2]]];r=k.slice(m[0].length)}
  const i=r.lastIndexOf('→');let a=r,c='',n='';if(i>=0){a=r.slice(0,i);c=r.slice(i+1);const j=c.indexOf('。');if(j>=0){n=c.slice(j+1);c=c.slice(0,j)}}
  return `<div class="memo"><h4>覚え方</h4>${parts.length?`<div class="mp">${parts.map(([x,y])=>`<span><b>${esc(x)}</b>${y?`<small>${esc(y)}</small>`:''}</span>`).join('<i>＋</i>')}</div>`:''}${a?`<p>${esc(a)}</p>`:''}${c?`<p class="mcc">${esc(c)}</p>`:''}${n?`<p class="mn">${esc(n)}</p>`:''}</div>`}
function showMemo(w){const q=$('#ask');if(!q||!w.k)return;q.innerHTML=memo(w.k);const b=q.firstChild;for(let f=20;f>=12;f--){b.style.fontSize=f+'px';if(q.scrollHeight<=q.clientHeight&&b.offsetHeight<=q.clientHeight)break}}
let NXT=0;function goNext(){clearTimeout(NXT);NXT=0;RUN.i++;showQ()}
document.addEventListener('click',e=>{if(NXT&&phase==='test'&&answered&&e.target.closest&&e.target.closest('#stage')){e.stopPropagation();goNext()}},true);
'''
rep('function showQ(){',JS+'function showQ(){')
rep("function showQ(){\n","function showQ(){clearTimeout(NXT);NXT=0;\n")
rep("""${dir==='ej'?head(w)+'<div class="q">意味として正しいものは？</div>':tags(w)+`<div class="mean" style="margin-top:20px;font-size:25px">${esc(w.m)}</div><div class="q">この意味の英単語は？</div>`}""",
    """${dir==='ej'?head(w)+'<div class="ask" id="ask"><div class="q">意味として正しいものは？</div></div>':tags(w)+`<div class="mean" style="margin-top:20px;font-size:25px">${esc(w.m)}</div><div class="ask" id="ask"><div class="q">この意味の英単語は？</div></div>`}""")
rep("""  if(ok&&S.mode==='fast'){setTimeout(()=>{RUN.i++;showQ()},550)}
  else if(!ok){$('#stage').querySelector('.card').classList.add('ans','ng1');$('#acts').innerHTML=`<button class="pri full" id="nextQ">次へ</button>`}
  else{
    const tc=$('#stage').querySelector('.card');tc.classList.add('ans');tc.querySelector('.choices').insertAdjacentHTML('beforebegin',`<div class="fb">${backHTML(w,ok?S.mode:'full')}</div>`);
    $('#acts').innerHTML=`<button class="pri full" id="nextQ">次へ</button>`;
  }""","""  const tc=$('#stage').querySelector('.card');
  if(ok&&S.mode==='fast'){tc.classList.add('ans');showMemo(w);NXT=setTimeout(goNext,w.k?800:550)}
  else if(!ok){tc.classList.add('ans','ng1');showMemo(w);$('#acts').innerHTML=`<button class="pri full" id="nextQ">次へ</button>`}
  else{
    tc.classList.add('ans');const q=$('#ask');if(q){q.innerHTML=`<div class="fbx">${backHTML(w,S.mode)}</div>`}
    $('#acts').innerHTML=`<button class="pri full" id="nextQ">次へ</button>`;
  }""")
# 詳細・カード裏：意味のすぐ下に覚え方
rep("function backHTML(w,mode){\n  let h=`<div class=\"mean\">${esc(w.m)}</div>`;","function backHTML(w,mode){\n  let h=`<div class=\"mean\">${esc(w.m)}</div>${w.k?memo(w.k):''}`;")
open(p,'w',encoding='utf8').write(s); print('ok')
