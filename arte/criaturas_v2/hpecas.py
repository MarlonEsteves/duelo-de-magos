# Hidra em peças: corta a pintura aprovada, completa o que fica escondido e arruma tudo numa folha
import cv2,json,numpy as np
from PIL import Image
C=np.asarray(Image.open('rec/m01.webp').convert('RGBA')).astype('f4');O=np.asarray(Image.open('rec_v1/m01_aberta.webp').convert('RGBA')).astype('f4');MM=np.asarray(Image.open('/home/user/duelo/arte/m01m.webp').convert('RGBA')).astype('f4')
H,W=C.shape[:2];yy,xx=np.mgrid[:H,:W].astype('f4')
def pol(P,s=.6):
    m=np.zeros((H*4,W*4),'u1');cv2.fillPoly(m,[(np.array(P,'f4')*4).round().astype('i4')],255);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255;return cv2.GaussianBlur(m,(0,0),s) if s else m
def bocaE1(I):  # a cabeça de baixo ganha a boca aberta: a mandíbula gira e o fundo da boca aparece
    J=pol([(37,407),(46,407.5),(54,403.5),(62,400),(72,397.5),(84,393),(97,389.5),(106,388),(106,404),(98,411),(70,413),(58,418),(50,421),(42,418),(37,411)],.5);a=17;M=cv2.getRotationMatrix2D((106,392),a,1)
    L=I.copy();L[...,3]*=J;L[...,:3]*=L[...,3:]/255;L=cv2.warpAffine(L,M,(W,H),flags=cv2.INTER_LINEAR);L[...,:3]/=np.maximum(L[...,3:]/255,1e-3)
    tr=lambda P:[tuple(M@np.array([x,y,1.])) for x,y in P];fb=[(44,404),(60,400),(80,395),(104,387)];T=tr([(104,390),(84,395),(62,402),(50,406)])
    v=np.zeros_like(I);m=pol(fb+[(109,392)]+T,.5);f=np.clip((106-xx)/55,0,1)[...,None];v[...,:3]=np.array([58,20,22.])*(1-f)+np.array([150,66,62.])*f;v[...,3]=m*255
    lg=pol(tr([(100,390),(84,392),(68,396),(60,400),(66,403),(86,398),(102,394)]),.7)[...,None];v[...,:3]=v[...,:3]*(1-lg)+np.array([176,92,84.])*lg
    d=np.zeros((H*4,W*4),'u1');c=np.zeros((H*4,W*4),'u1')
    for x,y,h in((47,407,7),(53,404,5.5),(59,402,5),(66,399.5,4)):q=(np.array(tr([(x-1.7,y+1.5),(x,y-h),(x+1.9,y+1)]),'f4')*4).astype('i4');cv2.fillPoly(d,[q],255);cv2.polylines(c,[q],1,150,2,cv2.LINE_AA)
    d,c=[cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA).astype('f4') for q in(d,c)];D=np.zeros_like(I);D[...,:3]=np.where(c[...,None]>90,np.array([30,26,20.]),np.array([236,228,206.]));D[...,3]=np.maximum(d,c)
    R=I.copy();R[...,3]*=1-J*np.clip((104-xx)/5,0,1);B=sobre(sobre(sobre(v,D),L),R);z=pol([(0,330),(125,330),(125,470),(0,470)],0)[...,None];return B*z+I*(1-z)
BE=[(328,327),(315,337),(307,352),(303,368),(298,380),(284,392),(272,407),(266,425),(264,445),(263,480),(256,500),(244,512),(247,530),(242,542),(253,564),(270,577),(283,584),(292,560),(290,545),(276,536),(277,522),(299,520),(309,545),(318,520),(316,500),(307,482),(321,473),(338,456),(348,446),(351,420),(349,409),(361,399),(372,386),(379,363),(379,350),(374,341),(358,340),(342,346),(333,348),(330,338)]
BD=[(606,347),(608,337),(618,346),(624,360),(626,378),(641,391),(656,411),(666,435),(667,460),(670,488),(686,515),(688,552),(674,570),(650,583),(637,574),(638,540),(634,521),(622,546),(614,520),(617,495),(624,485),(609,475),(594,461),(587,449),(580,432),(578,416),(569,406),(561,391),(555,368),(559,356),(566,346),(580,344),(598,351)]
CAB=[(405,62),(398,80),(401,102),(409,119),(424,137),(437,153),(437,163),(426,168),(436,180),(426,191),(440,197),(443,210),(450,216),(458,221),(470,228),(482,227),(497,216),(506,205),(509,199),(520,192),(509,181),(520,170),(503,161),(506,146),(516,126),(530,106),(533,95),(527,78),(513,60),(517,80),(519,98),(505,117),(489,138),(478,139),(471,129),(462,139),(456,142),(441,124),(421,104),(411,85)]
TOR=[(400,239),(377,266),(350,267),(334,288),(327,310),(329,330),(378,345),(379,363),(371,385),(388,424),(377,455),(381,468),(250,468),(150,600),(150,715),(780,715),(780,600),(690,468),(552,468),(554,455),(547,426),(564,396),(556,370),(566,345),(606,349),(609,320),(601,300),(582,271),(562,266),(548,250),(526,221),(515,213),(509,198),(440,196),(425,214)]
aE,aD,ca,to=pol(BE),pol(BD),pol(CAB),pol(TOR)
def corta(I,m):r=I.copy();r[...,3]*=m;return r
def sobre(a,b):  # b por cima de a
    x,y=a[...,3:]/255,b[...,3:]/255;z=y+x*(1-y);return np.dstack([(b[...,:3]*y+a[...,:3]*x*(1-y))/np.maximum(z,1e-4),z*255])
