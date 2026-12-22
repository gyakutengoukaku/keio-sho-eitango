// 起動の演出: コマ送りの画像と、開くまでの時間・スキップ・なし設定・初回を確かめる
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const er=[];
const mk=async(st,o={})=>{const c=await b.newContext({viewport:{width:390,height:740},deviceScaleFactor:1,...o});if(st)await c.addInitScript(s=>localStorage.setItem(s.k,s.v),{k:st.k,v:st.v});const p=await c.newPage();p.on('pageerror',e=>er.push(e.message));return p};
const p0=await mk();await p0.goto('http://localhost:8123/');await p0.waitForTimeout(700);await p0.screenshot({path:'/tmp/o_first.png'});await p0.click('#fgo');const ls=await p0.evaluate(()=>Object.entries(localStorage).find(([k,v])=>v.includes('"S"')));const st={k:ls[0],v:ls[1]};
const p=await mk(st);const cdp=await p.context().newCDPSession(p);await cdp.send('Emulation.setVirtualTimePolicy',{policy:'advance'}).catch(()=>{});
const p1=await mk(st);let t=Date.now();await p1.goto('http://localhost:8123/');await p1.waitForSelector('#op.out',{state:'attached'});console.log('開き始め',Date.now()-t);await p1.waitForSelector('#op',{state:'detached'});console.log('消えるまで',Date.now()-t);
const p2=await mk(st);t=Date.now();await p2.goto('http://localhost:8123/');await p2.waitForTimeout(250);await p2.mouse.click(200,300);await p2.waitForSelector('#op.out',{state:'attached',timeout:900});console.log('押して開く',Date.now()-t);
const off={k:st.k,v:st.v.replace('"op":1','"op":0')};const p3=await mk(off);await p3.goto('http://localhost:8123/');console.log('なし:',await p3.locator('#op').count());
const p4=await mk(st,{reducedMotion:'reduce'});await p4.goto('http://localhost:8123/');console.log('動きを減らす:',await p4.locator('#op').count());
// コマ送り: 全アニメーションを止めて時刻を指定
const q=await mk(st);await q.goto('http://localhost:8123/',{waitUntil:'commit'});await q.waitForSelector('#op');
const snap=async(ms,n)=>{await q.evaluate(ms=>document.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=ms}),ms);await q.screenshot({path:`/tmp/o${n}.png`})};
await q.evaluate(()=>{window.setTimeout=()=>0});for(const[i,ms]of[150,450,900,1400].entries())await snap(ms,i);
await q.evaluate(()=>document.querySelector('#op').click());for(const[i,ms]of[120,320,480,620,800,1100,1800].entries())await snap(ms,i+4);
console.log(er);await b.close()})()
