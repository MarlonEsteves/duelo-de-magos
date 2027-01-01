import numpy as np,cv2,sys,math,os
from PIL import Image
FPS=30;DUR=15.0;S=1080/768;W=1080;G='/home/user/duelo/arte/'
def pil(p):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)/255;a[...,:3]*=a[...,3:];return a[...,[2,1,0,3]]
bg0=cv2.resize(cv2.imread('fim_arena2e.png').astype(np.float32)/255,(W,W),interpolation=cv2.INTER_LANCZOS4)
def fig(n,h,luz):
    a=pil(n+'_r.png') if 'r2' not in n else pil(n+'.png');k=h*S/a.shape[0];a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);a[...,:3]*=np.array(luz[::-1],np.float32);a[...,:3]=np.minimum(a[...,:3],a[...,3:]);return a
F={'mago':fig('um_costas_r2',388,(1.16,1.1,1.06)),'elaor':fig('elaor_costas2_r2',392,(1.08,1.05,1.1)),'er':fig('eremir_luta',285,(1.06,1.02,1.08)),'ej':fig('eremir_joelho',186,(1.08,1.04,1.06))}
SH={}
def sheet(n,c,r):
    if n not in SH:
        a=pil(G+n+'.webp');h,w=a.shape[0]//r,a.shape[1]//c;SH[n]=[a[j*h:(j+1)*h,i*w:(i+1)*w] for j in range(r) for i in range(c)]
    return SH[n]
def over(c,a,x,y,al=1):
    h,w=a.shape[:2];x=int(round(x));y=int(round(y));x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,W)
    if x1<=x0 or y1<=y0:return
    p=a[y0-y:y1-y,x0-x:x1-x]*al;c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-p[...,3:])+p[...,:3]
def spr(c,a,cx,cy,w,ang=0,al=1):
    k=w*S/a.shape[1];hh=max(a.shape[:2])*k;n=int(hh*1.45)+4;M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),ang,k);M[0,2]+=n/2-a.shape[1]/2;M[1,2]+=n/2-a.shape[0]/2
    over(c,cv2.warpAffine(a,M,(n,n),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC),cx*S-n/2,cy*S-n/2,al)
YY,XX=np.mgrid[0:W,0:W].astype(np.float32)
def luz(c,cx,cy,r,cor,f):
    if f<=0:return
    R=int(r*S);x,y=int(cx*S),int(cy*S);x0,y0,x1,y1=max(x-R,0),max(y-R,0),min(x+R,W),min(y+R,W)
    if x1<=x0 or y1<=y0:return
    d=np.hypot(XX[y0:y1,x0:x1]-x,YY[y0:y1,x0:x1]-y)/R;g=(np.clip(1-d,0,1)**2*f)[...,None];c[y0:y1,x0:x1]=1-(1-np.minimum(c[y0:y1,x0:x1],1))*(1-g*np.array(cor[::-1],np.float32))
