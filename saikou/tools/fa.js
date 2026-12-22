// 画面ごとに、実際に描画に使われた書体・太さ・大きさと、フォントの読み込み量を数える
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:700}});const p=await c.newPage();
let bytes=0,files=0;p.on('response',async r=>{if(/woff2/.test(r.url())){files++;try{bytes+=(await r.body()).length}catch(e){}}});
const s=await c.newCDPSession(p);await s.send('DOM.enable');await s.send('CSS.enable');
const an=async n=>{await p.waitForTimeout(900);const {root}=await s.send('DOM.getDocument',{depth:-1});const {nodeIds}=await s.send('DOM.querySelectorAll',{nodeId:root.nodeId,selector:'#app *'});const F={};
 const st=await p.evaluate(()=>[...new Set([...document.querySelectorAll('#app *')].filter(e=>e.offsetParent&&[...e.childNodes].some(x=>x.nodeType===3&&x.data.trim())).map(e=>{const c=getComputedStyle(e);return c.fontSize+'/'+c.fontWeight}))]);
 for(const id of nodeIds){const {fonts}=await s.send('CSS.getPlatformFontsForNode',{nodeId:id}).catch(()=>({fonts:[]}));fonts.forEach(f=>F[f.postScriptName||f.familyName]=(F[f.postScriptName||f.familyName]||0)+f.glyphCount)}
 console.log('■',n,'\n  書体',JSON.stringify(F),'\n  大きさ/太さ',st.length,'通り',st.sort().join(' '))};
await p.goto('http://localhost:8123/');await p.waitForSelector('#fgo');await p.click('#fgo');await an('ホーム');await p.click('#goMain');await p.waitForSelector('.ch:not(.hid)');await p.click('#acts .idk');await an('問題');
console.log('フォント取得',files,'ファイル',Math.round(bytes/1024),'KB');await b.close()})()
