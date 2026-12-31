# transforma uma pintura de efeito em filme de quadros nítidos: python3 filmes.py bola|cometa|fogo|orbe|agua|po|pedra
import sys,os,numpy as np
from PIL import Image
from scipy import ndimage as nd
A='../arte/';D='/home/user/duelo/arte/'
def negro(n,lo=.05,hi=.32,buraco=True,fecha=5,gama=1):
    c=np.asarray(Image.open(A+n+'.png').convert('RGB'),np.float32)/255;b=np.median(np.concatenate([c[:6].reshape(-1,3),c[-6:].reshape(-1,3)]),0).max();c=np.clip((c-b-.01)/(1-b),0,1)**gama;m=c.max(2)
    a=np.clip((m-max(lo,.10))/(hi-lo),0,1);a=a*a*(3-2*a)
    if buraco:
        k=nd.binary_fill_holes(nd.binary_closing(m>.22,iterations=fecha) if fecha else m>.22);k=nd.binary_erosion(k,iterations=3);a=np.maximum(a,nd.gaussian_filter(k.astype(np.float32),1.6))
    a=np.maximum(a,m*np.clip((m-max(.06,lo-.04))/.10,0,1));h,w=m.shape;y,x=np.mgrid[0:h,0:w];e=np.minimum(np.minimum(x,w-1-x)/(w*.04),np.minimum(y,h-1-y)/(h*.04)).clip(0,1);a=a*e
    return np.dstack([np.minimum(c*e[...,None],a[...,None]),a])  # cor já multiplicada pelo alfa
def negro_sem_borda(n):
    c=np.asarray(Image.open(A+n+'.png').convert('RGB'),np.float32)/255;m=c.max(2);a=np.clip((m-.09)/.24,0,1);a=a*a*(3-2*a)
    # miolo escuro continua cheio: preenche na vertical entre as bordas claras
    if n=='pv_raioa':
        # só entre as fitas grossas: fio fino não entra na conta, então não sobra quadrado de fundo
        g=nd.binary_opening(m>.20,iterations=2);u=np.pad(g,30);u=nd.binary_closing(u,nd.generate_binary_structure(2,1),iterations=9)[30:-30,30:-30];u=nd.binary_erosion(u,iterations=1);a=np.maximum(a,nd.gaussian_filter(u.astype(np.float32),1.5)*.92)
    return np.dstack([np.minimum(c,a[...,None]),a])
def pega(P,X,Y):return np.dstack([nd.map_coordinates(P[...,i],[Y,X],order=1,mode='constant') for i in range(4)])
def ruido(n,s,semente):
    r=np.random.RandomState(semente);o=np.zeros((n,n),np.float32)
    for q,w in((s,.55),(s/2,.3),(s/4,.15)):z=nd.gaussian_filter(r.rand(n,n).astype(np.float32),q,mode='wrap');o+=w*(z-z.mean())/z.std()
    return np.clip(.5+o*.30,0,1)
