import re,sys
s=open('meiji_index.html',encoding='utf-8').read()
n=0
def R(a,b,count=1):
  global s,n
  c=s.count(a)
  if c<1: print('NOT FOUND:',a[:80]); sys.exit(1)
  if count==1 and c!=1: print('MULTI',c,a[:80]); sys.exit(1)
  s=s.replace(a,b); n+=1
# head
R('<title>情コミ英単語 3900</title>','<title>慶應商 英単語 3800</title>')
R(re.search(r'<meta name="claude:search" content="[^"]*">',s).group(0),
 '<meta name="claude:search" content="慶應義塾大学商学部の英語過去問31年分に出た約3800語を、日吉キャンパスから三田キャンパスへ建物を一つずつ進むステージ制で覚える英単語アプリ。紺・赤・青の三色旗の配色で、ステージごとに4択テストで仕分け、わからない語だけカードで覚え、星3つでクリアを目指す。忘却曲線で単語ごとに復習日を決め、間違えた単語はミス帳に自動で集まりAIコーチが覚え方を解説する。単語帳、フラッシュカード、間隔反復、ゲーム風の学習アプリ。">')
R(':root{color-scheme:light dark;--bg:light-dark(#f4f1fa,#100a22);--card:light-dark(#ffffff,#1c1436);--ink:light-dark(#1d1238,#f2eeff);--sub:light-dark(#625a7e,#b5aad6);--line:light-dark(#e2ddef,#3a2c66);--navy:#2b1758;--deep:light-dark(#2b1758,#1a0e3a);--acc:#c9a227;--onacc:#241246;--mk:light-dark(#7a3fc4,#c9a6ff);--A:#0f9d8a;--B:#e9a100;--C:#e2453b;--N:light-dark(#c9c2dc,#4b3d78)}',
 ':root{color-scheme:light dark;--bg:light-dark(#f2f4f9,#08101f);--card:light-dark(#ffffff,#111c33);--ink:light-dark(#0c1830,#eef2fb);--sub:light-dark(#55617c,#a8b4cf);--line:light-dark(#dbe1ee,#24345a);--navy:#0d2a5c;--deep:light-dark(#0d2a5c,#071634);--acc:#d1203a;--onacc:#ffffff;--blue:#2f6bc4;--brick:#9c3b2e;--mk:light-dark(#c8102e,#ff8b9c);--A:#0f9d8a;--B:#e9a100;--C:#e2453b;--N:light-dark(#c4cbdc,#33446d)}')
R('nav button{flex:1;padding:0 4px;font-size:13px;color:#d6cff2;white-space:nowrap}','nav button{flex:1;padding:0 4px;font-size:13px;color:#cfd9f0;white-space:nowrap}')
R('header{background:var(--deep);color:#fff}','header{background:var(--deep);color:#fff}\n.tri{height:9px;background:linear-gradient(180deg,var(--blue) 0 33%,var(--acc) 33% 67%,var(--navy) 67%)}')
R('rgba(43,23,88,.12)','rgba(13,42,92,.12)')
R('rgba(10,6,30,.55)','rgba(4,10,26,.55)')
R('#a98be0','#8fb0ee',count=2)
R('stroke="#c9a227"','stroke="#fff"',count=2)
# header
R('<h1>情コミ英単語 3900<small>明治 情報コミュニケーション学部 英語22年分の出現語</small></h1>','<h1>慶應商 英単語 3800<small>慶應義塾大学 商学部 英語31年分（1996〜2026）の出現語</small></h1>')
R('<div class="toast" id="toast" role="status"></div>','<div class="tri" aria-hidden="true"></div>\n<div class="toast" id="toast" role="status"></div>')
# hero
R('<h2>リバティタワーを、ステージで登る</h2>','<h2>日吉から三田へ、ステージで進む</h2>')
R('<p>1ステージ20語。テストで仕分けて、わからない語だけ覚えたらクリア。知っている階は飛び級試験でまとめて突破。</p>','<p>1ステージ20語。テストで仕分けて、わからない語だけ覚えたらクリア。日吉キャンパスの建物を順に抜け、3年生から通う三田キャンパスの演説館がゴール。知っているエリアは飛び級試験でまとめて突破。</p>')
R('<div class="fl0" id="hfl">1<small>F</small></div>','<div class="fl0" id="hfl">1<small>/22</small></div>')
# CSS additions for map
R('.ground{display:block;width:100%;height:auto;color:var(--deep)}',
 '.ground{display:block;width:100%;height:auto;color:var(--deep)}\n.flr .fn span b{display:block;font:700 10px/1.2 "Zen Kaku Gothic New",sans-serif;color:var(--acc);margin-bottom:2px}\n.flr .fn .nm{font-size:11px;font-weight:700;color:var(--ink)}\n.flr.mita{border-left-color:var(--navy);border-right-color:var(--navy)}\n.flr.hiyo{border-left-color:var(--blue);border-right-color:var(--blue)}\n.move{background:linear-gradient(90deg,var(--blue),var(--acc) 50%,var(--navy));color:#fff;text-align:center;font-weight:900;font-size:14px;padding:10px 8px;line-height:1.4}\n.move small{display:block;font-weight:400;font-size:12px;opacity:.9}\n.camp{font:800 13px/1 "Zen Kaku Gothic New",sans-serif;color:var(--sub);text-align:center;margin:14px 0 6px;letter-spacing:.1em}')
