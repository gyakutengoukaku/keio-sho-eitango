// 全語: 不正解画面の覚え方が1画面に収まるか・字の大きさ・部品分けの結果、4択の中身
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
await Promise.all([[320,568],[375,667],[390,664],[430,932]].map(async([vw,vh])=>{const c=await b.newContext({viewport:{width:vw,height:vh},hasTouch:true,deviceScaleFactor:1});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.route('**/',async r=>{const x=await r.fetch();r.fulfill({response:x,body:(await x.text()).replace("W.forEach(w=>BY[w.id]=w);","W.forEach(w=>BY[w.id]=w);window.__t={W,showMemo,ask:id=>{R.ids=[id];R.i=0;ask()}};")})});
await p.goto('http://localhost:8123/');await p.click('#fgo');await p.click('#goMain');await p.waitForSelector('.ch:not(.hid)');
const r=await p.evaluate(()=>{const o=[],n={},bad=[],s=document.querySelector('#stage');let parts=0;for(const w of __t.W){__t.ask(w.id);const L=[...document.querySelectorAll('.ch button')].map(x=>x.textContent);if(L.length!==4||new Set(L).size!==4)bad.push(w.w);document.querySelector('.ch').classList.remove('hid');__t.showMemo(w);const f=document.querySelector('#ask .memo').style.fontSize;n[f]=(n[f]||0)+1;parts+=!!document.querySelector('#ask .mp');if(s.scrollHeight>s.clientHeight||s.scrollWidth>s.clientWidth)o.push([w.w,s.scrollHeight-s.clientHeight])}return{o,n,parts,bad}});
console.log(vw,'はみ出し',r.o.length,JSON.stringify(r.o.slice(0,8)),'字',JSON.stringify(r.n),'部品',r.parts,'4択NG',r.bad,er);
for(const w of(vw===390?['predicament','windfall','conserve']:['deport'])){await p.evaluate(x=>__t.ask(__t.W.find(w=>w.w===x).id),w);await p.waitForSelector('.ch:not(.hid)');await p.click('#acts .idk');await p.waitForTimeout(150);await p.screenshot({path:`/tmp/m${vw}${w}.png`})}
await p.click('#acts button');await p.waitForTimeout(250);await p.screenshot({path:`/tmp/d${vw}.png`})}));
await b.close()})()
