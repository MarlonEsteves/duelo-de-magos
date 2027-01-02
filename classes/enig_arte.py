# recorta o cajado do Arcanista (estudo 1, fundo cinza) no formato dos outros, só na cópia de estudo
import cv2,numpy as np
from PIL import Image
D='duelo_arc/arte/';i=cv2.imread('arte/lj/enig0.png');h,w=i.shape[:2];BG=np.median(np.r_[i[:60].reshape(-1,3),i[:,:30].reshape(-1,3)],0)
d=np.abs(i.astype(int)-BG).max(2);sat=i.max(2).astype(int)-i.min(2)
f=((d<26)&(sat<16)).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(f,connectivity=4);A=np.zeros((h,w),bool)
for k in range(1,n):
    if st[k,4]>22 and (st[k,1]<260 or st[k,4]>3000):A|=lb==k
A=(~A).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(A);A=(lb==1+st[1:,4].argmax()).astype(np.uint8)*255
A=cv2.GaussianBlur(cv2.erode(A,np.ones((2,2))),(0,0),.7).astype(np.float32)/255;a=np.clip(A,.05,1)[...,None];c=np.clip((i-BG*(1-a))/a,0,255)
ys,xs=np.where(A>.5);y0,y1,x0,x1=ys.min()-4,ys.max()+2,xs.min()-11,xs.max()+11
c,A=c[y0:y1,x0:x1],A[y0:y1,x0:x1];e=720/c.shape[0];z=(round(c.shape[1]*e),720);c=cv2.resize(c,z,interpolation=cv2.INTER_AREA);A=cv2.resize(A,z,interpolation=cv2.INTER_AREA)
C=Image.fromarray(np.dstack([c[...,::-1],A*255]).clip(0,255).astype(np.uint8),'RGBA');C.save(D+'cajenigma.webp',quality=90,method=6)
bl=lambda r:cv2.GaussianBlur(A,(0,0),r);alt=(bl(3)*.3+bl(7)*.4+bl(14)*.3)*A;v=c[...,::-1]@np.array([.3,.59,.11])
M=Image.fromarray(np.dstack([A*0,alt*255,v,A*255]).clip(0,255).astype(np.uint8),'RGBA');M.save(D+'cajenigmam.webp',quality=82,method=6,exact=True);print(C.size,z[0]/720)
W=Image.new('RGB',(420,420),(60,110,130));q=C.crop((0,0,C.width,210)).resize((C.width*2,420));W.paste(q,(20,0),q);W.save('t46/en.png')
