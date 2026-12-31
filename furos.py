import numpy as np
from PIL import Image,ImageFilter,ImageDraw
def filt(m,F,n):
    i=Image.fromarray((m*255).astype('uint8'))
    for _ in range(n):i=i.filter(F)
    return np.asarray(i)>127
class nd:
    binary_dilation=staticmethod(lambda m,iterations:filt(m,ImageFilter.MaxFilter(3),iterations));binary_erosion=staticmethod(lambda m,iterations:filt(m,ImageFilter.MinFilter(3),iterations))
    binary_closing=staticmethod(lambda m,iterations:nd.binary_erosion(nd.binary_dilation(m,iterations),iterations))
    @staticmethod
    def binary_fill_holes(m):
        i=Image.fromarray((m*255).astype('uint8'));ImageDraw.floodfill(i,(0,0),128);return np.asarray(i)!=128
D='/home/user/duelo/arte/'
# insígnias vazadas: enche os buracos com a pintura original
for n in('gua','cle'):
    s=np.asarray(Image.open(f'arte/ins_{n}.png').convert('RGB'));c=Image.open(f'corte/{n}.webp').convert('RGBA');a=np.asarray(c).copy()
    b=np.zeros((a.shape[0]+2,a.shape[1]+2),bool);b[1:-1,1:-1]=a[...,3]>100;m=nd.binary_fill_holes(nd.binary_closing(b,iterations=2))[1:-1,1:-1]
    # onde o recorte fica na pintura
    R=s.astype(float).mean(2);T=a[...,:3].astype(float).mean(2);w=nd.binary_erosion(a[...,3]>250,3);H,W=T.shape;Y,X=np.where(w);Y,X=Y[::23],X[::23];V=T[Y,X]
    best=min((np.abs(R[Y+y,X+x]-V).mean(),y,x) for y in range(s.shape[0]-H+1) for x in range(s.shape[1]-W+1))
    d,y,x=best;print(n,best);p=s[y:y+a.shape[0],x:x+a.shape[1]];f=nd.binary_erosion(m,iterations=2)
    k=(1-a[...,3:]/255.)*f[...,None];a[...,:3]=(a[...,:3]*(1-k)+p*k).astype('uint8');a[...,3]=np.where(f,255,a[...,3]);Image.fromarray(a).save(f'corte/{n}.webp',quality=92)
# manchas claras atrás das pernas da Morwen: são sombra da capa
a=np.asarray(Image.open(D+'mago18.webp').convert('RGBA')).copy();h,w=a.shape[:2];r=a[...,:3].astype(int);z=(r.max(2)-r.min(2)<40)&(r.mean(2)>70)&(a[...,3]>40);z[:int(h*.83)]=0;z[int(h*.93):]=0;z[:,:140]=0;z[:,275:]=0
z=nd.binary_dilation(z,iterations=3);z[:,275:]=0;print(z.sum());a[z]=(34,2,22,255);Image.fromarray(a).save(D+'mago18.webp',quality=90,method=6)
m=Image.open(D+'mago18m.webp').convert('RGBA');q=np.asarray(m).copy();Z=np.asarray(Image.fromarray(z).resize(m.size));q[Z]=(255,int(q[...,1].mean()),30,255);Image.fromarray(q).save(D+'mago18m.webp',quality=82,method=6,exact=True)
