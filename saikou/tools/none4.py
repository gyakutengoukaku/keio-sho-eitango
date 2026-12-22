from none3 import *
import none3
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
F=['shou','kei','hou','bun','sou','kank','i','ri','yaku','kang'];J_=['商','経済','法','文','総合政策','環境情報','医','理工','薬','看護医療']
OV=dict(l.split('=',1) for l in '''bracket=かっこ；（所得などの）層
imperative=絶対に必要な；命令的な；急務
buffer=緩衝材；緩和する
hack=不正侵入する；うまいやり方
bustle=せわしなく動く；活気
maneuver=巧みに操る；策略；作戦行動
drone=ドローン；単調な低い音
default=初期設定；債務不履行
punk=パンク（音楽）；不良
arch=アーチ；弓形
chop=切り刻む
rumble=ゴロゴロ鳴る；轟音
stride=大またに歩く；歩幅；進歩
receptor=受容体；感覚器官
spike=急上昇；大くぎ；穂
exceedingly=非常に；きわめて
nexus=つながり；結びつき；中心
flounder=もがく；まごつく；ヒラメ
raft=いかだ；多数
canon=規範；正典；主要作品群
defer=延期する；（to〜）従う
pall=飽きられる；暗い影
hunch=直感；背を丸める
gravitation=引力；引き寄せられること
calculus=微積分学
transit=輸送；通過
parameter=変数；要因；限界
mole=モグラ；ほくろ；モル
cohort=（同じ特性の）集団；仲間
academia=学問の世界；大学
affiliation=提携；所属
nullify=無効にする；台なしにする
disenfranchise=選挙権・権利を奪う
artefact=人工物；工芸品
sceptical=懐疑的な
scepticism=懐疑的な態度；懐疑論
amidst=〜の真ん中に；〜の最中に
analog=アナログの；類似物
sync=同期（する）；一致
blubber=（クジラなどの）脂肪；泣きじゃくる
ambivalence=相反する感情；ためらい
ambivalent=相反する感情を持つ
situate=置く；位置づける
seep=にじみ出る
resonance=共鳴；響き
implant=埋め込む；植え付ける
polio=ポリオ；小児まひ
rewire=配線し直す；（脳などを）作り替える
affect=影響する
glitch=小さな不具合
cripple=機能をまひさせる；深刻な損害を与える
apprehend=逮捕する；理解する
trajectory=軌道；進む道筋
tweak=微調整する；ひねる
detritus=残骸；がれき；ごみ
encapsulate=要約する；カプセルに入れる
revelation=明らかにすること；意外な事実；啓示
susceptibility=影響されやすさ；感受性
psychic=霊能力のある；精神の
clinician=臨床医
bower=木陰；あずまや
boar=イノシシ；雄豚
serial=連続の；連載物
communion=親交；霊的な交わり
elevation=高度；高めること；昇進
preside=議長を務める；統括する
lucrative=もうかる
marital=結婚の；夫婦の
eugenic=優生学の
allay=（不安などを）静める
almond=アーモンド
bargain=取引'''.split('\n'))
def variant(w):
    v={w.replace('is','iz'),w.replace('ys','yz'),w.replace('our','or'),re.sub('^sc','sk',w),w.replace('ence','ense'),w.replace('ense','ence'),re.sub('re$','er',w),w.replace('logue','log')}-{w}
    return any(x in ALL for x in v)
def clean(t):
    t=re.sub(r"…?[‘']([をにのとがでは])'",r'〜\1',t);t=re.sub(r'〜([をにのとが])(?=[^\s])',r'〜\1',t)
    p=[x.strip(' 　,・') for x in re.split('；|・ ',t)];p=[re.sub(r'[)》>{}]+$','',x) for x in p if x and not x.startswith('=')]
    o=[]
    for x in p:
        x=x.replace(',','，') 
        if x not in o:o.append(x)
    return '；'.join(o[:3])
H,Z,DV=final();none=lambda r:r['w'] in('felt','bent','ness','jess','whirr') or variant(r['w'])
dr=[r['w'] for x in(H,Z,DV) for r in x if none(r)]
H,Z,DV=[[r for r in x if not none(r)] for x in(H,Z,DV)]
for x in(H,Z,DV):
    for r in x:
        if r['src']=='dic' and r['w'] not in XM: r['mean']=OV.get(r['w']) or clean(r['mean']) or r['m'] or ''
