import numpy as np
from PIL import Image,ImageFilter
D='/home/user/duelo/arte/'
for i,c in {11:(150,44,28),12:(58,104,52),13:(46,76,140),14:(98,54,146)}.items():
    im=Image.open(D+f'mago{i}.webp').convert('RGBA');m=np.asarray(Image.open(D+f'mago{i}m.webp').convert('RGBA').resize(im.size),float)/255;a=np.asarray(im,float)/255
    k=m[...,0:1];v=m[...,2:3];col=np.array(c)/255;n=col*.25*(1-v)+np.clip(col*1.5,0,1)*v;rgb=np.clip(a[...,:3]*(1-k)+n*k,0,1)**.86
    im=Image.fromarray((np.dstack([rgb,a[...,3]])*255).clip(0,255).astype('uint8'),'RGBA');im.thumbnail((400,480),Image.LANCZOS);im.save(D+f'r{i}.webp',quality=86,method=6)
import os
for i in range(6,14):
    if os.path.exists(f'fundo{i}.png'):Image.open(f'fundo{i}.png').convert('RGB').save(D+f'fundo{i}.webp',quality=86,method=6)
