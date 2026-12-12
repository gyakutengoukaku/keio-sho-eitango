# /tmp/tts/{w,e}/ID.mp3 → OUT/a{w,e}/NN.json ({id: base64})
import os,sys,json,base64,glob
out=sys.argv[1]
for k in ('w','e'):
    d=f'{out}/a{k}';os.makedirs(d,exist_ok=True);P={}
    for f in glob.glob(f'/tmp/tts/{k}/*.mp3'):
        i=int(os.path.basename(f)[:-4]);P.setdefault(i//100,{})[i]=base64.b64encode(open(f,'rb').read()).decode()
    for n,v in P.items(): json.dump(v,open(f'{d}/{n:02d}.json','w'),separators=(',',':'))
    print(k,sum(len(v) for v in P.values()),len(P))
