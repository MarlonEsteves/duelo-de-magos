import cv2,numpy as np
from PIL import Image
from meio import meio
L=lambda x:cv2.cvtColor(x.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
B=lambda l:(cv2.cvtColor(l,cv2.COLOR_LAB2BGR).clip(0,1)*255)
def aplica(k,old,new):
    im=np.asarray(Image.open(f'rec3/{k}_v1.webp').convert('RGBA'));c=im[...,2::-1].astype(np.float32)
    t=cv2.matchTemplate(old.astype('uint8'),c.astype('uint8'),cv2.TM_SQDIFF,mask=(im[...,3]>250).astype('uint8'));x,y=cv2.minMaxLoc(t)[2];h,w=c.shape[:2]
    print(k,x,y,float(np.abs(old[y:y+h,x:x+w]-c)[im[...,3]>250].mean()))
    o=(c+new[y:y+h,x:x+w]-old[y:y+h,x:x+w]).clip(0,255).astype('uint8');Image.fromarray(np.dstack([o[...,::-1],im[...,3]])).save(f'rec3/{k}.webp',quality=90,method=6)
# Sereia: pele com cor, lábios e maçãs do rosto
old=cv2.imread('gq_m00.png').astype(np.float32)
base=meio(cv2.imread('fin2/m00.png'),cv2.imread('e1_m00_1.png'));b=L(base)
m=((b[...,2]>3)&(b[...,1]<9)&(b[...,0]>22)).astype(np.float32);m[:,600:]=0;m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))),(0,0),1.5)[...,None]
l=L(old);n=l.copy();q=np.clip(l[...,0]/70,.5,1);n[...,0]=l[...,0]*.86+np.clip((74-l[...,0])*.35,0,9);n[...,1]=20*q+(l[...,1]-5)*.6;n[...,2]=25*q+(l[...,2]-3)*.6
Y,X=np.mgrid[:l.shape[0],:l.shape[1]];g=np.exp(-(((X-310)/13)**2+((Y-163)/11)**2));n[...,1]+=5*g
rs=np.clip(1.25-np.hypot((X-303)/34,(Y-155)/44),0,.5)*2;n[...,0]*=1-.08*rs;n[...,1]+=4.5*rs;n[...,2]+=5*rs
aplica('m00',old,B(l*(1-m)+n*m))
# Hidra: verde mais vivo só na pele, barriga e chifres iguais
old=cv2.imread('gq_m01.png').astype(np.float32);l=L(old);C=np.hypot(l[...,1],l[...,2]);v=np.clip((-l[...,1]-1)/4,0,1)*np.clip(C/8,0,1);Y,X=np.mgrid[:l.shape[0],:l.shape[1]];z=(np.hypot(X-205,Y-145)<58)&(l[...,1]<2.5)&(l[...,2]>6)&(Y>112);l[...,1]=np.where(z&(l[...,1]>-7),-7,l[...,1]);v=np.where(z,1,v).astype(np.float32);v=cv2.GaussianBlur(v,(0,0),1.2)[...,None]
n=l.copy();n[...,1]=l[...,1]*1.75-5;n[...,2]=l[...,2]*1.3+2;n[...,0]=np.clip(l[...,0]*1.1+1,0,97);aplica('m01',old,B(l*(1-v)+n*v))
R=[]
for k in('m00_v1','m00','m01_v1','m01'):
    x=np.asarray(Image.open(f'rec3/{k}.webp').convert('RGBA')).astype(float);a=x[...,3:]/255;o=(x[...,2::-1]*a+150*(1-a)).astype('uint8')
    if k[:3]=='m00':o=o[:420,80:420]
    R.append(cv2.resize(o,(int(o.shape[1]*700/o.shape[0]),700),interpolation=3))
cv2.imwrite('../rasc.png',np.hstack(R))
