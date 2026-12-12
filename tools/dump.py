import json,sys
W=json.load(open('/home/user/keio/words.json'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for w in W[a:b]: print(f"{w['id']}|{w['w']}|{w['pos']}|{w['m'][:30]}|{w['ph']}")
