# mapa da viagem, de baixo para cima: escola e vilas, cidades, cinco reinos. Escreve mapa9.json
import numpy as np,json,os
from PIL import Image,ImageFilter
NM=os.environ.get('NM','u');D='/home/user/duelo/arte/';W=804;f=W/512
ab=lambda n,q=768:np.asarray(Image.open('arte/'+n).convert('RGB').resize((W,round(q*f)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)),float)
def junta(a,b,s,cor,fo,la,ov):
    r=np.random.default_rng(s);z=sum(np.asarray(Image.fromarray((r.random((q,q))*255).astype('uint8')).resize((W,ov),Image.BICUBIC),float)/255*w for q,w in((5,.6),(11,.4)))
    y=np.linspace(0,1,ov)[:,None];m=np.clip((y-.5+(z-.5)*.7)/.4+.5,0,1);m=(m*m*(3-2*m))[...,None];c=a[-ov:]*(1-m)+b[:ov]*m
    n=(np.clip(1-np.abs(y-.5+(z-.5)*.5)/la,0,1)**1.2)[...,None]*fo;c=c*(1-n)+np.array(cor)*n;return np.concatenate([a[:-ov],c,b[ov:]])
CT=16
# imagem, corte em cima, cor da névoa da emenda com a de cima, força, largura, altura da emenda
# vilas a mais, de baixo para cima: imagem, casa, caminho do painel, atalho até a casa, névoa da emenda com a de cima
EX=[('vl6_741.png',(108,208),[(215,592),(205,545),(238,478),(236,440),(196,392),(152,350),(160,305),(205,262),(255,215),(258,178),(226,132),(172,82)],[(180,285),(150,250)],((206,222,196),.6,.4,150))]
if os.path.exists('arte/'+(os.environ.get('V7') or 'x')):EX.append((os.environ['V7'],*eval(os.environ['V7C'])))
nx=len(EX)
PC=[('k4_711.png',768,0,None),('k3_711.png',768,0,((150,178,190),.92,.6,150)),('k2_711.png',768,0,((196,176,186),.92,.6,150)),('k1_711.png',768,0,((214,150,104),.92,.6,150)),('k0_711.png',768,0,((150,150,140),.9,.6,130)),
 ('mc2_611.png',768,0,((58,112,126),.6,.5,170)),('mc1_611.png',768,CT,((196,214,196),.96,.62,170)),*[(e[0],640,0,((190,212,190),.5,.45,150)) for e in EX[::-1]],('vl5_731.png',640,0,((190,212,190),.6,.45,150)),('vl_722.png',960,0,((40,92,98),.45,.45,170))]
t=None;Y=[]
for i,(n,h,ct,j) in enumerate(PC):
    b=ab(n,h)[round(ct*f):]
    if t is None:t=b;Y.append(0)
    else:Y.append(t.shape[0]-j[3]-ct*f);t=junta(t,b,5+i,j[0],j[1],j[2],j[3])
