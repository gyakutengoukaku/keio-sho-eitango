const V='tl-shell-3aebaa1748',A='tl-audio',S=['./','data.json','short.json','manifest.webmanifest','icon-192.png'];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(S.map(u=>new Request(u,{cache:'reload'})))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('tl-shell-')&&n!==V).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
  if(u.pathname.includes('/audio/')){e.respondWith(caches.open(A).then(async c=>await c.match(r.url)||fetch(r)));return}
  e.respondWith(caches.open(V).then(async c=>{const k=r.mode==='navigate'?'./':r;try{const n=await Promise.race([fetch(r),new Promise((_,f)=>setTimeout(f,4000))]);if(n.ok)c.put(k,n.clone());return n}catch(x){return await c.match(k,{ignoreSearch:true})||fetch(r)}}))});
