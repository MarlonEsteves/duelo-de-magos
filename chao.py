# alinha onde o chão começa em cada arena (alvo .55 da altura). Sempre parte das cópias em bk46
import numpy as np
from PIL import Image
D='/home/user/duelo/arte/'
for n,f in{0:.63,5:.62,8:.58,9:.63,12:.60,14:.60,15:.63,16:.65}.items():
    a=np.asarray(Image.open(f'bk46/fundo{n}.webp').convert('RGB'),float);H=a.shape[0];A=.55
    # curva suave que passa por (0,0),(A,f),(1,1)
    y=np.linspace(0,1,H);k=np.array([0,A*.5,A,A+(1-A)*.5,1]);v=np.array([0,f*.52,f,f+(1-f)*.52,1])
    d=np.diff(v)/np.diff(k);m=np.r_[d[0],(d[:-1]+d[1:])/2,d[-1]];i=np.clip(np.searchsorted(k,y)-1,0,3);h=(k[1:]-k[:-1])[i];z=(y-k[i])/h
    s=(2*z**3-3*z**2+1)*v[i]+(z**3-2*z**2+z)*h*m[i]+(-2*z**3+3*z**2)*v[i+1]+(z**3-z**2)*h*m[i+1]
    p=np.clip(s*(H-1),0,H-1.001);j=p.astype(int);w=(p-j)[:,None,None];b=a[j]*(1-w)+a[j+1]*w
    Image.fromarray(b.clip(0,255).astype('uint8')).save(D+f'fundo{n}.webp',quality=88,method=5)