H=t.shape[0];Image.fromarray(t.clip(0,255).astype('uint8')).save(D+'mapa'+NM+'.webp',quality=78,method=6);print(t.shape,os.path.getsize(D+'mapa'+NM+'.webp')//1024,'KB')
P=lambda x,y:[round(x/5.12,1),round(y/H*100,2)]
G=lambda i:(lambda x,y:P(x,Y[i]+y*f))
g=[G(i) for i in range(9+nx)];K4,K3,K2,K1,K0,C,Q=g[:7];U,V=g[-2:];W=g[7:7+nx][::-1]
N=[V(150,922),V(285,912),V(398,865),V(388,785),V(262,748), V(410,575),V(400,360),V(115,622),V(110,262),
 Q(105,655),Q(405,455),Q(140,540),Q(283,190),C(395,665),C(128,405),C(75,165),C(425,470),
 K0(100,622),K0(262,440),K1(95,680),K1(292,440),K2(425,655),K2(255,440),K3(80,610),K3(262,470),K4(430,620),K4(75,560),K4(262,470)]
h=H/8.04;pt=lambda q:(q[0],round(q[1]*h/100,1))
def tr(*q):
    q=[pt(x) for x in q];d=f'M{q[0][0]} {q[0][1]}'
    if len(q)==2:a,b=q;return d+f'Q{(a[0]+b[0])/2:.1f} {b[1]+(a[1]-b[1])*.5:.1f} {b[0]} {b[1]}'
    for i in range(1,len(q)-1):a,b=q[i],q[i+1];e=b if i==len(q)-2 else ((a[0]+b[0])/2,(a[1]+b[1])/2);d+=f'Q{a[0]} {a[1]} {e[0]:.1f} {e[1]:.1f}'
    return d
T=[[i,tr(N[i-1],N[i])] for i in range(1,5)]
T+=[[5,tr(N[4],V(262,650),V(240,590),V(330,575),N[5])],[6,tr(V(238,570),V(290,450),V(310,385),N[6])],[7,tr(V(245,610),V(200,620),N[7])],[8,tr(V(292,410),V(260,310),V(190,285),N[8])]]
T+=[[9,tr(V(262,315),V(275,250),V(258,150),U(270,610),U(292,520),U(280,455),U(232,405),U(152,345),U(142,285),U(200,240),U(258,205),U(240,150),U(178,118),*[W[k](*p) for k in range(nx) for p in EX[k][2]],Q(228,712),Q(225,700),N[9])],[10,tr(Q(228,690),Q(215,600),Q(270,500),Q(300,415),N[10])],[11,tr(Q(262,560),N[11])],[12,tr(Q(278,490),Q(215,385),Q(290,280),N[12])],[13,tr(N[12],Q(275,90),C(245,760),C(238,690),N[13])],[14,tr(C(240,660),C(222,560),C(180,520),N[14])],[15,tr(N[14],N[15])],[16,tr(C(228,560),C(260,430),C(330,430),N[16])]]
T+=[[17,tr(C(262,430),C(300,330),C(250,190),C(285,100),K0(262,730),K0(255,660),N[17])]]
ent=[(K0,(255,680),(262,560)),(K1,(262,745),(265,560)),(K2,(258,750),(255,570)),(K3,(255,730),(262,580)),(K4,(250,730),(258,560))]
for q,(k,a,b) in enumerate(ent):
    cz=17+2*q;ma=18+2*q if q<4 else 27
    if q:T.append([cz,tr(N[cz-1],*[ent[q-1][0](*z) for z in ((345,520),(455,430),(440,270),(330,110),(262,40))],k(262,765),k(*a),N[cz])])
    if q==4:T+=[[26,tr(k(255,650),N[26])]]
    T.append([ma,tr(k(*a),k(*b),N[ma])])
def pat(n,q,rx,ry,a):return[n,round(q[0]-rx,1),round(q[1]-ry/H*100,2),2*rx,round(2*ry/H*100,2),a]
fx=lambda n,i,a:[n,0,round(max(0,Y[i]+(30 if i else 0))/H*100,2),100,round((Y[i+1]-Y[i]+110)/H*100,2),a]
F=[fx(18,4,17),fx(20,3,19),fx(22,2,21),fx(24,1,23),fx(27,0,25)]
F+=[pat(10,Q(410,480),46,520,10),pat(12,Q(230,185),62,430,12),pat(14,C(110,330),48,560,14),pat(16,C(400,440),46,560,16)]
F+=[pat('S',U(265,300),60,300,'S')]
F+=[pat(f'S{k+1}',W[k](265,330),60,300,f'S{k+1}') for k in range(nx)]
F+=[pat(5,V(410,590),30,230,5),pat(6,V(405,350),32,270,6),pat(7,V(105,640),32,220,7),pat(8,V(105,270),36,270,8)]
TS=tr(U(200,240),U(165,225),U(110,195))
NS=U(110,195)
S=[['Escola de Magia',V(0,692)[1],0,'#ffe9a8',51],['Terra das Vilas',V(0,178)[1],5,'#c9ff9a',50],['Estrada das Cidades',Q(0,716)[1],9,'#ffe08a',50]]+[[n,k(0,118)[1],a,c,50] for n,k,a,c in(('Vale da Lua',K0,17,'#7dffe0'),('Ruínas do Sol',K1,19,'#ffd98a'),('Montanha de Fogo',K2,21,'#ff9a6d'),('Picos de Gelo',K3,23,'#c8e8ff'),('Abismo de Cristal',K4,25,'#7dff9c'))]
m=lambda i:9+int(i[1:] or 0) if isinstance(i,str) else i+(1+nx)*(i>8)
N[9:9]=[NS]+[W[k](*EX[k][1]) for k in range(nx)];T=[[m(i),d] for i,d in T]+[[9,TS]]+[[10+k,tr(*[W[k](*p) for p in EX[k][3]],N[10+k])] for k in range(nx)];F=[[m(q[0]),*q[1:-1],m(q[-1])] for q in F];S=[[a,y,m(i),c,x] for a,y,i,c,x in S]
json.dump({'h':round(h,1),'nodo':N,'faixa':F,'trilha':T,'tit':S},open('mapa11.json','w'),ensure_ascii=False)
