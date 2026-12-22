// 不正解画面に覚え方を出しても1画面に収まるか（全語・小さい画面）と、詳細画面の見た目
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const[vw,vh]of[[320,568],[375,667],[390,664]]){const c=await b.newContext({viewport:{width:vw,height:vh},hasTouch:true,deviceScaleFactor:1});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('http://localhost:8123/');await p.click('#fgo');await p.click('#goMain');await p.waitForSelector('.ch:not(.hid)');
await p.click('#acts .idk');await p.waitForTimeout(100);
const r=await p.evaluate(async()=>{const W=await(await fetch('words.json')).json(),o=[],s=document.querySelector('#stage'),h=s.querySelector('.word');for(const w of W){h.textContent=w.w;h.className='word'+(w.w.length>11?' l':'');document.querySelector('#ask').textContent=w.k;if(s.scrollHeight>s.clientHeight)o.push([w.w,s.scrollHeight-s.clientHeight])}return o});
console.log(vw,'はみ出し',r.length,JSON.stringify(r.slice(0,8)),er);
await p.waitForTimeout(150);await p.screenshot({path:`/tmp/m${vw}.png`});await p.click('#acts button');await p.waitForTimeout(250);await p.screenshot({path:`/tmp/d${vw}.png`})}
await b.close()})()
