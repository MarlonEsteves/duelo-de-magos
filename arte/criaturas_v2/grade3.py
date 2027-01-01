# figuras recortadas sobre verde com a régua de 10% (x da esquerda, y do pé): grade.py saida n1 n2 ...
import sys,cv2,numpy as np
L=[]
for n in sys.argv[2:]:
    a=cv2.imread(f'rec3/{n}.webp',-1).astype(float);k=a[...,3:]/255;v=a[...,:3]*k+np.array([90,150,90.])*(1-k);s=640/max(a.shape[:2]);v=cv2.resize(v,None,fx=s,fy=s,interpolation=3).clip(0,255).astype('uint8');h,w=v.shape[:2]
    for i in range(1,10):
        x=int(w*i/10);y=int(h*(1-i/10));t=2 if i==5 else 1
        cv2.line(v,(x,0),(x,h),(255,255,255) if i==5 else (200,230,255),1);cv2.line(v,(0,y),(w,y),(255,255,255) if i==5 else (200,230,255),1);cv2.putText(v,str(i),(x+2,h-4),0,.5,(0,0,255),t);cv2.putText(v,str(i),(2,y-2),0,.5,(0,0,255),t)
    cv2.putText(v,n,(w//2,18),0,.7,(0,0,255),2);o=np.zeros((645,645,3),np.uint8);o[:h,:w]=v;L.append(o)
while len(L)%3:L.append(L[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+3]) for i in range(0,len(L),3)]))
