# 公開版(GitHub Pages)を作る: 過去問の文(ke,ky)を除き、注意書きを入れる
import json,sys,os
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
w=json.load(open('words.json'))
for x in w: x.pop('ke',None); x.pop('ky',None)
json.dump(w,open(f'{out}/words.json','w'),ensure_ascii=False,separators=(',',':'))
h=open('index.html').read()
h=h.replace('すべて収録した、自分用の英単語アプリ','すべて収録した英単語アプリ')
note='<p style="margin:0;font-size:12px;color:var(--sub)">慶應義塾大学とは関係のない、個人が作った受験用の学習アプリです。単語の選定は商学部の英語の過去問（1996〜2026年度）の出題回数をもとにしていますが、例文はすべてオリジナルです。学習記録はこの端末のブラウザに保存されます。</p>\n'
k='<button class="danger" id="reset">'
assert h.count(k)==1
h=h.replace(k,note+k)
h=h.replace('<link rel="apple-touch-icon"','<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon"',1)
ios='''<div class="grp" id="a2hs" hidden>iPhoneで使うとき<span>Safariの共有ボタン →「ホーム画面に追加」でアプリのように全画面で使えます。ホーム画面から開くと、学習記録がブラウザの自動削除の対象になりにくくなります。音が出ないときは本体の消音スイッチを確認してください。</span></div>\n'''
h=h.replace('<div class="grp">記録のバックアップ',ios+'<div class="grp">記録のバックアップ',1)
h=h.replace('</body>','''<script>(function(){var ios=/iP(hone|ad|od)/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);var sa=navigator.standalone||matchMedia('(display-mode: standalone)').matches;if(ios){document.getElementById('a2hs').hidden=false;if(!sa&&!localStorage.getItem('a2hs_shown')){localStorage.setItem('a2hs_shown','1');setTimeout(function(){try{toast('ホーム画面に追加するとアプリのように使えます')}catch(e){}},1500)}}})();</script>\n</body>''',1)
h=h.replace('学習記録はこの端末のブラウザに保存されます。','学習記録はこの端末のブラウザに保存されます。訪問者数だけを、個人を特定しない方法（GoatCounter、Cookieなし）で数えています。',1)
h=h.replace('</body>','<script data-goatcounter="https://youngblood-eitango.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n</body>',1)
assert 'goatcounter' in h and 'GoatCounter' in h
assert 'img/crest' not in h and 'img/mita' not in h  # 慶應の写真・塾章は非公開版のみ
open(f'{out}/index.html','w').write(h)
import shutil
for f in ('icon-180.png','icon-512.png','manifest.webmanifest'): shutil.copy(f,f'{out}/{f}')
print(len(w))
# v16: 本人撮影の日吉記念館の写真を公開版にも入れる（塾章・ペンマーク・ロゴ入り写真は入れない）
import subprocess,os
subprocess.run(['python3','/home/user/keio/v16priv.py',f'{out}/index.html',f'{out}/index.html','pub'],check=True)
os.makedirs(f'{out}/img',exist_ok=True); shutil.copy('/home/user/keio/priv_img/hiyoshi.jpg',f'{out}/img/hiyoshi.jpg')
h2=open(f'{out}/index.html').read(); assert 'img/crest' not in h2 and 'img/mita' not in h2 and 'img/pen' not in h2