e=lambda t,a,b:(lambda u:u*u*(3-2*u))(min(max((t-a)/(b-a),0),1))
def pulso(t,a,s,d):return e(t,a,a+s)*(1-e(t,a+s,a+s+d)) if t>a else 0
def boneco(c,n,cx,py,t,fase,inc=0,dx=0,dy=0,flash=0,cor=(1,1,1),esc=1,al=1,vento=1,ty=0):
    a=F[n];h,w=a.shape[:2];P=70;H2,W2=h+P,w+2*P
    yy,xx=np.mgrid[0:H2,0:W2].astype(np.float32);v=(h+P-yy)/h  # 0 no chao, 1 na cabeca
    resp=1+.006*math.sin(t*1.9+fase);alt=np.clip((v-.10)/.9,0,1.1)
    # pano: balanca so nas beiradas de baixo; pes e cajado firmes
    u=(xx-P)/w;pano=np.clip((v-.07)/.10,0,1)*np.clip((.52-v)/.3,0,1);bor=np.clip(np.abs(u-.45)*2.2,0,1)
    if n in('mago','elaor'):bor=bor*np.clip((.74-u)/.08,0,1)
    onda=np.sin(t*2.3+fase+v*7+u*3)*2.1*pano*bor*vento*S
    ox=inc*S*alt**1.5+onda;mx=xx-P-ox;my=h-(H2-yy)/resp/esc
    q=cv2.remap(a,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderValue=0)
    if flash>0:q=q.copy();q[...,:3]=np.minimum(q[...,:3]*(1+.5*flash*np.array(cor[::-1],np.float32))+q[...,3:]*np.array(cor[::-1],np.float32)*.13*flash,q[...,3:])
    # sombra pintada no chao
    sw=int(w*.9);sh=int(h*.085);s=np.zeros((sh*3,int(sw*1.5),4),np.float32);cv2.ellipse(s,(s.shape[1]//2,s.shape[0]//2),(sw//2,sh//2),0,0,360,(.05*.55,.03*.55,.06*.55,.55),-1);s=cv2.GaussianBlur(s,(0,0),sh*.25);over(c,s,(cx+dx)*S-s.shape[1]/2+w*.05,(py)*S-s.shape[0]/2-sh*.25,al)
    over(c,q,(cx+dx)*S-w/2-P,(py+dy)*S-H2,al)
# pontas dos cajados (mundo 768)
CR=(309,328);EL=(690,398);MA=(266,384);PEITO=(384,440)
def bola(c,n,t,x,y,d,vel=None,cau=None):
    if d<3:return
    if vel is not None and cau:
        a=sheet(cau,4,2)[int(t*18)%8];ang=-math.degrees(math.atan2(vel[1],vel[0]));L=d*2.3;spr(c,a,x-vel[0]*L*.42,y-vel[1]*L*.42,L,ang)
    spr(c,sheet(n,4,3)[int(t*16)%12],x,y,d)
def boom(c,n,t,t0,x,y,d,dur=.75):
    k=(t-t0)/dur
    if 0<=k<1:spr(c,sheet(n,4,3)[min(int(k*12),11)],x,y,d)
def voo(t,a,b,P,Q,arco=0):
    k=min(max((t-a)/(b-a),0),1);k=k**1.35;x=P[0]+(Q[0]-P[0])*k;y=P[1]+(Q[1]-P[1])*k-arco*4*k*(1-k);vx=Q[0]-P[0];vy=Q[1]-P[1]-arco*4*(1-2*k);n=math.hypot(vx,vy);return x,y,(vx/n,vy/n),k
rng=np.random.default_rng(4);NV=rng.random((46,5))
_f=np.zeros((65,65,4),np.float32);cv2.circle(_f,(32,32),26,(1,.98,.95,1),-1,cv2.LINE_AA);_f=cv2.GaussianBlur(_f,(0,0),2.5)
def floco(c,x,y,r):
    k=r*S/26;n=int(65*k)+4;X,Y=x*S-n/2,y*S-n/2;fx,fy=X-math.floor(X),Y-math.floor(Y);M=np.array([[k,0,n/2-32*k+fx],[0,k,n/2-32*k+fy]],np.float32)
    M2=cv2.invertAffineTransform(M);g=np.zeros((n+1,n+1,4),np.float32);q=4;big=cv2.warpAffine(_f,M*np.array([[q],[q]],np.float32),((n+1)*q,(n+1)*q));g=cv2.resize(big,(n+1,n+1),interpolation=cv2.INTER_AREA);over(c,g,math.floor(X),math.floor(Y),.9)
def fio(c,pts,l,al):
    p=(np.array(pts)*S*8).astype(int);n=len(p);o=np.zeros((W,W,4),np.float32)
    for cor,f in(((.10,.01,.06),1.0),((.42,.06,.26),.74),((.92,.30,.62),.34),((1,.85,.96),.10)):
        for i in range(n-1):
            g=max(1,int(round(l*S*f*(math.sin(math.pi*min(1,(i+1)/n*.93+.04))**.6))));cv2.line(o,tuple(map(int,p[i])),tuple(map(int,p[i+1])),(*cor,1.),g,cv2.LINE_AA,3)
    over(c,o,0,0,al)
def quadro(t):
    c=bg0.copy()
    # golpes: 1 Eremir 3.0 | 2 Elaor 5.7 | 3 mago 7.5 | 4 choque 10.0 | conexao 10.9-12.0
    i1,i2,i3,i4=3.0,5.7,7.5,10.15
    tens=e(t,8.2,9.6)*(1-e(t,10.4,11.2));c*=(1-.18*tens);
    if t>12:c=c*(1+.05*e(t,12,13.4))
    # neve fina que cai de verdade (longe)
    for a in NV[:30]:
        y=(a[1]*900+t*(26+34*a[2]))%800-20;x=(a[0]*820+14*math.sin(t*.8+a[3]*6)-t*9*a[4])%800-15;floco(c,x,y,.7+1.1*a[2])
    vivo=t<11.95
    carga1=e(t,1.2,2.35)*(t<2.45);carga4=e(t,8.3,9.5)*(t<9.65)
    d2=pulso(t,i2,.07,.5);d3=pulso(t,i3,.07,.5);d4=pulso(t,i4,.08,.9)
    solta=pulso(t,2.38,.10,.5)+pulso(t,9.58,.1,.4)
    falha=e(t,10.9,11.9);tr=math.sin(t*47)*1.6*falha*(t<11.95)
    if vivo:
        luz(c,384,470,210,(.55,.12,.45),.30*(carga1+carga4*1.3))
        boneco(c,'er',384,590,t,0,inc=-5*(carga1+carga4)+9*solta+10*(d2+d3)*-.6-12*d4+tr,dx=tr*.4,dy=-3*d4+14*e(t,11.45,11.95),flash=max(d2*.9,d3*.9,d4),cor=(.6,.85,1) if d2 else (1,.75,.35),vento=1+1.6*(carga1+carga4)+falha)
        ap=1-e(t,11.0,11.5);luz(c,*CR,46,(1,.15,.2),(.30+.12*math.sin(t*5))*ap+.5*(carga1+carga4))
    else:
        u=e(t,11.95,12.35);boneco(c,'ej',388,603,t,0,inc=-2+2*u,vento=.5,dy=-10*(1-u),esc=1.05-.05*u)
    # conexao do mago: fios de sombra que saem da cabeca e somem na noite
    if 10.75<t<12.2:
        cr=e(t,10.75,11.25);rom=e(t,11.55,12.1);al=1-e(t,11.95,12.2)
        for j in range(5):
            A=(384+(j-2)*7,338+abs(j-2)*4);B=(700+j*16,40+j*22);pts=[]
            a0,a1=rom*(.45+.1*j),cr*(1-.0*rom)
            for q in np.linspace(a0,max(a1,a0+.01),34):
                x=A[0]+(B[0]-A[0])*q;y=A[1]+(B[1]-A[1])*q**.8-40*math.sin(q*3.14);w=math.sin(q*9+t*7+j*1.7)*(5+13*q)*(1+rom);pts.append((x+w*.5,y+w))
            fio(c,pts,13-abs(j-2)*2.2,al)
        luz(c,384,345,60,(.6,.2,.8),.45*(1-e(t,11.5,11.9)))
    # bolas que passam atras dos magos da frente
    # Elaor: agua nasce na ponta do cajado
    k=e(t,4.35,5.1)
    if 4.35<t<5.15:luz(c,*EL,70,(.3,.7,1),.5*k);
    if 6.15<t<6.95:luz(c,*MA,70,(1,.6,.2),.5*e(t,6.15,6.9))
    h1=pulso(t,i1,.07,.8)
    c2=pulso(t,4.3,.7,.1)+carga4*.8;s2=pulso(t,5.12,.1,.5)+pulso(t,9.58,.1,.5);c3=pulso(t,6.1,.7,.1)+carga4*.8;s3=pulso(t,6.95,.1,.5)+pulso(t,9.58,.1,.5)
    boneco(c,'mago',158,752,t,1.3,inc=-5*c3+11*s3-13*h1,dx=-7*h1+4*s3,flash=h1*.8,cor=(.8,.5,1),vento=1+1.5*h1)
    boneco(c,'elaor',608,752,t,3.1,inc=4*c2-11*s2+12*h1,dx=7*h1-4*s2,flash=h1*.8,cor=(.8,.5,1),vento=1+1.5*h1)
    ex,mx=4*c2-11*s2,-5*c3+11*s3
    def nasce(a,b):return e(t,a,b)
    # golpe 1: bola roxa, nasce no cristal, cresce no caminho, explode entre os dois
    if 1.25<t<i1:
        x,y,v,q=voo(t,2.42,i1,(CR[0]-4*carga1,CR[1]-14),(384,640),18);bola(c,'fv_bolaa',t,x,y,6+34*nasce(1.25,2.35)+88*q,v if t>2.5 else None,'fv_cometaa')
    if i1<=t<i1+.8:luz(c,384,640,330,(.6,.25,.9),.55*pulso(t,i1,.05,.5))
    boom(c,'fv_fogoa',t,i1,384,628,470,.85)
    if 4.35<t<i2:
        x,y,v,q=voo(t,5.15,i2,(EL[0]+ex,EL[1]-6),PEITO,26);bola(c,'fv_orbe',t,x,y,5+36*nasce(4.35,5.1)+30*q)
    if i2<=t:luz(c,*PEITO,200,(.4,.75,1),.5*pulso(t,i2,.05,.45))
    boom(c,'fv_agua',t,i2,384,446,270)
    if 6.15<t<i3:
        x,y,v,q=voo(t,6.98,i3,(MA[0]+mx,MA[1]-6),PEITO,22);bola(c,'fv_bola',t,x,y,5+36*nasce(6.15,6.9)+30*q,v if t>7.03 else None,'fv_cometa')
    if i3<=t:luz(c,*PEITO,200,(1,.65,.25),.5*pulso(t,i3,.05,.45))
    boom(c,'fv_fogo',t,i3,384,440,290)
    # golpe 4: os tres ao mesmo tempo, choque no meio
    M=(384,478)
    if 8.35<t<i4:
        x,y,v,q=voo(t,9.62,10.0,(CR[0]-4*carga4,CR[1]-16),(M[0]-2,M[1]-44),6);bola(c,'fv_bolaa',t,x,y,6+62*nasce(8.35,9.5)+22*q)
        x,y,v,q=voo(t,9.62,10.0,(EL[0]+ex,EL[1]-6),(M[0]+34,M[1]+16),10);bola(c,'fv_orbe',t,x,y,5+50*nasce(8.35,9.5)+18*q)
        x,y,v,q=voo(t,9.62,10.0,(MA[0]+mx,MA[1]-6),(M[0]-36,M[1]+16),10);bola(c,'fv_bola',t,x,y,5+50*nasce(8.35,9.5)+18*q,v if 9.66<t<9.95 else None,'fv_cometa')
        luz(c,*M,160,(1,.85,.9),.7*e(t,9.95,i4))
    boom(c,'fv_fogoa',t,i4,384,462,330,.8);boom(c,'fv_agua',t,i4+.03,430,470,300,.8);boom(c,'fv_fogo',t,i4+.06,340,470,320,.85)
    if t>=i4:luz(c,*M,380,(1,.95,.95),.38*pulso(t,i4,.04,.5))
    if 11.85<t<12.6:boom(c,'fv_fogoa',t,11.85,384,520,230,.6)
    # o anel brilha na mao
    an=pulso(t,12.9,.5,1.2)
    if an:
        R=(158+ (790-470)*388/1565,752-(1616-674)*388/1565);luz(c,*R,40,(1,.95,.8),.8*an);l=17*an
        for a in(0,90):
            dx,dy=(l,0) if a==0 else(0,l);p=np.array([(R[0]-dx,R[1]-dy),(R[0]+(1.4 if a else 0),R[1]+(0 if a else 1.4)),(R[0]+dx,R[1]+dy),(R[0]-(1.4 if a else 0),R[1]-(0 if a else 1.4))])*S*8;cv2.fillConvexPoly(c,p.astype(int),(1,1,1),cv2.LINE_AA,3)
    for a in NV[30:]:
        y=(a[1]*900+t*(70+50*a[2]))%820-20;x=(a[0]*820+22*math.sin(t*.9+a[3]*6)-t*16*a[4])%800-15;floco(c,x,y,1.6+1.3*a[2])
    # camera: aproximacao lenta e tremor curto no impacto
    z=1.0+.05*e(t,.2,2.6)*(1-e(t,3.6,5))+.07*e(t,8.3,9.8)*(1-e(t,10.6,11.4))+.16*e(t,11.6,13.6);tm=sum(pulso(t,i,.03,.4)*f for i,f in((i1,6),(i2,3),(i3,3),(i4,9)))
    cx,cy=384,384+ (90*e(t,11.6,13.6));A=np.array([[z,0,(384-cx*z)*S+tm*math.sin(t*71)],[0,z,(384-cy*z)*S+tm*math.cos(t*63)]],np.float32);mn=(z-1)
    A[1,2]=min(0,max(A[1,2],W-W*z)) if mn>.012 else A[1,2]
    return cv2.warpAffine(c,A,(W,W),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
if __name__=='__main__':
    cv2.setNumThreads(1);i,n=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('qf',exist_ok=True)
    fr=[int(float(x)*FPS) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(int(DUR*FPS))
    for k in list(fr)[i::n]:cv2.imwrite(f'qf/{k:04d}.jpg',np.clip(quadro(k/FPS)*255,0,255).astype('uint8'),[1,95])
