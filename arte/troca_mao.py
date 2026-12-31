import numpy as np
from PIL import Image,ImageFilter,ImageDraw
def pol(P,wh,b=0,S=2):
    i=Image.new('L',(wh[0]*S,wh[1]*S));ImageDraw.Draw(i).polygon([(x*S,y*S) for x,y in P],fill=255);i=i.resize(wh,Image.LANCZOS)
    return i.filter(ImageFilter.GaussianBlur(b)) if b else i
# --- mão nova, com o anel de duas metades na base do anelar
h=Image.open('hd_ua_102.png').convert('RGB').crop((130,90,530,520)).resize((1200,1290),Image.LANCZOS)
a=np.asarray(h).astype(float);yy,xx=np.mgrid[:1290,:1200]
GX,GY=552,772;t=np.radians(-12);u=(xx-GX)*np.cos(t)+(yy-GY)*np.sin(t);v=-(xx-GX)*np.sin(t)+(yy-GY)*np.cos(t)
aro=(xx>478)&(xx<615)&(yy>660)&(yy<905);ouro=np.clip((a[...,0]-a[...,2]*1.75-8)/22,0,1)*aro
k=np.asarray(Image.fromarray((ouro*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1)))/255.*(v>0)
L=(a@[.3,.59,.11])[...,None];a=a*(1-k[...,None])+np.clip(L*np.array([.72,.75,.86]),0,255)*k[...,None]
def el(rx,ry,s=1.2):return np.clip((1-np.sqrt((u/rx)**2+(v/ry)**2))*min(rx,ry)/s+.5,0,1)[...,None]
baixo=np.clip(v/1.5+.5,0,1)[...,None]
def cor(c0,c1):return np.array(c0)*(1-baixo)+np.array(c1)*baixo
luz=np.clip(.5-(u*.6+v*.35)/110,0,1)[...,None]
sm=np.exp(-(((xx-GX-6)/70)**2+((yy-GY-9)/86)**2)**3)[...,None];a=a*(1-.45*sm)+np.array([70,28,18])*.45*sm
a=a*(1-el(62,80))+cor([52,32,12],[14,14,19])*el(62,80)
a=a*(1-el(58,76))+(cor([150,98,30],[52,54,64])+cor([100,95,75],[70,72,84])*luz**1.5)*el(58,76)
a=a*(1-el(46,63))+cor([70,44,18],[10,10,14])*el(46,63)
fac=np.abs(np.sin(np.arctan2(v,u)*4))[...,None];mi=np.clip(1-np.sqrt((u/26)**2+(v/36)**2),0,1)[...,None]>0
g=cor([226,221,208],[24,20,34])+cor([26,28,34],[34,28,50])*(luz*1.2+fac*.45-.6*mi*.5);a=a*(1-el(43,60))+np.clip(g,0,255)*el(43,60)
for bx,by,r,f in((-14,-30,9,.95),(12,26,6,.5)):
    b=np.exp(-(((u-bx)/r)**2+((v-by)/(r*1.4))**2))[...,None]*f;a=a*(1-b)+255*b
P=[(700,335),(600,322),(500,312),(430,300),(350,290),(270,303),(200,323),(125,358),(60,408),(28,460),(20,500),(38,547),(85,570),(125,572),(80,605),(68,680),(83,742),(118,781),(88,830),(90,880),(123,942),(180,978),(161,1010),(163,1047),(200,1092),(245,1120),(290,1126),(420,1110),(550,1087),(595,1107),(640,1152),(700,1197),(770,1222),(850,1228),(930,1202),(1000,1190),(1078,1196),(1078,1000),(1068,850),(1048,700),(1028,640),(960,583),(900,518),(830,438),(790,393),(740,348)]
mh=pol(P,(1200,1290),1.5)
# --- figuras: b recorte nativo; e,d bordas do cajado (alto e baixo); punho da manga; escala e lugar da mão
D={'um_45':dict(b=(70,250),alto=(190,(255,365)),baixo=(545,(292,408)),punho=[(457,242),(459,250),(472,264),(485,300),(491,360),(493,420),(494,480),(494,560),(720,560),(720,120),(452,120),(455,238)],x0=165,y0=195,y1=540,s=.355,o=(142,108),fz=(408,470)),
 'ua_32':dict(b=(76,262),alto=(205,(311,412)),baixo=(530,(361,470)),punho=[(484,222),(505,250),(527,285),(545,330),(553,380),(561,430),(567,480),(570,560),(720,560),(720,120),(488,120),(488,214)],x0=235,y0=205,y1=535,s=.325,o=(228,134),fz=(470,470))}
