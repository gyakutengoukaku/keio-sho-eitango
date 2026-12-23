import json,openpyxl,re,collections
W=json.load(open('words.json'));byw={}
for w in W: byw.setdefault(w['w'].lower(),w)
wb=openpyxl.load_workbook('/mnt/project-files/keio_sho_eigo/eitango_app/books/単語帳12冊_単語一覧.xlsx',read_only=True)
B=json.load(open('books.json'))
names=list(B)
sheets=wb.worksheets[1:]
SUF=['s','es','ed','d','ing','er','r','ers','or','ors','ion','ions','ation','ations','ition','ment','ments','ness','ity','ty','ly','ally','al','ial','ive','ful','less','ship','ism','ist','ists','able','ible','ize','ise','ization','ance','ence','ancy','ency','ant','ent','ous','ic','ical','y','ery','ry','ure','age','ee','hood','dom','ward','wards','en','ish']
BAD=set('的性化者人物事上中大小一的力的する')
def kan(s):return set(c for c in s if '\u4e00'<=c<='\u9fff')-BAD
def bases(x):
  out=set()
  for s in SUF:
    if x.endswith(s) and len(x)-len(s)>=3:
      st=x[:-len(s)];out|={st,st+'e'}
      if st.endswith('i'):out.add(st[:-1]+'y')
      if len(st)>3 and st[-1]==st[-2]:out.add(st[:-1])
      if s in('ation','ition','ion') and True: out|={st+'ate',st+'e'}
      if x.endswith('uction'):out.add(x[:-6]+'uce')
      if x.endswith('uct') or x.endswith('ucts'):out.add(re.sub('ucts?$','uce',x))
      if st.endswith('abil'):out.add(st[:-4]+'able')
      if st.endswith('ibil'):out.add(st[:-4]+'ible')
  return out
PRED=('er','or','ers','ors','ee','ees','ist','ists','ness','ment','ments','ion','ions','ity','ly','ing','ed','s','es','uct','ucts')
KEEP=set('fatal affection stranger hardship alternative hardly lately nearly shortly presently merely fairly barely scarcely shortly highly dearly greatly surely only early likely lovely ugly friendly elderly costly timely ally belly holy jolly bully rally reply supply apply comply imply multiply assembly butterfly accordingly gravely partly sharply'.split())
NK={};res={};samp=collections.Counter()
for k,ws in zip(names,sheets):
  bw={}
  for row in list(ws.iter_rows(values_only=True))[1:]:
    if row[1]:bw[str(row[1]).lower().strip()]=str(row[2] or '')
  have=set(B[k]['ids']);dv=[]
  for w in W:
    if w['id'] in have or w.get('lv')=='A':continue
    x=w['w'].lower()
    for b in bases(x):
      if b in bw and b!=x:
        sf=x[len(b.rstrip('e')):] if x.startswith(b.rstrip('e')) else ''
        ok=bool(kan(w['m'])&kan(bw[b]))
        if ok and x not in KEEP:dv.append(w['id']);samp[(x,b)]+=1
        if ok and x not in KEEP:NK[(x,b,w['m'][:10],bw[b][:10])]=1
        break
  res[k]=dv;print(k,len(have),len(dv))
json.dump(res,open('/tmp/dv.json','w'))
print(len(NK));import random;random.seed(2);L=list(NK);random.shuffle(L);print(L[:80])
