import json
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
F=['shou','kei','hou','bun','sou','kank','i','ri','yaku','kang'];J=['商','経済','法','文','総合政策','環境情報','医','理工','薬','看護医療']
c=json.load(open('counts.json'));A=json.load(open('words.json'))
M={w['w'].lower():w['m'] for w in json.load(open('/home/user/keio-sho-eitango/app/words.json')) if w['m']};M.update({w['w']:w['m'] for w in A})
wb=Workbook()
def sheet(ws,head,rows,wid):
    ws.append(head)
    for r in rows: ws.append(r)
    for x in ws[1]: x.font=Font(bold=True,color='FFFFFF');x.fill=PatternFill('solid',fgColor='A81E2D');x.alignment=Alignment(horizontal='center',wrap_text=True,vertical='center')
    for i,w in enumerate(wid,1): ws.column_dimensions[L(i)].width=w
    ws.freeze_panes='B2';ws.auto_filter.ref=ws.dimensions
n=len(F)
ws=wb.active;ws.title='難語720（アプリ収録）'
R=[]
for w in sorted(A,key=lambda w:-sum(w['by'])): R.append([w['w'],w['pos'],w['m'],sum(w['by']),w['nx'],*w['by'],'他学部から追加' if w['id']>=10000 else '商学部の過去問'])
sheet(ws,['単語','品詞','意味','合計','出た試験数',*J,'収録元'],R,[18,7,34,8,10]+[9]*n+[16])
ws=wb.create_sheet('全単語')
R=[]
for w,d in c['words'].items():
    v=[d['by'][f] for f in F]
    if sum(v): R.append([w,M.get(w,''),sum(v),sum(e>='2006' for e in d['ex']),*v])
R.sort(key=lambda r:(-r[2],r[0]))
sheet(ws,['単語（見出し語）','意味','合計','出た試験数',*J],R,[20,34,8,10]+[9]*n)
ws=wb.create_sheet('読み取った試験')
sheet(ws,['年度',*J,'合計'],[[y,*[c['tot'].get(f'{y}{f}') or '入手できず' for f in F],sum(c['tot'].get(f'{y}{f}') or 0 for f in F)] for i,y in enumerate(range(2006,2027),2)],[8]+[11]*n+[10])
ws.append([]);
for t in ['数字は読み取れた英単語の数。問題文だけでなく設問・選択肢も含む。','OCR（文字の自動読み取り）で数えたので、読み間違いによる数え漏れや誤りが少し混じる。','「全単語」は変化形（複数形・過去形など）を見出し語にまとめて数えた。「難語720」は、その語の変化形だけを数えた。','2006〜2026年度。商学部は東進の過去問、他学部はCATの配布PDFから。個人学習用。']: ws.append([t])
wb.save('慶應全学部_英単語_学部別出現回数_2006-2026.xlsx');print(len(R),R[:3],R[500][:1])
print([r[0] for r in R if not r[1]][:150])
print('missing',[k for y in range(2006,2027) for k in [f'{y}{f}' for f in F] if k not in c['tot']], sum(k>='2006' for k in c['tot']))