def folha(L,c,l,h,nome,q=88):
    o=Image.new('RGBA',(c*l,-(-len(L)//c)*h))
    for i,f in enumerate(L):
        a=np.clip(f[...,3:],0,1);k=np.where(a>.004,np.clip(f[...,:3]/np.maximum(a,.004),0,1),0);o.paste(Image.fromarray((np.dstack([k,a])*255+.5).astype(np.uint8),'RGBA'),(i%c*l,i//c*h))
    o.save(f'fv_{nome}.png');o.save(D+f'fv_{nome}.webp',quality=q,alpha_quality=92,method=5);print(nome,o.size,os.path.getsize(D+f'fv_{nome}.webp')//1024,'KB')
def grade(l):y,x=np.mgrid[0:l,0:l].astype(np.float32);return (x+.5)/l-.5,(y+.5)/l-.5
def centro(P,nucleo=False):
    a=P[...,3]>.5;y,x=np.where(a);p=lambda v:np.percentile(v,[1.5,98.5]);X=p(x);Y=p(y);return X.mean() if not nucleo else x.mean(),Y.mean() if not nucleo else y.mean(),max(X[1]-X[0],Y[1]-Y[0])*1.03
# esfera: a pintura inteira dá uma volta; as línguas tremem num ruído que também fecha a volta. nada de sobrepor duas cópias
def esfera(P,l,N,giro,folga=1.12,corta=.90,trem=.035):
    cx,cy,t=centro(P,True);x,y=grade(l);r=np.hypot(x,y)*2;L=[];Z=[ruido(l,l*.09,q)-.5 for q in(11,12,13,14)]
    for i in range(N):
        f=i/N*2*np.pi;an=giro*f;co,s=np.cos(f),np.sin(f);w=trem*np.clip(r*1.3-.3,0,1);X=x+(Z[0]*co+Z[1]*s)*w;Y=y+(Z[2]*co+Z[3]*s)*w;c,s=np.cos(an),np.sin(an)
        F=pega(P,cx+(c*X-s*Y)*t*folga,cy+(s*X+c*Y)*t*folga);k=np.clip((corta+(Z[0]*s+Z[1]*c)*.10-r)/.05,0,1);L.append(F*k[...,None])
    return L
# estouro: abre rápido, continua correndo para fora e se rasga em pedaços nítidos
def estouro(P,l,N,sem,gira=0,oco=.55,quente=None):
    cx,cy,t=centro(P);x,y=grade(l);r=np.hypot(x,y)*2;R=ruido(l,l*.055,sem);R2=ruido(l,l*.03,sem+9)-.5;R3=ruido(l,l*.03,sem+5)-.5;R4=ruido(l,l*.014,sem+3);L=[]
    for i in range(N):
        k=(i+.6)/N;e=1-(1-k)**3;s=.26+.64*e;w=.10*k;q=np.clip(r/s,0,2);f=1/s*(1+.16*k*(1-q));an=gira*k*(1.2-q*.6);c,z=np.cos(an),np.sin(an)
        X,Y=(c*x-z*y)*f+R2*w,(z*x+c*y)*f+R3*w;F=pega(P,cx+X*t*1.04,cy+Y*t*1.04)
        d=max(0,(k-.40)/.60);v=nd.gaussian_filter(F[...,:3].max(2),l*.006);lim=d*1.12-.10;campo=R*.42+R4*.20+v*.38+np.clip(q-.5,0,.6)*.25;m=np.clip((campo-lim)/.06+.5,0,1) if d>0 else 1
        if quente is not None and k<.34:
            h=(1-k/.34)*np.clip(1.15-q,0,1);F[...,:3]=np.minimum(F[...,:3]*(1+h[...,None]*1.6)+np.array(quente)*h[...,None]*F[...,3:]*.45,F[...,3:])
        L.append(F*(m[...,None] if d>0 else 1))
    return L
# bola: a pintura é enrolada numa esfera que rola, com luz de cima, então tem volume e não parece um prato
def globo(T,l,N,raio,luz,tomb=.45,cinta=1.):
    x,y=grade(l);x=x*2/raio;y=y*2/raio;r=np.hypot(x,y);z=np.sqrt(np.clip(1-r*r,0,1));h=T.shape[0];L=[];c0,s0=np.cos(tomb),np.sin(tomb)
    esp=lambda u:np.abs((u%2)-1)
    for i in range(N):
        X,Y=c0*x-s0*y,s0*x+c0*y;lon=np.arctan2(X,z)+i/N*2*np.pi;lat=np.arcsin(np.clip(Y,-1,1));u=esp(lon/np.pi*cinta);v=esp(lat/np.pi*1.5+.5)
        c=np.dstack([nd.map_coordinates(T[...,k],[v*(h-1),u*(h-1)],order=1,mode='reflect') for k in range(3)]);a=np.clip((1-r)*l*raio/2/1.4+.5,0,1);L.append(np.dstack([np.clip(luz(c,x,y,z,r),0,1)*a[...,None],a]))
    return L
def miolo(n,q=.52,gama=.8):
    c=np.asarray(Image.open(A+n+'.png').convert('RGB'),np.float32)/255;a=c.max(2)>.35;y,x=np.where(a);cy,cx=int(np.median(y)),int(np.median(x));m=int(c.shape[0]*q/2);return c[cy-m:cy+m,cx-m:cx+m]**gama
def fogoluz(c,x,y,z,r):
    k=np.clip(z,0,1)[...,None]**1.5;q=np.array([1.,.80,.34]);c=c*(1.05+.35*k)+q*k*.34;return c+np.array([1.,.52,.10])*(np.clip((r-.72)/.28,0,1)**2)[...,None]*.55
def agualuz(c,x,y,z,r):
    v=c@np.array([.60,.30,.10]);v=(np.clip((v-.06)/.94,0,1)**.85)[...,None]
    c=np.where(v<.86,np.array([.03,.24,.62])*(1-v/.86)+np.array([.16,.60,.95])*v/.86,np.array([.16,.60,.95])*(1-(v-.86)/.14)+np.array([.90,.98,1])*(v-.86)/.14*.8+(v-.86)/.14*np.array([.03,.12,.19]))
    s=np.clip(-.45*x-.62*y+.64*z,0,1)[...,None];c=c*(.62+.55*s);c=c+np.array([.45,.85,1.])*(np.clip((r-.78)/.2,0,1)**2*np.clip(.45+.6*y+.3*x,0,1))[...,None]*.7
    b=np.clip(1-np.hypot((x+.36)/.24,(y+.46)/.15),0,1);return c+np.clip(b*3,0,1)[...,None]*.9
def bolafogo(l,N):
    G=globo(miolo('pv_expl'),l,N,.74,fogoluz);R=esfera(negro('pv_bola'),l,N,-1,folga=1.10,corta=1.02,trem=.06);x,y=grade(l);r=np.hypot(x,y)*2;k=np.clip((r-.56)/.14,0,1)[...,None];return [g*(1-f[...,3:]*k)+f*k for g,f in zip(G,R)]
def bolaagua(l,N):return globo(miolo('pv_agua',.46,1),l,N,.94,agualuz)
# rabo da bola de fogo: a ponta da direita encosta na bola
def cometa(l,h,N):
    C=negro('fx_bola',buraco=False);H,W=C.shape[:2];y,x=np.mgrid[0:h,0:l].astype(np.float32);u=(x+.5)/l;v=(y+.5)/h-.5;L=[]
    for i in range(N):
        def rabo(f):
            d=(f-.5)*.08;o=np.sin(u*17+i/N*6.283)*.03*np.clip(.9-u,0,1);px=(u*.74+d)*W;py=(.47+(v+o)*.36+(.40-u*.74)*.12)*H;return pega(C,px,py)
        f=i/N;w=abs(2*f-1);L.append((rabo(f)*(1-w)+rabo((f+.5)%1)*w)*np.clip(u/.06,0,1)[...,None])
    return L
for n in sys.argv[1:]:
    if n=='bola':folha(bolafogo(240,12),4,240,240,'bola')
    if n=='cometa':folha(cometa(320,180,8),4,320,180,'cometa')
    if n=='fogo':folha(estouro(negro('pv_expl'),360,12,3,quente=(1,.80,.30)),4,360,360,'fogo',84)
    if n=='orbe':folha(bolaagua(260,12),4,260,260,'orbe')
    if n=='agua':
        # menos ponta e mais massa: apara as agulhas num contorno irregular
        P=negro('pv_agua',lo=.24,hi=.50,fecha=0,gama=.85);cx,cy,tt=centro(P);h,w=P.shape[:2];y,x=np.mgrid[0:h,0:w];r=np.hypot(x-cx,y-cy)/tt*2;R=ruido(h,h*.05,31);P=P*np.clip((.66+(R-.5)*.55-r)/.05,0,1)[...,None]
        folha(estouro(P,360,12,7),4,360,360,'agua',84)
    if n in('po','pedra'):
        sys.path.insert(0,A);import onnxruntime as rt
        S=rt.InferenceSession(A+'biref.onnx',providers=['CPUExecutionProvider'])
        def recorta(f):
            im=Image.open(A+f+'.png').convert('RGB');z=((np.asarray(im.resize((1024,1024),Image.LANCZOS),np.float32)/255-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32);y=S.run(None,{S.get_inputs()[0].name:z})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
            a=np.asarray(Image.fromarray((y*255).astype(np.uint8)).resize(im.size,Image.LANCZOS),np.float32)/255;c=np.asarray(im,np.float32)/255;bg=np.median(np.concatenate([c[:8].reshape(-1,3),c[:,:8].reshape(-1,3)]),0);return np.dstack([np.clip(np.minimum(c-bg*(1-a[...,None]),a[...,None]),0,1),a])
        if n=='po':folha(estouro(recorta('pv_terra'),360,12,4),4,360,360,'po',84)
        else:
            L=[]
            for f in('pv_ped1','pv_ped2','pv_ped3'):
                P=recorta(f);cx,cy,t=centro(P);x,y=grade(240);
                if f=='pv_ped2':w=.17;x=x*(1.12+.1*y)+(ruido(240,20,2)-.5)*w;y=y*1.22+(ruido(240,20,6)-.5)*w
                L.append(pega(P,cx+x*t*1.22,cy+y*t*1.22))
            folha(L,3,240,240,'pedra')

    if n in('luz','sombra'):folha(estouro(negro('pv_'+n,lo=.10,hi=.34,fecha=3,buraco=n!='luz'),360,12,21 if n=='luz' else 22,gira=.5 if n=='sombra' else .15,quente=(1,.92,.62) if n=='luz' else (.75,.30,1)),4,360,360,n,84)
    if n in('raioc','raioa'):
        # faixa que se repete sem emenda: recorta a altura do raio e funde o fim com o começo
        P=negro('pv_'+n,lo=.08,hi=.30,fecha=3);m=P[...,3].copy();h,w=m.shape;P0=negro_sem_borda('pv_'+n);l=P0[...,3].mean(1);y=np.where(l>.12*l.max())[0];y0,y1=max(y[0]-4,0),min(y[-1]+4,h);F=P0[y0:y1];F=F[:,int(w*.24):] if n=='raioc' else F;w=F.shape[1];f=w//5;t=np.linspace(0,1,f)[None,:,None];t=t*t*(3-2*t);G=F[:,:w-f].copy();G[:,:f]=F[:,w-f:]*(1-t)+F[:,:f]*t
        L=512;H=round(G.shape[0]*L/G.shape[1]);X,Y=np.meshgrid((np.arange(L)+.5)*G.shape[1]/L-.5,(np.arange(H)+.5)*G.shape[0]/H-.5);q=np.dstack([nd.map_coordinates(G[...,i],[Y,X],order=1,mode='grid-wrap') for i in range(4)]);b=np.minimum(np.arange(H),np.arange(H)[::-1])/(H*.06);q=q*np.clip(b,0,1)[:,None,None];folha([q],1,L,H,n,90)
