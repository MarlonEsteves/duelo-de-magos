import sys;AR=list(sys.argv)
import camadas as C,cv2,numpy as np
# camada do chapéu sozinha, ampliada, sobre verde, com régua de 20 em 20: nome:v:x0:y0:lado
L=[]
for g in AR[2].split(','):
    k,v,x,y,l=g.split(':');x,y,l=int(x),int(y),int(l);c,a,_=C.chapeu(k,v);a=a[...,None];o=c*a+np.array([.2,.75,.35])*(1-a);o=(np.clip(o,0,1)*255).astype('uint8')[y:y+l,x:x+l];z=620/l;o=cv2.resize(o,(620,620),interpolation=cv2.INTER_CUBIC)
    for t in range(0,l,20):
        p=int(t*z);cv2.line(o,(p,0),(p,8),(255,255,255),1);cv2.line(o,(0,p),(8,p),(255,255,255),1)
        if t%40==0:cv2.putText(o,str(x+t),(p,22),0,.42,(255,255,255),1);cv2.putText(o,str(y+t),(10,p+4),0,.42,(255,255,255),1)
    L.append(o)
n=3
while len(L)%n:L.append(np.zeros_like(L[0]))
cv2.imwrite(AR[1],np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)])[...,::-1])
