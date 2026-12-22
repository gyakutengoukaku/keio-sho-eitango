# 言い換えをまだ書いていない語を、memo_order.json の順に200語ずつ。python3 dumpp.py → 次の200語
import json,glob
D='/mnt/project-files/keio_sho_eigo/eitango_app/para/';have=set()
for f in glob.glob(D+'*.txt'):
    for l in open(f,encoding='utf8'):
        if '|' in l:have.add(int(l.split('|')[0]))
W={w['id']:w for w in json.load(open('/home/user/keio/words.json'))};O=json.load(open('/home/user/keio/memo_order.json'))
left=[i for i in O if i not in have];print('# 残り',len(left))
for i in left[:200]:
    w=W[i];print(f"{i}|{w['w']}|{w.get('pos','')}|{w['m'][:40]}")
