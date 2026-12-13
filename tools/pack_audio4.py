# 音声パック v4: /tmp/tts4 → tts2 → tts の順で優先。OUT/a{w,e}/NN.json
import os,sys,json,base64
out=sys.argv[1]; W=json.load(open('/home/user/keio/words.json'))
for k in ('w','e'):
    d=f'{out}/a{k}';os.makedirs(d,exist_ok=True);P={};c={}
    for x in W:
        i=x['id'];f=next((p for p in (f'/tmp/tts4/{k}/{i}.mp3',f'/tmp/tts2/{k}/{i}.mp3',f'/tmp/tts/{k}/{i}.mp3') if os.path.exists(p)),None)
        if not f: continue
        c[f.split('/')[2]]=c.get(f.split('/')[2],0)+1
        P.setdefault(i//100,{})[i]=base64.b64encode(open(f,'rb').read()).decode()
    for n,v in P.items(): json.dump(v,open(f'{d}/{n:02d}.json','w'),separators=(',',':'))
    print(k,c)
