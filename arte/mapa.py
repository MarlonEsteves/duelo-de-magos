import numpy as np
from PIL import Image
im=Image.open('mapa.png').convert('RGB');x0,x1=60,462;w=x1-x0
P=[im.crop((x0,a,x1,b)) for a,b in[(6,372),(390,640),(658,1088)]]
P[1]=P[1].resize((w,300),Image.LANCZOS)
ov=44;H=sum(p.height for p in P)-2*ov;out=np.zeros((H,w,3));y=0
rng=np.random.default_rng(3)
n=np.interp(np.arange(w),np.linspace(0,w,14),rng.uniform(-13,13,14))
for i,p in enumerate(P):
    a=np.asarray(p,float);h=a.shape[0]
    if i:
        yy=np.arange(h)[:,None]-n[None]*(np.arange(h)[:,None]<ov*2);m=np.clip((yy-6)/(ov-12),0,1);m=(m*m*(3-2*m))[...,None]
        base=out[y:y+h].copy();
        # sob o encaixe repete a borda de cima
        lim=ov
        base[lim:]=base[lim-1:lim]
        out[y:y+h]=base*(1-m)+a*m
    else: out[y:y+h]=a
    print(i,y,round(y/H*100,1));y+=h-ov
R=Image.fromarray(out.clip(0,255).astype('uint8')).resize((w*2,H*2),Image.LANCZOS);R.save('/home/user/duelo/arte/mapa.webp',quality=84,method=6);print(R.size)
g=R.resize((w,H));from PIL import ImageDraw;d=ImageDraw.Draw(g)
for i in range(0,100,10):d.line([(0,H*i//100),(w,H*i//100)],fill=(255,255,255));d.text((2,H*i//100),str(i),fill=(255,255,0));d.line([(w*i//100,0),(w*i//100,H)],fill=(120,120,120))
g.save('../mapag.png')
