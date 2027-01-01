import cv2,numpy as np,sys
from partes2 import *
o=[]
for z in sys.argv[1:]:
    n,f=z.split(':');i,L=partes2(n,int(f));a=i[...,3:]/255.;b=i[...,:3]*a+95*(1-a);g=b*.5
    for k,c in {1:(200,70,200),2:(90,240,250),3:(255,130,0),4:(60,200,60)}.items():g[L==k]=g[L==k]*.5+np.array(c)*.5
    o.append(np.hstack([cv2.resize(z.astype('uint8'),(int(i.shape[1]*850/i.shape[0]),850),interpolation=2) for z in(b,g)]))
k=(len(o)+1)//2;R=[np.hstack(o[:k]),np.hstack(o[k:])];W=max(r.shape[1] for r in R)
cv2.imwrite('r1.png',np.vstack([cv2.copyMakeBorder(r,0,0,0,W-r.shape[1],0) for r in R]))
