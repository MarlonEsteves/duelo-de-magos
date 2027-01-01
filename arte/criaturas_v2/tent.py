# tentáculo do ataque do Kraken na cor do corpo dele
import cv2,numpy as np
t=cv2.imread('/home/user/duelo/arte/fs_tent.webp',-1)
al=t[...,3]
b=cv2.cvtColor((t[...,:3]/255.).astype('f4'),cv2.COLOR_BGR2LAB);L,A,B=cv2.split(b)
azul=np.clip((-B-3)/10,0,1)           # só a pele azul; ventosas ficam claras
azul=cv2.GaussianBlur(azul,(0,0),.7)
L2=np.clip(L*1.05+9,0,78);q=np.clip(L2/36,0.35,1)*np.clip((95-L2)/40,.25,1)
n=cv2.merge([L2,27*q,4*q]);v=cv2.merge([np.clip(L*1.12+4,0,90),A*.3+2,B*.3+5])
o=n*azul[...,None]+v*(1-azul[...,None])
o=np.clip(cv2.cvtColor(o.astype('f4'),cv2.COLOR_LAB2BGR)*255,0,255).astype('uint8')
cv2.imwrite('tent_cor.png',np.dstack([o,al]))
H=1024;s=900/t.shape[0];a=cv2.resize(np.dstack([o,al]),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
c=np.full((H,576,3),128,'u1');y=(H-a.shape[0])//2;x=(576-a.shape[1])//2;m=a[...,3:]/255.
c[y:y+a.shape[0],x:x+a.shape[1]]=(a[...,:3]*m+c[y:y+a.shape[0],x:x+a.shape[1]]*(1-m));cv2.imwrite('tent_guia.png',c)
