# v8: 学習画面の単語を中央上に大きく（長い単語は自動で縮小）
p='index.html';s=open(p,encoding='utf-8').read()
s=s.replace('''${tags(w)}<div class="word en">${esc(w.w)}</div>''','''${tags(w)}<div class="word en${w.w.length>=15?' xl':w.w.length>=11?' lw':''}">${esc(w.w)}</div>''',1)
s=s.replace('</style>\n</body>','''
/* v8 word center */
#study .card .tag{justify-content:center}
#study .card .word{text-align:center;font-size:clamp(46px,14vw,68px)!important;line-height:1.05;margin:14px 0 4px!important;letter-spacing:.005em;overflow-wrap:anywhere}
#study .card .word.lw{font-size:clamp(36px,10.5vw,52px)!important}
#study .card .word.xl{font-size:clamp(28px,8vw,40px)!important}
#study .card .ipa{justify-content:center}
#study .card .q{text-align:center}
#study .card.fast:not(.flip) .word{margin-top:auto!important}
@media (max-height:700px){#study .card .word{font-size:clamp(40px,12vw,56px)!important;margin-top:8px!important}#study .card .word.lw{font-size:clamp(32px,9.5vw,44px)!important}}
''' + '</style>\n</body>',1)
open(p,'w',encoding='utf-8').write(s)
