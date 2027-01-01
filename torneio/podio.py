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
def cor_f(n,cor):
    i=cv2.resize(cv2.imread(A+n+'.webp',-1),None,fx=2,fy=2,interpolation=2);h,w=i.shape[:2];q=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV).astype(int);hu,s,v=q[...,0],q[...,1],q[...,2];Y,X=np.mgrid[:h,:w];y,x=Y/h,X/w;a=i[...,3]>20;fm=lambda m,k=7:cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,np.ones((k,k)))>0
    if n[:4]=='mago':P={'capa':fm(a&(hu>=138)&(hu<=178)&(s>60))}
    else:
        az=a&(hu>100)&(hu<135);P={'chapeu':fm(az&(y<.185)&(s>110),5),'cabelo':fm(a&(y>.17)&(y<.30)&(x>.36)&(x<.64)&(s<70)&(v>75),5)};P['capa']=fm(az&(s<135)&((x<.42)|(x>.62))&(y>.2))&~P['cabelo']
    o=i[...,:3].astype(float);L=o.max(2)/255 if n[:4]=='mago' else (o@np.array([.114,.587,.299]))/255
    for k,c in cor.items():
        m=P[k];md,hi=np.percentile(L[m],[55,98]);f=suave(m,.9)[...,None];c=hx(c);z=c*np.clip(L/md,0,1.25)[...,None];hl=np.clip((L-md)/(hi-md),0,1)[...,None]**2;z=z+(255-z)*hl*.22;o=o*(1-f)+np.clip(z,0,255)*f
    return np.dstack([np.clip(o,0,255).astype('uint8'),i[...,3]])
def mago(n,cor,caj,x,y,h,mao):
    f=cor_f(n,cor);k=e(h)/f.shape[0];f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else 2);w=f.shape[1];X,Y=e(x)-w*.5,e(y)-f.shape[0]
    s=np.zeros((H0,W0));cv2.ellipse(s,(e(x),e(y)-e(4)),(int(w*.42),e(7)),0,0,360,1,-1);s=cv2.GaussianBlur(s,(0,0),e(3))[...,None];bg[:]=bg*(1-.5*s)
    c=cv2.imread(A+caj+'.webp',-1);q=e(h*1.0)/c.shape[0];c=cv2.resize(c,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);mx,my=mao;cx,cy=X+mx*w,Y+f.shape[0]*my;poe(bg,f,X,Y);poe(bg,c,cx-c.shape[1]/2,cy-c.shape[0]*.40)
    # os dedos ficam por cima do cajado
    r=e(h*.030);M=np.zeros(f.shape[:2]);cv2.ellipse(M,(int(mx*w),int(my*f.shape[0])),(int(r*1.05),r),0,0,360,1,-1);M=cv2.GaussianBlur(M,(0,0),1.5);g=f.copy();g[...,3]=(g[...,3]*M).astype('uint8');poe(bg,g,X,Y)
mago('mago1',dict(capa='#1f6f6c'),'cajveneno',158,592,214,(.15,.392))
mago('mago7',dict(capa='#7fb2d4'),'cajfuria',492,592,214,(.19,.418))
mago('mg3_f',dict(capa='#1e2f6b',cabelo='#6b3a1e',chapeu='#1f2c63'),'caj0',326,532,272,(.13,.305))
cv2.imwrite(D+'podio.webp',np.clip(bg,0,255).astype('uint8'),[64,91]);cv2.imwrite('r1.png',cv2.resize(np.clip(bg,0,255).astype('uint8'),(1000,1200),interpolation=3))
