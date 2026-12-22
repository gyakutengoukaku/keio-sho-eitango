# v25: 解説に言い換え表現（words.json の pa）を表示（2026-12-23 本人「解説に言い換え表現も欲しい」）。覚え方の下に「言い換え」
p='index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
r("function memo(k){const T=","function memo(k,pa){if(!k)return pa?`<div class=\"memo\"><div class=\"mpa\"><p><b class=\"pl\">言い換え</b>${esc(pa)}</p></div></div>`:'';const T=")
i=s.index("function memo(k,pa)");j=s.index("</div>`}\nfunction showMemo",i)
s=s[:j]+"${pa?`<div class=\"mpa\"><p><b class=\"pl\">言い換え</b>${esc(pa)}</p></div>`:''}"+s[j:]
r("${w.k?memo(w.k):''}","${(w.k||w.pa)?memo(w.k,w.pa):''}")
r("if(!q||!w.k)return;q.innerHTML=memo(w.k);","if(!q||!(w.k||w.pa))return;q.innerHTML=memo(w.k,w.pa);")
r("NXT=setTimeout(goNext,w.k?800:550)","NXT=setTimeout(goNext,(w.k||w.pa)?(w.pa?1100:800):550)")
r('</head>','<style id="pacss">.memo .mpa{margin-top:.55em;padding-top:.45em;border-top:1px solid var(--line)}.memo .mpa .pl{font:600 .75em/1 var(--ja);color:var(--sub);margin-right:.5em;letter-spacing:.05em}.memo .mpa p{margin:0;font:400 1em/1.45 var(--en);color:var(--ink)}</style>\n</head>')
open(p,'w',encoding='utf8').write(s);print('ok')
