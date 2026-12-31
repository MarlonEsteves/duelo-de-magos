# muda a proporção do MODELO de pose (não é a pintura final): asas e chifres menores, pernas mais altas e grossas
import sys,numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
e,s=sys.argv[1:3];im=np.asarray(Image.open(e).convert('RGB'),float);H,W=im.shape[:2]
# altura: trechos da origem (fração) e quanto cada um cresce
P=[(0,.0),(.04,.7),(.30,.7),(.60,1.0),(.97,1.42),(1,.6)]
fr=np.array([p[0] for p in P]);sc=np.array([p[1] for p in P]);des=np.concatenate([[0],np.cumsum(np.diff(fr)*sc[1:])]);tot=des[-1]
NH=int(round(tot*H));yo=np.interp(np.linspace(0,tot,NH),des,fr)*(H-1)
xs=np.arange(W,dtype=float);Y=np.repeat(yo[:,None],W,1);X=np.repeat(xs[None],NH,0)
# pernas mais grossas: alarga em volta do eixo de cada uma, abaixo da barriga
f=yo/H;k=np.clip((f-.62)/.08,0,1)[:,None]
for cx,r,g in[(.315,.075,.0),(.46,.085,.30),(.665,.10,.34),(.37,.05,.0)]:
    d=X-cx*W;w=np.exp(-(d/(r*W))**2);X=X-d*w*g*k
o=np.dstack([map_coordinates(im[...,c],[Y,X],order=1,mode='nearest') for c in range(3)]);o=Image.fromarray(o.clip(0,255).astype(np.uint8))
# encaixa em 768x704 com folga
q=Image.new('RGB',(768,704),tuple(int(v) for v in im[4,4]));z=min(740/o.width,690/o.height);o=o.resize((int(o.width*z),int(o.height*z)),Image.LANCZOS);q.paste(o,((768-o.width)//2,704-o.height-4));q.save(s);print(NH,o.size)
