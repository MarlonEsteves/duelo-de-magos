# Ateliê: estandarte e manto montados pelo jogador (formas, costuras, estampas e posição do brasão)
from pers2 import *
TI=(28,22,20)
def reamostra(P,passo,fecha=False):  # pontos a distância igual ao longo da linha + direção
    P=np.asarray(P,float)
    if fecha:P=np.vstack([P,P[:1]])
    d=np.hypot(*np.diff(P,axis=0).T);s=np.r_[0,np.cumsum(d)];n=max(2,int(round(s[-1]/passo)));t=np.linspace(0,s[-1],n,endpoint=not fecha);Q=np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])];e=np.interp(t+1,s,P[:,0])-np.interp(t-1,s,P[:,0]),np.interp(t+1,s,P[:,1])-np.interp(t-1,s,P[:,1]);a=np.arctan2(e[1],e[0]);return Q,a
def costura(h,w,linha,tipo,cor,u,fecha=False):  # camada rgba com o bordado; u = tamanho do ponto
    c=np.zeros((h,w,3),'uint8');m=np.zeros((h,w),'uint8');c[:]=TI;C=tuple(float(x) for x in hx(cor));ES=tuple(x*.55 for x in C);CL=tuple(min(255,x*1.15+45) for x in C);S=8;ip=lambda p:tuple(int(round(z*(1<<3))) for z in p)
    def pol(pts,f,o=True):
        q=np.round(np.array(pts)*8).astype('int32')
        if o:cv2.polylines(c,[q],True,TI,max(1,int(u*.28)),cv2.LINE_AA,3);cv2.polylines(m,[q],True,255,max(1,int(u*.28)),cv2.LINE_AA,3)
        cv2.fillPoly(c,[q],f,cv2.LINE_AA,3);cv2.fillPoly(m,[q],255,cv2.LINE_AA,3)
    L=np.round(np.array(linha)*8).astype('int32')
    def fio(g,f):cv2.polylines(c,[L],fecha,f,max(1,int(g)),cv2.LINE_AA,3);cv2.polylines(m,[L],fecha,255,max(1,int(g)),cv2.LINE_AA,3)
    R=lambda a,x,y:(x*np.cos(a)-y*np.sin(a),x*np.sin(a)+y*np.cos(a))
    if tipo=='ponto':
        for p,a in zip(*reamostra(linha,u*2.3,fecha)):pol([p+R(a,x*u*.72,y*u*.24) for x,y in((-1,-1),(1,-1),(1.15,0),(1,1),(-1,1),(-1.15,0))],C)
    elif tipo=='corda':
        fio(u*1.55,TI);fio(u*1.15,ES)
        for p,a in zip(*reamostra(linha,u*.78,fecha)):pol([p+R(a,x*u,y*u) for x,y in((-.42,.52),(-.05,.52),(.42,-.52),(.05,-.52))],CL,False)
    elif tipo=='losango':
        for k,d in((.2,1.25),(.2,-1.25)):pass
        for i,(p,a) in enumerate(zip(*reamostra(linha,u*1.75,fecha))):
            k=1.0 if i%2==0 else .45;pol([p+R(a,x*u*k*.8,y*u*k) for x,y in((-1,0),(0,-1),(1,0),(0,1))],C)
    elif tipo=='folha':
        fio(u*.55,TI);fio(u*.3,C)
        for i,(p,a) in enumerate(zip(*reamostra(linha,u*1.25,fecha))):
            z=1 if i%2 else -1;pol([p+R(a,x*u,y*u*z) for x,y in((-.1,.05),(.25,.75),(.95,1.05),(.8,.4),(.2,0))],C)
    elif tipo=='faixa':fio(u*1.9,TI);fio(u*1.5,C);fio(u*.9,ES);fio(u*.55,C)
    return np.dstack([c,m])
def sobre(o,t,sh=None):
    a=t[...,3:]/255.;k=t[...,:3].astype(float)
    if sh is not None:k=k*sh[...,None]
    o[...,:3]=o[...,:3]*(1-a)+np.clip(k,0,255)*a
