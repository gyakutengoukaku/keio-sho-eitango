bash srv.sh; python3 ui.py; timeout 100 node t6.js $1 $2; python3 - "$1" <<'P'
import sys
from PIL import Image
D=[int(x) for x in (sys.argv[1] or '1234560')]
I=[[Image.open(f'/tmp/w{d}_{n}.png').convert('RGB').resize((273,518)) for n in range(7)] for d in D]
o=Image.new('RGB',(7*280,len(D)*524),'gray')
for y,r in enumerate(I):
  for x,i in enumerate(r):o.paste(i,(x*280,y*524))
o.save('/tmp/all.png')
P
