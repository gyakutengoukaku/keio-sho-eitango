import json,glob,re,collections
rows=json.load(open('allrows.json'))
ej={}
for f in sorted(glob.glob('/tmp/ejdict/*.txt')):
  for l in open(f):
    h,_,m=l.rstrip('\n').partition('\t')
    for x in h.split(','): ej.setdefault(x.strip().lower(),m)
MJ=[x for x in json.load(open('meiji_words.json')) if not x.get('ex')]
M={x['w'].lower():x for x in MJ}
EXTRA=set('environmentally manga underlined globally prioritize manufacturing politically millennial multilingualism critically digitize enormously ethnically unrestricted competitiveness database entrepreneurial networking packaging extensively flooding intentionally profitability unproductive explicitly aggressively cheerfully compelling continuously counterargument crucially damaging entrepreneurship foundational globalize impoverished ingeniously interactive kidnapping maximization methodology multicultural newfound outperform productively purchasing rationally routinely unappealing unintended unmanageable unsettling unsustainable wholeness underpaid millennia cheater multiethnic redistribution businesspeople commenter degrowth ngo buyback download overspend participative polluted societal sushi aerobics anglophone camcorder connectedness entitlement globalist industrialized informational interactivity laterally mindset postindustrial pricing redevelopment seasoned startup tech testable unhealthily vicariously worldview acutely aesthetically affiliated analogical archive arrogantly backstory belatedly bewildered biased biometric bonding catering ceaselessly centralized coaching coincidentally collaborative comprehensively computerization computing contrastingly controversially coronavirus credential cyberspace daunting deceptively desperately destabilization detectable differentiation disciplined discontinued discreetly disturbing diversified dopamine downside effortlessly elegantly equipped ethically euro externally extravagantly falsely fax federally fervently filmmaking forecaster generational genuinely geopolitical globalized grossly harshly harshness hierarchically homepage incessantly inclusiveness innovatively insightful interconnection internally internationally kickstart legitimately lending livability macro mechanized methodically mindfulness multiculturalism multipurpose neurobiology nongovernmental nonjudgmental nonrenewable notoriously objectively obsessively openness oppressed outraged outrageously outsource outsourcing overachiever overcapacity performative policymaker postmodern prematurely progressively racially reassess recklessly recycling reevaluate refrigerated refundable regionalization reinterpretation reintroduce reinvention remotely reshaping responsiveness restructuring retrain rework rigidly rigorously robustly scheduling screenwriter searchable selfie selfishly selflessly shareholding smuggling socializing sociologically solidly standardized starkly startled startlingly steeply subfield sustainably technologically telecommute telecommuting tempura tentatively transformative unassisted uncaring unchallenged underperform underway unevenly unfashionable unforeseeable unifying uniqueness unpatriotic unproven unreachable unsurprisingly unsustainability unusable unvaccinated unwillingness violator vocationally woefully yuppie'.split())
PS={'名詞':'名','動詞':'動','形容詞':'形','副詞':'副','前置詞':'前','代名詞':'代','接続詞':'接','助動詞':'助動','冠詞・限定詞':'冠','数詞':'数','間投詞':'間','その他':'','小辞(to/not等)':'副'}
LVM={'基礎':'A','標準':'B','発展':'C','難関':'D'}
lem=collections.OrderedDict()
for r in rows:
  if r[2]=='固有名詞':continue
  lem.setdefault(r[1],[]).append(r)
def good(s,forms):
  if not s:return -1
  s=s.strip(); n=len(s)
  if n<30 or n>200: return 0
  bad=len(re.findall(r'[^A-Za-z ,.\'’‘“”"\-;:?!()]',s))
  if re.search(r'\(\s*\)|\|| \d+ |_{2,}',s): bad+=5
  words=set(re.findall(r"[a-z]+",s.lower()))
  if not words&forms: bad+=10
  return 100-bad*5-abs(n-100)/10
out=[]
for w,rs in lem.items():
  yrs=set()
  for r in rs: yrs|=set(x.strip() for x in (r[7] or '').split(',') if x.strip())
  t=sum(int(r[3]) for r in rs); y=len(yrs)
  if not (w in M or (w in ej and len(w)>2) or w in EXTRA): continue
  rs2=sorted(rs,key=lambda r:-int(r[3]))
  forms=[]
  for r in rs2:
    for x in (r[8] or '').split(','):
      x=x.strip()
      if x and x not in forms: forms.append(x)
  fs=set(f.lower() for f in forms)|{w}
  best=max(rs2,key=lambda r:good(r[9],fs))
  ex=(best[9] or '').strip(); ky=best[10]
  if good(ex,fs)<40: ex='';ky=''
  pos='・'.join(dict.fromkeys(PS.get(r[2],'') for r in rs2 if int(r[3])>=max(2,int(rs2[0][3])*0.15) and PS.get(r[2],'')))
  o={'w':w,'pos':pos,'t':t,'y':y,'lv':LVM.get(rs2[0][5],'C'),'f':', '.join(forms[:6]),'ke':ex,'ky':str(ky or '')}
  if w in M:
    m=M[w]
    for k in ['ipa','pos','m','ph','phj','e','ej','rel','n','lv']: o[k]=m.get(k,'')
    o['src']='meiji'
  else: o['ejd']=ej.get(w,'')
  out.append(o)
out.sort(key=lambda o:(-o['t'],-o['y']))
json.dump(out,open('base.json','w'),ensure_ascii=False,indent=0)
new=[o for o in out if 'src' not in o]
print(len(out),'new',len(new), 'no ke',sum(1 for o in out if not o['ke']))
print(collections.Counter(o['lv'] for o in new))
