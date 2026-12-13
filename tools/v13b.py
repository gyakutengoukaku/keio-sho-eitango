import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p,encoding='utf-8').read()
assert '/* v13b */' not in s
css="""
/* v13b */
.tcard.ng1 .choices{margin-top:auto}
.tcard.ng1 .choices button:not(.ok):not(.ng){display:flex!important;opacity:1!important;color:var(--ink)}
.tcard.ng1 .choices button{min-height:52px}
.tcard .choices{counter-reset:ch}
.tcard .choices button{display:flex;align-items:center;gap:12px;counter-increment:ch}
.tcard .choices button::before{content:counter(ch);flex:none;width:26px;height:26px;border:1.5px solid #d5dbd8;border-radius:7px;display:grid;place-items:center;font:500 14px/1 -apple-system,Arial,sans-serif;color:#6b7570;background:#fff}
.choices button.ng{border-color:#c0504d!important;background:#fbe8ea!important;color:var(--ink)!important}
.choices button.ok{border-color:#4c9a5e!important;background:#e3f4e7!important;color:var(--ink)!important}
@media (max-height:700px){.tcard.ng1 .choices button{min-height:46px}}
@media (max-height:700px){.tcard .tag{display:none}.tcard .dots{display:none}.tcard .spk.pill{height:30px}.tcard .choices button::before{width:22px;height:22px;font-size:12px}.tcard .choices{gap:6px}}
"""
i=s.rindex('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok')
