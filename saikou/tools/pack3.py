import json,base64,os
W=json.load(open('words.json'));N=json.load(open('new.json'));nid={o['id'] for o in N};S='/home/user/keio-sho-eitango/app'
O=[o for o in W if o['a']>=13 and o['id'] not in nid]
for k in 'we':
    src={}
    for n in range(63): src.update(json.load(open(f'{S}/a{k}/{n:02d}.json')))
    for a in sorted({o['a'] for o in O}): json.dump({str(o['id']):src[str(o['id'])] for o in O if o['a']==a},open(f'a{k}/{a:02d}.json','w'),separators=(',',':'))
for a in sorted({o['a'] for o in W if o['id'] in nid}):
    json.dump({str(o['id']):base64.b64encode(open(f"tts/w/{o['id']}.mp3",'rb').read()).decode() for o in W if o['a']==a and o['id'] in nid},open(f'aw/{a:02d}.json','w'),separators=(',',':'))
for a in sorted({o['a'] for o in W if o['id'] in nid and o['e']}):
    json.dump({str(o['id']):base64.b64encode(open(f"tts/e/{o['id']}.mp3",'rb').read()).decode() for o in W if o['a']==a and o['id'] in nid and o['e']},open(f'ae/{a:02d}.json','w'),separators=(',',':'))
b=[o['w'] for o in W if str(o['id']) not in json.load(open(f"aw/{o['a']:02d}.json"))] if len(W)<0 else []
print(len(os.listdir('aw')),len(os.listdir('ae')))
