# v11: 長期記憶向けの復習強化
# 1) 復習で間違えた語は同じ回の最後にもう一度出す（その場で思い出し直す）
# 2) 制限時間を超えた正解は「遅い」扱いで間隔の伸びを小さく（速読の目標に合わせる）
# 3) 復習間隔は入試日を越えない（入試前に必ず一度は復習が来る）
# 4) 復習が溜まっている日は、ホームで「復習」を先頭・強調（新しい語より先に）
p='index.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert a in s,a[:50]; s=s.replace(a,b,1)
rep("const slow=ms>7000,","const slow=ms>(S.tl?S.tl*1000:7000),")
rep("const ivl=p=>Math.max(1,Math.round((p.s||1)*ST.g*Math.log(+S.target||.9)/Math.log(.9)));",
    "const ivl=p=>{const v=Math.max(1,Math.round((p.s||1)*ST.g*Math.log(+S.target||.9)/Math.log(.9)));const left=Math.round((new Date(...EXAM)-parse(today()))/864e5)-2;return left>=1?Math.min(v,Math.max(1,left)):v};")
rep("  record(w.id,ok,ms);\n","  record(w.id,ok,ms);\n  if(!ok&&RUN.kind==='rev'){RUN.rq=RUN.rq||new Set();if(!RUN.rq.has(w.id)){RUN.rq.add(w.id);RUN.ids.push(w.id)}}\n")
rep("  const pl=plan(), rv=$('#goRev'); rv.disabled=!pl.due.length;",
    "  const pl=plan(), rv=$('#goRev'); rv.disabled=!pl.due.length;\n  {const first=pl.due.length>=10&&(ST.diag||done);rv.classList.toggle('main',first);if(first){$('#goStage').classList.remove('main');rv.parentNode.insertBefore(rv,dg)}else{rv.parentNode.insertBefore(rv,$('#goStage').nextSibling)}}")
rep("<b>復習</b><span>忘れかけの単語。いま解くと記憶が長持ちします</span>","<b>${pl.due.length>=10?'まず復習':'復習'}</b><span>忘れかけの単語。新しい語より先に解くと記憶が長持ちします</span>")
open(p,'w',encoding='utf-8').write(s)
