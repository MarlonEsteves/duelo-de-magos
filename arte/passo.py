# aprendiz subindo: recorta do fundo cinza e apaga os degraus pintados junto
import numpy as np,cv2
from PIL import Image
a=np.array(Image.open('passo1.png').convert('RGB'));H,W=a.shape[:2];y,x=np.mgrid[0:H,0:W];mx=a.max(2).astype(int);mn=a.min(2).astype(int);cz=((mx-mn)<20)&(mx>70)
cz|=((mx-mn)<26)&(x<232)&(y>396)&(y>396+(x-95)*.95)          # os degraus, com as bordas escuras
n,l=cv2.connectedComponents(cz.astype('uint8'),connectivity=4);b=np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]]));fora=np.isin(l,b[b>0])&cz
f=(~fora).astype('uint8');f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5)));n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+s[1:,4].argmax()).astype('uint8')
al=cv2.GaussianBlur(cv2.erode(f,np.ones((3,3))).astype(np.float32),(0,0),1)
c=a.astype(np.float32);c=c*[.86,.88,.92]
ys,xs=np.where(al>.3);k=max(abs(xs.min()-252),abs(xs.max()-252))+14;x0,x1=252-k,252+k;y0,y1=ys.min()-14,min(H,ys.max()+16)
o=Image.fromarray(np.dstack([c,al*255]).clip(0,255).astype('uint8'),'RGBA').crop((x0,y0,x1,y1));print(o.size);o.thumbnail((400,480),Image.LANCZOS);o.save('/home/user/duelo/arte/passo.webp',quality=90,method=6,exact=True);z=Image.new('RGB',o.size,(90,130,90));z.paste(o,(0,0),o);z.save('../v61.png')
