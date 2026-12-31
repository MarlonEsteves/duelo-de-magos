# efeito em fundo preto: escurece o fundo de vez e apaga as beiradas (é desenhado somando luz)
import sys,numpy as np
from PIL import Image
for n in sys.argv[1:]:
    a=np.asarray(Image.open(n+'.png').convert('RGB')).astype(float)/255;h,w,_=a.shape
    b=np.median(np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3)]),0).max()+.02;a=np.clip((a-b)/(1-b),0,1)
    y,x=np.mgrid[0:h,0:w];e=np.minimum(np.minimum(x,w-1-x)/(w*.05),np.minimum(y,h-1-y)/(h*.05)).clip(0,1)
    if n in('fx_sopro','fx_olhar','fx_fenda'):e=np.minimum(y,h-1-y).clip(0,h*.08)/(h*.08)
    if n=='fx_sopro':e=e*np.clip((w-x-w*.03)/(w*.34)+.25*np.sin(y/h*40+np.sin(y/h*17)*2)*(x>w*.6),0,1)
    if n=='fx_raio':e=np.minimum(x,w-1-x).clip(0,w*.08)/(w*.08)
    i=Image.fromarray((a*e[...,None]*255).astype('uint8'));i.thumbnail((448,512));i.save('/home/user/duelo/arte/'+n+'.webp',quality=82,method=6);print(n,i.size,b.round(3))
