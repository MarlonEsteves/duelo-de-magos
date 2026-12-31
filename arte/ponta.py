import json,math
from PIL import Image,ImageDraw,ImageFilter
B={'um_45':(0,0,200,200),'ua_32':(10,30,210,230)}
o=Image.new('RGB',(1280,640))
for i,(n,b) in enumerate(B.items()):
    im=Image.open(n+'_anel.png').convert('RGB');c=im.crop([v*2 for v in b]).resize((640,640),Image.LANCZOS);c.save(f'pt_{n}.png');o.paste(c,(i*640,0))
o.save('../zz.png')
