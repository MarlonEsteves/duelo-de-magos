# junta os 14 efeitos pequenos numa folha só: menos arquivos, mesma pintura
import cv2,glob,json,os,numpy as np
F=sorted(glob.glob('../fx_antes/fx_*.webp'));I={os.path.basename(f)[:-5]:cv2.imread(f) for f in F};W=1840
T={};x=y=8;lin=0;P=[]
for n,i in sorted(I.items(),key=lambda k:-k[1].shape[0]):
    h,w=i.shape[:2]
    if x+w+8>W:x=8;y+=lin+16;lin=0
    T[n]=[x,y,w,h];P.append((i,x,y));x+=w+16;lin=max(lin,h)
A=np.zeros((y+lin+8,W,3),'u1')
for i,x,y in P:A[y:y+i.shape[0],x:x+i.shape[1]]=i
cv2.imwrite('rec/fx.webp',A,[cv2.IMWRITE_WEBP_QUALITY,94]);B=cv2.imread('rec/fx.webp');print(A.shape,os.path.getsize('rec/fx.webp')//1024,'KB','erro médio',round(float(np.abs(A.astype(int)-B).mean()),3));json.dump(T,open('../fx_lugar.json','w'))
