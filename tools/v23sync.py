# v23: アップデート後に網羅率が下がる不具合の修正（2026-12-22 本人報告）
# 原因1: 起動直後、クラウドの記録を読み終える前に保存(flush)が走ると、その端末の手元の記録だけでクラウドの100語単位の束を丸ごと上書きしていた
# 原因2: 束の保存は手元の記録で丸ごと置き換え(set)なので、別の端末で覚えた同じ束の語が古い内容で上書きされて消えていた
# 原因3: 手元にだけある新しい記録は、その語をもう一度解くまでクラウドに上がらなかった
# アップデートで開き直すとクラウドから読み直すため、消えた分だけ網羅率が下がって見えた
# 修正: 読み込みが終わるまで保存しない／束は保存直前にクラウドの最新と語ごとに新しい方を合わせてから書く／手元が新しい語は読み込み時に保存対象にする／リセットは rst で他端末にも伝える
p='index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)

r("let db=null, uid=null, tts=null, sampleFn=null, dirty=new Set(), saving=false, NST=0;",
  "let db=null, uid=null, tts=null, sampleFn=null, dirty=new Set(), saving=false, NST=0, cloudOK=false;")
r("  if(!db||!uid||saving)return; saving=true;","  if(!db||!uid||saving||!cloudOK)return; saving=true;")
r("ST:{days:trimDays(ST.days),bins:ST.bins,g:ST.g,stages:ST.stages,skip:ST.skip,miss:ST.miss.slice(0,300),fb:ST.fb||null,diag:ST.diag||null,ord:ST.ord||0,kako:ST.kako||{}},at:Date.now()};",
  "ST:{days:trimDays(ST.days),bins:ST.bins,g:ST.g,stages:ST.stages,skip:ST.skip,miss:ST.miss.slice(0,300),fb:ST.fb||null,diag:ST.diag||null,ord:ST.ord||0,kako:ST.kako||{},rst:ST.rst||0},at:Date.now()};")
r("      else{const n=parseInt(k.slice(1));data={p:{}};for(let i=n*100;i<n*100+100;i++)if(P[i])data.p[i]=P[i]}\n      await db.doc('data/users/'+uid+'/'+k).set(data);",
  """      else{const n=parseInt(k.slice(1)),R0=ST.rst||0;let cp={};
        try{const cur=await db.doc('data/users/'+uid+'/'+k).get();if(cur.exists)cp=(cur.data()||{}).p||{}}catch(e){dirty.add(k);throw e}
        let grew=false;for(const [id,v] of Object.entries(cp)){if(!v||(v.t||0)<R0)continue;const l=P[id];if(!l||(v.t||0)>(l.t||0)){P[id]=v;grew=true}}
        if(grew)saveLocal();
        data={p:{}};for(let i=n*100;i<n*100+100;i++)if(P[i])data.p[i]=P[i]}
      await db.doc('data/users/'+uid+'/'+k).set(data);""")
# 読み込み
r("""      for(const [k,v] of Object.entries(cloudP)){const l=P[k];if(!l||(v.t||0)>=(l.t||0))P[k]=v}
      if(meta){""","""      const rr=(meta&&meta.ST&&meta.ST.rst)||0;
      if(rr>(ST.rst||0)){for(const k of Object.keys(P))if((P[k].t||0)<rr)delete P[k];ST.rst=rr}
      const R0=ST.rst||0;
      for(const [k,v] of Object.entries(cloudP)){if(!v||(v.t||0)<R0)continue;const l=P[k];if(!l||(v.t||0)>=(l.t||0))P[k]=v}
      for(const [k,l] of Object.entries(P)){const v=cloudP[k];if(!v||(l.t||0)>(v.t||0))dirty.add(chunkOf(+k))}
      if(meta){""")
r("      migrate(); initStages(); saveLocal(); render(); syncControls();\n    }else if(Object.keys(P).length){Object.keys(P).forEach(k=>dirty.add(chunkOf(+k)));dirty.add('meta');flush()}",
  "      migrate(); initStages(); saveLocal(); render(); syncControls(); dirty.add('meta'); cloudOK=true; flush();\n    }else{cloudOK=true;if(Object.keys(P).length){Object.keys(P).forEach(k=>dirty.add(chunkOf(+k)));dirty.add('meta');flush()}}")
open(p,'w',encoding='utf8').write(s);print('ok')
