const V='tl-shell-dd6c6419f1',A='tl-audio2',S=["./", "data.json", "short.json", "manifest.webmanifest", "icon-192.png", "font/LICENSE.txt", "font/nj5.woff2", "font/nj7.woff2", "font/nj9.woff2", "font/num.woff2", "font/serif.woff2"];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(S.map(u=>new Request(u,{cache:'reload'})))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n==='tl-audio'||n.startsWith('tl-shell-')&&n!==V).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
  if(/\/roomg\//.test(u.pathname)){e.respondWith(caches.open(A).then(async c=>{const m=await c.match(r.url);if(m)return m;const n=await fetch(r);if(n.ok)c.put(r.url,n.clone());return n}));return}
  if(/\/(audio|room)\//.test(u.pathname)){e.respondWith(caches.open(A).then(async c=>await c.match(r.url)||fetch(r)));return}
  if(/\/(img|font)\//.test(u.pathname)){e.respondWith(caches.open(V).then(async c=>{const m=await c.match(r.url);if(m)return m;const n=await fetch(r);if(n.ok)c.put(r.url,n.clone());return n}));return}
  e.respondWith(caches.open(V).then(async c=>{const k=r.mode==='navigate'?'./':r;try{const n=await Promise.race([fetch(r),new Promise((_,f)=>setTimeout(f,4000))]);if(n.ok)c.put(k,n.clone());return n}catch(x){return await c.match(k,{ignoreSearch:true})||fetch(r)}}))});