def tapa(I,falta,r=5):  # completa buraco pequeno a partir da beirada
    g=cv2.inpaint(I[...,2::-1].clip(0,255).astype('u1'),(falta>.02).astype('u1'),r,cv2.INPAINT_TELEA)[...,::-1].astype('f4');o=I.copy();w=np.clip(falta*3,0,1)[...,None];o[...,:3]=I[...,:3]*(1-w)+g*w;o[...,3]=np.maximum(I[...,3],falta*255);return o
# pescoços: o que sobra fora do corpo, dos braços e da cabeça
fora=np.clip(1-np.maximum.reduce([aE,aD,ca,to]),0,1)
ZN=dict(e1=[(0,408),(0,300),(110,312),(150,330),(300,390),(392,380),(392,460),(250,475),(0,440)],e2=[(60,310),(60,190),(200,190),(250,270),(345,300),(345,352),(292,384),(200,350),(90,308)],e3=[(140,190),(140,20),(290,0),(330,160),(402,236),(402,262),(330,300),(200,225)],
 c=[(325,0),(430,0),(440,210),(401,240),(340,150)],d3=[(510,0),(690,0),(690,150),(600,262),(560,272),(505,215)],d2=[(690,90),(860,130),(860,225),(640,385),(595,375),(595,300),(660,270)],d1=[(760,249),(909,249),(909,380),(660,475),(540,475),(540,400),(600,388),(660,392),(760,330)])
