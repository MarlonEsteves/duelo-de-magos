# monta brasões: medalha vazia + símbolo, cada um com a sua cor; e a versão bordada no manto
import cv2,numpy as np
D='/tmp/claude-0/s/806285010649/scratchpad/arte/br/'
hx=lambda c:np.array([int(c[i:i+2],16) for i in(5,3,1)],float)
def tinge(g,c):  # relevo em cinza -> metal/esmalte da cor c, com brilho e sombra
    g=np.clip(g,0,1)[...,None];c=hx(c);return np.where(g<.62,c*(g/.62),c+(255-c)*((g-.62)/.38)*.75)
def redondo(f,n=512):  # recorta a medalha e devolve rgba quadrado
    i=cv2.imread(D+f+'.png');g=i.max(2)
    b=np.median(np.vstack([i[:12].reshape(-1,3),i[-12:].reshape(-1,3)]),0);d=np.abs(i.astype(float)-b).max(2)
    m=(cv2.GaussianBlur(d,(0,0),2)>16).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25)))
    c=max(cv2.findContours(m,0,1)[0],key=cv2.contourArea);return i,c
_m={}
def medalha(f,n=512):  # (rgb, alfa, miolo)
    if (f,n) in _m:return _m[f,n]
    i=cv2.imread(D+'s_'+f+'.png');g=i.max(2);b=(cv2.GaussianBlur(g,(0,0),1)>26).astype('uint8')
    c=max(cv2.findContours(b,0,2)[0],key=cv2.contourArea);al=np.zeros(g.shape,'uint8');cv2.drawContours(al,[c],-1,255,-1,16)
    h,w=g.shape;M=np.zeros((h+2,w+2),'uint8');q=cv2.GaussianBlur(i,(0,0),1);cv2.floodFill(q,M,(w//2,h//2),0,(4,)*3,(4,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
    d=cv2.morphologyEx(M[1:-1,1:-1],cv2.MORPH_CLOSE,np.ones((9,9)));c2=max(cv2.findContours(d,0,2)[0],key=cv2.contourArea);d[:]=0;cv2.drawContours(d,[cv2.convexHull(c2)],-1,255,-1,16)
    if f=='med0':
        p=cv2.convexHull(c2)[:,0].astype(float);o_=p.mean(0);r_=np.median(np.hypot(*(p-((p.max(0)+p.min(0))/2)).T));q_=(p.max(0)+p.min(0))/2;d[:]=0;cv2.circle(d,tuple(int(z*16) for z in q_),int(r_*16)+24,255,-1,16,4)
    else:d=cv2.dilate(d,np.ones((5,5)))
    x,y,W,H=cv2.boundingRect(c);e=(n-4)/max(W,H);T=np.float32([[e,0,n/2-(x+W/2)*e],[0,e,n/2-(y+H/2)*e]]);R=lambda z:cv2.warpAffine(z,T,(n,n),flags=cv2.INTER_AREA if e<1 else 2)
    _m[f,n]=(R(i).mean(2)/255.,R(al)/255.,R(d)/255.);return _m[f,n]
def simbolo(k,n=512):
    i=cv2.imread(D+'s_'+k+'.png').astype(float);g=i.mean(2)/255;b=np.percentile(np.r_[g[:10].ravel(),g[-10:].ravel()],90)
    f=(g>b+.07).astype('uint8');f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((5,5)))
    q,l,s,_=cv2.connectedComponentsWithStats(f);f=np.isin(l,[j for j in range(1,q) if s[j,4]>250]).astype('uint8')
    a=cv2.GaussianBlur(f.astype(float),(0,0),1.1);x,y,w,h=cv2.boundingRect(f);e=.92*n/max(w,h)
    M=np.float32([[e,0,n/2-(x+w/2)*e],[0,e,n/2-(y+h/2)*e]]);W=lambda z:cv2.warpAffine(z,M,(n,n),flags=cv2.INTER_AREA if e<1 else 2)
    g=W(g);a=np.clip(W(a),0,1);v=g[a>.9];lo,hi=np.percentile(v,[3,98]);return np.clip((g-lo)/(hi-lo),0,1)*.86+.1,a
def brasao(k,cs='#ffd663',cf='#2f6b3a',cr='#c98a4b',cf2=None,fo='med0',n=512,div=0):
    g,al,d=medalha(fo,n);den=d[...,None];Y,X=np.mgrid[:n,:n];x,y,w,h=cv2.boundingRect((d>.5).astype('uint8'));cx,cy=x+w/2,y+h/2
    gl=.60+.10*np.clip(1-np.hypot(X-x-w*.3,Y-y-h*.22)/(w*.8),0,1)-.13*np.clip((Y-cy)/h,0,1)
    b=cv2.GaussianBlur(1-d,(0,0),n*.016)*d;gl=gl*(1-.75*b);cam=tinge(gl,cf)
    if cf2:cam=np.where(((X<cx) if div==0 else ((X<cx)==(Y<cy)))[...,None],cam,tinge(gl,cf2))
    o=tinge(np.clip((g-.1)*.95,0,1),cr)*(1-den)+cam*den
    z=int(min(w,h)*(.80 if fo=='med0' else .84));gs,a=simbolo(k,z);px,py=int(cx-z/2),int((cy if fo=='med0' else y+h*.45)-z/2);A=np.zeros((n,n));G=A.copy();A[py:py+z,px:px+z]=a;G[py:py+z,px:px+z]=gs
    u=n/512;s=cv2.GaussianBlur(np.roll(A,(int(7*u),int(5*u)),(0,1)),(0,0),6*u)[...,None]*.55*den;o=o*(1-s);A=A[...,None];o=o*(1-A)+tinge(G*.93,cs)*A
    return np.dstack([np.clip(o,0,255).astype('uint8'),(al*255).astype('uint8')])
