# cenários mais claros e um pouco mais vivos: sempre a partir da pintura original
import numpy as np,sys,os,shutil
from PIL import Image
D='/home/user/duelo/arte/';O='orig/';os.makedirs(O,exist_ok=True)
def viva(im,g,s):
    a=np.asarray(im.convert('RGB'),float)/255;a=a**g;m=a.mean(2,keepdims=True);return Image.fromarray((np.clip(m+(a-m)*s,0,1)*255).astype('uint8'))
for n,g,s in[('fundo0',.86,1.3),('fundo1',1,1.18),('fundo2',.8,1.25),('mapa',.74,1.25)]:
    if not os.path.exists(O+n+'.webp'):shutil.copy(D+n+'.webp',O+n+'.webp')
    viva(Image.open(O+n+'.webp'),g,s).save(D+n+'.webp',quality=86,method=6)
for n in['mago_f','maga_f']+['r%d'%i for i in range(1,7)]:
    if not os.path.exists(O+n+'.webp'):shutil.copy(D+n+'.webp',O+n+'.webp')
    im=Image.open(O+n+'.webp').convert('RGBA');r=viva(im,.76,1.15);r.putalpha(im.getchannel('A'));r.save(D+n+'.webp',quality=86,method=6)
