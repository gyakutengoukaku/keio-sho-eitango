// 「言い換え」問題: 長い言い換えが選択肢でも1画面に収まるか、4つが違うか
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
await Promise.all([[320,568],[390,664]].map(async([vw,vh])=>{const p=await(await b.newContext({viewport:{width:vw,height:vh}})).newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.route('**/',async r=>{const x=await r.fetch();r.fulfill({response:x,body:(await x.text()).replace("W.forEach(w=>BY[w.id]=w);","W.forEach(w=>BY[w.id]=w);window.__t={W,showMemo,detail,ask:id=>{R.kind='syn';R.ids=[id];R.i=0;ask()}};")})});
await p.goto('http://localhost:8123/');await p.click('#fgo');await p.click('#goMain');await p.waitForSelector('.ch:not(.hid)');
const r=await p.evaluate(()=>{const o=[],bad=[],s=document.querySelector('#stage');let mx=0;for(const w of __t.W){__t.ask(w.id);document.querySelector('.ch').classList.remove('hid');const B=[...document.querySelectorAll('.ch button')];if(B.length!==4||new Set(B.map(x=>x.textContent)).size!==4)bad.push(w.w);mx=Math.max(mx,...B.map(x=>x.offsetHeight));if(s.scrollHeight>s.clientHeight||B.some(x=>x.scrollHeight>x.clientHeight+1||x.scrollWidth>x.clientWidth+1))o.push([w.w,s.scrollHeight-s.clientHeight])}return{o,bad,mx}});
console.log(vw,'はみ出し',r.o.length,JSON.stringify(r.o.slice(0,6)),'選択肢NG',r.bad,'最大の高さ',r.mx,er);
await p.evaluate(()=>__t.ask(__t.W.find(w=>w.w==='predispose').id));await p.waitForSelector('.ch:not(.hid)');await p.waitForTimeout(150);await p.screenshot({path:`/tmp/y${vw}.png`})}));await b.close()})()