o=Image.new('RGB',(1440,720))
for i,(n,c) in enumerate(D.items()):
    F=Image.open(n+'_final.png').convert('RGB');lim=Image.open(n+'.png').convert('RGB');bx=[c['b'][0],c['b'][1],c['b'][0]+120,c['b'][1]+120]
    q=np.asarray(lim.crop(bx).resize((720,720),Image.LANCZOS)).astype(float);n0=q.copy();fu=np.median(q[300:420,40:140].reshape(-1,3),0)
    ya,(ea,da)=c['alto'];yb,(eb,db)=c['baixo'];Y0,Y1=c['y0'],c['y1']
    for y in range(Y0,Y1):
        f=(y-ya)/(yb-ya);f=min(1,max(0,f));e=ea+(eb-ea)*f;d=da+(db-da)*f
        fx,fy=c['fz']
        q[y,c['x0']:]=fu
        if y>fy-20:q[y,int(d):]=q[y,int(d):]*0+n0[yb+(y%20),int(d):]
        x=np.arange(int(e)-10,int(d)+11);r=(x-e)/(d-e)
        A=n0[ya-((y-ya)%60 if (y-ya)//60%2==0 else 59-(y-ya)%60)];B=n0[min(719,yb+((yb-y)%60 if (yb-y)//60%2==0 else 59-(yb-y)%60))]
        ia=np.clip(ea+r*(da-ea),0,719);ib=np.clip(eb+r*(db-eb),0,719);xs=np.arange(720)
        q[y,x]=np.stack([np.interp(ia,xs,A[:,z])*(1-f)+np.interp(ib,xs,B[:,z])*f for z in range(3)],1)
    base=Image.fromarray(np.clip(q,0,255).astype('uint8'))
    s=c['s'];wh=(round(1200*s),round(1290*s));H=np.clip(a,0,255)
    pele=n0[330:470,250:380].reshape(-1,3).mean(0);hp=a[600:1000,300:800].reshape(-1,3).mean(0);gan=(pele/hp)*.5+.5
    ring=((xx-GX)/72)**2+((yy-GY)/140)**2<1;G=np.where(ring[...,None],1,gan);H=Image.fromarray(np.clip(H*G,0,255).astype('uint8')).resize(wh,Image.LANCZOS);m=mh.resize(wh,Image.LANCZOS)
    # sombra da mão no cajado e no manto
    sh=Image.new('L',(720,720));sh.paste(m.point(lambda v:v*.5),(c['o'][0]+5,c['o'][1]+12));sh=np.asarray(sh.filter(ImageFilter.GaussianBlur(7)))/255.
    bg=np.abs(np.asarray(base).astype(float)-fu).sum(2)>45;sh=sh*np.asarray(Image.fromarray((bg*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))/255.
    base=Image.fromarray(np.clip(np.asarray(base)*(1-sh[...,None]),0,255).astype('uint8'));base.paste(H,c['o'],m)
    lixo=pol(c['punho'],(720,720),1.2);base.paste(Image.fromarray(n0.astype('uint8')),(0,0),lixo)
    # borda do quadro volta ao original
    mk=Image.new('L',(720,720));ImageDraw.Draw(mk).rectangle((20,Y0-10,700,Y1+20),fill=255);mk=mk.filter(ImageFilter.GaussianBlur(4))
    org=F.crop([v*2 for v in bx]).resize((720,720),Image.LANCZOS);org.paste(base,(0,0),mk);base=org
    F.paste(base.resize((240,240),Image.LANCZOS),(bx[0]*2,bx[1]*2));F.save(n+'_v4.png');base.save(f'zm_{n}.png');o.paste(base,(i*720,0))
o.save('../zz.png')
