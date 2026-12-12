import re,sys
s=open('index_v1.html',encoding='utf-8').read()
def R(a,b):
  global s
  if s.count(a)!=1: print('COUNT',s.count(a),a[:90]); sys.exit(1)
  s=s.replace(a,b)
def cut(a,b):  # return segment from a (inclusive) to b (exclusive)
  i=s.index(a); j=s.index(b,i); return s[i:j]
# ---------- head ----------
R('<title>慶應商 英単語 3800</title>','<title>慶應商 英単語</title>')
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="慶應義塾大学商学部の英語過去問31年分に出た英単語をすべて収録した、自分用の英単語アプリ。ホームで学習モードと範囲を選び、日吉から三田へ進むステージ攻略、フラッシュカード、4択テスト、忘却曲線の復習、ミス帳で覚える。慶應のブランドカラーの濃紺・黄・赤と明朝体を使った落ち着いたデザイン。単語帳、間隔反復、ターゲットやmikanのような受験用英単語アプリ。">',s)
R('family=Zen+Kaku+Gothic+New:wght@400;700;900&family=Shippori+Mincho+B1:wght@700;800&family=Inter:wght@500;700;800','family=Zen+Kaku+Gothic+New:wght@400;700;900&family=Shippori+Mincho+B1:wght@600;800&family=EB+Garamond:wght@500;600;700&family=Inter:wght@500;700;800')
s=re.sub(r':root\{color-scheme:light dark;--bg:[^\n]*\n',':root{color-scheme:light dark;--kb:#001E62;--kr:#C63527;--ky:#F1C400;--bg:light-dark(#f4f5f8,#050a1a);--card:light-dark(#ffffff,#0d1631);--ink:light-dark(#0a1230,#eef1fa);--sub:light-dark(#5a6380,#a3adc8);--line:light-dark(#e1e5ee,#212c4f);--navy:#001E62;--deep:light-dark(#001E62,#000c2c);--acc:#F1C400;--onacc:#001E62;--mk:light-dark(#C63527,#ff8f7f);--A:#13866f;--B:#d99a00;--C:#C63527;--N:light-dark(#c9cfdc,#2f3a5e)}\n',s,count=1)
R('.en{font-family:Inter,system-ui,sans-serif}','.en{font-family:Inter,system-ui,sans-serif}.gd{font-family:"EB Garamond",Garamond,serif}')
# ---------- body top: header + map -> app bar + home/areas ----------
top=cut('<style>\nheader{','<style>\n.sec{')
NEWTOP=r'''<style>
header{background:var(--deep);color:#fff;position:sticky;top:0;z-index:12}
.hd{max-width:760px;margin:0 auto;padding:10px 16px;display:flex;align-items:center;gap:12px}
.hd h1{margin:0;font:800 19px/1.2 "Shippori Mincho B1",serif;letter-spacing:.06em;flex:1}
.hd h1 i{font:600 italic 15px "EB Garamond",serif;letter-spacing:0;opacity:.7;margin-left:6px}
.cd{font-size:12px;text-align:right;line-height:1.25}.cd b{font:700 24px/1 "EB Garamond",serif;color:var(--ky)}
#sync{font-size:11px;color:var(--sub);max-width:760px;margin:8px auto 0;padding:0 16px}
.tabs{position:fixed;left:0;right:0;bottom:0;z-index:15;background:var(--card);border-top:1px solid var(--line);display:flex;justify-content:center;padding-bottom:env(safe-area-inset-bottom)}
.tabs .in{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));width:100%;max-width:760px}
.tabs button{min-height:58px;border-radius:0;display:grid;justify-items:center;align-content:center;gap:2px;font-size:11px;color:var(--sub)}
.tabs svg{width:22px;height:22px}
.tabs button[aria-current=true]{color:var(--kb);font-weight:900}
:root[data-theme=dark] .tabs button[aria-current=true]{color:var(--ky)}@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .tabs button[aria-current=true]{color:var(--ky)}}
.tabs button[aria-current=true]::before{content:'';width:22px;height:3px;border-radius:2px;background:var(--ky);margin-bottom:2px}
main{padding-bottom:90px}
.toast{position:fixed;left:50%;top:16px;transform:translateX(-50%);background:var(--kb);color:#fff;font-weight:900;padding:12px 20px;border-radius:14px;z-index:60;box-shadow:0 8px 24px rgba(0,0,0,.3);display:none;max-width:90vw;text-align:center;border-bottom:3px solid var(--ky)}
.toast.on{display:block;animation:pop .35s ease}
@keyframes pop{from{transform:translate(-50%,-10px);opacity:0}to{transform:translate(-50%,0);opacity:1}}
</style>
<header><div class="hd">
<h1>慶應商 英単語<i>Vocabulary</i></h1>
<div class="cd" id="count"></div>
</div></header>
<div class="toast" id="toast" role="status"></div>
<nav class="tabs" id="nav"><div class="in">
<button data-v="home" aria-current="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>ホーム</button>
<button data-v="list"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 5h11a3 3 0 0 1 3 3v12H7a3 3 0 0 1-3-3z"/><path d="M18 8h2v12"/><path d="M8 9h6M8 13h6"/></svg>単語帳</button>
<button data-v="miss"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9 9l6 6M15 9l-6 6"/></svg>ミス帳</button>
<button data-v="stats"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>記録</button>
<button data-v="set"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19 12a7 7 0 0 0-.1-1.2l2-1.6-2-3.4-2.4 1a7 7 0 0 0-2-1.2L14 3h-4l-.5 2.6a7 7 0 0 0-2 1.2l-2.4-1-2 3.4 2 1.6A7 7 0 0 0 5 12a7 7 0 0 0 .1 1.2l-2 1.6 2 3.4 2.4-1a7 7 0 0 0 2 1.2L10 21h4l.5-2.6a7 7 0 0 0 2-1.2l2.4 1 2-3.4-2-1.6A7 7 0 0 0 19 12z"/></svg>設定</button>
</div></nav>

<style>
.hero{background:var(--deep);color:#fff;padding:6px 0 0;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1fr) 128px;gap:8px;align-items:end}
.hero h2{margin:4px 0 6px;font:800 clamp(24px,6.6vw,34px)/1.2 "Shippori Mincho B1",serif}
.hero p{margin:0 0 14px;font-size:13px;opacity:.85}
.lib{width:128px;height:auto;display:block}
.ring{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:rgba(255,255,255,.14);border-radius:14px;overflow:hidden;margin:0 0 18px}
.ring div{background:var(--deep);padding:10px 8px;text-align:center}
.ring b{display:block;font:700 26px/1.1 "EB Garamond",serif;color:#fff}.ring span{font-size:11px;opacity:.8}
.pg{height:6px;background:rgba(255,255,255,.15)}.pg i{display:block;height:100%;background:var(--ky)}
.sec{margin-top:22px}
.sec h2,.h2{font:800 18px/1.3 "Shippori Mincho B1",serif;margin:0 0 10px;display:flex;align-items:baseline;gap:8px}
.h2 small{font:400 12px "Zen Kaku Gothic New",sans-serif;color:var(--sub)}
.go{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 12px;align-items:center;width:100%;text-align:left;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:14px 16px;margin-bottom:10px}
.go b{font-size:16px}.go span{font-size:12px;color:var(--sub);grid-column:1}
.go em{grid-row:1/span 2;grid-column:2;font:700 normal 30px/1 "EB Garamond",serif;color:var(--kb)}
:root[data-theme=dark] .go em{color:var(--ky)}@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .go em{color:var(--ky)}}
.go.main{background:var(--kb);color:#fff;border:0;border-left:6px solid var(--ky)}.go.main span{color:#c9d2ea}.go.main em{color:var(--ky)}
.go:disabled{opacity:.55}
.modes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.mode{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:14px;text-align:left;display:grid;gap:6px;align-content:start;min-height:122px}
.mode svg{width:34px;height:34px}
.mode b{font-size:15px}.mode span{font-size:12px;color:var(--sub);line-height:1.45}
.ico{color:var(--kb)}:root[data-theme=dark] .ico{color:var(--ky)}@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .ico{color:var(--ky)}}
.back{display:inline-flex;align-items:center;gap:6px;color:var(--sub);font-size:14px;padding:0 4px;margin-top:8px}
.camp{display:flex;align-items:baseline;gap:8px;margin:20px 0 8px;font:800 17px "Shippori Mincho B1",serif}
.camp small{font:400 12px "Zen Kaku Gothic New",sans-serif;color:var(--sub)}
.areas{display:grid;gap:8px}
.ar{display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:2px 12px;align-items:center;text-align:left;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:10px 14px}
.ar .no{grid-row:1/span 2;font:700 24px/1 "EB Garamond",serif;color:var(--sub);text-align:center}
.ar b{font-size:15px}.ar .meta{font-size:12px;color:var(--sub);grid-column:2}
.ar .pc{grid-row:1/span 2;grid-column:3;font:700 16px "EB Garamond",serif}
.ar .bar2{grid-column:2/4;height:4px;border-radius:2px;background:var(--line);overflow:hidden;margin-top:4px}.ar .bar2 i{display:block;height:100%;background:var(--ky)}
.ar.here{border:2px solid var(--kb)}.ar.here .no{color:var(--kb)}
:root[data-theme=dark] .ar.here{border-color:var(--ky)}
.ar.done .no{color:var(--ky)}
.ar.lock{opacity:.55}
.ahead{background:var(--deep);color:#fff;padding:14px 0 18px}
.ahead small{font-size:12px;opacity:.8}.ahead h2{margin:2px 0 6px;font:800 26px/1.2 "Shippori Mincho B1",serif}
.ahead p{margin:0;font-size:13px;opacity:.85}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:16px 10px;margin-top:18px}
.stg{width:60px;height:60px;min-height:60px;justify-self:center;border-radius:16px;display:grid;place-items:center;font:700 21px/1 "EB Garamond",serif;position:relative;margin-bottom:12px;background:var(--card);border:1.5px dashed var(--N);color:var(--sub)}
.stg i{position:absolute;bottom:-17px;left:50%;transform:translateX(-50%);font-style:normal;font-size:11px;letter-spacing:-1px;white-space:nowrap;color:var(--N)}
.stg.done{background:var(--kb);border:1.5px solid var(--kb);color:#fff}
.stg.done i{color:var(--B)}
.stg.now{background:var(--ky);border:2px solid var(--kb);color:var(--kb);animation:pulse 1.6s ease-in-out infinite}
.stg.now::after{content:'NEXT';position:absolute;top:-10px;left:50%;transform:translateX(-50%);background:var(--kb);color:#fff;font:800 9px/1 Inter,sans-serif;padding:3px 6px;border-radius:6px}
.stg.open{border:1.5px solid var(--kb);color:var(--ink)}
.stg.lock svg{width:16px;height:16px;opacity:.6}
.stg.skip i{font:700 10px/1 'Zen Kaku Gothic New',sans-serif;letter-spacing:0;color:var(--B)}
@keyframes pulse{0%,100%{box-shadow:0 0 0 0 color-mix(in srgb,var(--ky) 70%,transparent)}50%{box-shadow:0 0 0 9px transparent}}
.exh{margin-top:14px;width:100%;min-height:52px;border:1.5px solid var(--ky);color:#fff;font-weight:900;border-radius:14px;font-size:15px}
.exh small{display:block;font-weight:400;font-size:12px;opacity:.8}
.rv{background:var(--card);border:2px solid var(--kb)}
.ch{background:var(--ky);color:var(--kb)}
.opt{display:grid;gap:6px;margin:14px 0}
.opt>span{font-size:13px;font-weight:700}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chips button{min-height:40px;padding:0 12px;border:1.5px solid var(--line);background:var(--card);border-radius:20px;font-size:14px}
.chips button[aria-pressed=true]{border-color:var(--kb);background:var(--kb);color:#fff;font-weight:700}
.opt select{font:inherit;font-size:16px;min-height:44px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink);padding:0 12px}
.cnt{font-size:13px;color:var(--sub);margin:4px 0 12px}
</style>
<main>
<div id="sync">データを読み込み中…</div>
<section class="view on" id="v-home">
<div class="hero"><div class="wrap">
<div><h2 id="hgreet">今日も、三田へ一歩。</h2><p id="hsub">読み込み中…</p></div>
<svg class="lib" viewBox="0 0 128 112" aria-hidden="true"><g fill="#a8473a"><rect x="14" y="58" width="80" height="54"/><path d="M14 58l10-14 10 14z"/><path d="M74 58l10-14 10 14z"/><path d="M38 58l16-20 16 20z"/><rect x="94" y="30" width="22" height="82"/><path d="M92 31l13-20 13 20z"/></g><rect x="104" y="2" width="2" height="12" fill="#a8473a"/><g fill="#f6e8c8"><rect x="20" y="68" width="6" height="14" rx="3"/><rect x="31" y="68" width="6" height="14" rx="3"/><rect x="42" y="68" width="6" height="14" rx="3"/><rect x="60" y="68" width="6" height="14" rx="3"/><rect x="71" y="68" width="6" height="14" rx="3"/><rect x="82" y="68" width="6" height="14" rx="3"/><circle cx="54" cy="50" r="5"/><rect x="101" y="42" width="8" height="14" rx="4"/><rect x="101" y="64" width="8" height="14" rx="4"/><rect x="101" y="86" width="8" height="14" rx="4"/></g><rect x="49" y="92" width="10" height="20" rx="5" fill="#000c2c"/></svg>
</div>
<div class="wrap"><div class="ring" id="ring"></div></div>
<div class="pg"><i id="hbar" style="width:0"></i></div>
</div>
<div class="wrap">
<div class="sec"><h2 class="h2">今日の学習</h2>
<button class="go main" id="goStage"><b>続きから</b><span>読み込み中</span><em>→</em></button>
<button class="go" id="goRev" disabled><b>復習</b><span>読み込み中</span><em>0</em></button>
</div>
<div class="sec"><h2 class="h2">モードを選ぶ<small>選んでから範囲を決めて始めます</small></h2>
<div class="modes">
<button class="mode" data-go="areas"><svg class="ico" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 29h24M8 29V15l9-7 9 7v14M13 29v-7h8v7"/><path d="M17 8V3l5 2-5 2" fill="var(--ky)"/></svg><b>ステージ攻略</b><span>日吉から三田まで22エリア。エリアを選んでステージに挑戦</span></button>
<button class="mode" data-mode="flash"><svg class="ico" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="9" y="5" width="18" height="24" rx="3" transform="rotate(8 18 17)"/><rect x="6" y="6" width="18" height="24" rx="3" fill="var(--card)"/><path d="M11 15h8M11 20h5"/></svg><b>フラッシュカード</b><span>めくって覚える。左右スワイプで「まだ」「覚えた」</span></button>
<button class="mode" data-mode="quiz"><svg class="ico" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="5" y="5" width="11" height="11" rx="2"/><rect x="18" y="5" width="11" height="11" rx="2" fill="var(--ky)" stroke="var(--ky)"/><rect x="5" y="18" width="11" height="11" rx="2"/><rect x="18" y="18" width="11" height="11" rx="2"/></svg><b>4択テスト</b><span>範囲と問題数を選んで腕試し。間違いはミス帳へ</span></button>
<button class="mode" id="missTest2"><svg class="ico" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 5h20v25l-10-6-10 6z"/><path d="M13 12l8 8M21 12l-8 8" stroke="var(--kr)"/></svg><b>苦手つぶし</b><span>ミス帳の語と、ランクCの語だけを出題</span></button>
</div></div>
</div>
</section>

<section class="view" id="v-areas"><div class="wrap">
<button class="back" data-v="home">← ホーム</button>
<div class="sec" style="margin-top:6px"><h2 class="h2">ステージ攻略<small>1ステージ20語・出題回数の多い順</small></h2>
<p class="cnt">商学部の1・2年生は日吉キャンパス、3・4年生は三田キャンパスで学びます。日吉の協生館から出発して、三田演説館がゴールです。</p></div>
<div id="areas"></div>
</div></section>

<section class="view" id="v-area">
<div class="ahead"><div class="wrap"><button class="back" data-v="areas" style="color:#c9d2ea;margin:0 0 4px">← エリア一覧</button><small id="aCamp"></small><h2 id="aName"></h2><p id="aInfo"></p><button class="exh" id="goExam" hidden>飛び級試験</button></div></div>
<div class="wrap"><div class="grid" id="tower"></div></div>
</section>
'''
s=s.replace(top,NEWTOP)
# remove old .sec definitions duplicate (old miss view style has .sec)
R('.sec{margin-top:22px}\n.sec h2{font:800 19px/1.3 "Shippori Mincho B1",serif;margin:0 0 10px}\n','')
# miss view: missTest button stays. study overlay / cards keep.
R('.card{background:var(--card);border-radius:22px;padding:20px;box-shadow:0 6px 24px rgba(13,42,92,.12);border:1px solid var(--line);border-top:5px solid var(--navy);','.card{background:var(--card);border-radius:22px;padding:20px;box-shadow:0 6px 24px rgba(0,30,98,.10);border:1px solid var(--line);border-top:4px solid var(--ky);')
R('.word{color:var(--ink);font:800 clamp(34px,9vw,52px)/1.1 Inter,sans-serif;','.word{color:var(--ink);font:600 clamp(40px,11vw,60px)/1.05 "EB Garamond",Garamond,serif;')
R('.clr{background:var(--deep);color:#fff;','.clr{background:var(--deep);color:#fff;border-bottom:4px solid var(--ky);')
R('.clr small{color:#ff9aa8;','.clr small{color:var(--ky);')
s=s.replace('.stars i.on{color:var(--acc);','.stars i.on{color:var(--ky);')
open('index_v2_partial.html','w',encoding='utf-8').write(s)
print('html ok')
