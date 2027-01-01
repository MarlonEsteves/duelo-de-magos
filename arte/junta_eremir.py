import cv2,numpy as np
S=2
a=cv2.resize(cv2.imread('eremir_b1.png'),None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4).astype(float)
x0,y0,x1,y1=[v*S for v in(425,310,565,450)];w=x1-x0
h=cv2.resize(cv2.imread('mh_eremir.png'),(w,w),interpolation=cv2.INTER_AREA).astype(float);r=a[y0:y1,x0:x1]
# mesmo fundo e mesma luz da pele
fh=np.median(h[10:60,-60:].reshape(-1,3),0);fr=np.median(r[10:60,-60:].reshape(-1,3),0);d=np.abs(h-fh).sum(2)[...,None];k=np.clip((d-14)/30,0,1);h=h*k+(h-fh+fr)*(1-k)
m=np.zeros((w,w),'uint8');P=np.array([(175,120),(260,120),(440,130),(440,470),(200,470),(130,300),(150,180)])*w/512;cv2.fillPoly(m,[P.astype(int)],255);m=cv2.GaussianBlur(m,(0,0),6)[...,None]/255.
pele=(k[...,0]>.9)&(m[...,0]>.9);pr=np.abs(r-fr).sum(2)>60;g=r[pr&(m[...,0]>.9)].mean(0)/h[pele].mean(0);h=h*(k*(g*.7+.3)+(1-k))
a[y0:y1,x0:x1]=r*(1-m)+np.clip(h,0,255)*m;cv2.imwrite('eremir_luta.png',a)
e=cv2.imread('elaor_c3.png');m=np.zeros(e.shape[:2],'uint8');cv2.ellipse(m,(501,435),(13,8),-10,0,360,255,-1)
hsv=e.astype(int);ouro=((hsv.max(2)-hsv.min(2)<40)&(m>0)).astype('uint8')*255;ouro=cv2.dilate(ouro,np.ones((3,3)));e=cv2.inpaint(e,ouro,3,cv2.INPAINT_NS)
e=cv2.resize(e[:,::-1],None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('elaor_costas.png',e)
z=np.hstack([cv2.resize(a[y0-40:y1+20,x0-60:x1].astype('uint8'),(600,600)),cv2.resize(e[700:980,60:340],(600,600))]);cv2.imwrite('../rasc.png',z)
