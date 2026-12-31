# imagens finais da Piromante
import numpy as np,sys
from PIL import Image
D='/home/user/duelo/arte/'
im=Image.open(D+'mago15.webp').convert('RGBA');m=np.asarray(Image.open(D+'mago15m.webp').convert('RGBA').resize(im.size),float)/255;a=np.asarray(im,float)/255
k=m[...,0:1];v=m[...,2:3];col=np.array((168,84,30))/255;n=col*.25*(1-v)+np.clip(col*1.5,0,1)*v;rgb=np.clip(a[...,:3]*(1-k)+n*k,0,1)**.86
r=Image.fromarray((np.dstack([rgb,a[...,3]])*255).clip(0,255).astype('uint8'),'RGBA');r.thumbnail((400,480),Image.LANCZOS);r.save(D+'r15.webp',quality=86,method=6)
b=Image.open(D+'i_bruxo.webp');i=Image.open('arte/i_piromante.png').convert('RGB').resize(b.size,Image.LANCZOS);i.save(D+'i_piromante.webp',quality=82,method=6);print(b.size)
