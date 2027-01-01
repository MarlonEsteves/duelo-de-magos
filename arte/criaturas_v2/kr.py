import cv2,numpy as np
l=cv2.cvtColor(cv2.imread('gq_m02.png').astype(np.float32)/255,cv2.COLOR_BGR2LAB);h,w=l.shape[:2];Y,X=np.mgrid[:h,:w].astype(np.float32)
r=cv2.cvtColor(cv2.imread('fin2/m02.png').astype(np.float32)/255,cv2.COLOR_BGR2LAB)
g=np.clip((400-Y)/150,0,1)*np.clip((290-X)/50,0,1);v=np.clip((r[...,1]-4)/5,0,1);suc=np.clip((r[...,2]-r[...,1]*.9)/3,0,1)*np.clip((r[...,0]-34)/8,0,1);suc=cv2.GaussianBlur(suc,(0,0),.8)
s=v*(1-suc);n=l.copy();n[...,0]=l[...,0]*.78;n[...,1]=l[...,1]*.8;n[...,2]=l[...,2]*.5
q=l.copy();q[...,1]=3;q[...,2]=4;q[...,0]=np.clip(l[...,0]*1.12,0,80)
e=(g*s)[...,None];f=(g*suc)[...,None];o=l*(1-e-f).clip(0,1)+n*e+q*f
o=(cv2.cvtColor(o,cv2.COLOR_LAB2BGR).clip(0,1)*255).astype('uint8');cv2.imwrite('fin3/m02.png',o);cv2.imwrite('../rasc.png',cv2.resize(o[30:480,90:540],(900,900),interpolation=3))
