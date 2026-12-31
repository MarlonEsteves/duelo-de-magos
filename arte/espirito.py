# espirito.py arte saida: fundo preto vira transparência de luz (névoa fica névoa)
import sys,numpy as np
from PIL import Image,ImageFilter
D='/home/user/duelo/arte/'
for p in sys.argv[1:]:
    s,o=p.split(':');c=np.asarray(Image.open(s+'.png').convert('RGB'),np.float32)/255
    mx=c.max(2);A=np.clip((mx-.035)/.965,0,1);C=np.clip(c/np.maximum(mx,.04)[...,None],0,1)
    lum=c@np.array([.3,.59,.11]);C=C*(.42+.58*np.clip(mx,0,1)[...,None]**.8)   # guarda o relevo escuro
    A=np.clip(A**.8*1.02,0,1)
    R={'an1':[(0,(70,0,10)),(.35,(170,20,8)),(.62,(255,96,14)),(.85,(255,190,70)),(1,(255,246,205))],'an3':[(0,(38,20,6)),(.35,(98,54,14)),(.62,(196,122,28)),(.85,(255,206,92)),(1,(255,248,214))],'an2':[(0,(8,60,58)),(.4,(30,140,120)),(.7,(130,232,196)),(1,(250,255,252))]}.get(o) if s[:2]=='es' else None
    if R:
        l=np.clip((lum/np.maximum(np.percentile(lum[A>.5],98),.1)),0,1)**(1.5 if o=='an3' else 1.35)
        C=np.stack([np.interp(l,[k for k,_ in R],[v[i]/255 for _,v in R]) for i in range(3)],-1)
    b=np.minimum.reduce([np.linspace(0,1,A.shape[1])*18,np.linspace(1,0,A.shape[1])*18]);A*=np.clip(b,0,1);b=np.linspace(0,1,A.shape[0])*18;A*=np.clip(np.minimum(b,b[::-1]),0,1)[:,None]
    ys,xs=np.where(A>.3);y0,y1,x0,x1=max(ys.min()-4,0),ys.max()+4,max(xs.min()-4,0),xs.max()+4
    f=lambda q:(np.clip(q[y0:y1,x0:x1],0,1)*255).astype(np.uint8)
    im=Image.fromarray(np.dstack([f(C),f(A)]),'RGBA');im.save(D+o+'.webp',quality=86,method=6)
    M=Image.fromarray(np.dstack([f(lum*0),f(lum*.5),f(lum),f(A)]),'RGBA');M.save(D+o+'m.webp',quality=80,method=6,exact=True);print(o,im.size)
