# 音声v4: lessac-medium、圧縮なし(ピーク正規化のみ)、44.1kHz MPEG-1 MP3（MPEG-2 22kHz低ビットレートの劣化を解消）
import json,sys,wave,io,subprocess,os,array
from piper import PiperVoice
from piper.config import SynthesisConfig
kind=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
lo,hi=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,10**9)
v=PiperVoice.load('/tmp/dl/piper/en-us-lessac-medium.onnx')
W=json.load(open('/home/user/keio/words.json'))
cfg=SynthesisConfig(length_scale=1.1 if kind=='w' else 1.05, noise_scale=0.6)
br='64k' if kind=='w' else '56k'
for x in W:
    if not lo<=x['id']<hi: continue
    t=x['w'] if kind=='w' else x.get('e')
    p=f"{out}/{x['id']}.mp3"
    if not t or os.path.exists(p): continue
    b=io.BytesIO()
    with wave.open(b,'wb') as wf: v.synthesize_wav(t,wf,syn_config=cfg)
    b.seek(0); r=wave.open(b); sr=r.getframerate(); a=array.array('h',r.readframes(r.getnframes()))
    pk=max(1,max(abs(s) for s in a)); g=min(4.0,0.89*32767/pk)
    a=array.array('h',(int(s*g) for s in a))
    o=io.BytesIO()
    with wave.open(o,'wb') as wf: wf.setnchannels(1);wf.setsampwidth(2);wf.setframerate(sr);wf.writeframes(a.tobytes())
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','wav','-i','-','-af','adelay=80,apad=pad_dur=0.12,highpass=f=50,aresample=44100:resampler=soxr','-ac','1','-c:a','libmp3lame','-b:a',br,p],input=o.getvalue(),check=True)
print('done',kind,lo,hi)
