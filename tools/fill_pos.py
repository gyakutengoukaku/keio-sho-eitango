# 品詞が空の語(ID3047〜)を単語集計Excel由来のallrowsの品詞で埋める
import json
W=json.load(open('words.json',encoding='utf-8'));R=json.load(open('allrows.json'))
M={'名詞':'名','形容詞':'形','動詞':'動','副詞':'副','固有名詞':'名','数詞':'数','接続詞':'接','間投詞':'間','前置詞':'前','助動詞':'助動','代名詞':'代','冠詞・限定詞':'冠'}
m={r[1].lower():r[2] for r in R};n=0
for w in W:
    if not w['pos']:
        p=M.get(m.get(w['w'].lower(),''),'')
        if p:w['pos']=p;n+=1
json.dump(W,open('words.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('filled',n,'empty',sum(1 for w in W if not w['pos']))
