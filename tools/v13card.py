import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(p, encoding='utf-8').read()
old_head = s[s.index('function head(w){'):]
old_head = old_head[:old_head.index('\n')]
new_head = ("function dots(w){const n={N:0,C:1,B:2,A:3}[st(w.id).r]||0;return `<span class=\"dots\" aria-label=\"習熟度 ${n}/3\">${[0,1,2].map(i=>`<i class=\"${i<n?'on':''}\"></i>`).join('')}</span>`}\n"
            "function head(w){return `${tags(w)}<span class=\"posb\">${posB(w)}</span><div class=\"word en${w.w.length>=15?' xl':w.w.length>=11?' lw':''}\">${esc(w.w)}</div>"
            "<div class=\"ipa\">${w.ipa?`<span class=\"en\">/${esc(w.ipa)}/</span>`:''}<button class=\"spk pill\" data-say=\"${esc(w.w)}\" aria-label=\"発音を聞く\">${SPK}<b>発音</b></button></div>${dots(w)}`}")
assert 'function dots(w)' not in s
s = s.replace(old_head, new_head)
css = """
/* v13 card */
#study .card,#sheetCard{border-top:6px solid #CFA23A!important}
.card>.posb,#sheetCard>.posb{display:flex;justify-content:center;gap:6px;margin-top:10px}
.card>.posb i,#sheetCard>.posb i{font:700 14px/1 'Zen Kaku Gothic New',sans-serif;padding:7px 14px;border-radius:999px}
#study .card .word,#sheetCard>.word{font-family:-apple-system,BlinkMacSystemFont,"Helvetica Neue","Segoe UI",Arial,sans-serif!important;font-weight:800!important;letter-spacing:-.01em!important;color:#17221c;text-align:center;margin:8px 0 6px!important}
#sheetCard>.word{font-size:clamp(36px,10vw,52px)}
#sheetCard>.ipa{justify-content:center}
.spk.pill{width:auto;height:34px;border-radius:999px;background:#fff;color:#4a5550;border:1.5px solid #d5dbd8;padding:0 14px;gap:6px;display:inline-flex;align-items:center;font:500 14px 'Zen Kaku Gothic New',sans-serif}
.spk.pill svg{width:18px;height:18px;color:#2b3a33}
.spk.pill b{font-weight:500}
.dots{display:flex;justify-content:center;gap:9px;margin:10px 0 4px}
.dots i{width:13px;height:13px;border-radius:50%;border:2.5px solid #d3e2d8;box-sizing:border-box}
.dots i.on{background:#4c9a5e;border-color:#4c9a5e}
@media (max-height:700px){.dots{margin:6px 0 2px}.card>.posb{margin-top:4px}}
"""
i = s.rindex('</style>')
s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('ok')
