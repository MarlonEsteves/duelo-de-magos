# figuras, retratos e arenas dos 7 reinos novos
import numpy as np,sys,os
from PIL import Image
D='/home/user/duelo/arte/';O=['dru','gua','fei','arc','pir','tem','cle'];C=[(60,120,170),(120,110,70),(190,50,40),(130,100,190),(220,110,40),(70,85,150),(215,180,100)]
q=sys.argv[1]
if q=='nome':
    import shutil
    for i,n in enumerate(O):shutil.copy(f'arte/an{n}k.png',f'arte/mago{18+i}k.png')
if q=='fundo':
    ref=np.mean([np.asarray(Image.open(f'bk46/fundo{n}.webp').convert('L'),float).mean() for n in range(17)])/255
    for i,n in enumerate(O):
        a=np.asarray(Image.open(f'arte/fun_{n}.png').convert('RGB'),float)/255;m=a.mean();g=np.log(max(.42,min(.52,ref*.4+m*.6)))/np.log(m);b=a**g;Image.fromarray((b.clip(0,1)*255).astype('uint8')).save(D+f'fundo{17+i}.webp',quality=86,method=6);print(n,round(m,2),round(b.mean(),2))
if q=='r':
    for i,c in enumerate(C):
        n=18+i;im=Image.open(D+f'mago{n}.webp').convert('RGBA');m=np.asarray(Image.open(D+f'mago{n}m.webp').convert('RGBA').resize(im.size),float)/255;a=np.asarray(im,float)/255
        k=m[...,0:1];v=m[...,2:3];col=np.array(c)/255;x=col*.25*(1-v)+np.clip(col*1.3,0,1)*v;rgb=np.clip(a[...,:3]*(1-k)+x*k,0,1)**.86
        r=Image.fromarray((np.dstack([rgb,a[...,3]])*255).clip(0,255).astype('uint8'),'RGBA');r.thumbnail((400,480),Image.LANCZOS);r.save(D+f'r{n}.webp',quality=86,method=6)