_p=cv2.imread(D+'podio61.png')[134:446,274:372].copy();_m=np.zeros(_p.shape[:2],'uint8')
for q in((40,211,13),(41,264,7),(3,178,9),(14,16,10)):cv2.circle(_m,q[:2],q[2],255,-1)
_p=cv2.inpaint(_p,_m,4,cv2.INPAINT_TELEA)
def ponta(f,t,w):  # quanto o pano desce em cada x (0..1 da altura da ponta)
    x=t*2-1;return {'reto':np.zeros_like(t)+.0,'ponta':1-np.abs(x),'andorinha':np.abs(x),'redondo':np.sqrt(np.clip(1-x*x,0,1)),'tres':1-np.abs(((t*3)%1)*2-1)}[f]
def estandarte(forma='reto',cost='corda',cor='#2f7a45',cor2='#e0b04a',est='lisa',fio='#ffd663',cx=None,py=.24,tam=.62,w=420,h=980):
    M=40;T=84;Hh=h+T+20;Wd=w+2*M+80;X0=M+40;o=np.zeros((Hh,Wd,4));Y,X=np.mgrid[:Hh,:Wd].astype('float32');t=np.clip((X-X0)/w,0,1);y=(Y-T)/h
    dp={'reto':0,'ponta':.14,'andorinha':.15,'redondo':.13,'tres':.10}[forma];lim=1-dp+dp*ponta(forma,t,w);mk=(X>=X0)&(X<X0+w)&(Y>=T-14)&(y<lim)
    g=cv2.resize(cv2.GaussianBlur(_p.max(2).astype('float32'),(0,0),.8),(w,h+14),interpolation=cv2.INTER_CUBIC);g=g/np.median(g);G=np.ones((Hh,Wd),'float32');G[T-14:T+h,X0:X0+w]=np.clip(1+(g-1)*1.15,.45,1.35)
    c1,c2=hx(cor),hx(cor2);P=np.zeros((Hh,Wd),bool)
    if est=='meia':P=t>.5
    if est=='faixa':P=np.abs(t-.5)<.19
    if est=='barras':P=(np.floor(y*5)%2==1)
    if est=='diagonal':P=(np.floor((t*w+y*h)/(w*.5))%2==1)
    f=suave(P,1.0)[...,None]
    if est in('arabesco','escamas'):
        Q=_tec(est);e=w/2.0/Q.shape[1];Q=cv2.resize(Q,None,fx=e,fy=e,interpolation=3);Q=np.tile(Q,(Hh//Q.shape[0]+2,4));f=np.zeros((Hh,Wd));f[:,X0:]=Q[:Hh,:Wd-X0];f=np.clip(f,0,1)[...,None]
    k=(c1*(1-f)+c2*f);tr=(.985+.015*np.sin(X*1.6)*np.sin(Y*1.6));o[...,:3]=np.clip(k*(G*tr)[...,None],0,255);a=(mk*255).astype('uint8');o[...,3]=cv2.GaussianBlur(a,(0,0),.9)
    cs,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    d=cv2.distanceTransform(np.pad(a,1)[1:-1,1:-1],2,5)
    if cost!='lisa':
        b=(d>22).astype('uint8');b[:T+14]=0;c,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);q=cv2.approxPolyDP(max(c,key=cv2.contourArea),1.5,True)[:,0];sobre(o,costura(Hh,Wd,q,cost,fio,13,True),np.clip(G,.6,1.15))
    cv2_o=o.copy();co=np.clip(o,0,255).astype('uint8').copy();L=np.zeros((Hh,Wd,3),'uint8');z=np.zeros((Hh,Wd),'uint8');cv2.drawContours(z,cs,-1,255,5,cv2.LINE_AA);zf=(z/255.)[...,None];o[...,:3]=o[...,:3]*(1-zf)+np.array(TI)*zf;o[...,3]=np.maximum(o[...,3],z)
    if cx is not None:
        from bordado import borda_fio,no_pano
        no_pano(o,borda_fio(cx),X0+w/2,T+py*h,int(tam*w),np.clip(G**1.25,.5,1.3)*.97)
    # vara dourada
    def peca(pts=None,circ=None):
        m=np.zeros((Hh,Wd),'uint8')
        if circ:cv2.circle(m,circ[:2],circ[2],255,-1,cv2.LINE_AA)
        else:cv2.fillPoly(m,[np.array(pts,'int32')],255,cv2.LINE_AA)
        e=cv2.dilate(m,cv2.getStructuringElement(2,(9,9)));ys=np.where(m.any(1))[0];q=np.clip((Y-ys[0])/(ys[-1]-ys[0]+1),0,1);lu=np.interp(q,[0,.28,.6,1],[1.05,1.35,.9,.55]);c=np.clip(hx('#c98a2c')*lu[...,None],0,255);f=(m/255.)[...,None];c=c*f+np.array(TI)*(1-f);f2=(e/255.)[...,None];o[...,:3]=o[...,:3]*(1-f2)+c*f2;o[...,3]=np.maximum(o[...,3],e)
    y0=T-16;peca([(X0-26,y0-11),(X0+w+26,y0-11),(X0+w+26,y0+11),(X0-26,y0+11)])
    for s,x in((-1,X0-26),(1,X0+w+26)):peca(circ=(x,y0,17));peca([(x+s*12,y0-9),(x+s*42,y0),(x+s*12,y0+9)])
    return np.clip(o,0,255).astype('uint8')
def _tec(k):  # desenho do pano em branco e preto, 0..1
    if k=='escamas':
        S=4;a,b=128,96;m=np.zeros((b*2*S,a*S),'uint8')
        for j in range(4,-2,-1):
            for i in range(-1,3):
                c=(int((i*a+(a//2 if j%2 else 0))*S),int((j*b/1.0-b*.42)*S));e=(int(a*.5*S),int(b*1.15*S));cv2.ellipse(m,c,e,0,0,180,0,-1,cv2.LINE_AA);cv2.ellipse(m,c,e,0,0,180,255,6*S,cv2.LINE_AA);cv2.ellipse(m,c,(int(e[0]*.66),int(e[1]*.72)),0,35,145,150,3*S,cv2.LINE_AA)
                cv2.line(m,(c[0],c[1]+int(e[1]*.25)),(c[0],c[1]+int(e[1]*.62)),200,3*S,cv2.LINE_AA)
        return cv2.resize(m,(a*2,b*4),interpolation=cv2.INTER_AREA)/255.
    g=cv2.cvtColor(cv2.imread(D+f't_{k}.png'),6).astype(float)/255
    if k=='arabesco':
        # um motivo só, repetido em xadrez
        c=g[45:290,183:347];_,lb,st,_c=cv2.connectedComponentsWithStats((cv2.dilate(c,np.ones((5,5)))>.25).astype('uint8'));c=c*(lb==1+np.argmax(st[1:,4]));c=cv2.copyMakeBorder(c,18,18,18,18,cv2.BORDER_CONSTANT);h,w=c.shape;o=np.zeros((h,w*2));o[:,:w]=c;q=np.roll(c,h//2,0);o[:,w:]=q;return o
    return g
BORDA={'galhos':(2,.24,.36),'chamas':(3,.20,.56)}
def _hem(m,h,w):
    k,lb,st,_=cv2.connectedComponentsWithStats(m.astype('uint8'));m=lb==1+np.argmax(st[1:,4]);cols=np.where(m.any(0))[0];bot=np.array([np.where(m[:,x])[0].max() for x in cols]);ok=bot>bot.max()-.16*h;cols,bot=cols[ok],bot[ok];x0,x1=cols[0],cols[-1];b=cv2.GaussianBlur(np.interp(np.arange(x0,x1+1),cols,bot).astype('float32').reshape(1,-1),(0,0),w*.012)[0];return x0,x1,b
def tecido(k,modo,fio,n):  # devolve a função que borda o desenho no pano, seguindo as dobras
    T=_tec(k).astype('float32')
    def f(o,i,m):
        h,w=m.shape;x0,x1,b=_hem(m,h,w);Y,X=np.mgrid[:h,:w].astype('float32');hx0=b.mean();g=cv2.GaussianBlur((i[...,:3].max(2)/255.).astype('float32'),(0,0),h*.006);gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3)*h*.018
        xc=POS[n][0]*w;t=np.clip((Y-.2*h)/(hx0-.2*h),0,1.1);u=(X-(xc*(1-t)+(x0+x1)/2*t))/((.17*h)*(1-t)+(x1-x0)/2*t)+gx/(.3*h);th,tw=T.shape
        if k in BORDA:
            nt,alt,topo=BORDA[k];B=np.interp(np.arange(w),np.arange(x0,x1+1),b).astype('float32')[None];v=(B-h*.03-Y)/(alt*h);uu=((u+1)/2*nt)%1;ys=(th-1)*(1-v*(1-topo));V=cv2.remap(T,(uu*(tw-1)).astype('float32'),ys.astype('float32'),1,borderValue=0);V[(v<0)|(v>1)]=0
        else:
            nt={'arabesco':3.1,'escamas':4.5}[k];esc={'arabesco':.235*2*th/tw*.5,'escamas':.135}[k];uu=((u+1)/2*nt)%1;vv=(Y/h/(nt and esc))%1;V=cv2.remap(T,(uu*(tw-1)).astype('float32'),(vv*(th-1)).astype('float32'),1)
        V=V*suave(m,1)*np.clip((Y/h-.235)/.03,0,1);V=V[...,None]
        if modo=='tom':c=np.clip(o*1.5+np.array([30,26,26]),0,255);return o*(1-V*.9)+c*V*.9
        md=np.median(g[m]);c=hx(fio)*np.clip(g/md,.38,1.25)[...,None]*(.92+.08*np.sin((X-Y)*1.7))[...,None];so=cv2.GaussianBlur(np.roll(V[...,0],int(h*.003),0),(0,0),h*.0015)[...,None]*.5;o=o*(1-so);return o*(1-V*.95)+np.clip(c,0,255)*V*.95
    return f
def manto(n,cor,cx,forma='reto',cost='corda',fio='#ffd663',esc=3,des=None,modo='fio'):
    f=figura(n,cor,cx,POS[n],esc).astype(float);liso=figura(n,cor,None,None,esc).astype(float);bras=np.abs(f-liso).max(2)>2;bras=cv2.morphologyEx(bras.astype('uint8'),cv2.MORPH_CLOSE,np.ones((15,15)))>0;i=cv2.resize(cv2.imread(A+n+'.webp',-1),None,fx=esc,fy=esc,interpolation=2);h,w=i.shape[:2];H=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV).astype(int);m=(i[...,3]>20)&(H[...,0]>=138)&(H[...,0]<=176)&(H[...,1]>60);m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,np.ones((11,11)));k,lb,st,_=cv2.connectedComponentsWithStats(m);m=lb==1+np.argmax(st[1:,4])
    cols=np.where(m.any(0))[0];bot=np.array([np.where(m[:,x])[0].max() for x in cols]);ok=bot>bot.max()-.16*h;cols,bot=cols[ok],bot[ok];x0,x1=cols[0],cols[-1];b=np.interp(np.arange(x0,x1+1),cols,bot);b=cv2.GaussianBlur(b.astype('float32').reshape(1,-1),(0,0),w*.012)[0];xs=np.arange(x0,x1+1);t=(xs-x0)/(x1-x0)
    R=.05*h;dn={'reto':0*t,'pontas':R*(1-np.abs((t*6%1)*2-1)),'ondas':R*.8*np.sqrt(np.clip(1-((t*5%1)*2-1)**2,0,1)),'ponta':R*1.5*(1-np.abs(t*2-1))**.9,'rasgado':None}[forma]
    if dn is None:rg=np.random.RandomState(4);u=np.sort(np.r_[0,1,rg.rand(20)]);v=rg.rand(22)*R*1.25;v[::2]*=.25;v[(u<.07)|(u>.93)]=0;dn=np.interp(t,u,v)
    if forma!='reto':
        for x,bb,d in zip(xs,b,dn):
            a,z=int(bb)-3,int(bb+d)
            for y in range(a,min(z,h-1)):
                s=int(bb)-6-int((y-a)*.9);f[y,x,:3]=f[s,x,:3]*(.97-.1*(y-a)/max(z-a,1));f[y,x,3]=255;i[y,x]=i[s,x];m[y,x]=1
    if des:
        fora=suave(bras,1.2)[...,None];q=tecido(des,modo,fio,n)(f[...,:3],i,m>0);f[...,:3]=q*(1-fora)+f[...,:3]*fora
    linha=np.c_[xs,b+dn]
    L=np.zeros((h,w),'uint8')
    if forma!='reto':cv2.polylines(L,[np.round(linha*8).astype('int32')],False,255,esc+1,cv2.LINE_AA,3);z=(L/255.)[...,None];f[...,:3]=f[...,:3]*(1-z)+np.array(TI)*z;f[...,3]=np.maximum(f[...,3],L)
    if cost!='lisa':
        u=h*.0115;g=cv2.GaussianBlur((i[...,:3].max(2)/255.).astype('float32'),(0,0),h*.004);sh=np.clip(g/np.median(g[m]),.55,1.2)
        if forma!='reto':sh=np.maximum(sh,.8)
        d2=dn if forma=='ponta' else dn*0
        l2=np.c_[xs,b+d2-u*2.2];keep=(t>.02)&(t<.98);f0=f[...,3].copy();cs=costura(h,w,l2[keep][::3],cost,fio,u);cs[...,3]=(cs[...,3]*(f0>128)).astype('uint8');sobre(f,cs,sh)
    return np.clip(f,0,255).astype('uint8')
fund=lambda i,c=(95,95,95):(i[...,:3]*(i[...,3:]/255.)+np.array(c)*(1-i[...,3:]/255.)).astype('uint8')
if __name__=='__main__' and len(__import__('sys').argv)>1:
    v=('leao','#ffd663','#2f6b3a','#b9743f');C=dict(capa='#1e2f6b',cabelo='#6b3a1e',chapeu='#2a2b36',botas='#6b3a1e');from bordado import borda_fio
    a=manto('mago_c',C,v,'reto','corda',des='arabesco',modo='tom');H=a.shape[0];b=estandarte('andorinha','folha','#2f6b3a','#3f8550','arabesco','#ffd663',v,.3);k=manto('mago_c',dict(capa='#22202b'),('dragao','#ff8a3c','#22202b','#8d8f98',None,'med1'),'reto','faixa','#e8862e',des='chamas')
    Z=lambda z:cv2.resize(z,(800,800),interpolation=3);cv2.imwrite('r1.png',np.hstack([np.hstack([Z(fund(borda_fio(v))),Z(fund(borda_fio(cv2.imread(A+'ins.webp',-1)[:224,:224])))]),Z(fund(a)[int(H*.24):int(H*.66),int(a.shape[1]*.40)-int(H*.21):int(a.shape[1]*.40)+int(H*.21)] if 0 else fund(a)[int(H*.25):int(H*.65),0:int(H*.4)]),Z(fund(k)[int(H*.25):int(H*.65),0:int(H*.4)]),Z(fund(b)[60:560,0:500])]));raise SystemExit
if __name__=='__main__':
    W=lambda f,i:cv2.imwrite(D+f+'.webp',i,[64,92]);eq=lambda i,h:cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h),interpolation=cv2.INTER_AREA)
    V=('leao','#ffd663','#2f6b3a','#b9743f');W('vila',brasao(*V,n=512));v=V;C=dict(capa='#1e2f6b',cabelo='#6b3a1e',chapeu='#2a2b36',botas='#6b3a1e')
    S='dragao lobo leao aguia urso cervo arvore serpente corvo polvo touro javali cavalo grifo fenix coruja caveira espadas'.split()
    for s in S:
        g,a=simbolo(s,120);W('m_'+s,np.dstack([np.clip(tinge(g*.93,'#ffd663' if s=='leao' else '#d9dedc'),0,255).astype('uint8'),(a*255).astype('uint8')]))
    meu=dict(forma='andorinha',cost='folha',cor='#2f6b3a',cor2='#3f8550',est='arabesco',fio='#ffd663');W('es_meu',eq(estandarte(**meu,cx=v,py=.3),760));W('es_podio',estandarte(**meu,cx=v,py=.19,h=1290))
    for k in ['reto','ponta','andorinha','redondo','tres']:W('ef_'+k,eq(estandarte(k,'lisa','#8fa3a0',h=560),150))
    for k in ['lisa','meia','faixa','barras','diagonal','arabesco']:W('ee_'+k,eq(estandarte('reto','lisa','#2f6b3a','#e0b04a' ,k,h=560),150))
    for k in ['lisa','ponto','corda','folha','faixa']:
        b=np.zeros((90,170,4));b[...,:3]=hx('#1e2f6b');b[...,3]=255
        if k!='lisa':sobre(b,costura(90,170,[(-20,45),(190,45)],k,'#ffd663',17))
        W('ec_'+k,b.astype('uint8'))
    B=lambda *a:a
    for j,a in enumerate([dict(forma='ponta',cost='corda',cor='#1f3f8f',cor2='#c9ced6',est='meia',fio='#e9eef2',cx=B('lobo','#e9eef2','#1f3f8f','#c9ced6'),py=.45),dict(forma='reto',cost='faixa',cor='#22202b',cor2='#8c1f24',est='diagonal',fio='#e0b04a',cx=B('dragao','#ff8a3c','#22202b','#8d8f98',None,'med1'),py=.3),dict(forma='redondo',cost='folha',cor='#7c1f26',cor2='#96323a',est='arabesco',fio='#ffd663',cx=B('grifo','#ffd663','#22202b','#e0b04a'),py=.45)]):W(f'ex_e{j}',eq(estandarte(**a),420))
    o=[]
    def M(nome,h,*a,**k):
        z=manto(*a,**k);W(nome,eq(z,h));o.append(eq(fund(z),900));return z
    M('ma_meu',900,'mago_c',C,v,'reto','corda',des='arabesco',modo='tom')
    M('ex_m0',560,'mago_c',dict(capa='#22202b',cabelo='#e6e6e6',chapeu='#22202b',botas='#2b2b33'),B('dragao','#ff8a3c','#22202b','#8d8f98',None,'med1'),'reto','faixa','#e8862e',des='chamas')
    M('ex_m1',560,'maga_c',dict(capa='#7c1f26',cabelo='#6b2f1a'),B('grifo','#ffd663','#22202b','#e0b04a'),'reto','faixa',des='arabesco')
    M('ex_m2',560,'mago_c',dict(capa='#1f4f33',cabelo='#8a5a2c',chapeu='#1f4f33',botas='#4a2f1c'),B('cervo','#ffd663','#22301f','#b9743f'),'ponta','corda',des='galhos')
    M3=M('ex_m3',560,'maga_c',dict(capa='#2b5f8c',cabelo='#23242e'),B('serpente','#e9eef2','#173a55','#c9ced6'),'reto','folha','#e9eef2',des='arabesco',modo='tom')
    for k in [None,'arabesco','galhos','chamas']:
        z=manto('mago_c',C,None,'reto','lisa',des=k);h,w=z.shape[:2];q=z[int(h*.44):int(h*.885),int(w*.07):int(w*.68)];a=q[...,3:]/255.;W('md_'+str(k),cv2.resize((q[...,:3]*a+np.array([42,34,6])*(1-a)).astype('uint8'),(200,int(200*q.shape[0]/q.shape[1])),interpolation=cv2.INTER_AREA))
    for k in ['reto','ponta','ondas']:
        z=manto('mago_c',dict(C,capa='#5d77b0'),None,k,'lisa');h,w=z.shape[:2];W('mf_'+k,cv2.resize(z[int(h*.66):,:int(w*.80)],(150,int(150*.34*h/(w*.8))),interpolation=cv2.INTER_AREA))
    cv2.imwrite('r1.png',np.hstack(o))
