# junta bola, cometa e estouro de cada elemento numa folha só: arte/fw_fogo.webp e arte/fw_agua.webp
import numpy as np,cv2,math
from PIL import Image
import filme4 as M
M.prepara();OUT='/home/user/duelo/arte/'
CW,CH,EW,BW=512,192,340,256
rn=np.random.default_rng(4)
def tira(kx,ky,P=480):   # ruido que se repete a cada P, para o filme rodar sem emenda
    g=rn.random((ky,kx)).astype(np.float32);g=np.hstack([g]*5);a=cv2.resize(g,(P*5,420),interpolation=cv2.INTER_CUBIC);return a[:,P:P*2]*2-1
A,B,C=tira(6,7),tira(14,16),tira(8,12);cols=np.arange(1060)
f=lambda R,d:np.take(R,(cols+int(d))%480,axis=1)
yy,xx=M.yy_,M.xx_;u=np.clip((900-xx)/900,0,1)
def cometa(n,i):
    v=i*40;ox=f(A,v)*60*u+f(B,v*2)*22*u;oy=f(C,v)*(5+30*u)+f(B,v*2)*(2+9*u)
    if n=='az':ox*=.7;oy*=.55
    q=cv2.remap(M.CM[n],xx+ox,yy+oy,cv2.INTER_LINEAR,borderValue=0);som=np.clip((1.10-u*1.14+.22*f(B,v)*np.clip(u*2,0,1))*4,0,1);q=q*som[...,None]
    q=q*np.clip((1058-xx)/20,0,1)[...,None]
    k=CW/1060;o=cv2.resize(q,(CW,int(420*k)),interpolation=cv2.INTER_AREA);y=(o.shape[0]-CH)//2;o=o[y:y+CH];b=np.clip(np.minimum(np.arange(CH),np.arange(CH)[::-1])/6,0,1)[:,None,None];return o*b
def estouro(n,i,N=12):
    S=EW;W0=M.W;c=np.zeros((W0,W0,4),np.float32);t=(i+.35)/N*.78
    M.boom(c,'fv_fogo' if n=='fg' else 'fv_agua',t,0,384,384,300/340*560 if n=='fg' else 480,.78);M.explode(c,n,t,0,384,384,640,0,.62);return cv2.resize(c[135:945,135:945],(S,S),interpolation=cv2.INTER_AREA)
# a pilha do filme usa fundo opaco: aqui guarda a transparencia
def over(c,a,x,y,al=1):
    h,w=a.shape[:2];x=int(round(x));y=int(round(y));x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,M.W),min(y+h,M.W)
    if x1<=x0 or y1<=y0:return
    p=a[y0-y:y1-y,x0-x:x1-x]*al;c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-p[...,3:])+p
M.over=over
for n,nome in(('fg','fogo'),('az','agua')):
    F=np.zeros((BW+CH*3+EW*2,2048,4),np.float32);V=M.viva(n)
    for i in range(8):F[:BW,i*BW:(i+1)*BW]=np.clip(cv2.resize(V[round(i*1.5)%12],(BW,BW),interpolation=cv2.INTER_AREA),0,1)
    for i in range(12):r,c=divmod(i,4);F[BW+r*CH:BW+(r+1)*CH,c*CW:(c+1)*CW]=cometa(n,i)
    for i in range(12):r,c=divmod(i,6);F[BW+3*CH+r*EW:BW+3*CH+(r+1)*EW,c*EW:(c+1)*EW]=np.clip(estouro(n,i),0,1)
    al=F[...,3:];rgb=np.clip(F[...,:3]/np.maximum(al,1e-4),0,1)[...,::-1];im=Image.fromarray((np.dstack([rgb,al[...,0]])*255).round().astype('uint8'));im.save(OUT+f'fw_{nome}.webp',quality=86,method=5);print(nome,im.size)
    bg=Image.new('RGB',im.size,(90,100,110));bg.paste(im,(0,0),im);bg.resize((1024,im.size[1]//2)).save(f'../fw_{nome}.png')
