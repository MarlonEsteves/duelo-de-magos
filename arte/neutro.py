# pose do meio: os dois pés no chão, feita do lado sem a perna levantada
import numpy as np
from PIL import Image
D='/home/user/duelo/arte/';o=Image.open(D+'passo.webp').convert('RGBA');W,H=o.size;print(W,H);a=np.array(o).astype(float);c=W//2
m=a.copy();d=a[:,c:W];m[:,c-d.shape[1]:c]=d[:,::-1][:,-c:] if d.shape[1]>c else d[:,::-1]
y0=int(H*.785)                                  # bainha do manto
perna=a[y0:,int(W*.42):int(W*.62)].copy();corpo=m.copy()
# tira a perna do centro: abaixo da bainha só fica tecido roxo
yy,xx=np.mgrid[0:H,0:W];rx=(a[...,2]>a[...,0]*1.05);rx=np.hstack([rx[:,c:][:,::-1],rx[:,c:]])[:,-W:];corpo[(yy>y0)&~rx]=0
r=Image.new('RGBA',(W,H));P=Image.fromarray(perna.clip(0,255).astype('uint8'),'RGBA');w=P.width
for dx,dy in((-int(W*.115),-int(H*.028)),(int(W*.115),0)):
    L=Image.new('RGBA',(W,H));L.paste(P,(c-w//2+dx-int(W*.02),y0+dy));r=Image.alpha_composite(r,L)
r=Image.alpha_composite(r,Image.fromarray(corpo.clip(0,255).astype('uint8'),'RGBA'));r.save(D+'passo0.webp',quality=90,method=6,exact=True)
z=Image.new('RGB',(W*2+10,H),(90,130,90));z.paste(o,(0,0),o);z.paste(r,(W+10,0),r);z.save('../v70.png')
