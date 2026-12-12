# 音声v2: 22.05kHz・48kbps・コンプレッサーで音量を上げる・先頭に無音100ms（聞き取りやすさ改善）
import json,sys,wave,io,subprocess,os
from piper import PiperVoice
from piper.config import SynthesisConfig
kind=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
v=PiperVoice.load('/tmp/dl/piper/en-us-lessac-medium.onnx')
W=json.load(open('/home/user/keio/words.json'))
src=json.load(open(sys.argv[3])) if len(sys.argv)>3 else None
cfg=SynthesisConfig(length_scale=1.1 if kind=='w' else 1.05)
br='48k' if kind=='w' else '40k'
for x in W:
    t=x['w'] if kind=='w' else (src.get(str(x['id'])) if src else x['e'])
    p=f"{out}/{x['id']}.mp3"
    if not t or os.path.exists(p): continue
    b=io.BytesIO()
    with wave.open(b,'wb') as wf: v.synthesize_wav(t,wf,syn_config=cfg)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','wav','-i','-','-af','adelay=100,highpass=f=70,acompressor=threshold=0.08:ratio=4:attack=5:release=60:makeup=3,alimiter=limit=0.95','-ar','22050','-ac','1','-b:a',br,p],input=b.getvalue(),check=True)
print('done',kind)
