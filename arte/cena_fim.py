import numpy as np
from PIL import Image,ImageFilter,ImageDraw
K=2;A=Image.open('fim_arena2e.png').convert('RGB').resize((1536,1536),Image.LANCZOS)
def poe(c,n,cx,py,h,luz):
    f=Image.open(n+'_r.png');w=round(f.width*h/f.height);f=f.resize((w*K,h*K),Image.LANCZOS);q=np.asarray(f,np.float32).copy();q[...,:3]=np.clip(q[...,:3]*np.array(luz),0,255);f=Image.fromarray(q.astype('uint8'),'RGBA')
    s=Image.new('L',c.size,0);d=ImageDraw.Draw(s);r=w*.36;d.ellipse([(cx-r)*K,(py-h*.045)*K,(cx+r*1.25)*K,(py+h*.03)*K],fill=150)
    s=s.filter(ImageFilter.GaussianBlur(h*.03*K/2));c.paste((18,14,30),(0,0),s);c.paste(f,((round(cx-w/2))*K,(py-h)*K),f)
cs=[]
for n in('um_costas','ua_costas'):
    c=A.copy();poe(c,'eremir_luta',384,590,285,(1.06,1.02,1.08));poe(c,n,165,752,385,(1.16,1.1,1.06));poe(c,'elaor_costas2',603,752,385,(1.08,1.05,1.1));cs.append(c)
o=Image.new('RGB',(3096,1536),(20,18,26));o.paste(cs[0],(0,0));o.paste(cs[1],(1560,0));o.save('../batalha_final.png');o.resize((1548,768),3).save('../rasc.png')
