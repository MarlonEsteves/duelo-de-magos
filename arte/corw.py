# a pintura sem asas (w_x) ganha a cor da aprovada (j_x); onde a asa cobria, a cor vem do corpo em volta
import sys,numpy as np,cv2
import poli_c as PC
n=sys.argv[1];P=PC.A if n=='a' else PC.C
import os
src=f'w_{n}_bruta.png'
if not os.path.exists(src):os.rename(f'w_{n}.png',src)
W=cv2.imread(src).astype(np.float32)/255;J=cv2.imread(f'j_{n}.png').astype(np.float32)/255;H,L=W.shape[:2]
fw=(np.abs(W-W[4,4]).max(2)>.10).astype(np.uint8);fw=cv2.morphologyEx(fw,cv2.MORPH_CLOSE,np.ones((9,9)));fw[590:]=0
asa=np.zeros((H,L),np.uint8);cv2.fillPoly(asa,[np.array(P['frente'],np.int32)],1);cv2.fillPoly(asa,[np.array(P['tras'],np.int32)],1);asa=cv2.dilate(asa,np.ones((9,9)))
m=(fw*(1-asa)).astype(np.float32);lab=lambda c:cv2.cvtColor(c,cv2.COLOR_BGR2LAB);w,j=lab(W),lab(J);G=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
d=0;peso=0
for s,k in((7,1.),(25,.02),(70,.0004)):
    q=G(m,s);c=G((j-w)*m[...,None],s);d=d+c*k;peso=peso+q*k
d=d/(peso[...,None]+1e-7);o=w+d*G((fw).astype(np.float32),1.2)[...,None]
o=np.clip(cv2.cvtColor(o.astype(np.float32),cv2.COLOR_LAB2BGR),0,1);cv2.imwrite(f'w_{n}.png',(o*255).round().astype(np.uint8))
