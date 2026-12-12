# 音声パック: /tmp/tts2/{w,e}（v2音声）を優先し、無ければ /tmp/tts/{w,e}（旧音声）。OUT/a{w,e}/NN.json
import os,sys,json,base64
out=sys.argv[1]; W=json.load(open('/home/user/keio/words.json'))
for k in ('w','e'):
    d=f'{out}/a{k}';os.makedirs(d,exist_ok=True);P={};c=[0,0]
    for x in W:
        i=x['id'];f2=f'/tmp/tts2/{k}/{i}.mp3';f1=f'/tmp/tts/{k}/{i}.mp3'
        f=f2 if os.path.exists(f2) else (f1 if os.path.exists(f1) else None)
        if not f: continue
        c[f==f2]+=1
        P.setdefault(i//100,{})[i]=base64.b64encode(open(f,'rb').read()).decode()
    for n,v in P.items(): json.dump(v,open(f'{d}/{n:02d}.json','w'),separators=(',',':'))
    print(k,'new',c[1],'old',c[0])
