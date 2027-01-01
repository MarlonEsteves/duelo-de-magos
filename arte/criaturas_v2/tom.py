import cv2,numpy as np
L=lambda x:cv2.cvtColor(x.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
S=lambda k,l:cv2.imwrite(f'gq_{k}.png',(cv2.cvtColor(l,cv2.COLOR_LAB2BGR).clip(0,1)*255).astype('uint8'))
# mostarda vira castanho-dourado
for k,g,d in(('m11',.3,1),('n00',.33,.88)):
    l=L(cv2.imread(f'gq_{k}.png'));a,b=l[...,1],l[...,2];C=np.hypot(a,b);m=np.clip((C-12)/8,0,1)*np.clip((a+5)/4,0,1)*np.clip((b-10)/6,0,1);m=cv2.GaussianBlur(m,(0,0),1.5)
    if k=='n00':m[:, 400:]=0
    l[...,1]=a+g*C*m;l[...,2]=b*(1-.08*m);l[...,0]*=1-(1-d)*m;S(k,l)
# Cérbero: as três cabeças iguais, pretas em cima e ferrugem só no focinho
l=L(cv2.imread('gq_n11.png'));h,w=l.shape[:2];Y,X=np.mgrid[:h,:w].astype(np.float32);b=l[...,2]
def el(cx,cy,rx,ry):return np.clip((1.15-np.hypot((X-cx)/rx,(Y-cy)/ry))/.35,0,1)
m=el(645,165,95,75)*(1-el(742,205,70,70));eye=(l[...,0]>50)&(np.hypot(l[...,1],b)>38);m=m*(1-cv2.GaussianBlur(eye.astype(np.float32),(0,0),2))
m=m[...,None];n=l.copy();n[...,1]*=.12;n[...,2]=n[...,2]*.12;n[...,0]*=.93;l=l*(1-m)+n*m
q=el(150,120,120,80)*(1-el(135,215,80,62));q=(q*np.clip((l[...,2]-3)/5,0,1)*(l[...,0]<75))[...,None];n=l.copy();n[...,1]*=.2;n[...,2]*=.2;l=l*(1-q)+n*q;o=L(cv2.imread('gq_n11.png'));e=(np.hypot(o[...,1],o[...,2])>24)&(o[...,0]>42)&(((abs(X-199)<16)&(abs(Y-158)<9))|((abs(X-677)<16)&(abs(Y-157)<9))|((abs(X-744)<9)&(abs(Y-162)<9)));e=cv2.GaussianBlur(e.astype(np.float32),(0,0),1)[...,None];n=o.copy();n[...,0]=o[...,0]*1.08;n[...,1]=36;n[...,2]=62;l=l*(1-e)+n*e;S('n11',l)
R=[cv2.imread(f'gq_{k}.png') for k in('n11','m11','n00')];cv2.imwrite('../r1.png',np.hstack(R))
