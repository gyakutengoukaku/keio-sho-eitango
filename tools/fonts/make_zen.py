# Zen Old Mincho SemiBold を index.html（見出し・JSの文言）で使う字だけに絞る。文言を増やしたら作り直す
import sys,re,os
from fontTools.ttLib import TTFont
from fontTools import subset
src=open(sys.argv[2],encoding='utf8').read()
chars=''.join(sorted(set(re.findall('[぀-ヿ一-龥々]',src))|set(map(chr,range(32,127)))|set('、。・（）？「」ー『』〜…！：　')))
o=subset.Options();o.flavor='woff2';o.layout_features=['kern','liga','palt','ccmp','locl'];o.hinting=False
f=TTFont(sys.argv[1]);s=subset.Subsetter(o);s.populate(text=chars);s.subset(f);subset.save_font(f,'zen.woff2',o);print(os.path.getsize('zen.woff2')//1024,'KB')
