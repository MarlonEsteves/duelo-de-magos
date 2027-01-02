# cabeças e chapéus padrão na mesma medida (tela LW x LH), e a montagem na medida do jogo
import cv2,numpy as np,os,json,sys
from PIL import Image
from montar2 import corpo,limpa,H0,K,FI,bl
import chapeu as CH
LW,LH=640,760;TOPO=(320,228);yy,xx=np.mgrid[:LH,:LW]
PELE=np.float32([.86,.55,.38]);PELEA=np.float32([.95,.72,.58])
def lev(c,A,e,p,q):  # leva o ponto p da pintura ao ponto q da camada, com escala e
    M=np.float32([[e,0,q[0]-p[0]*e],[0,e,q[1]-p[1]*e]]);f=lambda z:cv2.warpAffine(z.astype('float32'),M,(LW,LH),flags=cv2.INTER_AREA if e<.9 else cv2.INTER_CUBIC)
    a=f(A);return np.clip(f(c*A[...,None])/np.maximum(a,.02)[...,None],0,1),np.clip(a,0,1)
CB={}
NC={'n':(.86,(322,72)),'m':(.94,(324,110))}  # costas: escala e topo da cabeça na pintura
def trancas(g,v,c,A):
    """o fundo claro entre as tranças sai pela cor; e o pedaço de ombro da pintura também"""
    p=np.asarray(Image.open(g+'.png').convert('RGB')).astype('float32')/255;bg=np.median(p[:8].reshape(-1,3),0);Y,X=np.mgrid[:640,:640];l=p.min(2);B=np.clip((bg.min()-.10-l)/.34,0,1)
    z=(Y>(300)).astype('float32');z*=np.where((p[...,0]-p[...,2])>.10,0,1);z=bl(z,1);A=A*(1-z)+np.minimum(A,B)*z;a=np.clip(B,.08,1)[...,None];q=np.clip((p-bg*(1-a))/a,0,1);c=c*(1-z[...,None])+q*z[...,None]
    if v=='f':A=A*(1-bl(((Y>395)&(np.abs(X-328)>92)&((p[...,0]-p[...,2])>.10)).astype('float32'),1.2).clip(0,.5)*2)
    return c,A
def cabeca(sx,v):
    if (sx,v) not in CB:
        f={'of':('h_mago_f',.711,(320,252),CH.OLHO),'af':('h_maga_f',.833,(319,242),CH.OLHO),'oc':('h_mago_c',.94,(324,110),TOPO),'ac':('h_maga_c',.86,(322,72),TOPO),'nf':('neg_nf1',.70,(328,240),CH.OLHO),'mf':('neg_mf1',.711,(327,246),CH.OLHO),'nc':('neg_nc1',*NC['n'],TOPO),'mc':('neg_mc1',*NC['m'],TOPO)}[sx+v];c,A=limpa(f[0])
        if sx=='n':c,A=trancas(f[0],v,c,A)
        c,A=lev(c,A,*f[1:])
        if sx+v=='of':  # reflexo azul da pintura na têmpora vira cinza de cabelo
            z=(c[...,2]>c[...,0]+.05)&(yy<352)&(np.abs(xx-320)>45);z=bl(cv2.dilate(z.astype('uint8'),np.ones((3,3))),1)[...,None];g=(c@np.float32([.3,.59,.11]))[...,None];c=c*(1-z)+np.minimum(g*np.float32([.97,.98,1.02]),.72)*z
        if sx+v=='nc':z=bl(((c[...,0]-c[...,2]>.12)).astype('float32'),.8)[...,None];c=c*(1-z)+c*np.float32([.42,.30,.26])*z  # risca do cabelo na cor da pele
        CB[sx,v]=(c,A)
    return CB[sx,v]
