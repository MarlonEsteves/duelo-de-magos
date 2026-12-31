from PIL import Image
import os
for o,F in(('n.png',['g360a','g360b','c0a','c2a','c2n']),('n2.png',['c0b1','c0b5','c0b10','c0b12','jSsolta','jQdados','jSdados'])):
    F=[f for f in F if os.path.exists(f+'.png')];print(F)
    I=[Image.open(f+'.png').convert('RGB') for f in F];m=Image.new('RGB',(sum(i.width+8 for i in I),700),'gray');x=0
    for i in I:
        m.paste(i,(x,0));x+=i.width+8
    m.save(o)