R('.flr{display:grid;grid-template-columns:62px minmax(0,1fr);','.flr{display:grid;grid-template-columns:78px minmax(0,1fr);')
# AREAS
R('const SZ=20, FLOORS=23;','''const SZ=20;
const AREA=[['日吉','協生館'],['日吉','第2校舎'],['日吉','第3校舎'],['日吉','第4校舎A棟'],['日吉','第4校舎B棟'],['日吉','第4校舎独立館'],['日吉','第6校舎'],['日吉','第7校舎'],['日吉','第8校舎'],['日吉','来往舎'],['日吉','藤山記念館'],['日吉','塾生会館'],['日吉','日吉図書館'],['日吉','記念館'],['三田','幻の門'],['三田','東館'],['三田','南校舎'],['三田','西校舎'],['三田','北館'],['三田','三田メディアセンター'],['三田','図書館旧館'],['三田','三田演説館']];
const FLOORS=AREA.length, MITA=14;
const an=f=>AREA[Math.max(0,Math.min(FLOORS-1,f))][1], ac=f=>AREA[Math.max(0,Math.min(FLOORS-1,f))][0];''')
R("const LS='jc3900_v1';","const LS='keiosho3800_v1';")
R('const EXAM=[2027,1,8];','const EXAM=[2027,1,14];')
R("$('#count').innerHTML=a>=0?`学部別 2/8 まで<br><b>${a}</b> 日`:'入試おつかれさま'","$('#count').innerHTML=a>=0?`商学部 2/14 まで<br><b>${a}</b> 日`:'入試おつかれさま'")
# SVGs: roof = 図書館旧館 (Mita), ground = 日吉
old_svg=s[s.index('function towerSVG(top){return top'):s.index('/* ---------- render ---------- */')]
new_svg='''function towerSVG(top){return top
 ?`<svg class="roof" viewBox="0 0 560 150" aria-hidden="true"><rect x="0" y="0" width="560" height="150" fill="none"/><g fill="var(--brick)"><rect x="150" y="70" width="230" height="80"/><path d="M150 70 L175 44 L200 70Z"/><path d="M330 70 L355 44 L380 70Z"/><path d="M215 70 L265 30 L315 70Z"/><rect x="380" y="34" width="44" height="116"/><path d="M376 36 L402 4 L428 36Z"/></g><g fill="#f3e6c9" opacity=".9"><rect x="165" y="86" width="12" height="22" rx="6"/><rect x="190" y="86" width="12" height="22" rx="6"/><rect x="215" y="86" width="12" height="22" rx="6"/><rect x="240" y="86" width="12" height="22" rx="6"/><rect x="278" y="86" width="12" height="22" rx="6"/><rect x="303" y="86" width="12" height="22" rx="6"/><rect x="328" y="86" width="12" height="22" rx="6"/><rect x="353" y="86" width="12" height="22" rx="6"/><circle cx="265" cy="56" r="9"/><rect x="394" y="52" width="16" height="26" rx="8"/><rect x="394" y="92" width="16" height="26" rx="8"/></g><rect x="252" y="118" width="26" height="32" rx="13" fill="var(--deep)"/><text x="280" y="146" text-anchor="middle" font-size="0">図書館旧館</text></svg><p class="camp">三田キャンパス</p>`
 :`<p class="camp">日吉キャンパス</p><svg class="ground" viewBox="0 0 560 96" aria-hidden="true"><rect x="0" y="0" width="560" height="12" fill="currentColor"/><g fill="currentColor" opacity=".9"><rect x="150" y="22" width="260" height="10"/><rect x="160" y="32" width="240" height="44"/></g><g fill="#fff" opacity=".35"><rect x="176" y="40" width="14" height="30"/><rect x="204" y="40" width="14" height="30"/><rect x="232" y="40" width="14" height="30"/><rect x="314" y="40" width="14" height="30"/><rect x="342" y="40" width="14" height="30"/><rect x="370" y="40" width="14" height="30"/></g><rect x="262" y="44" width="36" height="32" fill="var(--acc)"/><rect x="0" y="76" width="560" height="6" fill="var(--blue)"/><rect x="0" y="82" width="560" height="6" fill="var(--acc)"/><rect x="0" y="88" width="560" height="8" fill="currentColor"/><g fill="currentColor" opacity=".3"><circle cx="70" cy="50" r="26"/><circle cx="110" cy="58" r="18"/><circle cx="470" cy="48" r="26"/><circle cx="508" cy="58" r="18"/></g></svg>`}

'''
s=s.replace(old_svg,new_svg); n+=1
# render
R("$('#hfl').innerHTML=`${cur>=NST?'23':curF}<small>F</small>`;","$('#hfl').innerHTML=`${cur>=NST?FLOORS:curF}<small>/${FLOORS}</small>`;")
R("$('#hsub').textContent=cur>=NST?`全${NST}ステージ制覇。前へ。`:`ステージ ${done} / ${NST} クリア・覚えた語","$('#hsub').textContent=cur>=NST?`全${NST}ステージ制覇。三田演説館に到着。`:`いま ${ac(curF-1)}・${an(curF-1)}　ステージ ${done} / ${NST} クリア・覚えた語")
R("""h+=`<section class="flr${lit?' lit':''}${here?' here':''}"><div class="fn"><b>${f+1}F</b><span>${f===FLOORS-1?'最上階':mix}</span>${open?`<button class="ex" data-exam="${f}" aria-label="${f+1}階の飛び級試験">飛び級</button>`:''}</div>""",
 """if(f===MITA-1&&byF[MITA]&&byF[MITA].length)h+=`<div class="move">日吉 → 三田<small>3・4年生は三田キャンパスへ。ここからが後半戦</small></div>`;
    h+=`<section class="flr${lit?' lit':''}${here?' here':''} ${f>=MITA?'mita':'hiyo'}"><div class="fn"><b>${f+1}</b><span><span class="nm">${esc(an(f))}</span><br>${f===FLOORS-1?'ゴール':mix}</span>${open?`<button class="ex" data-exam="${f}" aria-label="${esc(an(f))}の飛び級試験">飛び級</button>`:''}</div>""")
