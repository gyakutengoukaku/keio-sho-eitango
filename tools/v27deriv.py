# v27: 終えた単語帳で派生語も外す・基本語の選択肢（2026-12-23 本人「なぜproductとか残るの？」）
# 原因: つづり完全一致だけで外していたので、本に produce があっても product・production・consumer などの派生語が残った。
#       また worker・teacher・coffee のように、どの単語帳にも載らないほど基本の語も残った
# books.json: 各冊に dv(派生語のid)を追加。作り方 deriv.py = 接尾辞(-er,-tion,-ly,-ness…)を外した語が本にあり、
#   かつアプリの意味と本の意味に同じ漢字がある語だけ(意味がずれる派生語は残す。fatal, affection, stranger, hardship 等は手で除外)
#   cA=基本語A(CEFR-J A1・A2), cB=基本語B(CEFR-J B1) を先頭に追加
p='index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
r("(S.done||[]).forEach(k=>((BOOKS[k]||{}).ids||[]).forEach(i=>DONE.add(i)))}",
  "(S.done||[]).forEach(k=>{const b=BOOKS[k]||{};(b.ids||[]).forEach(i=>DONE.add(i));(b.dv||[]).forEach(i=>DONE.add(i))})}")
r("<em>このアプリの${b.ids.length.toLocaleString()}語</em>",
  "<em>${b.ids.length.toLocaleString()}語${b.dv&&b.dv.length?`＋派生語${b.dv.length.toLocaleString()}`:''}</em>")
r("'単語帳のつづりと完全に一致する語だけを外します。'",
  "'単語帳の語に加えて、意味がそのままの派生語（produce→product、consume→consumer など）も外します。意味がずれる派生語は残します。'")
r("終えた単語帳<span>チェックした単語帳に載っている語は、",
  "終えた単語帳<span>チェックした単語帳に載っている語とその派生語は、")
open(p,'w',encoding='utf8').write(s);print('ok')
