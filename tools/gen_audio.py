# 全単語(と例文)の音声を piper(en-us lessac medium) で作り mp3 にする
import json,sys,wave,io,subprocess,os
from piper import PiperVoice
kind=sys.argv[1]  # w or e
out=f'/tmp/tts/{kind}'; os.makedirs(out,exist_ok=True)
v=PiperVoice.load('/tmp/dl/piper/en-us-lessac-medium.onnx')
W=json.load(open('/home/user/keio/words.json'))
br='32k' if kind=='w' else '24k'
for x in W:
    t=x['w'] if kind=='w' else x['e']
    p=f"{out}/{x['id']}.mp3"
    if not t or os.path.exists(p): continue
    b=io.BytesIO()
    with wave.open(b,'wb') as wf: v.synthesize_wav(t,wf)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','wav','-i','-','-ac','1','-b:a',br,p],input=b.getvalue(),check=True)
print('done',kind)
