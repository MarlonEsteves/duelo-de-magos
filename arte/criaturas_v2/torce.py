import cv2,numpy as np
# pescoço torcido: mede eixo, bordas e faixa da barriga; refaz a pele dando a volta até a nuca
CL=dict(d3=[(540,244),(572,212),(592,175),(601,148)],d2=[(612,345),(655,352),(692,318),(715,270),(742,222)],d1=[(640,438),(700,440),(752,418),(778,385),(800,352)])
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def bil(I,x,y):Q=I.copy();Q[...,:3]*=Q[...,3:]/255;R=cv2.remap(Q,x.astype('f4'),y.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).clip(0,255);R[...,:3]=(R[...,:3]/np.maximum(R[...,3:]/255,1e-3)).clip(0,255);return R
def torce(N,n,ponta=16):
    H,W=N.shape[:2];P=np.array(CL[n],'f4')
    def curva(P,k=160):
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];t=np.linspace(0,d[-1],k);return np.stack([np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1])],1)
    liso=lambda v,s:cv2.GaussianBlur(np.pad(np.asarray(v,'f4').reshape(len(v),-1),((40,40),(0,0)),'reflect',reflect_type='odd'),(1,0) if 0 else (1,2*int(3*s)+1),s,borderType=cv2.BORDER_REPLICATE)[40:-40]
    C=liso(curva(P),9);al=N[...,3];R=np.arange(-60,61)*.75
    for _ in range(4):
        T=np.gradient(C,axis=0);T/=np.hypot(*T.T)[:,None];Nn=np.stack([-T[:,1],T[:,0]],1)  # normal: lado da barriga
        L=[]
        for c,m in zip(C,Nn):
            a=cv2.remap(al,(c[0]+R*m[0]).astype('f4')[None],(c[1]+R*m[1]).astype('f4')[None],cv2.INTER_LINEAR)[0]>128;i=60;e=i;
            while e>0 and a[e-1]:e-=1
            d=i
            while d<120 and a[d+1]:d+=1
            L.append((R[e],R[d]))
        L=np.array(L);C=liso(C+Nn*L.mean(1)[:,None]*.8,8)
    T=np.gradient(C,axis=0);T/=np.hypot(*T.T)[:,None];Nn=np.stack([-T[:,1],T[:,0]],1);ed=liso(np.stack([cv2.medianBlur(L[:,i:i+1].astype('f4').copy(),5).reshape(-1) for i in(0,1)],1),4);b=[]
    for c,m,(e,d) in zip(C,Nn,ed):  # onde começa a barriga
        q=np.linspace(0,1,80);v=cv2.remap(N[...,:3],(c[0]+(e+(d-e)*q)*m[0]).astype('f4')[None],(c[1]+(e+(d-e)*q)*m[1]).astype('f4')[None],cv2.INTER_LINEAR)[0];o=(v[:,0]>v[:,1]*1.12)&(v.sum(1)>120);w=np.where(o[24:])[0];b.append((w[0]+24)/79 if len(w)>4 else np.nan)
    b=np.array(b);k=np.arange(len(b));ok=~np.isnan(b);b=np.interp(k,k[ok],b[ok]);b=liso(cv2.medianBlur(b.astype('f4')[:,None].copy(),5).reshape(-1),6)[:,0]-.03
    # coordenadas de cada ponto: u ao longo, s atravessado; depois da ponta segue reto e fecha redondo
    n_=len(C);st=np.hypot(*(C[-1]-C[-2]));ex=int(ponta/st);tf=T[-8:].mean(0);tf/=np.hypot(*tf);Ce=np.r_[C,C[-1]+tf*(np.arange(1,ex+41)*st)[:,None]];yy,xx=np.mgrid[:H,:W].astype('f4');x0,y0=np.maximum(Ce.min(0)-50,0).astype(int);x1,y1=(Ce.max(0)+50).astype(int);px=np.stack([xx[y0:y1,x0:x1],yy[y0:y1,x0:x1]],-1).reshape(-1,2)
    D=((px[:,None]-Ce[None])**2).sum(2);i=D.argmin(1);Te=np.r_[T,np.repeat(tf[None],ex+40,0)];Ne=np.stack([-Te[:,1],Te[:,0]],1);r=px-Ce[i];du=(r*Te[i]).sum(1)/st;dn=(r*Ne[i]).sum(1);u=i+du;ui=np.minimum(u,n_-1);I_=lambda v:np.interp(ui,k,v)
    e,d=I_(ed[:,0]),I_(ed[:,1]);s=(dn-e)/(d-e);ur=np.where(u>n_-1,np.maximum(2*(n_-1)-u,0),np.clip(u,0,n_-1));br=np.interp(ur,k,b);t=u/(n_-1);b2=br+(1.0-br)*ss(.30,.86,t);sb=.36*ss(.55,1.0,t)
    so=np.where(s<b2,s*br/b2,br+(s-b2)/np.maximum(1-b2,.02)*(1-br));g=s*br/b2
    lado=s<sb;so=np.where(lado,1-(s/np.maximum(sb,1e-3))*(1-br)*.97,g*1. if 0 else so)
    if len({len(k),len(ed),len(C),len(Nn)})>1:print(len(k),ed.shape,C.shape,Nn.shape,T.shape)
    er,dr=np.interp(ur,k,ed[:,0]),np.interp(ur,k,ed[:,1]);z=er+(dr-er)*np.clip(so,.02,.985);cx,cy=np.interp(ur,k,C[:,0]),np.interp(ur,k,C[:,1]);nx,ny=np.interp(ur,k,Nn[:,0]),np.interp(ur,k,Nn[:,1]);V=bil(N,(cx+z*nx).reshape(y1-y0,-1),(cy+z*ny).reshape(y1-y0,-1)).reshape(-1,4)
    hw=(d-e)/2;cm=(d+e)/2;over=np.maximum(u-(n_-1+ex*.5),0)*st;dist=hw-np.hypot(dn-cm,over);linha=np.clip((2.1-dist)/1.2,0,1)[:,None]*ss(.3,.5,t)[:,None];V[:,:3]=V[:,:3]*(1-linha)+np.array([14,22,12.])*linha
    jb=np.clip(1-np.abs(s-sb)*(d-e)/1.1,0,1)*(sb>.04);V[:,:3]=V[:,:3]*(1-jb[:,None]*.8)+np.array([18,26,14.])*jb[:,None]*.8
    V[:,3]=255*np.clip(dist+.5,0,1);w=ss(.20,.30,t)[:,None];O=N[y0:y1,x0:x1].reshape(-1,4);out=N.copy();F=O.copy();F[:,:3]=O[:,:3]*(1-w)+V[:,:3]*w;F[:,3]=O[:,3]*(1-w[:,0])+V[:,3]*w[:,0]
    # espinhos do dorso continuam onde a barriga ainda não chegou
    sp=(w[:,0]>0)&(t<.72)&(O[:,3]>V[:,3]);F[sp]=O[sp];out[y0:y1,x0:x1]=F.reshape(y1-y0,-1,4);return out,tuple(C[-1]+tf*ponta*.5)
