from pers2 import *
E=2.4
bg=cv2.imread(D+'podio61.png');mk=np.zeros(bg.shape[:2],'uint8');[cv2.circle(mk,p,15,255,-1) for p in((340,34),(379,84),(195,82))];bg=cv2.inpaint(bg,mk,5,cv2.INPAINT_TELEA);bg=cv2.resize(bg,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC).astype(float);H0,W0=bg.shape[:2]
bg=np.clip(bg*np.array([.90,.95,.98]),0,255)
def poe(o,im,x,y,som=1):  # cola im (rgba) com canto em x,y
    h,w=im.shape[:2];x,y=int(x),int(y);x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W0),min(y+h,H0);c=im[y0-y:y1-y,x0-x:x1-x].astype(float);a=c[...,3:]/255.;o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-a)+c[...,:3]*a
def pano(i,c,claro=1.):  # brasão bordado na bandeira, com a luz do pano
    (x,y,l)=c;b=cv2.resize(i,(l,l),interpolation=cv2.INTER_AREA).astype(float);r=bg[y-l//2:y-l//2+l,x-l//2:x-l//2+l];g=cv2.GaussianBlur(r.max(2).astype('float32'),(0,0),5);b[...,:3]*=np.clip(g/np.median(g),.6,1.2)[...,None];poe(bg,np.clip(b,0,255).astype('uint8'),x-l//2,y-l//2)
ins=cv2.imread(A+'ins.webp',-1);I=lambda k:ins[(k>>2)*224:(k>>2)*224+224,k%4*224:k%4*224+224]
v=brasao('trigo','#ffd663','#2f6b3a','#b9743f',n=512)
# bandeira do meio no verde da vila; a da direita no azul dos Picos de Gelo
def tinta(x0,x1,y0,y1,cor,hmin,hmax,smin=0):
    r=bg[y0:y1,x0:x1];q=cv2.cvtColor(np.clip(r,0,255).astype('uint8'),cv2.COLOR_BGR2HSV).astype(int);m=(q[...,0]>=hmin)&(q[...,0]<=hmax)&(q[...,1]>=smin);m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,np.ones((9,9)));g=r.mean(2);f=suave(m>0,1)[...,None];r[:]=r*(1-f)+np.clip(hx(cor)*np.clip(g/np.median(g[m>0]),.3,1.6)[...,None],0,255)*f
e=lambda z:int(z*E)
tinta(e(268),e(376),e(128),e(450),'#2f7a45',35,85,90)
r=bg[e(170):e(500),e(443):e(534)];g=r.mean(2);r[:]=np.clip(hx('#5f9cc4')*np.clip(g/np.median(g),.5,1.7)[...,None],0,255)
pano(v,(e(322),e(196),e(86)));pano(I(0),(e(160),e(222),e(72)));pano(I(7),(e(488),e(222),e(72)))
def mago(n,cor,caj,x,y,h,cx=None,pos=None,mao=None):
    f=figura(n,cor,cx,pos,2);al=f[...,3]>20;ys=np.where(al.any(1))[0];k=e(h)/f.shape[0];f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);w=f.shape[1];X,Y=e(x)-w*.44,e(y)-f.shape[0]
    s=np.zeros((H0,W0));cv2.ellipse(s,(e(x),e(y)-e(4)),(int(w*.42),e(7)),0,0,360,1,-1);s=cv2.GaussianBlur(s,(0,0),e(3))[...,None];bg[:]=bg*(1-.5*s)
    c=cv2.imread(A+caj+'.webp',-1);q=e(h*.98)/c.shape[0];c=cv2.resize(c,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);mx,my=mao;poe(bg,c,X+mx*w-c.shape[1]/2,Y+f.shape[0]*my-c.shape[0]*.44);poe(bg,f,X,Y)
mago('mago1_c',dict(capa='#1f6f6c'),'cajveneno',152,594,222,mao=(.955,.39))
mago('mago4_c',dict(capa='#7fb2d4'),'cajfuria',480,594,216,mao=(.96,.41))
mago('mago_c',dict(capa='#1e2f6b',cabelo='#6b3a1e',chapeu='#2a2b36',botas='#6b3a1e'),'caj0',318,532,262,v,POS['mago_c'],(.93,.40))
cv2.imwrite(D+'podio.webp',np.clip(bg,0,255).astype('uint8'),[64,91]);cv2.imwrite('r1.png',cv2.resize(np.clip(bg,0,255).astype('uint8'),(1000,1200),interpolation=3))
