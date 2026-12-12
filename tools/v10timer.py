# v10: 4択に制限時間（既定3秒・2秒/5秒/なし切替）。時間切れは「わからない」扱い。
# 根拠: 慶應商の英語は90分で英文約5,600語(2024-26年度)。読解に60分使うと毎分約95語が最低ライン、見直し込みで毎分150語(1語0.4秒)が目標
p='index.html';s=open(p,encoding='utf-8').read()
# 設定の既定値
s=s.replace("hide:true,engine:'device'}","hide:true,tl:3,engine:'device'}",1)
# ボタン
s=s.replace('<button data-tg="hide" aria-pressed="false">','<button data-tl="1" aria-pressed="true" id="tlBtn">制限3秒</button><button data-tg="hide" aria-pressed="false">',1)
# 表示時にタイマーバー
s=s.replace("<div class=\"choices${S.hide?' hid':''}\">","<div class=\"tbar\"><i id=\"tbarI\"></i></div><div class=\"choices${S.hide?' hid':''}\">",1)
s=s.replace("  $('#acts').innerHTML=''; shownAt=performance.now();\n","  $('#acts').innerHTML=''; shownAt=performance.now(); if(!S.hide)startTimer();\n",1)
s=s.replace("function revealChoices(){const c=$('.choices.hid');if(c){c.classList.remove('hid');shownAt=performance.now()}}",
"""function revealChoices(){const c=$('.choices.hid');if(c){c.classList.remove('hid');shownAt=performance.now();startTimer()}}
let tlSeq=0;
function startTimer(){const my=++tlSeq,b=$('#tbarI');if(!S.tl||!b){if(b)b.parentNode.style.visibility='hidden';return}
  b.style.transition='none';b.style.width='100%';void b.offsetWidth;b.style.transition=`width ${S.tl}s linear`;b.style.width='0%';
  setTimeout(()=>{if(my!==tlSeq||answered||phase!=='test')return;const k=$('.idk button');if(k){answer(k);const f=$('.tcard .fb');if(f)f.insertAdjacentHTML('afterbegin','<p class="tout">時間切れ（目標：見た瞬間に意味が浮かぶ）</p>')}},S.tl*1000)}
function tlLabel(){return S.tl?`制限${S.tl}秒`:'制限なし'}""",1)
# 回答時にタイマー停止、ランクAは制限時間内のみ
s=s.replace("if(answered)return; answered=true; hideSeq++; revealChoices();","if(answered)return; answered=true; hideSeq++; tlSeq++; revealChoices(); tlSeq++; {const b=$('#tbarI');if(b){b.style.transition='none';b.style.width=getComputedStyle(b).width}}",1)
s=s.replace("&&ms<4000){P[w.id].r='A'","&&ms<(S.tl?S.tl*1000:4000)){P[w.id].r='A'",1)
# ボタンのクリック処理
s=s.replace("  if(t.dataset.tg){","  if(t.dataset.tl){const o=[3,2,5,0];S.tl=o[(o.indexOf(S.tl)+1)%o.length];setOpt('tl',S.tl);t.textContent=tlLabel();t.setAttribute('aria-pressed',S.tl?'true':'false');toast(S.tl?`4択の制限時間：${S.tl}秒（${S.tl<=2?'慶應の速読レベル':S.tl<=3?'標準':'ゆっくり'}）`:'制限時間なし');return}\n  if(t.dataset.tg){",1)
s=s.replace('</style>\n</body>','''
/* v10 timer */
.tbar{height:5px;border-radius:3px;background:var(--line);overflow:hidden;margin-top:auto}
.tbar i{display:block;height:100%;width:100%;background:linear-gradient(90deg,var(--kr),var(--ky))}
.tcard .tbar+.choices{margin-top:8px!important}
.tcard.ans .tbar{display:none}
.tout{margin:0 0 6px;font-size:12px;color:var(--kr);font-weight:700}
''' + '</style>\n</body>',1)
open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read()
s=s.replace("  $$('[data-tg]').forEach(b=>b.setAttribute('aria-pressed',!!S[b.dataset.tg]));","  $$('[data-tg]').forEach(b=>b.setAttribute('aria-pressed',!!S[b.dataset.tg]));\n  {const b=$('#tlBtn');if(b){if(S.tl===undefined)S.tl=3;b.textContent=tlLabel();b.setAttribute('aria-pressed',!!S.tl)}}",1)
s=s.replace("（選択肢は${S.hide?'1.5秒隠れます':'すぐ表示'}）。","（選択肢は${S.hide?'1.5秒隠れます':'すぐ表示'}・${S.tl?'答えは'+S.tl+'秒以内':'制限時間なし'}）。",1)
open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read()
o="覚えた語（ランクA・B）が、過去問の英文に出る単語の延べ何%にあたるか。</p>"
assert o in s
s=s.replace(o,o+"<h3 class=\"h2\" style=\"margin-top:16px\">必要な読む速さ</h3><p class=\"cnt\">2024〜2026年度の英文は1年分で約5,600語（設問の英語を含む）。試験時間90分のうち60分を読むのに使うとしても、毎分約95語が最低ライン。見直しや迷う時間を考えると毎分150語（1語0.4秒）が目安です。単語は「見た瞬間に意味が浮かぶ」状態にするため、4択は既定で3秒の制限時間（慣れたら2秒）にしています。</p>",1)
open(p,'w',encoding='utf-8').write(s)
