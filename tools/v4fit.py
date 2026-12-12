# 学習画面を1画面に収める（スクロールなし・答えは親指の届く下側）
h=open('index.html').read()
if 'data-ph' in h and 'fitv4' in h: raise SystemExit('already')
def rep(a,b):
    global h
    assert h.count(a)==1,(a[:70],h.count(a)); h=h.replace(a,b)
# phaseを#studyに反映
rep("function progress(","function setPh(p){$('#study').dataset.ph=p}\nfunction progress(")
rep("const w=RAW[RUN.ids[RUN.i]]; phase='test'; answered=false;","const w=RAW[RUN.ids[RUN.i]]; phase='test'; setPh('test'); answered=false;")
rep("const w=RAW[CARD.q[CARD.i]]; phase='card';","const w=RAW[CARD.q[CARD.i]]; phase='card'; setPh('card');")
rep("const w=RAW[FL.q[FL.i]]; phase='flash';","const w=RAW[FL.q[FL.i]]; phase='flash'; setPh('flash');")
rep("  phase='res'; $('#progBar').style.width='100%';","  phase='res'; setPh('res'); $('#progBar').style.width='100%';")
# 解答後: 下にカードを足さず、同じカードの中に解説（中だけスクロール）
rep("""    $('#stage').querySelector('.card').insertAdjacentHTML('afterend',`<div class="card" style="margin-top:12px;flex:none;min-height:0">${backHTML(w,ok?S.mode:'full')}</div>`);""",
"""    const tc=$('#stage').querySelector('.card');tc.classList.add('ans');tc.querySelector('.choices').insertAdjacentHTML('beforebegin',`<div class="fb">${backHTML(w,ok?S.mode:'full')}</div>`);""")
rep("    const okb=$('.choices .ok');if(okb)okb.scrollIntoView({block:'center'});\n","")
css='''
/* fitv4: 1画面に収める */
.study{height:100dvh;overscroll-behavior:contain}
.stop{padding:6px 12px 2px}
.stop .prog{height:6px}
.xbtn{height:40px;min-height:40px}
.study[data-ph=res] .smodes,.study[data-ph=flash] .smodes{display:none}
.study[data-ph=test] .smodes{justify-content:flex-end}.study[data-ph=test] .smodes button[data-m]{display:none}.study[data-ph=test] .smodes button{flex:none;padding:0 12px;min-height:28px}
.smodes{padding:0 12px 6px}.smodes button{min-height:32px;font-size:12px}
.stage{padding:4px 12px 8px;overflow:hidden}
.study[data-ph=res] .stage{overflow:auto}
.stage>.card{flex:1;min-height:0;overflow:auto;padding:16px 18px;border-radius:20px}
.tcard{flex:1!important;display:flex;flex-direction:column;overflow:hidden!important}
.tcard .tag,.fitcard .tag{flex-wrap:nowrap;overflow:hidden}
.tcard .tag span:nth-child(n+3){display:none}
.tcard .tag span{font-size:11px;white-space:nowrap}
.tcard .word{font-size:clamp(34px,10vw,52px);margin:10px 0 2px}
.tcard .ipa{font-size:15px}.tcard .spk{width:40px;height:40px}
.tcard .q{font-size:13px;margin-top:4px}
.tcard .choices{margin-top:auto;padding-top:10px;gap:8px}
.tcard .choices button{min-height:52px;padding:8px 14px;font-size:16px;line-height:1.35;border-radius:14px}
.tcard .idk{margin-top:8px}
.tcard .idk button{min-height:40px;font-size:13px;min-width:50%;border-radius:12px}
.tcard .fb{flex:1;min-height:60px;overflow:auto;margin-top:8px;padding:10px 12px;background:color-mix(in srgb,var(--ky) 8%,var(--card));border-radius:12px}
.tcard .fb .mean{font-size:19px}
.tcard.ans .choices{margin-top:8px}
.tcard.ans .choices button:not(.ok):not(.ng){display:none}
.tcard.ans .choices button{min-height:44px}
.tcard.ans .idk{display:none}
.tcard.ans .q{display:none}
.acts{padding:8px 12px calc(8px + env(safe-area-inset-bottom))}
.acts button{min-height:54px}
@media (max-height:700px){.tcard .word{font-size:clamp(30px,9vw,44px);margin-top:4px}.tcard .choices button{min-height:46px;font-size:15px}.acts button{min-height:48px}}
'''
rep('</style>\n</body>',css+'</style>\n</body>')
open('index.html','w').write(h);print('ok')
