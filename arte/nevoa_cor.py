import numpy as np,cv2
_c={}
def _fbm(W,sem,ks,am,bil=False):
    k=(W,sem)
    if k not in _c:
        r=np.random.default_rng(sem);o=np.zeros((W*2,W*2),np.float32)
        for q,a in zip(ks,am):
            n=cv2.resize(r.random((q,q)).astype(np.float32),(W*2,W*2),interpolation=cv2.INTER_CUBIC);o+=a*(1-np.abs(n*2-1) if bil else n)
        _c[k]=(o-o.mean())/o.std()
    return _c[k]
def _j(T,W,x,y):
    x=int(abs((x%(2*W))-W));y=int(abs((y%(2*W))-W));return T[y:y+W,x:x+W]
def pinta(d,W=1080,t=0):
    """densidade -> nevoa densa: tufos, bordas esfiapadas e volume macio (BGRA premultiplicado)"""
    b=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
    F1=_fbm(W,1,(18,40,90,190),(.5,.28,.15,.08));F2=_fbm(W,2,(18,40,90,190),(.5,.28,.15,.08));G=_fbm(W,3,(34,74,150,320),(.5,.3,.18,.1),True)
    d=np.clip(cv2.resize(d.astype(np.float32),(W,W),interpolation=cv2.INTER_CUBIC),0,None);d=b(d,3)
    yy,xx=np.mgrid[0:W,0:W].astype(np.float32);ox,oy=t*22,t*-38
    a=_j(F1,W,ox+300,oy+500);c=_j(F2,W,ox+300,oy+500)
    d1=cv2.remap(d,xx+a*17,yy+c*17,cv2.INTER_LINEAR);d2=cv2.remap(d,xx-c*34,yy+a*34,cv2.INTER_LINEAR);d=.62*d1+.38*b(d2,4)
    g=_j(G,W,t*30+200+0*ox,t*-52+700);l=np.log1p(d*2.0);borda=np.clip(1-l*1.9,0,1)
    l=np.clip(l*(1+.30*g)-borda*np.clip(.085-.07*g,0,.3),0,None)
    alt=b(l,7)*.9+b(l,22)*1.5+l*.0+.040*b(g,1.9)*np.clip(l*3,0,1)
    nx=cv2.Sobel(alt,cv2.CV_32F,1,0,scale=.125)*17;ny=cv2.Sobel(alt,cv2.CV_32F,0,1,scale=.125)*17;n=np.sqrt(nx*nx+ny*ny+1)
    s=np.clip((nx*.6+ny*.66+.5)/n,0,1);som=np.clip(b(l,34)*.75,0,1)
    al=np.clip(1-np.exp(-l*2.35),0,.95)
    A,B,C=[np.array(q[::-1],np.float32) for q in((.085,.06,.12),(.25,.185,.335),(.52,.43,.63))]
    k=np.clip(s*1.2-.22*som,0,1)[...,None];r=(np.clip((s-.6)*1.5,0,1)*(1-.65*som))[...,None];o=A*(1-k)+B*k;o=o*(1-r)+C*r
    fina=np.clip(1-al*1.3,0,1)[...,None];o=o*(1-.5*fina)+np.array((.45,.33,.38),np.float32)*.5*fina
    return np.dstack([o*al[...,None],al]).astype(np.float32)
