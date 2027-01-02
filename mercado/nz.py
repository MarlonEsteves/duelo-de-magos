import camadas as C,cv2,numpy as np
L=[]
for v in'fc':
    c,a,R=C.junto('n',v,None);a=a[...,None];o=c*a+np.array([.75,.35,.55])*(1-a);q=np.zeros_like(o);q[R==2]=(.2,.4,1);q[R==6]=(1,.6,.2);L+=[o[200:720,110:530],q[200:720,110:530]]
cv2.imwrite('../t46/nz.png',(np.clip(np.hstack(L),0,1)*255).astype('uint8')[...,::-1])
