# v12b: テスト結果の「間違えた語」一覧を、解いた単語の一覧（○×・絞り込み・タップで詳細）に置き換える
p='/home/user/keio/index.html';s=open(p,encoding='utf-8').read()
a="$('#stage').insertAdjacentHTML('beforeend',`<div class=\"lg\" id=\"lg\">"
b="const html=`<div class=\"lg\" id=\"lg\">"
assert a in s; s=s.replace(a,b,1)
a2="<p class=\"cnt\">単語をタップすると詳しい説明が出ます</p></div>`)}"
b2="<p class=\"cnt\">単語をタップすると詳しい説明が出ます</p></div>`;const wl=$('#stage .wl');if(wl){wl.insertAdjacentHTML('beforebegin',html);$$('#stage .wl').forEach(x=>x.style.display='none')}else $('#stage').insertAdjacentHTML('beforeend',html)}"
assert a2 in s; s=s.replace(a2,b2,1)
open(p,'w',encoding='utf-8').write(s)
print('ok')
