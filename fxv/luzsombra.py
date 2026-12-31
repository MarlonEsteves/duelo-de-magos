# luz e sombra no mesmo desenho aprovado do fogo: só a cor de cada tom muda; na sombra o miolo é negro
import numpy as np,os
from PIL import Image
D='/home/user/duelo/arte/'
def mapa(v,P):
    x=[p[0] for p in P];return np.dstack([np.interp(v,x,[p[1][i] for p in P]) for i in range(3)])
LUZ=[(0,(.36,.20,.04)),(.22,(.66,.40,.08)),(.42,(.94,.68,.20)),(.60,(1,.88,.52)),(.76,(1,.96,.84)),(1,(1,1,1))]
SOM=[(0,(.02,.01,.05)),(.22,(.13,.04,.26)),(.42,(.36,.10,.62)),(.62,(.62,.24,.92)),(.80,(.86,.52,1)),(1,(.98,.90,1))]
for n,c,l in(('bola',4,3),('cometa',4,2),('fogo',4,3)):
    I=np.asarray(Image.open(f'fv_{n}.png').convert('RGBA'),np.float32)/255;H,W=I.shape[:2];ch,cw=H//l,W//c
    a=I[...,3];v=I[...,:3]@np.array([.34,.52,.14],np.float32);y,x=np.mgrid[0:H,0:W];r=np.hypot((x%cw+.5)/cw-.5,(y%ch+.5)/ch-.5)*2
    for k,P in(('c',LUZ),('a',SOM)):
        u=np.clip((v-.08)/.84,0,1)
        if k=='a':
            if n=='bola':m=np.clip((.70-r)/.10,0,1);w=np.clip((u-.45)/.55,0,1);u=u*(1-m)+np.clip((1-w)*1.25,0,1)**1.3*.74*m
            elif n=='fogo':u=np.clip(u,0,1)**1.9*1.05
            else:u=u*.86
        o=np.dstack([mapa(u,P),a]);q=Image.fromarray((np.clip(o,0,1)*255+.5).astype(np.uint8),'RGBA');q.save(f'fv_{n}{k}.png');q.save(D+f'fv_{n}{k}.webp',quality=86,alpha_quality=90,method=5);print(n+k,q.size,os.path.getsize(D+f'fv_{n}{k}.webp')//1024,'KB')