H=[r for r in H if r['mean']];Z=[r for r in Z if r['mean']];DV=[r for r in DV if r['mean']]
wb=Workbook()
def sheet(t,rows,der=False,first=False):
    ws=wb.active if first else wb.create_sheet();ws.title=t
    ws.append(['単語','意味']+(['もとの語'] if der else [])+['出た試験数','合計回数',*J_,'アプリ'])
    for r in rows:
        b=C[r['w']]['by'];ws.append([r['w'],r['mean']]+([r['r'].replace('develope','develop')] if der else [])+[r['n'],r['s'],*[b[f] for f in F],'収録済み' if r['w'] in app else ''])
    for x in ws[1]: x.font=Font(bold=True,color='FFFFFF');x.fill=PatternFill('solid',fgColor='A81E2D');x.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    for i,w in enumerate([19,44]+([15] if der else [])+[8,8]+[7]*10+[10],1): ws.column_dimensions[L(i)].width=w
    for r in ws.iter_rows(min_row=2,max_col=2):
        r[0].font=Font(bold=True)
        r[1].alignment=Alignment(wrap_text=True,vertical='center')
    ws.freeze_panes='B2';ws.auto_filter.ref=ws.dimensions;ws.page_setup.orientation='landscape';ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.sheet_properties.pageSetUpPr.fitToPage=True;ws.print_title_rows='1:1'
A=[r for r in H if r['n']>=2];B=[r for r in H if r['n']==1]
sheet('載っていない語（2試験以上）',A,first=True);sheet('1つの試験だけ',B);sheet('派生語・複合語',DV,True);sheet('基本語',Z)
ws=wb.create_sheet('見かた');ws.column_dimensions['A'].width=100
for t in ['慶應全学部の入試英語（2006〜2026年度、202試験）に出た語から、次の4つに載っている語を除いた。',
 '①ターゲット1900（1,900語） ②システム英単語（2,027語） ③英検準1級 単熟語EX ④中学単語（公式の一覧がないので、CEFR-Jという公開リストのA1〜A2で代用）',
 '①②は ukaru-eigo.com の見出し語一覧と照合した。シス単の多義語の章や、単語帳の中で派生語・関連語として小さく載っている語までは照合していない。',
 '「派生語・複合語」は、4つに載っている語から作れる語。もとの語を知っていれば意味を推測しやすい。もとの語は自動で判定したので、一部ずれがある。',
 '「基本語」は、4つにはないがごく一般的な語。中学〜高校基礎で習う語が多い。',
 '意味は、アプリにある語はアプリのもの、ない語は公開の英和辞書（ejdict）から短くしたもの。入試での意味と違うことがある。',
 '回数は文字の自動読み取りで数えたので、少し誤差がある。「1つの試験だけ」は読み間違いが混じりやすい。',
 '薬2006・2007・2021・2024、看護医療2021〜2024は入手できず、入っていない。個人学習用。']: ws.append([t]);ws.cell(ws.max_row,1).alignment=Alignment(wrap_text=True)
out='/mnt/project-files/saikou_eitango/慶應過去問_単語帳にない語_2006-2026.xlsx';wb.save(out)
print(len(A),len(B),len(DV),len(Z),'dropped variants',dr[:60])
raw={w.lower() for _,w in T}|{w.lower() for _,w in Y}|{w.lower() for w in EXRAW}
W=load_workbook(out);bad=[(s.title,r[0].value) for s in W.worksheets[:4] for r in s.iter_rows(min_row=2) if r[0].value in raw or r[0].value in J];print('overlap',bad)
print('blank',sum(not r['mean'] for x in(H,Z,DV) for r in x),'in app',sum(r['w'] in app for r in A),sum(r['w'] in app for r in H))
shou=[r for r in A if C[r['w']]['by']['shou']];print('商に出た',len(shou),'未収録',sum(r['w'] not in app for r in A))
for r in A[:12]+A[300:306]+A[900:906]+B[::260]+DV[::300]: print(r['w'],r['mean'],r['n'],r['s'],r['r'])
print([(r['w'],r['mean']) for r in A if re.search("[‘'=<>]",r['mean'])]);print(sum(1 for r in A if C[r['w']]['by']['shou']),sum(1 for r in H if r['w'] in app),len({r['w'] for r in A if C[r['w']]['by']['shou']}&{r['w'] for r in H if r['w'] in app}));print('hard',[r['w'] for r in A if r['z']<3.2][:40])
