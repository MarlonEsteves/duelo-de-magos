# mapas de movimento das pinturas da abertura (metade esquerda: água, balanço, nuvem; direita: fumaça, fogo, luz)
import numpy as np,cv2,sys,os
from PIL import Image
D='/home/user/duelo/arte/'
def hsv(a):return cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(int)
def pol(W,H,p,f=5):
    m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.array(q,np.int32) for q in p],1);return cv2.GaussianBlur(m,(0,0),f) if f else m
def bl(m,s):return cv2.GaussianBlur(m.astype(np.float32),(0,0),s)
def salva(n,a,ag,ba,nu,fu,fo,lu):
    H,W=a.shape[:2];z=lambda q:np.zeros((H,W),np.float32) if q is None else np.clip(q,0,1)
    M=np.hstack([np.dstack([z(ag),z(ba),z(nu)]),np.dstack([z(fu),z(fo),z(lu)])]);M=(M*255).astype('uint8');M=cv2.resize(M,(W,H//2),interpolation=cv2.INTER_AREA);Image.fromarray(M).save(D+n+'v.webp',quality=90,method=6)
    prova=a.astype(float)*.35;prova+=np.dstack([z(ba)*150+z(fo)*200,z(ba)*120+z(nu)*120,z(ag)*200+z(nu)*120]);prova[...,0]+=z(fu)*160;Image.fromarray(prova.clip(0,255).astype('uint8')).save('p_'+n+'.png')
yy=lambda H,W:np.mgrid[0:H,0:W].astype(np.float32)
def nuvem(a,lim):
    h=hsv(a);H,W=a.shape[:2];y,x=yy(H,W);m=((h[...,1]<95)&(h[...,2]>165)|(h[...,0]>92)&(h[...,0]<125)&(h[...,2]>120))&(y<lim);return bl(m,5)*np.clip((lim-y)/50,0,1)
def verde(a):h=hsv(a);return (h[...,0]>26)&(h[...,0]<96)&(h[...,1]>60)
def hist1():
    a=np.array(Image.open('hist1.png').convert('RGB'));H,W=a.shape[:2];y,x=yy(H,W);h=hsv(a)
    pes=pol(W,H,[[(345,315),(420,310),(440,390),(470,640),(445,730),(320,735),(310,640),(250,700),(240,470),(330,400)]],4)
    ag=((h[...,0]>86)&(h[...,0]<125)&(h[...,1]>40)&(y>408)&(y<685)&(x<335)).astype('uint8');ag=cv2.morphologyEx(ag,cv2.MORPH_OPEN,np.ones((3,3)));ag=cv2.morphologyEx(ag,cv2.MORPH_CLOSE,np.ones((11,11)));ag=bl(ag,1.6)*(1-pes)
    gr=bl(verde(a)&(y>600),5)*np.clip((y-590)/70,0,1)*(1-pes)*.6;arv=bl(verde(a)&(h[...,2]<120)&(y>440),4)*.45*(1-pes)
    capa=pol(W,H,[[(335,470),(455,460),(462,645),(312,642)]],9)*np.clip((y-450)/190,0,1)*.85
    fu=pol(W,H,[[(78,268),(108,268),(124,212),(72,208)],[(394,262),(428,262),(450,190),(385,180)]],7);nu=nuvem(a,330)*(1-pes)*(1-fu);fo=pol(W,H,[[(86,273),(104,273),(102,246),(88,246)],[(396,268),(428,268),(420,246),(404,246)]],4)
    # o dragão sai da pintura e vira figura solta
    cx=(78,5,482,220);r=a[cx[1]:cx[3],cx[0]:cx[2]];al=recorta(r);z=np.zeros((H,W),np.uint8);z[cx[1]:cx[3],cx[0]:cx[2]]=(al>.04)*255;z=cv2.dilate(z,np.ones((13,13)));cv2.fillPoly(z,[np.array([(70,0),(482,0),(478,45),(378,125),(382,212),(215,212),(150,120)],np.int32)],255);fd=ceu(a,z);sprite('drv',r,al,fd[cx[1]:cx[3],cx[0]:cx[2]]);nu=np.maximum(nu,bl(z>0,6)*.8)*(y<330);Image.fromarray(fd).save(D+'hist1.webp',quality=88,method=6)
    salva('hist1',a,ag,np.maximum(np.maximum(gr,arv),capa),nu,fu,fo,None)
def hist2():
    a=np.array(Image.open('hist2.png').convert('RGB'));H,W=a.shape[:2];y,x=yy(H,W)
    ar=bl(verde(a)&(y>370)&((x<178)|(x>382+(700-y)*-.0)),5)*np.clip((y-360)/40,0,1);esc=pol(W,H,[[(228,412),(362,412),(512,768),(290,768)]],5);ar=ar*(1-esc)*.8;gr=bl(verde(a)&(x>=178)&(y>440),4)*.35*(1-esc)
    ba=pol(W,H,[[(155,178),(184,178),(184,300),(168,322),(155,300)]],2)*np.clip((y-178)/130,0,1)*.8+pol(W,H,[[(404,178),(438,178),(438,300),(420,320),(404,300)]],2)*np.clip((y-178)/130,0,1)*.8
    torre=pol(W,H,[[(58,768),(58,330),(120,320),(120,150),(160,40),(200,20),(270,20),(350,120),(375,20),(432,140),(462,330),(462,470),(300,470)]],4);nu=nuvem(a,430)*(1-torre)
    cx=(362,585,450,742);r=a[cx[1]:cx[3],cx[0]:cx[2]];al=recorta(r);z=np.zeros((H,W),np.uint8);z[cx[1]:cx[3],cx[0]:cx[2]]=(al>.05)*255;z[438:502,293:326]=255;z[700:742,372:425]=255;z=cv2.dilate(z,np.ones((9,9)));fd=degraus(a,z);sprite('anda',r,al,None);Image.fromarray(fd).save(D+'hist2.webp',quality=88,method=6)
    salva('hist2',a,None,np.maximum(np.maximum(ar,gr),ba),nu,None,None,None)
def degraus(a,z):
    # apaga as pessoas com a própria escada: cada degrau é continuado a partir da parte vazia dele
    H,W=z.shape;f=a.astype(np.float32);o=f.copy();L=lambda y:266+(y-428)*.199;R=lambda y:318+(y-428)*.504;livre=cv2.dilate(z,np.ones((3,3)))==0
    def le(y,x):
        x=min(max(x,0),W-1.01);k=int(x);return o[y,k]*(1-x+k)+o[y,k+1]*(x-k)
    for y in range(H):
        xs=np.where(z[y]>0)[0]
        if not len(xs):continue
        l,r=L(y),R(y);dentro=[x for x in xs if x<=r]
        s0=((min(dentro)-4-l)/(r-l)) if dentro else .4
        for x in xs:
            s=(x-l)/(r-l)
            if s<=1:q=(s-s0)/max(1-s0,.01);f[y,x]=le(y,l+(s0-(s0-.06)*q)*(r-l) if s0>.25 else l+(s0+.02)*(r-l))
            else:
                d=1
                while y-d>0 and not(0<=int(x-.504*d)<W and livre[y-d,int(x-.504*d)]) :d+=1
                f[y,x]=le(y-d,x-.504*d)
    m=np.clip(bl(z>0,1)*1.6,0,1)[...,None];return (o*(1-m)+f*m).clip(0,255).astype('uint8')
def ceu(a,z):
    # céu liso por trás do dragão: a cor das bordas se espalha para dentro
    e=8;W,H=a.shape[1]//e,a.shape[0]//e;q=cv2.dilate(cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA),np.ones((3,3)))>0;p=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32);p[q]=p[~q&(np.mgrid[0:H,0:W][0]<28)].mean(0)
    for _ in range(4000):
        b=np.pad(p,((1,1),(1,1),(0,0)),'edge');p=np.where(q[...,None],(b[2:,1:-1]+b[:-2,1:-1]+b[1:-1,2:]+b[1:-1,:-2])/4,p)
    r=cv2.resize(p,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC);r+=np.random.default_rng(3).normal(0,1.2,r.shape);m=np.clip(bl(z>0,5)*2,0,1)[...,None];return (a*(1-m)+r*m).clip(0,255).astype('uint8')
def fundo(a,z):
    p=cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);q=cv2.dilate(cv2.resize(z,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_NEAREST),np.ones((3,3)));r=cv2.inpaint(p,q,5,cv2.INPAINT_TELEA);r=cv2.GaussianBlur(cv2.resize(r,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),3);m=bl(z>0,2.5)[...,None];m=np.maximum(m,(z>0)[...,None]);m=bl(m[...,0],1.5)[...,None];return (a*(1-m)+r*m).clip(0,255).astype('uint8')
S=None
def recorta(r):
    global S
    import onnxruntime as rt
    if S is None:S=rt.InferenceSession('biref.onnx',providers=['CPUExecutionProvider'])
    im=Image.fromarray(r);x=np.asarray(im.resize((1024,1024),Image.LANCZOS),np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32);y=S.run(None,{S.get_inputs()[0].name:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    return np.asarray(Image.fromarray((y*255).astype('uint8')).resize(im.size,Image.LANCZOS),np.float32)/255
def sprite(n,r,al,bg):
    c=r.astype(np.float32)
    if bg is not None:q=np.clip(al,.05,1)[...,None];c=np.where(al[...,None]<.97,((c-bg*(1-q))/q).clip(0,255),c)
    o=Image.fromarray(np.dstack([c,al*255]).clip(0,255).astype('uint8'),'RGBA');P=Image.new('RGBA',(o.width+40,o.height+60));P.paste(o,(20,30));P.save(D+n+'.webp',quality=90,method=6,exact=True);print(n,P.size)
def cor(h,a,b,s,v):return (h[...,0]>=a)&(h[...,0]<=b)&(h[...,1]>=s)&(h[...,2]>=v)
def hist0():
    a=np.array(Image.open('hist0.png').convert('RGB'));H,W=a.shape[:2];y,x=yy(H,W);h=hsv(a);Image.fromarray(a).save(D+'hist0.webp',quality=88,method=6)
    d1=pol(W,H,[[(0,0),(110,0),(150,140),(200,150),(275,270),(225,320),(200,390),(190,480),(130,460),(115,560),(80,640),(0,650)]],8);d2=pol(W,H,[[(512,0),(430,0),(385,120),(400,200),(330,130),(280,300),(300,430),(350,460),(440,520),(512,430)]],8)
    terra=pol(W,H,[[(0,500),(90,470),(512,480),(512,650),(400,670),(330,768),(150,768),(60,690)]],8);nu=bl((h[...,1]<110)&(h[...,2]>120)|cor(h,95,125,60,60),5)*(1-np.maximum(d1,d2))*(1-terra)
    rio=bl(cor(h,85,125,25,110)&(y>635)&(x>215)&(x<312),2);fu=bl(cor(h,125,165,90,110)&(x>275)&~((x>385)&(y<275)),4)*.8
    asa=pol(W,H,[[(0,0),(100,0),(135,150),(60,200),(0,220)]],14)*np.clip((130-x)/130,0,1)+pol(W,H,[[(512,0),(430,10),(400,150),(470,300),(512,300)]],14)*np.clip((x-400)/112,0,1)+pol(W,H,[[(0,430),(60,400),(110,560),(60,640),(0,640)]],14)*np.clip((y-430)/200,0,1)
    salva('hist0',a,rio,asa*.8,nu,fu,None,pol(W,H,[[(20,80),(260,150),(290,300),(170,470),(20,470)]],40)*.45)
def hist3():
    a=np.array(Image.open('hist3.png').convert('RGB'));H,W=a.shape[:2];y,x=yy(H,W);h=hsv(a);Image.fromarray(a).save(D+'hist3.webp',quality=88,method=6)
    capa=pol(W,H,[[(215,480),(290,480),(300,545),(390,520),(390,560),(320,610),(330,768),(60,768),(180,600)]],5)
    ag=pol(W,H,[[(0,535),(60,490),(160,440),(245,425),(265,470),(200,490),(170,590),(110,650),(20,700),(0,768)]],5)*(1-capa);ag=ag*np.clip(1-bl(cor(h,0,60,0,95),2)*.9,0,1)
    fo=bl(cor(h,0,30,150,190)&(((x>170)&(x<300)&(y>440)&(y<600)&(y<620-x*.2))|((x>355)&(x<445)&(y>425)&(y<550))),4)
    mao=pol(W,H,[[(372,490),(420,490),(420,530),(372,530)]],4);fo=fo*(1-mao*.7)*(1-capa*.7)
    fera=pol(W,H,[[(255,205),(300,300),(270,430),(300,480),(512,560),(512,310),(400,180)]],8);casa=pol(W,H,[[(0,290),(60,210),(230,250),(240,360),(120,400),(0,400)]],8)
    ar=bl((verde(a)|cor(h,20,96,40,0))&(y<330),6)*(1-fera)*(1-casa)*np.clip((330-y)/140,.15,1);gr=bl(verde(a)&(y>610),5)*(1-capa)*.7;cap=capa*np.clip((y-590)/170,0,1)*np.clip((330-x)/200,.2,1)
    nu=bl((h[...,2]>190)&(h[...,1]<120)&(y<150),6)*(1-ar)*(x<330)
    salva('hist3',a,ag,np.maximum(np.maximum(ar*.9,gr),cap),nu,fo*.55,fo,pol(W,H,[[(180,40),(400,60),(330,330),(160,330)]],45))
def hist4():
    a=np.array(Image.open('hist4.png').convert('RGB'));H,W=a.shape[:2];y,x=yy(H,W);h=hsv(a);Image.fromarray(a).save(D+'hist4.webp',quality=88,method=6)
    gente=pol(W,H,[[(50,768),(40,620),(40,480),(150,460),(500,460),(500,768)]],8);d1=pol(W,H,[[(0,50),(60,70),(125,150),(215,190),(215,225),(140,285),(0,290)]],6);d2=pol(W,H,[[(300,40),(400,120),(512,30),(512,270),(380,270),(318,225),(330,170)]],6)
    livre=(1-gente*.97)*(1-d1)*(1-d2)
    ag=pol(W,H,[[(130,0),(245,0),(235,300),(262,400),(230,470),(150,470),(135,370),(170,300)]],8);fg=pol(W,H,[[(240,0),(395,0),(370,130),(330,240),(405,400),(395,470),(320,480),(260,330),(265,170)]],8)
    fu=np.maximum(ag*bl(h[...,2]>150,3),fg*bl((h[...,2]>140)&~cor(h,8,25,0,0)|cor(h,0,30,170,170),3))*livre*.8;fo=fg*bl(cor(h,0,32,150,180),3)*livre*.8
    nu=bl((h[...,1]<120)&(h[...,2]>120)|cor(h,95,125,50,90),5)*livre*(1-np.maximum(ag,fg))*np.clip((600-y)/60,0,1);paus=sum(pol(W,H,[q],4) for q in([(30,395),(75,395),(95,500),(55,500)],[(140,392),(165,392),(180,480),(150,480)],[(218,392),(245,392),(255,475),(228,475)],[(268,405),(298,405),(305,500),(275,500)],[(335,410),(360,410),(375,490),(345,490)],[(428,362),(475,362),(465,440),(450,490),(425,490)]));nu=nu*np.clip(1-paus*1.3,0,1);fu=fu*np.clip(1-paus*1.3,0,1)
    asa=pol(W,H,[[(0,60),(80,100),(120,190),(60,190),(0,170)]],10)*np.clip((130-x)/110,0,1)+pol(W,H,[[(405,170),(430,80),(512,30),(512,150),(470,170)]],10)*np.clip((x-400)/90,0,1)
    capa=sum(pol(W,H,[q],6) for q in([(75,540),(140,540),(145,642),(50,632)],[(165,530),(235,530),(245,645),(148,645)],[(280,530),(355,530),(365,645),(268,645)],[(385,530),(435,530),(448,640),(372,640)]))*np.clip((y-530)/110,0,1)
    gr=bl(verde(a)&(y>635),4)*.5;salva('hist4',a,None,np.maximum(asa,np.maximum(capa,gr)),nu,fu,fo,pol(W,H,[[(170,430),(350,430),(380,650),(150,650)]],40)*.6)
def fundo3():
    a=np.array(Image.open('fundo3.png').convert('RGB'));H,W=a.shape[:2];y,x=yy(H,W);b=[]
    for p,t in[([(172,60),(225,0),(212,215),(172,205)],0),([(266,172),(298,180),(298,330),(284,360),(268,330)],172),([(480,175),(515,165),(515,330),(496,360),(481,340)],170),([(556,0),(625,20),(628,190),(600,175),(575,170)],0)]:b.append(pol(W,H,[p],3)*np.clip((y-t)/150,0,1)*.8)
    sol=pol(W,H,[[(340,130),(440,130),(620,560),(230,560)]],40)
    nu=pol(W,H,[[(345,185),(432,185),(432,338),(345,338)],[(224,170),(262,160),(262,300),(224,280)],[(520,160),(556,170),(556,280),(520,300)]],3)*nuvem(a,345);salva('fundo3',a,None,sum(b),nu,None,None,sol)
if __name__=='__main__':
    for n in sys.argv[1:]:globals()[n]()
