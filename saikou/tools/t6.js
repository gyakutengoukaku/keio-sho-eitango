// 曜日ごとの演出のコマ送り。引数で曜日を絞れる(0日〜6土)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const er=[];const D=process.argv[2]?[...process.argv[2]].map(Number):[1,2,3,4,5,6,0];const [vw,vh]=(process.argv[3]||'390x740').split('x').map(Number);
await Promise.all(D.map(async d=>{const c=await b.newContext({viewport:{width:vw,height:vh}});const q=await c.newPage();q.on('pageerror',e=>er.push(d+e.message));await q.goto('http://localhost:8123/');await q.click('#fgo');await q.waitForSelector('#op',{state:'detached'});await q.waitForTimeout(300);await q.click('[data-v=set]');
await q.evaluate(()=>{window.setTimeout=()=>0});await q.click(`[data-dy="${d}"]`);
const snap=async(ms,n)=>{await q.evaluate(ms=>document.getAnimations({subtree:true}).forEach(a=>{if(window.OLD?.has(a))return;a.pause();a.currentTime=ms+(a.effect.getTiming().delay<0?0:0)}),ms);if(ms>900)await q.evaluate(()=>{const s=document.querySelector('#opt b span');if(s)s.textContent='54'});await q.screenshot({path:`/tmp/w${d}_${n}.png`})};
await q.waitForTimeout(950);await snap(350,0);await snap(1000,1);await snap(1900,2);await q.evaluate(()=>{window.OLD=new Set(document.getAnimations({subtree:true}));document.querySelector('#op').click()});for(const[i,ms]of[300,520,800,1050].entries())await snap(ms,i+3)}));
console.log(er);await b.close()})()
