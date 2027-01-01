from pers2 import *
E=2.4
bg=cv2.imread(D+'podio61.png');mk=np.zeros(bg.shape[:2],'uint8');[cv2.circle(mk,p,15,255,-1) for p in((340,34),(379,84),(195,82))];bg=cv2.inpaint(bg,mk,5,cv2.INPAINT_TELEA);bg=cv2.resize(bg,None,fx=E,fy=E,interpolation=cv2.INTER_CUBIC).astype(float);H0,W0=bg.shape[:2]
def poe(o,im,x,y,som=1):  # cola im (rgba) com canto em x,y
    h,w=im.shape[:2];x,y=int(x),int(y);x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W0),min(y+h,H0);c=im[y0-y:y1-y,x0-x:x1-x].astype(float);a=c[...,3:]/255.;o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-a)+c[...,:3]*a
# ---- frente do pódio: três blocos iguais, 2º mais alto que o 3º ----
from PIL import Image,ImageDraw,ImageFont
SOBE,DESCE=-10,9
def degrau(x0,x1,t,d):
    Y=np.arange(H0)/E;mx,my=np.meshgrid(np.arange(W0),np.arange(H0));my=my.astype('float32')
    for X in range(int(x0*E),int(x1*E)):
        k=t(X/E);dd=d*min(1,max(0,(X/E-x0)/10 if d<0 else (x1-X/E)/10)) if (X/E-x0<10 if d<0 else x1-X/E<10) else d
        y=Y.copy();a=505;m=(Y>=a)&(Y<k+dd);y[m]=a+(Y[m]-a)*(k-a)/(k+dd-a);m=(Y>=k+dd)&(Y<605+dd);y[m]=Y[m]-dd;m=(Y>=605+dd)&(Y<690);y[m]=605+(Y[m]-605-dd)*85/(85-dd);my[:,X]=y*E
    return cv2.remap(bg.astype('float32'),mx.astype('float32'),my,cv2.INTER_LINEAR).astype(float)
bg=degrau(4,194,lambda x:553 if x>85 else 593-(max(x,14)-14)*40/71,SOBE)
bg=degrau(446,638,lambda x:553 if x<558 else 553+(min(x,627)-558)*40/69,DESCE)
TI=(28,22,20)
def ret(x0,y0,x1,y1,c0,c1,borda=1.5,vert=True):  # retângulo com luz suave e traço
    a,b,c,d=[int(round(z*E)) for z in(x0,y0,x1,y1)];n=(d-b) if vert else (c-a);g=np.linspace(0,1,n)[:,None]*(hx(c1)-hx(c0))+hx(c0);bg[b:d,a:c]=g[:,None] if vert else g[None]
    if borda:
        j=np.clip(bg,0,255).astype('uint8').copy();cv2.rectangle(j,(a,b),(c,d),TI,max(1,int(round(borda*E))),cv2.LINE_AA);bg[:]=j
def texto(s,h,cx,cy):  # número dourado, centrado pelo desenho e não pela linha
    f=ImageFont.truetype('fontes/newrocker.ttf',int(h*E*1.6))
    try:f.set_variation_by_axes([700])
    except Exception:pass
    b=f.getbbox(s);k=h*E/(b[3]-b[1]);f=ImageFont.truetype('fontes/newrocker.ttf',int(h*E*1.6*k))
    try:f.set_variation_by_axes([700])
    except Exception:pass
    b=f.getbbox(s);w,hh=b[2]-b[0],b[3]-b[1];p=14;M=Image.new('L',(w+2*p,hh+2*p),0);ImageDraw.Draw(M).text((p-b[0],p-b[1]),s,font=f,fill=255,stroke_width=max(1,int(h*E*.022)));M=np.array(M)
    r=int(1.7*E);ext=cv2.GaussianBlur(cv2.dilate(M,cv2.getStructuringElement(2,(2*r+1,2*r+1))),(0,0),.8);H=M.shape[0]
    g=np.linspace(0,1,H)[:,None,None];c=hx('#ffe38a')*(1-g)+hx('#c98a22')*g;c=np.broadcast_to(c,(H,M.shape[1],3)).copy();z=cv2.GaussianBlur(cv2.distanceTransform((M>127).astype('uint8'),2,5).clip(0,2.6*E),(0,0),1.1);gx,gy=cv2.Sobel(z,5,1,0),cv2.Sobel(z,5,0,1);l=-(gx*.5+gy*.85);l/=np.abs(l).max();c+=(np.clip(l,0,1)[...,None]*(255-c)*.75);c*=1-.5*np.clip(-l,0,1)[...,None];m=(M/255.)[...,None];c=c*m+np.array(TI)*(1-m)
    poe(bg,np.dstack([c.astype('uint8'),ext]),cx*E-M.shape[1]/2,cy*E-H/2)
LO=cv2.imread(D+'louro1.png');al=np.clip((240-LO[...,0].astype(float))/70,0,1);LO=np.dstack([LO,(al*255).astype('uint8')]);yy,xx=np.where(al>.5);LO=LO[yy.min():yy.max()+1,xx.min():xx.max()+1]
def louro(h,cx,cy,abre):  # os dois ramos, com folga no meio para o número
    k=h*E/LO.shape[0];L=cv2.resize(LO,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);w=L.shape[1]//2;y=cy*E-L.shape[0]/2;poe(bg,L[:,:w],cx*E-w-abre*E/2,y);poe(bg,L[:,w:],cx*E+abre*E/2,y)
