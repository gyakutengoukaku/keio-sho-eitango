// 学習記録のクラウド保存: 端末2台を、同じ偽のクラウド(このスクリプト内)につないで確かめる
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const DB={},er=[];let down=false,delay=0;const wait=ms=>new Promise(r=>setTimeout(r,ms));
const dev=async(ctx)=>{const p=await ctx.newPage();p.on('pageerror',e=>{er.push(e.message);console.log('ERR',e.message)});p.on('console',m=>m.type()==='error'&&console.log(m.text()));await p.exposeFunction('__db',async(op,k,v)=>{await wait(delay);if(down)throw new Error('offline');if(op==='all')return JSON.stringify(DB);if(op==='get')return JSON.stringify(DB[k]??null);DB[k]=JSON.parse(v)});
  await p.addInitScript(()=>{const S=(id,d)=>({id,exists:d!=null,data:()=>d});window.claude={use:async n=>n==='user'?{id:async()=>'u'}:{collection:()=>({get:async()=>({docs:Object.entries(JSON.parse(await __db('all'))).map(([k,v])=>S(k,v))})}),doc:p=>{const k=p.split('/').pop();return{get:async()=>S(k,JSON.parse(await __db('get',k))),set:async v=>{await __db('set',k,JSON.stringify(v))}}}}}});
  await p.route('http://localhost:8123/',async r=>{const s=await r.fetch();await r.fulfill({response:s,body:(await s.text()).replace('loadLocal();opening();','window.__ev=s=>eval(s);loadLocal();opening();')})});
  await p.goto('http://localhost:8123/');for(let n=0;n<60;n++){const s=await p.evaluate(()=>{try{return __ev('W.length')}catch(e){return String(e)}});if(s>0)break;if(n==20)console.log('待ち',s,await p.evaluate(()=>document.body.innerText.slice(0,80)));await wait(100)}if(await p.locator('#fgo').count())await p.evaluate(()=>__ev('S.fac=S.fac||[0];S.ft=S.ft||1;setFac();closeSheet()'));return p};
const ctx=()=>b.newContext({viewport:{width:390,height:740}});
const learn=(p,a,n)=>p.evaluate(([a,n])=>__ev(`for(const id of W.slice(${a},${a+n}).map(w=>w.id)){P[id]={c:1,t:Date.now(),d:today()};save(id)}`),[a,n]);
const cnt=()=>new Set(Object.entries(DB).filter(([k])=>k!=='meta').flatMap(([,v])=>Object.keys(v.p))).size,loc=p=>p.evaluate(()=>__ev('Object.keys(P).length'));
const A=await ctx(),B=await ctx();let a=await dev(A),i=await dev(B);await wait(600);
await learn(a,0,30);await wait(900);await learn(i,30,30);await wait(900);console.log('1. 古い端末Bから保存しても60語残る:',cnt());
await a.close();delay=700;a=await dev(A);await learn(a,60,5);await wait(200);console.log('2. 読み終える前に保存しない(60のまま):',cnt());await wait(16000);delay=0;await wait(900);console.log('   読み終えた後は65:',cnt());
down=true;await a.close();a=await dev(A);await learn(a,65,20);await wait(300);await a.close();down=false;a=await dev(A);await wait(1500);console.log('3. 圏外で覚えた20語が次に開くと上がる(85):',cnt(),'端末',await loc(a));
await i.close();i=await dev(B);await wait(1200);console.log('4. 端末Bで開き直すと85:',await loc(i));
console.log(er);await b.close()})()
