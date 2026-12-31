# dragões do reino: o Celestial tingido na cor de cada elemento; a máscara de volume é a mesma
import numpy as np,shutil
from PIL import Image
D='/home/user/duelo/arte/';im=np.asarray(Image.open(D+'dragc.webp').convert('RGBA'),float)/255
l=(im[...,:3]@[.3,.59,.11])[...,None];sat=(im[...,:3].max(-1)-im[...,:3].min(-1))[...,None]
C=[((8,40,86),(70,158,226),(214,242,255)),((74,10,6),(222,74,26),(255,214,120)),((34,66,70),(150,206,204),(244,255,252)),((44,28,12),(156,112,58),(240,214,150))]
for i,(a,b,c) in enumerate(C):
    a,b,c=[np.array(x)/255 for x in(a,b,c)];u=np.clip((l-.12)/.42,0,1);v=np.clip((l-.54)/.44,0,1)**1.6;g=a*(1-u)+b*u;g=g*(1-v)+c*v
    o=g*.86+im[...,:3]*.14+np.where(sat>.45,.10,0)*np.array(c);q=Image.fromarray((np.dstack([o.clip(0,1),im[...,3]])*255).astype('uint8'),'RGBA');q.save(D+f'drg{i}.webp',quality=84,method=6);shutil.copy(D+'dragcm.webp',D+f'drg{i}m.webp')
