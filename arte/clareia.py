# clareia só as sombras (não mexe nas luzes) e apaga sobra cinza do fundo. uso: clareia.py nome [x0,y0,x1,y1 ...]  caixas de 0 a 1 onde procurar sobra
import sys,numpy as np
from PIL import Image
D='/home/user/duelo/arte/';n=sys.argv[1]
c=np.asarray(Image.open(D+n+'.webp').convert('RGBA'),np.float32)/255;H,W=c.shape[:2];rgb,a=c[...,:3].copy(),c[...,3].copy()
for b in sys.argv[2:]:
    x0,y0,x1,y1=[float(v) for v in b.split(',')];s=np.s_[int(y0*H):int(y1*H),int(x0*W):int(x1*W)];q=rgb[s];mx,mn=q.max(2),q.min(2)
    cinza=np.clip((.2-(mx-mn)/np.maximum(mx,.01))/.08,0,1)*(mx>.42);a[s]*=1-cinza
L=rgb@np.array([.3,.59,.11],np.float32);g=L+.34*L*np.clip(1-L/.5,0,1)**1.0*1.5+.012;rgb=np.clip(rgb*(g/np.maximum(L,.012))[...,None].clip(1,1.6),0,1)
o=(np.dstack([rgb,a])*255).round().astype(np.uint8);Image.fromarray(o,'RGBA').save(D+n+'.webp',quality=88,method=6)
m=np.asarray(Image.open(D+n+'m.webp').convert('RGBA')).copy();m[...,3]=o[...,3];m[...,2]=np.clip(rgb@np.array([.3,.59,.11],np.float32)*255,0,255);Image.fromarray(m,'RGBA').save(D+n+'m.webp',quality=82,method=6,exact=True);print(n,'claro')
