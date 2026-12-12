# v7: トップを小さく（学習ボタンがすぐ見える）+ 2027年入試の読める見込み値
import re,sys
p='index.html';s=open(p,encoding='utf-8').read()
# hero: 3つの数字を1行の小さなステータスに
a=s.index('<p class="all97" id="all97"></p>');b=s.index('<p id="hsub" class="hsub"></p>')
s=s[:a]+'''<div class="stat3">
<div class="s3 cov"><svg viewBox="0 0 120 120" class="covr" aria-hidden="true"><circle cx="60" cy="60" r="52" class="t"/><circle cx="60" cy="60" r="52" class="v" id="covArc"/></svg><div class="covt"><b id="covP">0<span>%</span></b></div></div>
<div class="s3t"><small>網羅率</small><em id="covN">0 / 0語</em></div>
<div class="s3 dl"><small>入試まで</small><b><span id="dN">0</span>日</b><em id="dDate">2/14</em></div>
<div class="s3 pj"><small>2027入試の英文</small><b id="pjMe">0%</b><em>読める見込み</em></div>
</div>
<p class="all97" id="all97"></p>
<div class="ring" id="ring"></div>
'''+s[b:]
# quote をホーム最下部へ
s=s.replace('<figure class="quote" id="quote"></figure>\n<div class="sec"><h2 class="h2">今日の学習</h2>','<div class="sec"><h2 class="h2">今日の学習</h2>',1)
s=s.replace('''</div></div>
</div>
</section>

<section class="view" id="v-areas">''','''</div></div>
<figure class="quote" id="quote"></figure>
</div>
</section>

<section class="view" id="v-areas">''',1)
# JS
s=s.replace("{const a97=Math.round(W.reduce((a,w)=>a+(w.t||0),0)/ALLTOT*100);$('#all97').innerHTML=`全${W.length.toLocaleString()}語を覚えると、過去問の英文の<b>約${a97}%</b>の単語が分かる`}",
"$('#all97').innerHTML=`全${W.length.toLocaleString()}語を覚えれば、2027年入試の英文の<b>約${PJ}%</b>が読める見込み`")
s=s.replace("const TOT=()=>ALLTOT;","""const TOT=()=>ALLTOT;
// 2027見込み: 2022〜2026年の各年で「前年までに出た語」だけで当年の英文(固有名詞除く)の何%が分かったかの平均 95.7%
const PJ=95.7, PJBT=[[2022,94.9],[2023,96.3],[2024,96.8],[2025,95.0],[2026,95.7]];
function pjOf(ids){const all=covOf(W.map(w=>w.id));return all?covOf(ids)/all*PJ:0}""")
old=s[s.index("  $('#cov2').innerHTML="):]
old=old[:old.index('\n')+1]
s=s.replace(old,"  {const m=pjOf(knownIds());$('#pjMe').textContent=(m<10&&m>0?m.toFixed(1):Math.round(m))+'%';$('#dDate').textContent=a>0?'1日'+per+'語':'2/14'}\n")
s=s.replace("$('#dN').textContent=Math.max(0,a);","$('#dN').textContent=Math.max(0,a);")
# 分析ページに見込みの根拠を追加
s=s.replace("$('#anaMe').innerHTML=`","$('#anaMe').innerHTML=`<div class=\"covtab\">${PJBT.map(([y,v])=>`<div><span>${y}年</span><span class=\"b\"><i style=\"width:${v}%\"></i></span><em>${v}%</em></div>`).join('')}</div><p class=\"cnt\">2027年入試の見込み：各年の英文（固有名詞を除く）を、その前年までの過去問に出た単語だけでどれだけ読めたかを検証。直近5年の平均は<b>${PJ}%</b>。全${W.length.toLocaleString()}語を覚えれば2027年もこの程度が読める見込みで、あなたの今の見込みは<b>${pjOf(knownIds()).toFixed(1)}%</b>です。</p>",1)
s=s.replace('</style>\n</body>','''
/* v7 compact top */
.hero2 .wrap{padding-top:8px!important;padding-bottom:10px!important}
.htop{gap:8px!important}.emb.sm{width:30px!important;height:30px!important}
.htop h2{display:none}.ltn{font-size:10px!important}
.stat3{display:grid;grid-template-columns:48px 1fr auto auto;gap:10px;align-items:center;margin:8px 0 6px}
.s3.cov{position:relative;width:48px;height:48px;max-width:none;aspect-ratio:auto}
.s3.cov .covt b{font:700 14px/1 "EB Garamond",serif!important}.s3.cov .covt b span{font-size:.7em}
.s3.cov .covr circle{stroke-width:11}
.s3t small,.s3 small{display:block;font-size:10px;opacity:.8;letter-spacing:.05em;white-space:nowrap}
.s3t em,.s3 em{display:block;font-style:normal;font-size:11px;opacity:.85;white-space:nowrap}
.s3{text-align:center;padding-left:10px;border-left:1px solid rgba(241,196,0,.3)}
.s3.cov{border:0;padding:0}
.s3 b{display:block;font:700 22px/1.1 "EB Garamond",serif;color:var(--ky)}
.s3 b span{font:inherit}
.all97{margin:4px 0 6px!important;padding:5px 8px!important;font-size:12px!important}
.all97 b{font-size:15px!important}
.hsub{display:none}
#ring{margin:0!important;font-size:12px}
#v-home .sec:first-of-type{margin-top:10px}
''' + '</style>\n</body>',1)
open(p,'w',encoding='utf-8').write(s)
# --- 第2段: さらに小さく
s=open(p,encoding='utf-8').read()
s=s.replace("2027年入試の英文の<b>約${PJ}%</b>が読める見込み`","2027年入試の英文の<b>約${PJ}%</b>が読める見込み`".replace('全',''))
s=s.replace('</style>\n</body>','''
.hd{padding-top:6px!important;padding-bottom:6px!important;min-height:0!important}
.hd h1{font-size:17px!important}.hd h1 i{font-size:13px!important}
#ring{border-radius:10px!important;margin:0!important}
#ring div{padding:4px 6px!important;display:flex;align-items:baseline;justify-content:center;gap:6px}
#ring b{font-size:17px!important}#ring b small{font-size:11px!important}
#ring span{font-size:10px!important;order:-1}
.hero2::before{inset:4px 4px 0!important}
#v-home .go{padding:10px 14px!important;border-radius:14px!important;margin-bottom:8px!important}
#v-home .go b{font-size:15px!important}#v-home .go span{font-size:11px!important}#v-home .go em{font-size:24px!important}
#v-home .sec h2.h2{font-size:14px!important;margin-bottom:6px!important}
''' + '</style>\n</body>',1)
open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read()
s=s.replace("`全${W.length.toLocaleString()}語を覚えれば、2027年入試の英文の<b>約${PJ}%</b>が読める見込み`","`全${W.length.toLocaleString()}語で 2027入試の英文の<b>約${PJ}%</b>が読める見込み`")
open(p,'w',encoding='utf-8').write(s)
# リセット後は自動で実力診断を開始
s=open(p,encoding='utf-8').read()
s=s.replace("$('#setMsg').textContent='記録を消しました。';render()}","$('#setMsg').textContent='記録を消しました。';render();toast('実力診断から始めます');setTimeout(diag,600)}",1)
open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read();s=s.replace("$('#setMsg').textContent='記録を消しました。';render()}","$('#setMsg').textContent='記録を消しました。';render();toast('実力診断から始めます');setTimeout(diag,600)}",1);open(p,'w',encoding='utf-8').write(s)
