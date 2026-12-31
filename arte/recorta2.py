import numpy as np
from PIL import Image,ImageDraw,ImageFilter
D='/home/user/duelo/arte/'
for i,(cx,cy,r) in enumerate([(192,191,151),(192,192,152.5),(192,189,156)]):
    im=Image.open(f'b{i}.png').convert('RGB')
    a=np.asarray(im,float);bg=a[:12].mean((0,1));df=np.abs(a-bg).sum(2);
    k=4;m=Image.new('L',(384*k,384*k));ImageDraw.Draw(m).ellipse([(cx-r)*k,(cy-r)*k,(cx+r)*k,(cy+r)*k],fill=255);m=m.resize((384,384),Image.LANCZOS)
    im.putalpha(m);b=int(r)+2;im.crop((cx-b,cy-b,cx+b,cy+b)).save(D+f'b{i}.webp',quality=90,method=6)
im=Image.open('mestre.png').convert('RGB');f=im.copy();W,H=im.size
for p in[(0,0),(W-1,0),(0,H//2),(W-1,H//2),(W//2,2),(0,450),(W-1,450)]:ImageDraw.floodfill(f,p,(255,0,255),thresh=46)
a=np.asarray(f);m=~((a[...,0]==255)&(a[...,1]==0)&(a[...,2]==255));m=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(.9))
im.putalpha(m);im=im.crop((26,14,492,505));im.thumbnail((360,380),Image.LANCZOS);im.save(D+'mestre.webp',quality=88,method=6);print(im.size)
