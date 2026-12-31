# recorta as peças (fundo liso) e salva sem fundo
from PIL import Image,ImageFilter
import numpy as np,glob,os,sys
from scipy import ndimage as nd
for f in sorted(glob.glob('arte/st_'+(sys.argv[1] if len(sys.argv)>1 else '*')+'.png')):
    k=os.path.basename(f)[3:-4];p,s=k.split('_');s=s[1:] if s in('a0','a1','a2','a3') else s
    im=Image.open(f).convert('RGB');a=np.asarray(im).astype(float);H,W=a.shape[:2]
    bd=np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)]);bg=np.median(bd,0)
    d=np.sqrt(((a-bg)**2).sum(2));m=d<(34 if s!='2' else 40);l,n=nd.label(m);ed=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0}
    fora=np.isin(l,list(ed))
    if p in('colar','anel'):
        sz=nd.sum(m,l,range(1,n+1))
        for i,z in enumerate(sz,1):
            if i in ed or z<90 or d[l==i].mean()>=14:continue
            if p=='colar' and np.where(l==i)[0].mean()>H*.47 or p=='anel' and z<max([v for q,v in enumerate(sz,1) if q not in ed] or [0]):continue
            fora|=l==i
    if s in('vampiro','critico') and p not in('colar','anel'):
        for i,z in enumerate(nd.sum(m,l,range(1,n+1)),1):
            if i not in ed and z>50 and d[l==i].mean()<10:fora|=l==i
    if p in('roupa','bota') and s!='2':
        cz=(a.max(2)-a.min(2)<26)&(a.min(2)>120);cz[:int(H*.8)]=False;lc,nc=nd.label(cz|fora);b0=set(np.unique(lc[fora]))-{0};fora|=np.isin(lc,list(b0))&cz
    if s=='2' and p!='anel':
        cz=(a[...,2]>a[...,0]+22)&(a.max(2)<125)&(a[...,1]<a[...,2]*.75);lc,nc=nd.label(cz|fora);b0=set(np.unique(lc[fora]))-{0};fora|=np.isin(lc,list(b0))&cz
    if p=='anel' and s in('2','alquimista','piromante','clerigo','tempestario'):
        cz=(a[...,0]<80)&(a[...,2]>a[...,0]+18) if s=='2' else (a.max(2)-a.min(2)<30)&(a.min(2)>110)
        if s!='2':cz[:int(H*.7)]=False
        lc,nc=nd.label(cz|fora);b0=set(np.unique(lc[fora]))-{0};fora|=np.isin(lc,list(b0))&cz
    if p=='anel' and s=='0':
        # a pedra saiu violeta: vira azul safira
        z=(a[...,0]>a[...,1]*1.02+4)&(a[...,2]>a[...,1]+12)&(a[...,2]>=a[...,0]-6);z[int(H*.42):]=False;r0,g0=a[...,0].copy(),a[...,1].copy();a[...,0]=np.where(z,g0*.55,r0);a[...,1]=np.where(z,(r0+g0)*.52,g0)
    al=1-nd.binary_dilation(fora,iterations=1).astype(float)
    lb,n=nd.label(al>0)
    if n>1:
        sz=nd.sum(al>0,lb,range(1,n+1));al[~np.isin(lb,[i for i,z in enumerate(sz,1) if z>max(sz)*.02])]=0
    al=np.asarray(Image.fromarray((al*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.9))).astype(float)/255;al=np.clip((al-.25)/.6,0,1)
    A=np.clip(al,.02,1)[...,None];c=np.where(al[...,None]<.98,np.clip((a-bg*(1-A))/A,0,255),a)
    o=Image.fromarray(np.dstack([c,al*255]).astype('uint8'),'RGBA');b=Image.fromarray((al*255).astype('uint8')).point(lambda v:255*(v>40)).getbbox();o=o.crop(b);m2=max(o.size);q=Image.new('RGBA',(int(m2*1.05),)*2);q.paste(o,((q.width-o.width)//2,(q.height-o.height)//2));q.resize((240,240),Image.LANCZOS).save(f'/tmp/claude-0/s/806285010649/scratchpad/pq/q_{p}{s}.webp',quality=88)
