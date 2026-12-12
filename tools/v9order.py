# v9: ステージの並びを「レベル順(A中学基本→B高校基本→C入試標準→D難関)・同レベル内は頻出順」に。
# 単語IDは変えないので学習記録(P)・音声はそのまま。ステージ番号の意味が変わるため、初回だけステージのクリア状況を記録から再計算する
p='index.html';s=open(p,encoding='utf-8').read()
old="W=RAW.filter(w=>!w.ex);\n  NST=Math.ceil(W.length/SZ); initStages(); render();"
new="W=RAW.filter(w=>!w.ex);\n  {const LO={A:0,B:1,C:2,D:3};W.sort((a,b)=>(LO[a.lv]??4)-(LO[b.lv]??4)||(b.t||0)-(a.t||0)||a.id-b.id)}\n  NST=Math.ceil(W.length/SZ); if(ST.ord!==2){ST.stages={};ST.skip={};ST.ord=2;initStages();saveMeta()}else initStages(); render();"
assert old in s; s=s.replace(old,new,1)
open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read();s=s.replace("diag:ST.diag||null},at:Date.now()}","diag:ST.diag||null,ord:ST.ord||0},at:Date.now()}",1);open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read()
o="for(const [k,v] of Object.entries(m.stages||{}))ST.stages[k]=Math.max(ST.stages[k]||0,v);\n        Object.assign(ST.skip,m.skip||{});"
assert o in s
s=s.replace(o,"if((m.ord||0)===(ST.ord||0)){for(const [k,v] of Object.entries(m.stages||{}))ST.stages[k]=Math.max(ST.stages[k]||0,v);\n        Object.assign(ST.skip,m.skip||{})}else dirty.add('meta');",1)
open(p,'w',encoding='utf-8').write(s)
