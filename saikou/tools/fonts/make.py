# 使う字だけを抜き出した軽いフォントを作る。引数: SourceSerif4.ttf(可変) ZenOldMincho-SemiBold.ttf。見出しの文言を増やしたら作り直す
import sys,re,os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset
D=os.path.dirname(os.path.abspath(__file__))
def out(f,chars,name):
    o=subset.Options();o.flavor='woff2';o.layout_features=['kern','liga','palt','mark','mkmk','lnum','ccmp','locl'];o.hinting=False
    s=subset.Subsetter(o);s.populate(text=chars);miss=set(chars)-set(map(chr,f.getBestCmap()));s.subset(f);p=f'{D}/{name}.woff2';subset.save_font(f,p,o);print(name,os.path.getsize(p)//1024,'KB','ない字',sorted(miss))
lat=''.join(map(chr,range(32,127)))+'éæðŋɑɔəɛɜɡɪʃʊʌʒʤʧˈˌθ–—’“”・＿'
for n,w,o in(('ss-d',600,46),('ss-r',400,16),('ss-b',600,18)):
    out(instantiateVariableFont(TTFont(sys.argv[1]),{'wght':w,'opsz':o}),lat,n)
out(instantiateVariableFont(TTFont(sys.argv[1]),{'wght':300,'opsz':60}),'0123456789','ss-l')   # 起動の演出の大きな数字
src=open(f'{D}/../index_v1.html',encoding='utf8').read()+open(f'{D}/../ui.py',encoding='utf8').read()
out(TTFont(sys.argv[2]),''.join(sorted(set(re.findall('[぀-ヿ一-龥々]',src))|set(map(chr,range(32,127)))|set('、。・（）？「」ー'))),'zen')