NOMES={'h_estrelas':'tri','h_ameixa':'ameixa','h_tiara':'tiara','h_dragao':'dragao','h_flores':'flores','h_coroa':'coroa','h_galhada':'galhada','h_gelo':'gelo','h_obsidiana':'obs','o_mago':'o_mago','o_mg3':'o_mg3','o_maga':'o_maga','o_ma3':'o_ma3'}
DY={'o_mago':30,'coroa':38,'o_ma3':14,'gelo':12,'flores':26,'galhada':4,'tri':26,'ameixa':42}
HT={}
TAM={'ameixa':.85};TAMC={'ameixa':.95}  # tamanho em relação à cabeça
SOLTA={'tiara_f':('tia_f2',.318,(385,280),(320,286)),'tiara_c':('tia_c1',.34,(384,256),(320,300)),'o_ma3_f':('cor_ma3f',.56,(385,505),(320,284)),'o_ma3_c':('cor_ma3f',.56,(385,505),(320,292)),'o_maga_f':('cor_magaf',.31,(388,205),(320,288))}  # peça pintada sozinha em fundo verde: recorte exato
def solta(g,e,o,q):
    p=np.asarray(Image.open(g+'.png').convert('RGB')).astype('float32')/255;f=np.median(p[:12].reshape(-1,3),0);vd=p[...,1]-np.maximum(p[...,0],p[...,2]);A=np.clip(1-(vd-.06)/(.75*(f[1]-max(f[0],f[2]))-.06),0,1);p=p.copy();p[...,1]=np.minimum(p[...,1],np.maximum(p[...,0],p[...,2]))
    if g=='tia_c1':A[:221,124:644]=0  # a volta da argola fica atrás da cabeça
    if g[:3]=='cor':
        Y,X=np.mgrid[:A.shape[0],:A.shape[1]];dx=np.abs(X-(385 if g=='cor_ma3f' else 388))
        if g=='cor_ma3f':A[(dx<155)&(Y>527-23*np.sqrt(np.clip(1-(dx/155.)**2,0,1)))]=0  # o lado de dentro fica atrás da cabeça
        else:A[(dx>58)&(Y<183-((dx-55)/185.)**2*22-1)]=0;A[(dx<=58)&(Y<135)]=0
    s=cv2.GaussianBlur(p,(0,0),.9);p=np.clip(p+.5*(p-s),0,1);return lev(p,A,e,o,q)
def chapeu(k,v):
    """cor, alfa, linha da borda (acima dela a cabeça some nos chapéus fechados)"""
    if (k,v) in HT:return HT[k,v]
    n=NOMES[k]
    if f'{n}_{v}' in SOLTA:HT[k,v]=(*solta(*SOLTA[f'{n}_{v}']),0);return HT[k,v]
    F=n in CH.ABA or n=='tri' or n in CH.ELMO
    if v=='f':
        _,p,A=CH.chap('tri5' if n=='tri' else n,'f');z=TAM.get(n,1);c,a=lev(p/255,A,z,(320,CH.ROSTO.get(n,0)-34),(320,CH.ROSTO.get(n,0)-34+DY.get(n,0)));bo={'tri':300,'obs':415,'dragao':415}.get(n,CH.ROSTO.get(n,0)-34)+DY.get(n,0)
    else:
        p,A=CH.costas('tric21' if n=='tri' else n);e,o,q=(1,(320,228),(320,250)) if n=='tri' else (1.2*TAMC.get(n,1),(324,215),(320,{'flores':322,'tiara':296}.get(n,290)));c,a=lev(p/255,A,e,o,q);m=a[:,300:340].max(1)>.5;bo=int(np.where(a[:,262:378].mean(1)>.6)[0].max())-22 if F else 0
    if v=='f' and (n in CH.ABA or n=='tri'):c,a=beira(c,a,k)
    HT[k,v]=(c,a,bo if F else 0);return HT[k,v]
