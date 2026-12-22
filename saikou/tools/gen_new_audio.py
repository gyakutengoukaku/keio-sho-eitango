# 追加語(ID 10000〜)の音声を作る: python3 gen_new_audio.py w|e  → tts/w/ID.mp3（既存アプリの音声v4と同じ設定）
import json,sys,wave,io,subprocess,os,array
from piper import PiperVoice
from piper.config import SynthesisConfig
kind=sys.argv[1]; out=f'/home/user/sk/tts/{kind}'; os.makedirs(out,exist_ok=True)
v=PiperVoice.load('/tmp/dl/piper/en-us-lessac-medium.onnx')
cfg=SynthesisConfig(length_scale=1.1 if kind=='w' else 1.05, noise_scale=0.6)
br='64k' if kind=='w' else '56k'
part=int(sys.argv[2]) if len(sys.argv)>2 else 0
for x in json.load(open('/home/user/sk/new.json'))[part::int(sys.argv[3]) if len(sys.argv)>3 else 1]:
    p=f"{out}/{x['id']}.mp3"
    if os.path.exists(p) or not (kind=='w' or x['e']): continue
    b=io.BytesIO()
    with wave.open(b,'wb') as wf: v.synthesize_wav(x['w'] if kind=='w' else x['e'],wf,syn_config=cfg)
    b.seek(0); r=wave.open(b); sr=r.getframerate(); a=array.array('h',r.readframes(r.getnframes()))
    pk=max(1,max(abs(s) for s in a)); g=min(4.0,0.89*32767/pk)
    a=array.array('h',(int(s*g) for s in a))
    o=io.BytesIO()
    with wave.open(o,'wb') as wf: wf.setnchannels(1);wf.setsampwidth(2);wf.setframerate(sr);wf.writeframes(a.tobytes())
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','wav','-i','-','-af','adelay=80,apad=pad_dur=0.12,highpass=f=50,aresample=44100:resampler=soxr','-ac','1','-c:a','libmp3lame','-b:a',br,p],input=o.getvalue(),check=True)
