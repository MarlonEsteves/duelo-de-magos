import cv2,numpy as np,os
a=cv2.imread('gp_m01.png').astype(float);S=3
A=cv2.resize(a,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
for n,(x,y) in dict(e=(225,460),d=(590,460)).items():
    f=f'dh_{n}_1.png'
    if not os.path.exists(f):continue
    h=cv2.resize(cv2.imread(f),(480,480),interpolation=cv2.INTER_AREA).astype(float)
    b=dict(e=(20,200),d=(400,200))[n];h=h*(np.median(A[y*S+b[1]:y*S+b[1]+60,x*S+b[0]:x*S+b[0]+50],(0,1))/np.median(h[b[1]:b[1]+60,b[0]:b[0]+50],(0,1)));m=np.zeros((480,480),np.float32)
    P=dict(e=[(20,130),(150,125),(260,125),(300,160),(310,320),(215,435),(60,435),(20,330)],d=[(95,165),(130,125),(260,125),(325,170),(325,430),(170,430),(100,330)])[n]
    cv2.fillPoly(m,[np.array(P)],1.);m=cv2.GaussianBlur(m,(0,0),10)[...,None]
    s=np.s_[y*S:y*S+480,x*S:x*S+480];A[s]=A[s]*(1-m)+h*m
cv2.imwrite('hidra_g.png',A.clip(0,255).astype('uint8'));print(A.shape)
cv2.imwrite('../rasc.png',np.hstack([A[y*S:y*S+480,x*S:x*S+480] for x,y in((225,460),(590,460))]))
