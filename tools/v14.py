import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(p, encoding='utf-8').read()
assert '/* v14 */' not in s

# ---- 1) distractors: same POS, look-alike spelling (but never 1-letter diff), similar level ----
a = s.index('function pickDistractors(w){')
b = s.index('function showQ(){')
NEW_PD = r'''/* v14 */
function lev(a,b){if(Math.abs(a.length-b.length)>2)return 9;const m=a.length,n=b.length;let pr=Array.from({length:n+1},(_,j)=>j);for(let i=1;i<=m;i++){const cu=[i];for(let j=1;j<=n;j++)cu[j]=Math.min(pr[j]+1,cu[j-1]+1,pr[j-1]+(a[i-1]===b[j-1]?0:1));pr=cu}return pr[n]}
function bgr(s){const o=new Set();for(let i=0;i<s.length-1;i++)o.add(s.slice(i,i+2));return o}
function dice(a,b){const A=bgr(a),B=bgr(b);if(!A.size||!B.size)return 0;let c=0;A.forEach(x=>{if(B.has(x))c++});return 2*c/(A.size+B.size)}
function cpre(a,b){let i=0;while(i<a.length&&i<b.length&&a[i]===b[i])i++;return i}
function csuf(a,b){let i=0;while(i<a.length&&i<b.length&&a[a.length-1-i]===b[b.length-1-i])i++;return i}
const LVN={A:0,B:1,C:2,D:3};
function pickDistractors(w){
  const ww=w.w.toLowerCase(), fm=first(w.m), p0=(w.pos||'')[0];
  const ok=x=>{if(x.id===w.id||!x.m||!x.pos||!p0||x.pos[0]!==p0)return false;
    const xw=x.w.toLowerCase(), xm=first(x.m);
    if(xw===ww||xm===fm||xm.includes(fm)||fm.includes(xm))return false;
    if(lev(xw,ww)<=1)return false;                       // 一文字違いは出さない
    if((xw.startsWith(ww)||ww.startsWith(xw))&&Math.abs(xw.length-ww.length)<=4)return false; // 派生形(economic/economical)は出さない
    if(dice(xm,fm)>=.5)return false;                      // ほぼ同じ意味は出さない
    const xs=x.m.split(/[；;、,]/).map(t=>t.replace(/[（(][^）)]*[）)]/g,'').trim()).filter(Boolean);if(xs.some(t=>dice(t,fm)>=.5||t===fm))return false;
    const k1=s=>(s.replace(/^[をにがでとへのはもA-Za-z〜～\s（）()]+/,'').match(/[\u4e00-\u9fff]/)||[''])[0];if(p0!=='名'&&k1(xm)&&k1(xm)===k1(fm))return false; // 動・形・副は同じ漢字で始まる意味(減少する/減る)を出さない
    return true};
  const pool=W.filter(ok);
  if(pool.length<3){const src=W.filter(x=>x.id!==w.id&&x.m);const o=new Set();while(o.size<3)o.add(src[Math.floor(Math.random()*src.length)]);return [...o]}
  const lw=LVN[w.lv]??1;
  const sc=x=>{const xw=x.w.toLowerCase();
    return dice(xw,ww)*6+Math.min(cpre(xw,ww),5)*1.2+Math.min(csuf(xw,ww),4)*.8
      +(x.pos===w.pos?1:0)+(Math.abs((LVN[x.lv]??1)-lw)<=1?1:0)-Math.abs(xw.length-ww.length)*.15+Math.random()*1.2};
  const ranked=pool.map(x=>[sc(x),x]).sort((a,b)=>b[0]-a[0]).slice(0,10).map(r=>r[1]);
  const out=[];const used=new Set([fm]);
  for(const x of shuffle(ranked)){const m=first(x.m);if(used.has(m))continue;if([...used].some(u=>dice(u,m)>=.5))continue;used.add(m);out.push(x);if(out.length===3)break}
  while(out.length<3){const x=pool[Math.floor(Math.random()*pool.length)];if(!out.includes(x))out.push(x)}
  return out;
}
'''
s = s[:a] + NEW_PD + s[b:]

# ---- 2) audio: Web Audio (unlocked on every tap) so async-loaded packs still play on iPhone ----
old_play = "const play=b64=>{try{speechSynthesis.cancel()}catch(e){}AUD.pause();AUD.src='data:audio/mpeg;base64,'+b64;AUD.playbackRate=+S.rate||1;AUD.onended=AUD.onerror=done;AUD.play().catch(()=>{if(!device())done()})};"
assert old_play in s
new_play = "const play=b64=>{try{speechSynthesis.cancel()}catch(e){}waPlay(b64,done,()=>{AUD.pause();AUD.src='data:audio/mpeg;base64,'+b64;AUD.playbackRate=+S.rate||1;AUD.onended=AUD.onerror=done;AUD.play().catch(()=>{if(!device())done()})})};"
s = s.replace(old_play, new_play)

WA = r'''
/* v14 audio: Web Audio */
let ACX=null,WSRC=null;const WBUF=new Map();
try{if(navigator.audioSession)navigator.audioSession.type='playback'}catch(e){}
function acx(){try{if(!ACX){const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;ACX=new C()}if(ACX.state!=='running')ACX.resume().catch(()=>{});return ACX}catch(e){return null}}
function waUnlock(){const c=acx();if(!c)return;try{const b=c.createBuffer(1,1,22050),s=c.createBufferSource();s.buffer=b;s.connect(c.destination);s.start(0)}catch(e){}}
['touchend','click','keydown'].forEach(ev=>document.addEventListener(ev,waUnlock,{passive:true,capture:true}));
function b64ab(b){const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u.buffer}
function waPlay(b64,done,fallback){const c=acx();if(!c){fallback();return}
  const go=buf=>{try{if(WSRC){try{WSRC.onended=null;WSRC.stop()}catch(e){}}const s=c.createBufferSource();s.buffer=buf;s.playbackRate.value=+S.rate||1;s.connect(c.destination);s.onended=()=>{if(WSRC===s)WSRC=null;done()};WSRC=s;s.start(0)}catch(e){fallback()}};
  const k=b64.length+':'+b64.slice(100,140);const hit=WBUF.get(k);if(hit){go(hit);return}
  try{c.decodeAudioData(b64ab(b64),buf=>{WBUF.set(k,buf);if(WBUF.size>300)WBUF.delete(WBUF.keys().next().value);go(buf)},()=>fallback())}catch(e){fallback()}}
'''
anchor = 'function say(text,btn){'
s = s.replace(anchor, WA + anchor, 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
