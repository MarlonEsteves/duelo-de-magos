# retratos de busto dos rivais para o mapa: o rosa da marcação vira a cor do manto
import numpy as np,os
from PIL import Image
import sys;D='/home/user/duelo/arte/';C={7:(120,170,205),8:(44,120,84),9:(70,96,130),10:(56,110,70),1:(40,92,92),2:(150,84,30),3:(120,26,26),4:(48,110,108),5:(176,112,44),6:(150,44,28)}
for i,c in C.items():
    if len(sys.argv)>1 and str(i) not in sys.argv[1:]:continue
    if not os.path.exists(D+f'mago{i}.webp'):continue
    im=Image.open(D+f'mago{i}.webp').convert('RGBA');m=np.asarray(Image.open(D+f'mago{i}m.webp').convert('RGBA').resize(im.size),float)/255;a=np.asarray(im,float)/255
    k=m[...,0:1];v=m[...,2:3];col=np.array(c)/255;n=col*.25*(1-v)+np.clip(col*1.5,0,1)*v;rgb=a[...,:3]*(1-k)+n*k
    im=Image.fromarray((np.dstack([rgb,a[...,3]])*255).clip(0,255).astype('uint8'),'RGBA');im.thumbnail((400,480),Image.LANCZOS);im.save(D+f'r{i}.webp',quality=86,method=6)
