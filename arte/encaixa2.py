import numpy as np
from PIL import Image,ImageFilter,ImageDraw
def pol(P,wh,b=0,S=3):
    i=Image.new('L',(wh[0]*S,wh[1]*S));ImageDraw.Draw(i).polygon([(x*S,y*S) for x,y in P],fill=255);i=i.resize(wh,Image.LANCZOS)
    return i.filter(ImageFilter.GaussianBlur(b)) if b else i
a=np.asarray(Image.open('mao_mago.png').convert('RGB')).astype(float);yy,xx=np.mgrid[:640,:640]
M=[(258,65),(205,69),(165,77),(128,93),(112,115),(107,150),(103,180),(88,202),(58,222),(47,245),(52,278),(70,305),(68,318),(55,332),(50,358),(62,385),(85,410),(91,435),(88,475),(97,507),(125,532),(152,556),(180,574),(208,582),(234,581),(254,572),(265,556),(330,560),(399,545),(404,566),(418,585),(442,598),(474,604),(506,601),(536,590),(562,572),(585,545),(612,500),(640,470),(640,330),(590,322),(577,290),(572,250),(577,205),(571,148),(549,111),(520,101),(500,98),(478,87),(447,81),(418,90),(389,91),(386,112),(330,80)]
# contorno e sombra suave onde a pele termina, embaixo
im=Image.fromarray(np.clip(a,0,255).astype('uint8'));W=Image.new('L',(1920,1920));dw=ImageDraw.Draw(W);S1=[(120,530),(152,556),(180,574),(208,582),(234,581),(254,572),(265,556)];S2=[(400,556),(404,566),(418,585),(442,598),(474,604),(506,601),(536,590),(562,572),(585,545),(612,500)]
for S in(S1[1:],S2):dw.line([(x*3,y*3) for x,y in S],fill=255,width=15,joint='curve')
so=Image.new('L',(1920,1920));ds=ImageDraw.Draw(so)
for S in(S1,S2):ds.line([(x*3,y*3) for x,y in S],fill=150,width=70,joint='curve')
so=np.asarray(so.resize((640,640)).filter(ImageFilter.GaussianBlur(9)))[...,None]/255.;W=np.asarray(W.resize((640,640),Image.LANCZOS))[...,None]/255.;a=a*(1-.75*so);a=a*(1-W)+np.array([26,14,12])*W
ring=np.zeros((640,640),bool)
FM=[(498,45),(540,60),(585,105),(630,113),(665,150),(720,160),(755,185),(775,225),(795,290),(814,345),(845,378),(885,420),(915,470),(938,540),(950,610),(950,700),(938,800),(912,862),(800,868),(720,866),(640,895),(575,908),(540,905),(515,890),(503,865),(500,838),(470,852),(400,880),(340,889),(290,882),(284,900),(262,905),(240,898),(220,885),(185,862),(145,818),(131,775),(133,720),(100,685),(73,640),(76,600),(97,560),(90,520),(52,475),(50,445),(75,415),(105,390),(115,345),(105,290),(110,245),(140,205),(195,184),(240,184),(275,195),(300,212),(322,230),(400,240),(470,265),(492,280),(484,235),(462,190),(446,140),(445,105),(458,70),(480,50)]
FM=[(x*2/3,y*2/3) for x,y in FM];af=np.asarray(Image.open('mao_maga.png').convert('RGB')).astype(float);am,Mm=a,M
D={'um_45':dict(b=(70,250),alto=(190,(255,365)),baixo=(545,(292,408)),punho=[(440,226),(456,248),(472,264),(485,300),(491,360),(493,420),(494,480),(494,560),(720,560),(720,120),(460,120),(456,236)],velha=[(170,195),(440,185),(484,240),(500,330),(504,560),(270,545),(165,480)],s=.585,c=(330,362)),
 'ua_32':dict(b=(76,262),alto=(205,(311,412)),baixo=(530,(361,470)),punho=[(484,222),(505,250),(527,285),(545,330),(553,380),(561,430),(567,480),(570,560),(720,560),(720,120),(488,120),(484,216)],velha=[(240,205),(470,205),(520,240),(556,330),(565,540),(340,540),(235,470)],s=.52,c=(392,370))}