BEI={}
def beira(c,a,k,X=86):
    """borda da frente da aba em cima da testa: uma curva só, lisa, sem dente nem resto de cabelo da pintura"""
    H=a>.5;xs=np.arange(320-X,321+X);fl=[]
    y=int(H[:,320].argmax())
    while H[y:y+3,320].any():y+=1
    yc=y-30  # no meio da aba: a ponta dobrada do chapéu não entra na conta
    for x in xs:
        y=yc+int(H[yc:yc+60,x].argmax());g=0;u=y
        while y<LH and g<3:
            if H[y,x]:u=y;g=0
            else:g+=1
            y+=1
        fl.append(u)
    fl=np.float64(fl);ok=np.ones(len(xs),bool)
    for _ in range(6):
        P=np.polyfit(xs[ok]-320,fl[ok],2);e=fl-np.polyval(P,xs-320);ok=np.abs(e)<max(3,np.median(np.abs(e[ok]))*2.5)
    BEI[k]=P;f=np.polyval(P,xs-320)-1;c=c.copy();a=a.copy()
    for x,y0,yf in zip(xs,fl,f):
        s=int(min(y0,yf))-2
        for y in range(s,int(yf)+2):c[y,x]=c[s,x];a[y,x]=1
        d=yy[:,x];a[:,x]*=np.clip(yf+.5-d+.5,0,1)
    return c,a
def junto(sx,v,k):
    """cabeça com chapéu: cor, alfa, rótulo (2 cabelo, 3 chapéu, 5 pele)"""
    c,a=cabeca(sx,v);c=c.copy();a=a.copy()
    R=rotulo(sx,v,c,a)
    if not k:return c,a,R
    hc,ha,bo=chapeu(k,v);n=NOMES[k]
    if n in('tiara','o_maga'):ha=ha*np.clip(bl(cv2.dilate(a,np.ones((5,5))),1),0,1)
    if bo:
        H=ha>.5;lin=H.any(1);x0=np.where(lin,H.argmax(1),999);x1=np.where(lin,LW-1-H[:,::-1].argmax(1),-1)
        if n in CH.ELMO:fora=((xx<x0[:,None])|(xx>x1[:,None]))&(yy<bo)
        else:cb=np.where(H.any(0),LH-1-H[::-1].argmax(0),0);fora=(yy<(cb[None]-1 if v=='f' else np.minimum(cb[None]-1,bo+10)))&(np.abs(xx-320)<125)
        if v=='f' and n in CH.ABA:Y=np.polyval(BEI[k],xx-320)-1;fora=(yy<Y)&(np.abs(xx-320)<170)
        fora|=yy<(np.where(H.any(1))[0].min()+60 if n in CH.ELMO else 0)
        if v=='c' and n in CH.ELMO:fora|=(yy<300)
        a=a*(1-bl(((fora|H&(yy<bo)) if v=='c' and n in CH.ELMO else fora&~H).astype('float32'),2 if v=='c' and n in CH.ELMO else .8)*(1-ha))
        if v=='f' and n in CH.ABA:ha=ha*(1-np.clip(yy-Y,0,1)*(np.abs(xx-320)<170)*a)  # o cabelo cai por cima do lado de dentro da aba
        if v=='f' and (n in CH.ABA or n=='tri'):  # o lado de dentro da aba, atrás da cabeça
            cols=np.where((ha>.5).any(0))[0];bt=np.array([np.where(ha[:,x]>.5)[0].max() for x in cols]);l=cols<232;r=cols>408
            if l.sum()>5 and r.sum()>5:
                yb=np.interp(xx[0],[cols[l][-1]-3,cols[r][0]+3],[np.median(bt[l][-12:-3]),np.median(bt[r][3:12])]);top=bo-52;m=((yy<yb-1)&(yy>H[bo-90:].argmax(0)[None]+bo-86)&H[bo-90:].any(0)[None]&(yy>top)&(np.abs(xx-320)<100)).astype('float32');m=bl(m,.8);esc=np.median(hc[(ha>.9)&(yy>bo-10)],0) if ((ha>.9)&(yy>bo-10)).any() else np.float32([.05,.05,.1]);esc=esc*.75
                c=(c*a[...,None]+esc*(m*(1-a))[...,None])/np.maximum(a+m*(1-a),.02)[...,None];a=a+m*(1-a)
    # sombra do chapéu na cabeça
    s=np.clip(bl(np.roll(ha,9 if bo else 6,0),5)*1.1,0,1)*(1-ha)*.55;
    if n in('tiara','o_maga'):s*=.5
    c=c*(1-s[...,None]*np.float32([.8,.95,1]))
    o=ha+a*(1-ha);c=(hc*ha[...,None]+c*(a*(1-ha))[...,None])/np.maximum(o,.02)[...,None];R=np.where(ha>.5,0,R)
    if n in('o_mago','o_mg3'):h=cv2.cvtColor((np.clip(c,0,1)*255).astype('uint8'),cv2.COLOR_RGB2HSV);R=np.where((ha>.5)&(h[...,0]>100)&(h[...,0]<135),3,R)
    return np.clip(c,0,1),o,np.where(o<.3,0,R).astype('uint8')