R("""h+=towerSVG(false)+'<p class="gl">1F エントランス・駿河台キャンパス</p>';""","""h+=towerSVG(false)+'<p class="gl">スタート：日吉キャンパス 協生館</p>';""")
R("eb.innerHTML=`${cf+1}F の飛び級試験を受ける","eb.innerHTML=`${an(cf)} の飛び級試験を受ける")
R("<small>${curF}F・20語</small>","<small>${an(curF-1)}・20語</small>")
# clear / results
R("""${up?`<p style="margin:10px 0 0;color:var(--acc);font-weight:900">${newF+1}F に到達。前へ。</p>`:''}""","""${up?`<p style="margin:10px 0 0;color:#ff9aa8;font-weight:900">${newF===MITA?'三田キャンパスに到着。':''}${esc(an(newF))} に到達。</p>`:''}""")
R("""<h3>${r.ok===n?'全問正解。前へ。':r.ok/n>=.8?'その調子。前へ。':'おつかれさま。前へ。'}</h3>""","""<h3>${r.ok===n?'全問正解。':r.ok/n>=.8?'その調子。':'おつかれさま。'}</h3>""")
R("toast(`${f+1}F はすべてクリア済みです`)","toast(`${an(f)} はすべてクリア済みです`)")
R("<h3>${f+1}F 飛び級試験</h3>","<h3>${esc(an(f))} 飛び級試験</h3>")
R("`${f+1}F 飛び級`","`${an(f)} 飛び級`")
R("<small>FLOOR ${f+1} EXAM</small><h3>${all?`${f+1}F 突破`","<small>AREA ${f+1} EXAM</small><h3>${all?`${esc(an(f))} 突破`")
R("${all?`${f+1}F の全ステージを飛ばしました。前へ。`:passed.length?","${all?`${esc(an(f))} の全ステージを飛ばしました。`:passed.length?")
R("'この階は1ステージずつ進めるのが近道です。'","'このエリアは1ステージずつ進めるのが近道です。'")
R("<small>${floorOf(k)+1}F ・ ","<small>${ac(floorOf(k))}・${esc(an(floorOf(k)))} ・ ")
# coach
R('明治大学情報コミュニケーション学部を目指す高校生','慶應義塾大学商学部を目指す高校生')
# keio past exam sentence on card
R("""    if(w.e)h+=`<div class="row"><h4>例文</h4>""","""    if(w.ke)h+=`<div class="row"><h4>慶應商の過去問から（${esc(w.ky)}年度）</h4><div class="inline"><button class="spk" data-say="${esc(w.ke)}" aria-label="過去問の文を聞く">${SPK}</button><p class="en">${hl(w.ke,w)}</p></div></div>`;
    if(w.e)h+=`<div class="row"><h4>例文</h4>""")
