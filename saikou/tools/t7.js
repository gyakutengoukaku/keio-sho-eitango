// 日付から曜日の演出が選ばれるか、設定の試し見が実時間で最後まで進むか
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const er=[];
for(let i=20;i<27;i++){const c=await b.newContext({viewport:{width:390,height:740},timezoneId:'Asia/Tokyo'});const p=await c.newPage();p.on('pageerror',e=>er.push(e.message));await p.clock.setFixedTime(new Date(`2026-12-${i}T08:00:00+09:00`));await p.goto('http://localhost:8123/',{waitUntil:'commit'});await p.waitForSelector('#op.k'+((i-20)%7),{state:'attached',timeout:4000});console.log('12/'+i,'k'+(i-20)%7);await c.close()}
const p=await(await b.newContext({viewport:{width:390,height:740},deviceScaleFactor:1})).newPage();p.on('pageerror',e=>er.push(e.message));await p.goto('http://localhost:8123/');await p.click('#fgo');await p.waitForSelector('#op',{state:'detached'});
for(const d of[1,2,3,4,5,6,0]){await p.click('[data-v=set]');if(d==1)await p.locator('.dy').scrollIntoViewIfNeeded(),await p.screenshot({path:'/tmp/set.png'});const t=Date.now();await p.click(`[data-dy="${d}"]`);await p.waitForSelector('#op.out',{state:'attached'});const a=Date.now()-t;await p.waitForSelector('#op',{state:'detached'});console.log(d,a,Date.now()-t,await p.locator('#op').count())}
// 途中で連打
await p.click('[data-v=set]');await p.click('[data-dy="3"]');await p.waitForTimeout(200);await p.mouse.click(200,300);await p.waitForTimeout(1500);console.log('連打後',await p.locator('#op').count());
console.log(er);await b.close()})()
