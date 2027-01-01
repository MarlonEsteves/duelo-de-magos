import cv2,numpy as np
x=cv2.imread('gq_m00.png');l=cv2.cvtColor(x.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
m=((l[...,2]>3)&(l[...,1]<9)&(l[...,0]>22)).astype(np.float32);m[:, 600:]=0;m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))),(0,0),1.5)[...,None]
n=l.copy();n[...,1]=l[...,1]*.3+5;n[...,2]=l[...,2]*.25+3;n[...,0]=np.clip(l[...,0]*1.04+3,0,97);l=l*(1-m)+n*m
cv2.imwrite('gq_m00.png',(cv2.cvtColor(l,cv2.COLOR_LAB2BGR).clip(0,1)*255).astype('uint8'))
