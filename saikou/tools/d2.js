const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage();
let h=fs.readFileSync('index.html','utf8').replace('loadLocal();\nfetch','window.__w=(f,n)=>{S.fac=[f];setFac();return shuffle(L).slice(0,n).map(w=>w.w+"「"+first(w.m)+"」× "+wrongs(w,"ej").map(x=>first(x.m)).join(" / "))};window.__t=()=>{const t=performance.now();L.slice(0,50).forEach(w=>wrongs(w,"ej"));return (performance.now()-t)/50};\nloadLocal();\nfetch');
await p.route('**/i.html',r=>r.fulfill({contentType:'text/html',body:h}));await p.goto('http://localhost:8123/i.html');await p.waitForSelector('#fgo');
for(const f of[0,2,6,7])console.log((await p.evaluate(f=>__w(f,16),f)).join('\n'));console.log('ms',await p.evaluate(()=>__t()));await b.close()})()
