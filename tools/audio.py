# 録音済み音声(aw/NN.json, ae/NN.json: {id: base64 mp3})で読み上げる。無いときは端末の読み上げ
h=open('index.html').read()
if 'function preIds' in h: raise SystemExit('already')
def rep(a,b):
    global h
    assert h.count(a)==1,(a,h.count(a)); h=h.replace(a,b)
rep("function say(text,btn){","""const AUD=new Audio();AUD.preload='auto';const PACK={},PEND={};let AMAP=null;
function amap(){if(AMAP)return AMAP;AMAP=new Map();RAW.forEach(w=>{if(!w)return;AMAP.set(w.w,['w',w.id]);if(w.e)AMAP.set(w.e,['e',w.id])});return AMAP}
function pack(k,n){const key=k+n;if(PACK[key])return Promise.resolve(PACK[key]);return PEND[key]||(PEND[key]=fetch(`a${k}/${String(n).padStart(2,'0')}.json`).then(r=>r.ok?r.json():{}).catch(()=>({})).then(j=>PACK[key]=j))}
function preIds(ids){const s=new Set();(ids||[]).forEach(id=>{s.add('w'+Math.floor(id/100));s.add('e'+Math.floor(id/100))});s.forEach(x=>pack(x[0],+x.slice(1)))}
document.addEventListener('touchend',function u(){try{AUD.muted=true;AUD.src='data:audio/mpeg;base64,SUQzBAAAAAAAI1RTU0UAAAAPAAADTGF2ZjYwLjE2LjEwMAAAAAAAAAAAAAAA//NwwAAAAAAAAAAAAEluZm8AAAAPAAAABgAAAykAWlpaWlpaWlpaWlpaWlpaWnt7e3t7e3t7e3t7e3t7e3t7nJycnJycnJycnJycnJycnL29vb29vb29vb29vb29vb293t7e3t7e3t7e3t7e3t7e3t7/////////////////////AAAAAExhdmM2MC4zMQAAAAAAAAAAAAAAACQCowAAAAAAAAMpso+sIAAAAAAAAAAAAAAAAAD/80DEAAAAA0gAAAAATEFNRTMuMTAwVVVVVVVVVVVVVUxBTUUzLjEwMFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVf/zQsRbAAADSAAAAABVVVVVVVVVVVVVVVVVVVVVVVVVVUxBTUUzLjEwMFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVf/zQMSkAAADSAAAAABVVVVVVVVVVVVVVVVVVVVVVVVVTEFNRTMuMTAwVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV//NCxKMAAANIAAAAAFVVVVVVVVVVVVVVVVVVVVVVVVVVTEFNRTMuMTAwVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV//NAxKQAAANIAAAAAFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVX/80LEowAAA0gAAAAAVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVU=';AUD.play().then(()=>{AUD.pause();AUD.muted=false},()=>{AUD.muted=false})}catch(e){}},{once:true,passive:true});
function say(text,btn){""")
rep("  if(S.engine==='claude'&&tts){tts.speak(text,{language:'en',rate:+S.rate}).then(done,()=>{if(!device())done()});return}",
"""  const m=RAW.length?amap().get(text):null;
  if(m){const k=m[0],id=m[1],n=Math.floor(id/100);
    const play=b64=>{try{speechSynthesis.cancel()}catch(e){}AUD.pause();AUD.src='data:audio/mpeg;base64,'+b64;AUD.playbackRate=+S.rate||1;AUD.onended=AUD.onerror=done;AUD.play().catch(()=>{if(!device())done()})};
    const p=PACK[k+n];
    if(p&&p[id]){play(p[id]);return}
    if(!p){pack(k,n).then(j=>{if(j[id])play(j[id]);else if(!device())done()});return}
  }""")
rep("function flash(ids){","function flash(ids){preIds(ids);")
rep("function quiz(ids,kind,label,done){","function quiz(ids,kind,label,done){preIds(ids);")
rep("function learnLoop(ids,k){","function learnLoop(ids,k){preIds(ids);")
open('index.html','w').write(h); print('ok')
