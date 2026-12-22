# v21: 学年を選ぶ（2026-12-22 本人「何年生か選ばせてそれに応じて、およそで良いからカウントダウン」）
# S.gr = '1'|'2'|'3'(高3・既卒)。入試年 = 今の学年度+1+(3-学年)。日付は 2/14 ごろ(2027のみ要項で確定)。初回だけ選ぶ画面、設定でも変更
p='index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)

r('const EXAM=[2027,1,14];','''let EXAM=[2027,1,14];
const GRN={'1':'高1','2':'高2','3':'高3・既卒'};
function setExam(){const d=new Date(),ay=d.getMonth()>=3?d.getFullYear():d.getFullYear()-1;EXAM=[ay+1+(3-(+S.gr||3)),1,14];
  const y=EXAM[0],ro=n=>[[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']].reduce((a,[v,c])=>{while(n>=v){a+=c;n-=v}return a},'');
  document.querySelectorAll('.exY').forEach(e=>e.textContent=y);const rm=document.getElementById('exRo');if(rm)rm.textContent=ro(y)}
const exApprox=()=>EXAM[0]!==2027;
const exLbl=()=>'2/14'+(exApprox()?'ごろ':'');''')
r("$('#count').innerHTML=a>=0?`商学部 2/14 まで","$('#count').innerHTML=a>=0?`商学部 ${exLbl()} まで")
# 年の表示
r('<div class="oey">ENTRANCE EXAMINATION · 2027</div>','<div class="oey">ENTRANCE EXAMINATION · <span class="exY">2027</span></div>')
r('fill="#F1C400">MMXXVII</text>','fill="#F1C400" id="exRo">MMXXVII</text>')
r('<small class="ltn">ENTRANCE EXAMINATION 2027</small>','<small class="ltn">ENTRANCE EXAMINATION <span class="exY">2027</span></small>')
r('<em id="dDate">2/14</em>','<em id="dDate">2/14</em>')
r('<small>2027入試の英文</small>','<small><span class="exY">2027</span>入試の英文</small>')
r("語で 2027入試の英文の<b>","語で ${EXAM[0]}入試の英文の<b>")
r("<p class=\"cnt\">2027年入試の見込み：","<p class=\"cnt\">${EXAM[0]}年入試の見込み：")
r("語を覚えれば2027年もこの程度","語を覚えれば${EXAM[0]}年もこの程度")
r("$('#dDate').textContent=a>0?'1日'+per+'語':'2/14'}","$('#dDate').textContent=a>0?'1日'+per+'語'+(exApprox()?'（目安）':''):exLbl()}")
r("$('#opS').textContent=a===0?'本日':'2027'","$('#opS').textContent=a===0?'本日':String(EXAM[0])")
r("if(a>0)$('#opN').innerHTML=`<b>${a}</b><span>日</span>`","if(a>0)$('#opN').innerHTML=`${exApprox()?'<span>約</span>':''}<b>${a}</b><span>日</span>`")
r('function render(){renderQuote();','function render(){setExam();renderQuote();')
# 設定
r('''<label>起動時の演出<span>''','''<label>学年<span>入試までの日数と1日の目安がこの学年に合わせて変わります（入試日は2/14ごろで計算）。</span><select id="sGr"><option value="1">高1</option><option value="2">高2</option><option value="3">高3・既卒</option></select></label>
<label>起動時の演出<span>''')
r("['sOp','op']];","['sOp','op'],['sGr','gr']];")
# 初回の学年選び
CSS='''<style id="grcss">
#grq{position:fixed;inset:0;z-index:9000;display:flex;align-items:flex-end;justify-content:center;background:#000a22b3;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);animation:opFd .3s both}
#grq .gb{width:100%;max-width:520px;background:var(--card,#fff);color:var(--ink,#111);border-radius:18px 18px 0 0;padding:26px 22px calc(22px + env(safe-area-inset-bottom));box-sizing:border-box}
#grq h3{font:600 20px/1.35 var(--mi);margin:0 0 6px}#grq p{font-size:13.5px;color:var(--sub);margin:0 0 18px;line-height:1.6}
#grq button{display:flex;justify-content:space-between;align-items:center;width:100%;min-height:56px;margin-top:10px;padding:0 18px;border-radius:12px;border:1px solid var(--line);background:var(--bg);color:inherit;font:600 17px/1 var(--ja)}
#grq button em{font:400 13px/1 var(--ja);font-style:normal;color:var(--sub)}
</style>'''
r('</head>',CSS+'\n</head>')
r("/* ---------- boot ---------- */",'''function askGrade(){if(S.gr||document.getElementById('grq'))return;const d=new Date(),ay=d.getMonth()>=3?d.getFullYear():d.getFullYear()-1;
  const el=document.createElement('div');el.id='grq';
  el.innerHTML=`<div class="gb"><h3>いま何年生ですか？</h3><p>入試までの日数と、1日に進める語数の目安を合わせます。あとから設定で変えられます。</p>${['3','2','1'].map(g=>`<button data-g="${g}">${GRN[g]}<em>${ay+1+(3-g)}年2月の入試${g==='3'?'':'（目安）'}</em></button>`).join('')}</div>`;
  el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;el.remove();setOpt('gr',b.dataset.g);syncControls()});
  document.body.appendChild(el)}
/* ---------- boot ---------- */''')
r("try{opening()}catch(e){const o=document.getElementById('op');if(o)o.remove()}","try{opening()}catch(e){const o=document.getElementById('op');if(o)o.remove()} askGrade();")
open(p,'w',encoding='utf8').write(s);print('ok')
