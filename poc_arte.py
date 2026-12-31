# frascos das poções novas, a partir dos dois que já existem (só troca a cor do líquido e da luz)
from PIL import Image
import numpy as np, colorsys
D='/home/user/duelo/arte/'
def faz(src,out,h,sat=1,val=1,flip=False,esc=1):
    a=Image.open(D+src).convert('RGB');n=a.size
    H,S,V=[np.asarray(c).astype(float)/255 for c in a.convert('HSV').split()]
    alvo=(H>.2)&(H<.5) if 'p1' in src else ((H>.8)|(H<.045))
    # base clara o bastante para aceitar cor viva
    m=np.where(alvo,np.clip(S*1.4,0,1),0)
    H2=np.where(alvo,h+(((H-.33) if 'p1' in src else ((H+.5)%1-.5))*.35),H)%1
    S2=np.clip(S*(1-m+m*sat),0,1);V2=np.clip(V*(1-m+m*val),0,1)
    b=Image.merge('HSV',[Image.fromarray((c*255).astype('uint8')) for c in(H2,S2,V2)]).convert('RGB')
    if flip:b=b.transpose(Image.FLIP_LEFT_RIGHT)
    if esc!=1:
        w=int(n[0]/esc);o=(n[0]-w)//2;b=b.crop((o,o,o+w,o+w)).resize(n,Image.LANCZOS)
    b.save(D+out,quality=88)
faz('i_p2.webp','i_fo.webp',.075,1,1.15)
faz('i_p1.webp','i_ca.webp',.6,.75,1.25)
faz('i_p1.webp','i_es.webp',.82,.9,1.2,True)
faz('i_p2.webp','i_mu.webp',.21,1,1.0)
faz('i_p2.webp','i_p3.webp',.13,.7,1.45,False,1.18)