def rotulo_n(sx,c,a,H,S,V):
    """rosto negro: pele = 6 (já pintada no tom), cabelo = 2"""
    p=(((H<20)|(H>170))&((S>(95 if sx=='n' else 88))&(V>(48 if sx=='n' else 40))|(S>(135 if sx=='n' else 120))&(V>16))).astype('uint8');p=cv2.morphologyEx(cv2.medianBlur(p,5),cv2.MORPH_CLOSE,np.ones((5,5)))
    N,lb,st,ce=cv2.connectedComponentsWithStats(p);z=np.zeros_like(p)
    for i in range(1,N):
        if st[i,4]>260:z[lb==i]=1
    N,lb,st,ce=cv2.connectedComponentsWithStats(1-z)  # brilho dentro da pele é pele; sobrancelha, olho e barba não
    for i in range(1,N):
        x,y,w,hh,t=st[i]
        if t<420 and not(CH.OLHO[1]-30<ce[i][1]<CH.OLHO[1]+12) and abs(ce[i][0]-320)<62:z[lb==i]=1
    R=np.where(z>0,6,2)
    for s in(-1,1):
        o=(((xx-320-s*30)/17.)**2+((yy-CH.OLHO[1]-1)/7.5)**2)<1;R[o]=np.where(((S<85)&(V>95)|(V<45))[o],0,6)
    return np.where(a>.3,R,0).astype('uint8')
def rotulo(sx,v,c,a):
    h=cv2.cvtColor((c*255).astype('uint8'),cv2.COLOR_RGB2HSV).astype(int);H,S,V=h[...,0],h[...,1],h[...,2]
    if sx=='o':p=((H<16)|(H>172))&(S>58);R=np.where(p,5,2)
    else:p=((H<17)|(H>172))&(V>125)&(S<165);R=np.where(p,5,2)
    if v=='c':return np.where(a>.3,2,0).astype('uint8')
    if sx in'nm':return rotulo_n(sx,c,a,H,S,V)
    fc=(((xx-320)/(66 if sx=='a' else 74))**2+((yy-365)/92.)**2)<1
    if sx=='a':R=np.where(~fc&(V<165)&(yy<440),2,R)
    if sx=='a':  # o lado sombreado do pescoço é pele
        R=np.where((np.abs(xx-326)<58)&(yy>408)&(yy<522)&((H<17)|(H>172))&(V>98)&(S<190)&(bl(V.astype('float32'),3)>104),5,R)
    R=cv2.medianBlur(R.astype('uint8'),5)
    if sx=='a':  # brilho do cabelo fora do rosto é cabelo
        N,lb,st,ce=cv2.connectedComponentsWithStats((R==5).astype('uint8'))
        for i in range(1,N):
            if st[i,4]<1500:R[lb==i]=2
    # pontos soltos de cabelo dentro do rosto (brilho da testa, do nariz) são pele; sobrancelha e barba ficam
    N,lb,st,ce=cv2.connectedComponentsWithStats((R==2).astype('uint8'))
    for i in range(1,N):
        x,y,w,hh,t=st[i]
        if t<700 and abs(ce[i][0]-320)<60 and not(CH.OLHO[1]-26<ce[i][1]<CH.OLHO[1]-4 and w>hh*1.3):R[lb==i]=5
    # no olho só o branco e a íris ficam de fora; a pálpebra é pele
    for s in(-1,1):
        o=(((xx-320-s*30)/17.)**2+((yy-CH.OLHO[1]-1)/7.5)**2)<1;R[o]=np.where(((S<85)&(V>95)|(V<70))[o],0,5)
    return np.where(a>.3,R,0).astype('uint8')
