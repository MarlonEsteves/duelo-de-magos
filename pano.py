# monta a volta de 360: P (praça) + A + C (portão) + B, com as pontas misturadas
import os,numpy as np
from placa import taverna
from PIL import Image
a='arte/';L=lambda n:np.asarray(Image.open(a+n).convert('RGB').resize((n[0]=='p' and n[1]!='c' and 832 or 576,1024)),np.float32)
P=L('cd_a_991.png');C=L('pc_2.png')
G=[L(n) if os.path.exists(a+n) else np.full((1024,832,3),150,np.float32) for n in('pg_a.png','ph_1.png')]
T=np.zeros((1024,2176,3),np.float32);T[:,0:576]=P;T[:,1088:1664]=C
def poe(g,x0,Lf,Rt):
    # acerta a cor pelas duas pontas e entra aos poucos sobre a pintura vizinha
    if g.std()>1:
        d0=(Lf[:,-160:]-g[:,:160]).mean((0,1));d1=(Rt[:,:160]-g[:,-160:]).mean((0,1));k=np.linspace(0,1,832)[None,:,None];g=g+d0*(1-k)+d1*k
    w=np.ones(832);f=np.linspace(0,1,110);f=f*f*(3-2*f);w[:50]=0;w[50:160]=f;w[-160:-50]=f[::-1];w[-50:]=0
    for i in range(832):
        x=(x0+i)%2176;T[:,x]=T[:,x]*(1-w[i])+g[:,i]*w[i]
poe(G[0],416,P,C);poe(G[1],1504,C,P)
T[:,1088:1664]=taverna(T[:,1088:1664])
# conserto da emenda do mercado com a arena
if os.path.exists(a+'pg_c.png'):
    import cv2
    g=np.asarray(Image.open(a+'pg_c.png').convert('RGB').resize((512,512),Image.LANCZOS),np.float32);m=np.asarray(Image.open(a+'gr_c.png').convert('RGB').resize((512,512),Image.NEAREST),np.float32)
    m=(np.abs(m-150).max(2)<3).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7)));m[440:]=np.maximum(m[440:],0);m=cv2.dilate(m,np.ones((9,9)));m=cv2.GaussianBlur(m.astype(np.float32),(0,0),4)[...,None]
    T[512:1024,330:842]=T[512:1024,330:842]*(1-m)+g*m
I=Image.fromarray(np.clip(T,0,255).astype(np.uint8));B=I.resize((3264,1536),Image.LANCZOS)
I.save('pano.png');B.save('/home/user/duelo/arte/cidade.webp',quality=82,method=6);print(os.path.getsize('/home/user/duelo/arte/cidade.webp')//1024,'KB')