def bloco(x0,x1,y0,y1,n,hl,hn,abre,base):
    col=8;ret(x0,y0,x1,y1,'#d79f45','#b57b2f')
    px0,py0,px1,py1=x0+col,y0+col-1,x1-col,y1-4
    ret(px0,py0,px1,py1,'#f4f1ee','#d3d2da',1.3);j=np.clip(bg,0,255).astype('uint8').copy();q=3.2;cv2.rectangle(j,(int((px0+q)*E),int((py0+q)*E)),(int((px1-q)*E),int((py1-q)*E)),(168,160,158),2,cv2.LINE_AA);bg[:]=j
    # sombra da borda de cima sobre o painel
    a=int((py0+.8)*E);s=int(5*E);bg[a:a+s,int((px0+.8)*E):int((px1-.8)*E)]*=np.linspace(.78,1,s)[:,None,None]
    for (e,h) in base:ret(x0-e,y1,x1+e,y1+h,'#e3b05a','#a56c27');y1+=h
    cx,cy=(x0+x1)/2,(py0+py1)/2;louro(hl,cx,cy,abre);texto(n,hn,cx,cy)
bloco(24,192,605+SOBE,667,'2',52,43,34,[(4,13)])
bloco(448,616,605+DESCE,667,'3',37,33,26,[(7,13)])
bloco(192,448,540,682,'1',112,84,26,[(18,9),(23,16)])
bg=np.clip(bg*np.array([.90,.95,.98]),0,255)
def pano(i,c,claro=1.):  # brasão bordado na bandeira, com a luz do pano
    from bordado import borda_fio;(x,y,l)=c;b=cv2.resize(borda_fio(i),(l,l),interpolation=cv2.INTER_AREA).astype(float);r=bg[y-l//2:y-l//2+l,x-l//2:x-l//2+l];g=cv2.GaussianBlur(r.max(2).astype('float32'),(0,0),5);b[...,:3]*=np.clip(g/np.median(g),.6,1.2)[...,None];poe(bg,np.clip(b,0,255).astype('uint8'),x-l//2,y-l//2)
ins=cv2.imread(A+'ins.webp',-1);I=lambda k:ins[(k>>2)*224:(k>>2)*224+224,k%4*224:k%4*224+224]
v=brasao('leao','#ffd663','#2f6b3a','#b9743f',n=512)
# bandeira do meio no verde da vila; a da direita no azul dos Picos de Gelo
def tinta(x0,x1,y0,y1,cor,hmin,hmax,smin=0):
    r=bg[y0:y1,x0:x1];q=cv2.cvtColor(np.clip(r,0,255).astype('uint8'),cv2.COLOR_BGR2HSV).astype(int);m=(q[...,0]>=hmin)&(q[...,0]<=hmax)&(q[...,1]>=smin);m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,np.ones((9,9)));g=r.mean(2);f=suave(m>0,1)[...,None];r[:]=r*(1-f)+np.clip(hx(cor)*np.clip(g/np.median(g[m>0]),.3,1.6)[...,None],0,255)*f
e=lambda z:int(z*E)
tinta(e(268),e(376),e(128),e(450),'#2f7a45',35,85,90)
r=bg[e(170):e(500),e(443):e(534)];g=r.mean(2);r[:]=np.clip(hx('#5f9cc4')*np.clip(g/np.median(g),.5,1.7)[...,None],0,255)

mk=np.zeros((H0,W0),'uint8')
for x0,x1,y0,y1 in((244,290,98,140),(350,396,98,140)):mk[e(y0):e(y1),e(x0):e(x1)]=255
bg[:]=cv2.inpaint(np.clip(bg,0,255).astype('uint8'),mk,7,cv2.INPAINT_TELEA)
es=cv2.imread(D+'es_podio.webp',-1);q=e(110)/420;es=cv2.resize(es,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);poe(bg,es,e(321.5)-es.shape[1]/2,e(104))
pano(I(0),(e(160),e(222),e(72)));pano(I(7),(e(488),e(222),e(72)))
def cor_f(n,cor):
    i=cv2.resize(cv2.imread(A+n+'.webp',-1),None,fx=2,fy=2,interpolation=2);h,w=i.shape[:2];q=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV).astype(int);hu,s,v=q[...,0],q[...,1],q[...,2];Y,X=np.mgrid[:h,:w];y,x=Y/h,X/w;a=i[...,3]>20;fm=lambda m,k=7:cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,np.ones((k,k)))>0
    if n[:4]=='mago':P={'capa':fm(a&(s>60)&(((hu>=138)&(hu<=178))|(((hu>178)|(hu<5))&(v<110)&(n=='mago7'))),5)}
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
mago('mago1',dict(capa='#1f6f6c'),'cajveneno',103,583,200,(.15,.392))
mago('mago7',dict(capa='#7fb2d4'),'cajfuria',538,601,200,(.19,.418))
mago('mg3_f',dict(capa='#1e2f6b',cabelo='#6b3a1e',chapeu='#1f2c63'),'caj0',326,532,272,(.13,.305))
cv2.imwrite(D+'podio.webp',np.clip(bg,0,255).astype('uint8'),[64,91]);cv2.imwrite('r1.png',cv2.resize(np.clip(bg,0,255).astype('uint8'),(1000,1200),interpolation=3))