CP={}
def monta(n,k,raw=0,neg=0):
    """figura pronta: cor, alfa, rótulo, manto, sombra em K*caixa"""
    b,v=n.split('_');sx='a' if b in('ma1','maga','ma3') else 'o'
    if n not in CP:CP[n]=corpo(n)
    if neg:sx={'a':'n','o':'m'}[sx]
    return finaliza(CP[n],sx,v,k)
def base(d,v,sx):
    """corpo com o pescoço na cor da pele e sem a cabeça do manequim"""
    c,A=d['c'].copy(),d['A'].copy();h,w=A.shape;Y,X=np.mgrid[:h,:w];G=d['G'];l=np.clip(c@np.float32([.3,.59,.11])/.52,0,1.5)[...,None];g=bl(cv2.dilate(G.astype('uint8'),np.ones((3,3))),.8)[...,None];T=PELEA if sx in'an' else PELE;c=c*(1-g)+np.clip(T*l,0,1)*g
    wd=max(G[y].sum() for y in range(d['t0']+20,d['t0']+80));hh=1.27*wd;el=((X-d['cx'])/(wd/2+9))**2+((Y-d['t0']-hh/2)/(hh/2+4))**2<1;el|=(Y<d['t0']+hh*.55)&(np.abs(X-d['cx'])<wd/2+14);el|=(Y<d['t0']+hh*.97)&(np.abs(X-d['cx'])<wd/2+40)&(np.abs(X-d['cx'])>wd*.3)&(d['k']<.25);A=A*(1-bl(el.astype('float32'),.7));return c,A,G&~el
ESC={'o':.661,'a':.61,'m':.661,'n':.61}
def finaliza(d,sx,v,k):
    c,A,G=base(d,v,sx);bw=d['bw'];W=int(round(bw*K/2)*2);Hh=int(round(H0*K));M=d['M'].copy();M[0,2]+=(W-bw)/2;M[1,2]+=Hh-H0;f=lambda z,M=M:cv2.warpAffine(z.astype('float32'),M,(W,Hh),flags=cv2.INTER_AREA)
    a=f(A);C=f(c*A[...,None])/np.maximum(a,.02)[...,None];k1=np.clip(f(d['k']*A),0,1);vv=f(d['v']);pn=f(G)
    hc,ha,R=junto(sx,v,k);e=ESC[sx]*d['e'];px=M[0,0]*d['cx']+M[0,2];py=M[1,1]*(d['t0']+(2 if sx=='o' else -2))+M[1,2];N=np.float32([[e,0,px-TOPO[0]*e],[0,e,py-TOPO[1]*e]])
    a2=np.clip(f(ha,N),0,1);c2=f(hc*ha[...,None],N)/np.maximum(a2,.02)[...,None];r2=cv2.warpAffine(R,N,(W,Hh),flags=cv2.INTER_NEAREST)
    # sombra da cabeça no corpo
    s=np.clip(bl(np.roll(a2,10,0),7),0,1)*.5*(1-a2);C=C*(1-s[...,None]);vv=vv*(1-s)
    o=a2+a*(1-a2);C=(c2*a2[...,None]+C*(a*(1-a2))[...,None])/np.maximum(o,.02)[...,None]
    return dict(c=np.clip(C,0,1),a=np.clip(o,0,1),k=k1*(1-a2),v=np.where(a2>.5,c2@np.float32([.3,.59,.11]),vv),r=np.where(a2>.5,r2,np.where(pn>.5,5,0)).astype('uint8'),a2=a2,N=N,w=W,h=Hh)
def quadro(L,s,cor=(70,92,104),cap=None):
    T=[]
    for n,k in L:
        m=monta(n,k);c=m['c']
        if cap is not None:z=np.clip(m['v']/.55,0,1.6)[...,None];c=c*(1-m['k'][...,None])+np.clip(np.float32(cap)/255*z,0,1)*m['k'][...,None]
        o=c*m['a'][...,None]+np.float32(cor)/255*(1-m['a'][...,None]);T.append((np.clip(o,0,1)*255).astype('uint8'))
    return T