# plano de corte, direção para dentro do corpo e quanto continua por baixo
EX=dict(e1=((262,432),(1,-.03),96),e2=((296,347),(1,0),78),e3=((346,261),(.87,.49),48),c=((402,168),(.22,.975),78),d3=((549,237),(-.66,.75),46),d2=((626,335),(-1,.12),52),d1=((668,432),(-1,-.03),92))
def pescoco(I,n):
    z=pol(ZN[n],0)*fora;P=corta(I,z);q,lb,st,_=cv2.connectedComponentsWithStats((P[...,3]>60).astype('u1'));bom=np.isin(lb,[i for i in range(1,q) if st[i,4]>330]).astype('u1');P[...,3]*=cv2.dilate(bom,np.ones((3,3)))
    if n=='c':  # atrás do chifre da cabeça principal
        f=np.clip(ca*pol([(360,60),(412,60),(421,110),(426,150),(434,170),(440,215),(402,240)],0),0,1);P[...,3]*=1-cv2.GaussianBlur(cv2.dilate(ca,np.ones((5,5))),(0,0),.7);B_=[(408,60),(411,76),(419,98),(421,122),(425,146),(432,168),(441,216)];g=pol([(400,66)]+B_+[(412,240),(402,236),(398,140)],.5);ln=np.zeros((H*4,W*4),'u1');cv2.polylines(ln,[(np.array(B_,'f4')*4).astype('i4')],0,255,7,cv2.LINE_AA);ln=cv2.resize(ln,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255;v=np.zeros_like(I);tx_=cv2.GaussianBlur(np.roll(I[...,:3],(-150,-60),(0,1)),(0,0),.1)*0+np.array([44,68,33.]);v[...,:3]=tx_*(1-ln[...,None])+np.array([12,18,10.])*ln[...,None];v[...,3]=np.maximum(g,ln)*255;P=sobre(v,P)
    (jx,jy),d,l=EX[n];d=np.array(d)/np.hypot(*d);t=(xx-jx)*d[0]+(yy-jy)*d[1];mx,my=(xx-2*t*d[0]).astype('f4'),(yy-2*t*d[1]).astype('f4');Q=P.copy();Q[...,:3]*=Q[...,3:]/255;R=cv2.remap(Q,mx,my,cv2.INTER_LINEAR);R[...,:3]/=np.maximum(R[...,3:]/255,1e-3);R[...,3]*=np.clip(t,0,1)*np.clip(l-t,0,1);return sobre(R,P)
HP=dict(h3=('d3',[(575,98),(592,102),(596,107),(593,113),(596,124),(602,135),(612,142),(626,145),(632,162),(690,162),(690,0),(505,0),(505,40),(560,85)],((598,128),(.30,-.95),27)),
 h2=('d2',[(690,118),(705,150),(728,168),(742,175),(744,182),(752,187),(747,191),(757,199),(756,210),(760,220),(768,228),(776,242),(850,262),(850,108),(700,108)],((754,206),(.9,-.43),26)),
 h1=('d1',[(765,256),(790,291),(812,309.5),(806,315),(800,318),(810,322),(809,332),(813,342),(820,350),(830,353),(842,372),(909,387),(909,248),(765,248)],((808,336),(.55,-.83),25)))
from torce import torce
PT={}
def figura(I):
    F={n:pescoco(I,n) for n in ZN}
    NN={}
    for h,(n,P,(j,d,l)) in HP.items():  # cabeça solta do pescoço; o pescoço continua por baixo dela, com a ponta redonda
        m=pol(P,.5);N=F[n];F[h]=corta(N,m);d=np.array(d)/np.hypot(*d);t=(xx-j[0])*d[0]+(yy-j[1])*d[1];NN[n]=corta(N,1-m);B=corta(N,1-m);B[...,3]*=(t<3);Q=B.copy();Q[...,:3]*=Q[...,3:]/255;g=np.maximum(t,0)+3
        R_=cv2.remap(Q,(xx-2*np.maximum(t+3,0)*d[0]).astype('f4'),(yy-2*np.maximum(t+3,0)*d[1]).astype('f4'),cv2.INTER_LINEAR);R_[...,:3]/=np.maximum(R_[...,3:]/255,1e-3);R_[...,3]*=np.clip(t+4,0,1)*np.clip(l*.62+1-np.hypot(xx-j[0]-d[0]*l*.25,yy-j[1]-d[1]*l*.25),0,1);F[n]=sobre(R_,corta(N,1-m))
    for i in '321':F['t'+i],PT['t'+i]=torce(NN['d'+i],'d'+i)
    F['hf']=corta(F['c'],pol([(325,0),(415,0),(415,58),(401,74),(395,88),(384,97),(356,97),(347,78),(333,74),(328,40)],.6))
    # corpo: sem braços e sem cabeça, com a lateral do tronco pintada atrás do braço e o pescoço atrás do queixo
    K=corta(I,np.clip(to*(1-np.maximum.reduce([aE,aD,ca])),0,1));esc=np.array([38,58,28.]);
    for P in([(331,336),(345,362),(358,388),(370,398),(388,426),(392,380),(390,330)],[(604,340),(596,366),(580,392),(568,400),(547,428),(545,380),(556,340)]):
        m=pol(P,.8);ln=np.zeros((H*4,W*4),'u1');cv2.polylines(ln,[(np.array(P[:5],'f4')*4).astype('i4')],0,255,9,cv2.LINE_AA);ln=cv2.resize(ln,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255;v=np.zeros_like(I);v[...,:3]=esc*(1-ln[...,None])+np.array([10,14,10.])*ln[...,None];v[...,3]=np.maximum(m,ln)*255;K=sobre(v,K)
    gola=pol([(449,196),(470,192),(499,196),(509,214),(503,236),(448,236),(440,214)],1.5);v=np.zeros_like(I);v[...,:3]=np.array([46,68,34.])*(1-.45*np.clip(np.abs(xx-474)/36,0,1))[...,None];v[...,3]=gola*255;bd=cv2.dilate(ca,np.ones((5,5)))*pol([(430,150),(520,150),(520,212),(503,222),(480,231),(466,231),(446,220),(430,206)],0);K[...,3]*=1-bd*(ca<.99)*pol([(446,206),(503,206),(503,232),(446,232)],0);K=sobre(v,K);q,lb,st,_=cv2.connectedComponentsWithStats((K[...,3]>60).astype('u1'));K[...,3]*=cv2.dilate((lb==1+st[1:,4].argmax()).astype('u1'),np.ones((3,3)));F['corpo']=K
    for n,a,c,r in(('bE',aE,(350,352),27),('bD',aD,(586,354),27)):
        B=corta(I,a);cap=np.clip(r+1-np.hypot(xx-c[0],yy-c[1]),0,1)*(1-a);F[n]=tapa(B,cap,4)
    F['oE']=corta(I,pol([(327,300),(327,325),(330,339),(333,349),(343,347),(358,341),(374,342),(374,330),(384,312),(405,292),(385,268),(350,266),(334,286)],.5)*np.clip(to+aE,0,1));F['oD']=corta(I,pol([(609,310),(609,330),(606,349),(598,352),(580,345),(566,346),(565,330),(558,310),(540,290),(560,268),(583,271),(601,298)],.5))
    F['cab']=corta(I,ca);return F
O=bocaE1(O);A,B=figura(C),figura(O);N={n:None for n in A}
OR=['e1','e2','e3','c','d3','h3','d2','h2','d1','h1','corpo','cab','bE','bD','oE','oD','hf','t3','t2','t1']
# folha: cada peça num retângulo próprio
R={}
for n in OR:
    a=np.maximum(A[n][...,3],B[n][...,3] if n in ZN or n[0]=='h' else 0)>6;ys,xs=np.where(a);R[n]=[max(0,xs.min()-2),max(0,ys.min()-2),min(W,xs.max()+3),min(H,ys.max()+3)]
LW=1000;L={};x=y=4;lin=0
for n in sorted(OR,key=lambda n:-(R[n][3]-R[n][1])):
    w,h=R[n][2]-R[n][0],R[n][3]-R[n][1]
    if x+w+4>LW:x=4;y+=lin+6;lin=0
    L[n]=(x,y);x+=w+6;lin=max(lin,h)
LH=(y+lin+4+3)//4*4;fo=[np.zeros((LH,LW,4),'f4') for _ in range(3)]
for n in OR:
    x0,y0,x1,y1=R[n];x,y=L[n];s=(slice(y,y+y1-y0),slice(x,x+x1-x0))
    def sangra(I):  # a cor continua um pouco além da beirada, para não aparecer risco claro
        q=I[y0:y1,x0:x1].copy();v=(q[...,3]<8).astype('u1');g=cv2.inpaint(q[...,:3].clip(0,255).astype('u1'),cv2.dilate(v,np.ones((1,1))),3,cv2.INPAINT_TELEA);q[v>0,:3]=g[v>0];return q
    fo[0][s]=sangra(A[n]);m=MM.copy();cob=(MM[...,3]>200)&(C[...,3]>200);g=cv2.inpaint(m[...,:3].clip(0,255).astype('u1'),(~cob).astype('u1')[...,]*((A[n][...,3]>0).astype('u1')),3,cv2.INPAINT_TELEA);m[...,:3]=g;m[...,3]=A[n][...,3];fo[2][s]=m[y0:y1,x0:x1]
    if n in ZN or n[0]=='h':fo[1][s]=sangra(B[n])
D='/home/user/duelo/arte/';T=[Image.fromarray(f.clip(0,255).astype('u1')) for f in fo]
T[0].save('rec/m01p.webp',quality=92,method=6);T[1].save('rec/m01pb.webp',quality=92,method=6);T[2].resize((LW//2,LH//2),Image.LANCZOS).save('rec/m01pm.webp',quality=84,method=6,exact=True)
json.dump(dict(w=int(W),h=int(H),lw=int(LW),lh=int(LH),o=OR,r={n:[int(v) for v in(*R[n],*L[n])] for n in OR}),open('../hpecas.json','w'))
import os;print(LW,LH,[os.path.getsize(f'rec/m01p{k}.webp')//1024 for k in('','b','m')])
f=fo[0];al=f[...,3:]/255;cv2.imwrite('../r1.png',(f[...,2::-1]*al+np.array([170,140,190.])*(1-al)).clip(0,255).astype('u1'))
# remontada parada: tem de bater com a pintura
Z=np.zeros_like(C)
for n in OR:
    if n[0]!='t' and n!='hf':Z=sobre(Z,A[n])
pr=lambda I:I[...,:3]*I[...,3:]/255;print('diferença parada',float(np.abs(pr(Z)-pr(C)).mean().round(3)),'máx',float(np.abs(pr(Z)-pr(C)).max()));dd=np.abs(pr(Z)-pr(C)).max(2);ys,xs=np.where(dd>60);print(len(xs),[(int(a),int(b)) for a,b in list(zip(xs,ys))[::max(1,len(xs)//12)]])

z=O[...,3:]/255;v=(O[...,2::-1]*z+np.array([170,140,190.])*(1-z)).clip(0,255).astype('u1')[300:440,0:180];cv2.imwrite('../r2.png',cv2.resize(v,None,fx=5,fy=5,interpolation=2))

print(PT);cv2.imwrite('../r2.png',np.hstack([(lambda q:(cv2.resize((q[...,2::-1]*q[...,3:]/255+np.array([170,140,190.])*(1-q[...,3:]/255)).clip(0,255).astype('u1'),(480,480),interpolation=2)))(A[n][y:y+w,x:x+w]) for n,x,y,w in(('t3',490,90,190),('t2',590,180,220),('t1',640,290,220))]))
