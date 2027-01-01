# transforma um brasão (rgba) em bordado: fios seguindo o desenho, borda em ponto cheio, pontas de fio irregulares
import cv2,numpy as np
def _lic(d,n,L=26,gr=2.0,seed=3):  # fios: ruído esticado ao longo da direção d
    r=np.random.RandomState(seed).rand(n,n).astype('float32');r=cv2.GaussianBlur(r,(0,0),gr);r=(r-r.mean())/r.std();Y,X=np.mgrid[:n,:n].astype('float32');s=r.copy();c,t=np.cos(d).astype('float32'),np.sin(d).astype('float32')
    for z in(1,-1):
        px,py=X.copy(),Y.copy()
        for _ in range(L):
            vx=cv2.remap(c,px,py,1);vy=cv2.remap(t,px,py,1);px+=z*vx*1.3;py+=z*vy*1.3;s+=cv2.remap(r,px,py,1,borderMode=cv2.BORDER_REFLECT)
    s=(s-s.mean())/s.std();return np.clip(.5+s*.28,0,1)
_ca={}
def borda_fio(im,n=640,anel=None):  # im = desenho pronto, ou a receita do brasão (símbolo, cores...) para bordar direto
    spec=None
    if isinstance(im,(tuple,list)):
        spec=tuple(im);c=(spec,n)
        if c in _ca:return _ca[c]
        from brasao import brasao
        im=brasao(*spec[:6],n=n)
    anel=anel or (.085 if spec else .125)
    im=cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA if im.shape[0]>n else 2).astype('float32');al=im[...,3]/255;fo=(al>.5).astype('uint8');fo=cv2.morphologyEx(fo,cv2.MORPH_OPEN,np.ones((9,9)));Y,X=np.mgrid[:n,:n].astype('float32')
    c=max(cv2.findContours(fo,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0].astype('float32')
    for _ in range(3):c=np.c_[[cv2.GaussianBlur(np.r_[c[-40:,k],c[:,k],c[:40,k]].reshape(1,-1),(0,0),5)[0][40:-40] for k in(0,1)]].T
    fo[:]=0;cv2.fillPoly(fo,[np.round(c*8).astype('int32')],1,8,3);ds=cv2.distanceTransform(fo,2,5);R=anel*n
    # posição de cada ponto ao longo da borda
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];q=max(1,len(c)//720);C,Sx=c[::q],s[::q];yy,xx=np.where((ds>0)&(ds<R*1.25));o=np.empty(len(yy));
    for a in range(0,len(yy),20000):o[a:a+20000]=Sx[((xx[a:a+20000,None]-C[:,0])**2+(yy[a:a+20000,None]-C[:,1])**2).argmin(1)]
    # refina ao longo da tangente
    S=np.zeros((n,n),'float32');S[yy,xx]=o;k=np.searchsorted(Sx,o).clip(1,len(C)-2);tx,ty=C[k+1,0]-C[k-1,0],C[k+1,1]-C[k-1,1];nn=np.hypot(tx,ty);S[yy,xx]+=((xx-C[k,0])*tx+(yy-C[k,1])*ty)/nn
    m=(ds>R*.25)&(ds<R*.95)&(al>.9);cor=np.median(im[...,:3][m],axis=0);mx=cor.max();cor=cor*min(1.9,175/max(mx,1))
    if spec and len(spec)>3:
        from brasao import hx as _h
        cor=_h(spec[3]).astype('float32')*.92
    T=7.0;f=S/T;fi=np.floor(f);u=np.abs(f-fi-.5)*2;h=np.modf(np.abs(np.sin(fi*127.1)*43758.5))[0];fioB=(1-.5*u**3)*(.9+.2*h);p=np.clip(ds/R,0,1);rel=.62+.55*np.clip(np.sin(np.pi*p),0,1)**.7
    an=cor[None,None]*(fioB*rel)[...,None]+ (np.clip(np.sin(np.pi*p)-.72,0,1)*1.1*(1-u))[...,None]*70
    if spec is not None:
        from brasao import simbolo,hx
        k,cs,cf=spec[0],hx(spec[1]),hx(spec[2]);cf2=spec[4] if len(spec)>4 else None;quad=spec[6] if len(spec)>6 else 0
        x0,y0,bw,bh=cv2.boundingRect(fo);cx,cy=x0+bw/2,y0+bh/2-(n*.012 if bh>bw*1.08 else 0);z=int(min(bw,bh)*(.72 if bh<=bw*1.08 else .74));g_,a_=simbolo(k,z);g=np.zeros((n,n),'float32');a0=np.zeros((n,n),'float32');q0,q1=int(cy-z/2),int(cx-z/2);g[q0:q0+z,q1:q1+z]=g_*(a_>.02);a0[q0:q0+z,q1:q1+z]=a_
        fundo=np.zeros((n,n,3),'float32')+cf.astype('float32')
        if cf2:m2=((X>cx)^(Y>cy)) if quad else X>cx;fundo[m2]=hx(cf2)
    else:
        g=im[...,:3].max(2)/255;a0=None;fundo=None
    g2=cv2.GaussianBlur(g,(0,0),2.6);gx,gy=cv2.Sobel(g2,5,1,0),cv2.Sobel(g2,5,0,1);J=[cv2.GaussianBlur(z,(0,0),8) for z in(gx*gx,gy*gy,gx*gy)];ang=.5*np.arctan2(2*J[2],J[0]-J[1])+np.pi/2;w=np.clip((np.sqrt(J[0]+J[1])-.01)/.08,0,1)
    vx,vy=[cv2.GaussianBlur((w*f(2*ang)+(1-w)*b).astype('float32'),(0,0),5) for f,b in((np.cos,-.5),(np.sin,.87))];d=.5*np.arctan2(vy,vx);fio=_lic(d,n,20,1.5);fio=np.clip((fio-.5)*1.5+.5,0,1)
    # fundo em ponto de tapeçaria: fileiras de pontos curtos, desencontrados
    Hh,Lp=6.4,30.;ln=np.floor(Y/Hh);xx2=X+np.mod(ln,4)*Lp*.37;pt=np.floor(xx2/Lp);rd=np.modf(np.abs(np.sin(ln*12.9898+pt*78.233)*43758.5))[0];fy=np.abs(Y/Hh-ln-.5)*2;fx=np.abs(xx2/Lp-pt-.5)*2;tap=(1.05-.42*fy**2.5)*(1-.35*np.clip((fx-.86)/.14,0,1))*(.90+.18*rd)
    def tons(L,N=4):  # poucas cores de linha, com passagem curta entre elas
        q=L*N;f=np.floor(q);r=q-f;return (f+np.clip((r-.5)*3.5+.5,0,1))/N
    if spec is not None:
        v=g[a0>.9];lo,hi=np.percentile(v,[4,96]);L=np.clip((cv2.GaussianBlur(g,(0,0),1.3)-lo)/(hi-lo),0,1);tn=tons(np.clip(L+(fio-.5)*.22,0,1));S_=cs[None,None]*(.46+.52*tn)[...,None]*(.66+.50*fio)[...,None]
        bord=np.clip(cv2.distanceTransform((a0>.5).astype('uint8'),2,5)/4.5,0,1);S_*=(.55+.45*bord)[...,None];som=cv2.GaussianBlur(np.roll(a0,(4,3),(0,1)),(0,0),3.5)[...,None]*.55;con=np.clip(cv2.GaussianBlur(cv2.dilate(a0,np.ones((7,7))),(0,0),1),0,1)[...,None]
        mi=fundo*tap[...,None]*(1-som);mi=mi*(1-con*.55);A=np.clip(a0,0,1)[...,None];mi=mi*(1-A)+S_*A
    else:
        cl=cv2.GaussianBlur(cv2.bilateralFilter(im[...,:3],9,40,7),(0,0),1.8);L=cl.max(2)/255;tn=tons(np.clip(L+(fio-.5)*.18,0,1),5);mi=cl/np.maximum(L,.04)[...,None]*(.10+.70*tn)[...,None]*(.68+.46*fio)[...,None]
    den=np.clip((ds-R)/2+.5,0,1)[...,None];o=an*(1-den)+mi*den
    sul=np.exp(-((ds-R)/3.2)**2)*.6;o*=1-sul[...,None]
    jag=h*3.2+np.sin(S*.9)*.6;a=np.clip(ds-1.0-jag,0,1.6)/1.6
    r=np.dstack([np.clip(o,0,255),a*255]).astype('uint8')
    if spec:_ca[(spec,n)]=r
    return r
def no_pano(o,B,x,y,N,luz,alt=1.):  # assenta o bordado: relevo de sombra em volta, dobra do pano por cima. o = rgb float, luz = 1 no tom médio
    H,W=o.shape[:2];b=cv2.resize(B,(N,N),interpolation=cv2.INTER_AREA).astype(float);L=np.zeros((H,W,4),'float32');x,y=int(x-N/2),int(y-N/2);L[y:y+N,x:x+N]=b
    a=L[...,3]/255;s=cv2.GaussianBlur(np.roll(a,(int(max(1,N*.012)),int(max(1,N*.006))),(0,1)),(0,0),max(1,N*.010))[...,None]*.42;r=cv2.GaussianBlur(a,(0,0),max(1,N*.02))[...,None]*.12
    o[...,:3]=o[...,:3]*(1-s)*(1-r);a=a[...,None];o[...,:3]=o[...,:3]*(1-a)+np.clip(L[...,:3]*luz[...,None],0,255)*a;return L[...,3]>2
