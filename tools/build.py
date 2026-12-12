import json,re,glob
base=json.load(open('base.json')); cmu=json.load(open('cmu.json'))
G={}
for f in sorted(glob.glob('gen/*.txt')):
  for l in open(f,encoding='utf-8'):
    l=l.rstrip('\n')
    if not l: continue
    p=l.split('|')
    if p[1]=='-': G[p[0]]=None; continue
    assert len(p)==8,(f,l)
    G[p[0]]=dict(zip(['m','ph','phj','e','ej','rel','n'],p[1:]))
REN={'i':'I','american':'American','japanese':'Japanese','british':'British','european':'European','ceo':'CEO','chinese':'Chinese','asian':'Asian','tv':'TV','indian':'Indian','vietnamese':'Vietnamese','african':'African','ai':'AI','french':'French','protestant':'Protestant','german':'German','fao':'FAO','christian':'Christian','dna':'DNA','swedish':'Swedish','caucasian':'Caucasian','arab':'Arab','atlantic':'Atlantic','beethoven':'Beethoven','copernican':'Copernican','englishman':'Englishman','grecian':'Grecian','hawaiian':'Hawaiian','hindu':'Hindu','italian':'Italian','latin':'Latin','mafia':'Mafia','mexican':'Mexican','montreal':'Montreal','roman':'Roman','tory':'Tory','bali':'Bali','ngo':'NGO','burmese':'Burmese','australian':'Australian','euro':'euro','specie':'species','politic':'politics','gdp':'GDP','greek':'Greek','dutch':'Dutch','scottish':'Scottish','olympic':'Olympic','americanization':'Americanization','ethic':'ethics','logistic':'logistics'}
V={'aa':'ɑ','ae':'æ','ah':'ə','ao':'ɔ','aw':'aʊ','ay':'aɪ','eh':'ɛ','er':'ər','ey':'eɪ','ih':'ɪ','iy':'i','ow':'oʊ','oy':'ɔɪ','uh':'ʊ','uw':'u'}
C={'b':'b','ch':'ʧ','d':'d','dh':'ð','f':'f','g':'g','hh':'h','jh':'ʤ','k':'k','l':'l','m':'m','n':'n','ng':'ŋ','p':'p','r':'r','s':'s','sh':'ʃ','t':'t','th':'θ','v':'v','w':'w','y':'j','z':'z','zh':'ʒ'}
def ipa(w):
  pr=cmu.get(w.lower())
  if not pr: return ''
  ph=pr[0].split(); out=[]; nv=sum(1 for x in ph if x[:2] in V and x[-1].isdigit())
  for i,x in enumerate(ph):
    if x[-1].isdigit():
      base_=x[:-1]; s=x[-1]; mark={'1':'ˈ','2':'ˌ'}.get(s,'') if nv>1 else ''
      if base_=='ah' and s=='1': sym='ə'
      else: sym=V[base_]
      if mark:
        if out and i>0 and not ph[i-1][-1].isdigit(): out.insert(len(out)-1,mark)
        else: out.append(mark)
      out.append(sym)
    else: out.append(C.get(x,x))
  return ''.join(out)
def clean(s):
  if not s: return ''
  s=re.sub(r'^\s*(\(?[0-9a-zA-Z]{1,2}[\).]|\d+)\s+','',s.strip())
  s=re.sub(r'\s+',' ',s)
  if re.search(r'\(\s*[\w\s]{0,3}\)|\||_|\d\s*\)|\[|\]|[^\x00-\x7f’‘“”—–é]',s): return ''
  if len(re.findall(r'\b\d+\b',s))>2: return ''
  if not re.search(r'[.?!"”]$',s) and len(s)<60: return ''
  return s
out=[];miss=[]
for o in base:
  w=o['w']
  if 'src' not in o:
    g=G.get(w,'MISSING')
    if g=='MISSING': miss.append(w); continue
    if g is None: continue
    o.update(g); o['ipa']=ipa(REN.get(w,w))
  if not o.get('ipa'): o['ipa']=ipa(w)
  ke=clean(o.get('ke',''))
  rec={'id':len(out),'w':REN.get(w,w),'ipa':o['ipa'],'pos':o['pos'],'m':o['m'],'ph':o['ph'],'phj':o['phj'],'e':o['e'],'ej':o['ej'],'rel':o['rel'],'n':o['n'],'t':o['t'],'y':o['y'],'lv':o['lv'],'f':o['f'],'ke':ke,'ky':o['ky'] if ke else ''}
  out.append(rec)
print('missing',miss)
open('words.json','w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in out)+'\n]\n')
import collections
print(len(out),'noipa',sum(1 for r in out if not r['ipa']),'noke',sum(1 for r in out if not r['ke']),'nom',sum(1 for r in out if not r['m']))
print(collections.Counter(r['lv'] for r in out))
for r in out[::400]: print(r['w'],r['ipa'],r['m'][:20],'|',r['ke'][:90])
