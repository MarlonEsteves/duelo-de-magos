# Tarasca: cinza de pedra quente, longe do azul do Leviatã
import cv2,numpy as np
from PIL import Image
im=np.asarray(Image.open('rec_v1/n00_cinza.webp').convert('RGBA'));l=cv2.cvtColor(im[...,:3].astype('f4')/255,cv2.COLOR_RGB2LAB)
m=np.clip((3-l[...,2])/4,0,1)*np.clip((l[...,1]+7)/4,0,1);m=cv2.GaussianBlur(m,(0,0),1)[...,None]
n=l.copy();n[...,1]=l[...,1]*.4+3;n[...,2]=l[...,2]*.35+11;n[...,0]=l[...,0]*1.03
o=(cv2.cvtColor(l*(1-m)+n*m,cv2.COLOR_LAB2RGB).clip(0,1)*255).astype('uint8')
Image.fromarray(np.dstack([o,im[...,3]])).save('rec3/n00.webp',quality=90,method=6)
def g(x):
    a=x[...,3:]/255.;return (x[...,2::-1]*a+150*(1-a)).astype('uint8')
k=np.asarray(Image.open('rec3/m00.webp').convert('RGBA'));A=cv2.resize(g(k)[:420,80:420],(567,700));B=g(np.dstack([o,im[...,3]]));cv2.imwrite('../r1.png',np.hstack([A,cv2.resize(B,(int(B.shape[1]*700/B.shape[0]),700))]))
