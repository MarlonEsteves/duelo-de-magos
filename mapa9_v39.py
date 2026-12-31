# mapa da viagem: escola e vilas, cidades, e por cima os cinco reinos que já existiam. Escreve mapa9.json
import numpy as np,json,os,shutil
from PIL import Image,ImageFilter
D='/home/user/duelo/arte/';O='arte/orig/mapa_5reinos.webp'
if not os.path.exists(O):shutil.copy(D+'mapa.webp',O)
W=804;f=W/512
ab=lambda n,q=864:np.asarray(Image.open(n).convert('RGB').resize((W,round(q*f)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)),float)
rei=np.asarray(Image.open(O).convert('RGB'),float)[:3240];CT=16;ci1=ab('arte/mc1_611.png',768)[round(CT*f):];ci2=ab('arte/mc2_611.png',768);vil=ab('arte/mapa0.png');ov=170
def junta(a,b,s,cor,fo=.5,la=.45):
    r=np.random.default_rng(s);z=sum(np.asarray(Image.fromarray((r.random((q,q))*255).astype('uint8')).resize((W,ov),Image.BICUBIC),float)/255*w for q,w in((5,.6),(11,.4)))
    y=np.linspace(0,1,ov)[:,None];m=np.clip((y-.5+(z-.5)*.7)/.4+.5,0,1);m=(m*m*(3-2*m))[...,None];c=a[-ov:]*(1-m)+b[:ov]*m
    n=(np.clip(1-np.abs(y-.5+(z-.5)*.5)/la,0,1)**1.2)[...,None]*fo;c=c*(1-n)+np.array(cor)*n;return np.concatenate([a[:-ov],c,b[ov:]])
c0=rei.shape[0]-ov;t=junta(rei,ci2,5,(70,130,135));c1=t.shape[0]-ov;t=junta(t,ci1,6,(196,214,196),.96,.62);v0=t.shape[0]-ov;t=junta(t,vil,9,(70,130,135));H=t.shape[0]
Image.fromarray(t.clip(0,255).astype('uint8')).save(D+'mapav.webp',quality=80,method=6);print(t.shape,os.path.getsize(D+'mapav.webp')//1024,'KB')
P=lambda x,y:[round(x,1),round(y/H*100,2)]
V=lambda x,y:P(x/5.12,v0+y*f);C=lambda x,y:P(x/5.12,c0+y*f);Q=lambda x,y:P(x/5.12,c1+(y-CT)*f);R=lambda x,y:P(x,y*35.7)
N=[V(205,838),V(290,800),V(372,745),V(300,700),V(195,660), V(368,540),V(424,440),V(372,330),V(105,375),
 Q(105,655),Q(405,455),Q(140,540),Q(283,190),C(395,665),C(128,405),C(75,165),C(425,470),
 R(55,84.75),R(27,80.8),R(49,72.61),R(53,66.12),R(76,58.3),R(57,50.02),R(24.2,41.6),R(56.9,33.81),R(82.8,28.36),R(24.2,24.81),R(53.8,17.72)]
h=H/8.04;pt=lambda q:(q[0],round(q[1]*h/100,1))
def tr(*q):
    q=[pt(x) for x in q];d=f'M{q[0][0]} {q[0][1]}'
    if len(q)==2:a,b=q;return d+f'Q{(a[0]+b[0])/2:.1f} {b[1]+(a[1]-b[1])*.5:.1f} {b[0]} {b[1]}'
    for i in range(1,len(q)-1):a,b=q[i],q[i+1];e=b if i==len(q)-2 else ((a[0]+b[0])/2,(a[1]+b[1])/2);d+=f'Q{a[0]} {a[1]} {e[0]:.1f} {e[1]:.1f}'
    return d
T=[[i,tr(N[i-1],N[i])] for i in range(1,5)]
T+=[[5,tr(N[4],V(262,640),V(262,560),V(300,545),N[5])],[6,tr(V(262,560),V(262,480),V(350,455),N[6])],[7,tr(V(250,480),V(232,395),V(300,365),N[7])],[8,tr(V(250,480),V(232,410),V(170,395),N[8])]]
T+=[[9,tr(V(232,395),V(238,290),V(280,190),Q(235,760),Q(225,700),N[9])],[10,tr(Q(228,690),Q(215,600),Q(270,500),Q(300,415),N[10])],[11,tr(Q(262,560),N[11])],[12,tr(Q(278,490),Q(215,385),Q(290,280),N[12])],[13,tr(N[12],Q(275,90),C(245,760),C(238,690),N[13])],[14,tr(C(240,660),C(222,560),C(180,520),N[14])],[15,tr(N[14],N[15])],[16,tr(C(228,560),C(260,430),C(330,430),N[16])],[17,tr(C(262,430),C(300,330),C(250,190),C(285,110),N[17])]]
T+=[[i,tr(N[i-1],N[i])] for i in range(18,28)]
def pat(n,q,rx,ry,a):return[n,round(q[0]-rx,1),round(q[1]-ry/H*100,2),2*rx,round(2*ry/H*100,2),a]
b=[0,1110,1672,2265,2774,c0+60];fx=lambda n,k,a:[n,0,round(b[4-k]/H*100,2) if k<4 else 0,100,round((b[5-k]-b[4-k]+30)/H*100,2),a]
F=[fx(18,0,17),fx(20,1,19),fx(22,2,21),fx(24,3,23),fx(27,4,25)]
F+=[pat(10,Q(410,480),46,520,10),pat(12,Q(230,185),62,430,12),pat(14,C(110,330),48,560,14),pat(16,C(400,440),46,560,16)]
F+=[pat(5,N[5],27,200,5),pat(6,N[6],25,190,6),pat(7,N[7],28,210,7),pat(8,N[8],34,270,8)]
S=[['Escola de Magia',V(0,590)[1],0,'#ffe9a8',29],['Terra das Vilas',V(0,232)[1],5,'#c9ff9a',50],['Estrada das Cidades',Q(0,738)[1],9,'#ffe08a',50]]+[[n,round(N[i][1]-74/ (H*390/804)*100,2),a,c,50] for n,i,a,c in(('Vale da Lua',18,17,'#7dffe0'),('Ruínas do Sol',20,19,'#ffc65c'),('Montanha de Fogo',22,21,'#ff7a4d'),('Picos de Gelo',24,23,'#a8dcff'),('Abismo de Cristal',27,25,'#7dff9c'))]
json.dump({'h':round(h,1),'nodo':N,'faixa':F,'trilha':T,'tit':S},open('mapa9.json','w'),ensure_ascii=False)
