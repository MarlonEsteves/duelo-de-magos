from PIL import Image,ImageFilter
from collections import deque
import numpy as np
b=Image.open('arte/lv_1.png').convert('RGB');B=np.asarray(b).astype(float)
w=(B.min(2)>225);m=np.zeros(w.shape,bool);q=deque([(0,0),(511,0),(0,511),(511,511)])
while q:
    y,x=q.popleft()
    if 0<=y<512 and 0<=x<512 and w[y,x] and not m[y,x]:
        m[y,x]=1;q.extend([(y+1,x),(y-1,x),(y,x+1),(y,x-1)])
A=Image.fromarray(((~m)*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
COR=dict(feiticeiro='c8321f',druida='2f8f3a',guardiao='2f6fd0',arcanista='7a35a8',xama='b06a2a',alquimista='c98a12',necromante='147a5c',cronomante='23468f',bruxo='5a1fa0',piromante='4a3a34',clerigo='8a8064',tempestario='46506e')
yy,xx=np.mgrid[:512,:512];sat=B.max(2)-B.min(2);lum=B.mean(2)
# apaga o medalhão pequeno do original: o novo é desenhado por cima, no centro da capa
gold=(B[...,0]-B[...,2]>60)&(B[...,1]>75)&~((xx-255)**2+(yy-249)**2<80**2)
g=np.asarray(Image.fromarray((gold*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.5))).astype(float)/255
pag=((lum>95)&(xx>330))|((xx>372)&(sat<30));r2=(xx-255)**2+(yy-249)**2;lum=np.where(r2<80**2,46,lum)
for c,h in COR.items():
    k=np.array([int(h[i:i+2],16) for i in(0,2,4)],float);T=np.clip(lum[...,None]/52*k*.78,0,255);f=np.maximum(g,pag.astype(float))[...,None]
    im=Image.fromarray((B*f+T*(1-f)).astype('uint8'));im.putalpha(A);im.save(f'capa_{c}.png')
