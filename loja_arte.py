# luz colorida atrás de cada peça nova e gravação no tamanho do jogo
from PIL import Image
import numpy as np,os,sys
D='/home/user/duelo/arte/';C=dict(e0=(20,90,190),e1=(190,50,10),e2=(30,140,120),e3=(150,95,15),p1=(15,130,60),p2=(170,20,40),peca=(90,40,180),primo=(150,105,20),refl=(40,110,180),escudo=(60,90,140),selo=(110,40,180),trans=(150,110,30),mina=(170,115,20),esca=(110,40,170),fo=(180,80,10),ca=(30,80,180),es=(120,40,170),mu=(90,140,10))
y,x=np.mgrid[0:512,0:512];g=np.clip(1-np.hypot(x-256,y-235)/300,0,1)[...,None]**1.3
for k,c in C.items():
    n=f'arte/n_{k}_901.png'
    if not os.path.exists(n):print('falta',k);continue
    a=np.asarray(Image.open(n).convert('RGB').resize((512,512))).astype(float);l=g*np.array(c)*.85
    Image.fromarray((255-(255-a)*(255-l)/255).clip(0,255).astype('uint8')).resize((400,400),Image.LANCZOS).save(D+f'i_{k}.webp',quality=88)