# no Claude API usage in the app (user request): drop AI coach and Claude voice
R("try{sampleFn=await claude.use('sample')}catch(e){sampleFn=null}","sampleFn=null;")
R("try{tts=await claude.use('tts')}catch(e){tts=null}","tts=null;")
R(re.search(r'<div class="ai" id="coach">.*?</div></div>',s,re.S).group(0),'<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:14px"><button class="btn" id="missTest">ミスした語だけテスト</button></div><p class="ai-t" id="coachT" hidden></p><button id="coachGo" hidden></button>')
R(re.search(r'<label>音声の種類.*?</label>',s,re.S).group(0),'')
R("const CTL=[['sTarget','target',v=>+v],['sMax','maxRev',v=>Math.max(20,Math.min(1000,+v||200))],['sTest','test'],['sVoice','voice'],['sEngine','engine'],['sRate','rate']];","const CTL=[['sTarget','target',v=>+v],['sMax','maxRev',v=>Math.max(20,Math.min(1000,+v||200))],['sTest','test'],['sVoice','voice'],['sRate','rate']];")
R('<p style="margin:0;color:var(--sub);font-size:14px">テストで間違えた単語が自動で集まります。何と取り違えたかも記録します。</p>','<p style="margin:0;color:var(--sub);font-size:14px">テストで間違えた単語が自動で集まります。何と取り違えたかも記録します。</p>')
R("if(!sampleFn)$('#coach').hidden=true;","")
R('.clr small{color:var(--acc);','.clr small{color:#ff9aa8;')
R('間違えた単語はミス帳に自動で集まりAIコーチが覚え方を解説する。','間違えた単語は取り違えた答えとともにミス帳に自動で集まる。')
open('index.html','w',encoding='utf-8').write(s)
print('ok',n)
