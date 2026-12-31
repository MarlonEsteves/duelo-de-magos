# recorta o cajado de adestramento (fundo branco) no mesmo formato dos outros
import cv2,numpy as np
from PIL import Image
D='/home/user/duelo/arte/'
i=cv2.imread('arte/cjd_1201.png');h,w=i.shape[:2];d=(255-i.min(2)).astype(int)
bg=np.zeros((h+2,w+2),np.uint8);q=i.copy();fl=4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE
for s in((2,2),(w-3,2),(2,h-3),(w-3,h-3)):cv2.floodFill(q,bg,s,0,(28,)*3,(28,)*3,fl)
# os vãos brancos de dentro do aro
n,lb,st,_=cv2.connectedComponentsWithStats((i.min(2)>236).astype(np.uint8))
A=bg[1:-1,1:-1]==255
for k in range(1,n):
    if st[k,4]>60 and st[k,1]<160:A|=lb==k
A=(~A).astype(np.uint8)*255;A=cv2.erode(A,np.ones((2,2)));A=cv2.GaussianBlur(A,(0,0),.7).astype(np.float32)/255
a=np.clip(A,.05,1)[...,None];c=np.clip((i-255*(1-a))/a,0,255);ys,xs=np.where(A>.5);y0,y1,x0,x1=ys.min()-4,ys.max()+2,xs.min()-11,xs.max()+11
c,A=c[y0:y1,x0:x1],A[y0:y1,x0:x1];e=720/c.shape[0];z=(round(c.shape[1]*e),720);c=cv2.resize(c,z,interpolation=cv2.INTER_AREA);A=cv2.resize(A,z,interpolation=cv2.INTER_AREA)
C=Image.fromarray(np.dstack([c[...,::-1],A*255]).clip(0,255).astype(np.uint8),'RGBA');C.save(D+'cajdoma.webp',quality=88,method=6)
bl=lambda r:cv2.GaussianBlur(A,(0,0),r);alt=(bl(3)*.3+bl(7)*.4+bl(14)*.3)*A;v=c[...,::-1]@np.array([.3,.59,.11])
M=Image.fromarray(np.dstack([A*0,alt*255,v,A*255]).clip(0,255).astype(np.uint8),'RGBA');M.save(D+'cajdomam.webp',quality=82,method=6,exact=True);print(C.size)
W=Image.new('RGB',(520,740),(60,110,130));W.paste(C,(20,10),C);W.paste(M,(270,10),M);W.save('ol.png')