o=Image.new('RGB',(1440,720))
for i,(n,c) in enumerate(D.items()):
    a,M,cx,cy,rg=(am,Mm,325,335,((xx-206)/40)**2+((yy-381)/68)**2<1) if i==0 else (af,FM,262,322,((xx-131)/38)**2+((yy-436)/58)**2<1)
    F=Image.open(n+'_final.png').convert('RGB');bx=[c['b'][0],c['b'][1],c['b'][0]+120,c['b'][1]+120]
    n0=np.asarray(Image.open(n+'.png').convert('RGB').crop(bx).resize((720,720),Image.LANCZOS)).astype(float);q=n0.copy();fu=np.median(q[300:420,40:140].reshape(-1,3),0)
    ya,(ea,da)=c['alto'];yb,(eb,db)=c['baixo'];xs=np.arange(720)
    for y in range(180,560):
        f=min(1,max(0,(y-ya)/(yb-ya)));e=ea+(eb-ea)*f;d=da+(db-da)*f;q[y]=fu
        if y>450:q[y,int(d):]=n0[min(719,yb+8+y%20),int(d):]
        x=np.arange(int(e)-10,int(d)+11);r=(x-e)/(d-e);z=lambda k:k%60 if k//60%2==0 else 59-k%60
        A=n0[max(0,ya-z(abs(y-ya)))];B=n0[min(719,yb+z(abs(yb-y)))]
        q[y,x]=np.stack([np.interp(np.clip(ea+r*(da-ea),0,719),xs,A[:,w])*(1-f)+np.interp(np.clip(eb+r*(db-eb),0,719),xs,B[:,w])*f for w in range(3)],1)
    vm=np.asarray(pol(c['velha'],(720,720),4))[...,None]/255.;base=n0*(1-vm)+q*vm
    # cor da pele igual à da figura
    pele=n0[330:470,280:370].reshape(-1,3).mean(0) if i==0 else n0[340:470,330:430].reshape(-1,3).mean(0);hp=a[430:540,130:400].reshape(-1,3).mean(0);G=np.where(rg[...,None],1,(pele/hp)*.75+.25)
    H=Image.fromarray(np.clip(a*G,0,255).astype('uint8'));s=c['s'];w=round(640*s);T=(720,720)
    def leva(im,fd):
        t=Image.new(im.mode,T,fd);t.paste(im.resize((w,w),Image.LANCZOS),(round(c['c'][0]-cx*s),round(c['c'][1]-cy*s)));return t.rotate(6,resample=Image.BICUBIC,center=c['c'],fillcolor=fd)
    m=leva(pol(M,(640,640),1),0);H=leva(H,tuple(int(p) for p in pele))
    sh=Image.new('L',T);sh.paste(m.point(lambda p:p*.5),(5,11));sh=np.asarray(sh.filter(ImageFilter.GaussianBlur(7)))/255.;sh=sh*np.clip((np.abs(base-fu).sum(2)-40)/40,0,1)
    base=Image.fromarray(np.clip(base*(1-sh[...,None]),0,255).astype('uint8'));pu=pol(c['punho'],T,1);ori=Image.fromarray(n0.astype('uint8'));base.paste(ori,(0,0),pu);base.paste(H,(0,0),m);pb=np.asarray(pu)*np.clip((np.arange(720)[:,None]-285)/25,0,1);base.paste(ori,(0,0),Image.fromarray(pb.astype('uint8')))
    mk=Image.new('L',T);ImageDraw.Draw(mk).rectangle((90,150,700,600),fill=255);mk=mk.filter(ImageFilter.GaussianBlur(5));org=F.crop([p*2 for p in bx]).resize(T,Image.LANCZOS);org.paste(base,(0,0),mk)
    F.paste(org.resize((240,240),Image.LANCZOS),(bx[0]*2,bx[1]*2));F.save(n+'_v6.png');org.save(f'ze_{n}.png');o.paste(org,(i*720,0))
o.save('../rasc2.png')
