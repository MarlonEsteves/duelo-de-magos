# ponta da cauda: a mesma pintura aprovada, esticada com suavidade no final e afinando até a ponta
import numpy as np,cv2
from scipy.interpolate import CubicSpline
K=2.56/.62
OC=np.array([(70,160),(120,178),(180,174),(232,150),(278,108),(307,81),(334,66)],float)/.62;OW=np.array([62,42,31,27.5,21,12,1.])/.62
NC=np.array([(70,160),(120,178),(180,174),(234,148.5),(286,109),(333,79),(384,62)],float)/.62;NW=np.array([62,42,31,25.5,17.5,9.5,1.2])/.62
def curva(P,W,n=900):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];s=np.linspace(0,d[-1],n);return s,CubicSpline(d,P)(s),np.maximum(CubicSpline(d,W)(s),.6),d
def afina(a):
    g=cv2.resize(a[330:530,468:768],(768,512),interpolation=cv2.INTER_LANCZOS4);so,co,wo,do=curva(OC,OW);sn,cn,wn,dn=curva(NC,NW);s0=do[2]
    yy,xx=np.mgrid[0:512,0:768].astype(np.float32);P=np.stack([xx,yy],-1).reshape(-1,2);i=np.zeros(len(P),int)
    for k in range(0,len(P),40000):i[k:k+40000]=((P[k:k+40000,None]-cn[None,::3])**2).sum(2).argmin(1)*3
    T=np.gradient(cn,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.stack([-T[:,1],T[:,0]],1);v=P-cn[i];al=(v*T[i]).sum(1);d=(v*N[i]).sum(1)
    To=np.gradient(co,axis=0);To/=np.linalg.norm(To,axis=1)[:,None];No=np.stack([-To[:,1],To[:,0]],1)
    l=sn[i]+np.clip(al,-3,40);Ln,Lo=sn[-1]-s0,so[-1]-s0;q=np.clip(l-s0,0,None);lo=s0+q-(Ln-Lo)*(np.minimum(q,Ln)/Ln)**2
    f=lambda A:np.stack([np.interp(lo,so,A[:,j]) for j in range(A.shape[1])],1);wO,wN=np.interp(lo,so,wo),np.interp(l,sn,wn);e=np.maximum(np.abs(d)-wN,0);dd=np.sign(d)*(np.minimum(np.abs(d),wN)*wO/wN+e)
    Q=f(co)+f(No)*dd[:,None];passou=np.clip(l-sn[-1],0,None);Q+=passou[:,None]*np.array([1.5,-.5])
    Q=Q.reshape(512,768,2).astype(np.float32);r=cv2.remap(g,Q[...,0],Q[...,1],cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    t=np.clip((l-s0)/20,0,1).reshape(512,768);w=(np.abs(d)<np.maximum(wN,wO)+26).reshape(512,768).astype(np.float32);w=cv2.GaussianBlur(w,(0,0),5)*t;bg=np.median(g[200:,420:].reshape(-1,3),0)
    zona=cv2.GaussianBlur(((xx>165/.62)&(yy>32/.62)&(yy<440)&((yy<250)|(xx>260))).astype(np.float32),(0,0),4)
    dist=(np.abs(d)>wN+24).reshape(512,768)&(l>s0+30).reshape(512,768);r=np.where(dist[...,None]&((yy>60/.62)|(xx<300))[...,None],g*0+bg,r.astype(float)) if 0 else r.astype(float)
    m=(w*zona)[...,None];o=g*(1-m)+r*m
    # some com a ponta antiga que sobrou fora da nova
    fora=((np.abs(d)>wN+1.5)&(l>so[-1]*.80)).reshape(512,768)&(yy>46/.62);m2=cv2.GaussianBlur(fora.astype(np.float32),(0,0),1.)[...,None];o=o*(1-m2)+bg*m2
    b=a.copy();z=cv2.resize(o.clip(0,255).astype('uint8'),(300,200),interpolation=cv2.INTER_AREA);dif=cv2.resize((m+m2).clip(0,1)[...,0] if (m+m2).ndim>2 else m,(300,200),interpolation=cv2.INTER_AREA)[...,None];p=b[330:530,468:768].astype(float);b[330:530,468:768]=(p*(1-dif)+z*dif).round().astype('uint8');return b
