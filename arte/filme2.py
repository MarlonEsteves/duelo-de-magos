import numpy as np,cv2,sys,math,os
from PIL import Image
FPS=30;DUR=17.9;S=1080/768;W=1080;G='/home/user/duelo/arte/'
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

import bracos
from nevoa_cor import pinta
PC={}
for n,h,lz in(('mago',388,(1.16,1.1,1.06)),('elaor',392,(1.08,1.05,1.1)),('er',285,(1.06,1.02,1.08))):
    pc,pt=bracos.sep(n);H=pc['base'].shape[0];k=h*S/H;o={}
    for q,v in pc.items():
        v=v/255;v[...,:3]=v[...,2::-1]*v[...,3:]*np.array(lz[::-1],np.float32);v[...,:3]=np.minimum(v[...,:3],v[...,3:]);o[q]=cv2.resize(v,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    PC[n]=(o,{q:(p[0]*k,p[1]*k) for q,p in pt.items()},k)
PT={'mago':(868,52),'elaor':(823,138),'er':(106,132)}
AN={'mago':(778,612),'elaor':(0,0),'er':(0,0)}
def lanca(c,n,cx,py,t,fase,th=0,ph=0,th2=0,inc=0,dx=0,dy=0,flash=0,cor=(1,1,1),vento=1,so=False):
    """boneco articulado; devolve a ponta do cajado e o anel no mundo"""
    pc,pt,k=PC[n];h,w=pc['base'].shape[:2];P=int(130*S);W2,H2=w+2*P,h+P;X0=(cx+dx)*S-w/2-P;Y0=(py+dy)*S-H2
    sub=np.array([[1,0,P+X0-math.floor(X0)],[0,1,P+Y0-math.floor(Y0)]],np.float64);hom=lambda M:np.vstack([M,[0,0,1]])
    resp=1+.006*math.sin(t*1.9+fase);C=np.array([[1,-inc*S/h,inc*S],[0,resp,h*(1-resp)],[0,0,1]])   # inclina a partir dos pes
    base=hom(sub)@C;A=hom(bracos.rot(pt['ombro'],th+.5*math.sin(t*1.7+fase)));p=np.array([*pt['pulso'],1.]);d=(A@p-p)[:2];B=bracos.rot(pt['pulso'],ph);B[:,2]+=d;B=hom(B)
    def mundo(q):v=base@B@np.array([q[0]*k,q[1]*k,1.]);return((v[0]+math.floor(X0))/S,(v[1]+math.floor(Y0))/S)
    if so:return mundo(PT[n]),mundo(AN[n])
    o=np.zeros((H2+2,W2+2,4),np.float32)
    def bota(a,M):
        M=(base@M)[:2].astype(np.float32);q=cv2.warpAffine(a,M,(W2+2,H2+2),flags=cv2.INTER_CUBIC);q=np.clip(q,0,1);o[:]=o*(1-q[...,3:])+q
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);v=1-yy/h;u=xx/w;pano=np.clip((v-.07)/.10,0,1)*np.clip((.55-v)/.3,0,1);bor=np.clip(np.abs(u-.42)*2.4,0,1)
    on=(np.sin(t*2.3+fase+v*7+u*3)*2.4*vento+1.6*(vento-1))*pano*bor*S;I=np.eye(3)
    bs=cv2.remap(pc['base'],xx-on,yy,cv2.INTER_LINEAR,borderValue=0)
    if n=='er':bota(pc['manga'],A);bota(bs,I);bota(pc['caj'],B);bota(pc['mao'],hom(bracos.rot(pt['ombro2'],th2)))
    else:bota(pc['caj'],B);bota(pc['manga'],A);bota(bs,I)
    if flash>0:
        cr=np.array(cor[::-1],np.float32);o[...,:3]=np.minimum(o[...,:3]*(1+.5*flash*cr)+o[...,3:]*cr*.13*flash,o[...,3:])
    sw=int(w*.9);sh=int(h*.085);s=np.zeros((sh*3,int(sw*1.5),4),np.float32);cv2.ellipse(s,(s.shape[1]//2,s.shape[0]//2),(sw//2,sh//2),0,0,360,(.05*.55,.03*.55,.06*.55,.55),-1);s=cv2.GaussianBlur(s,(0,0),sh*.25);over(c,s,(cx+dx)*S-s.shape[1]/2+w*.05,py*S-s.shape[0]/2-sh*.25)
    over(c,o,math.floor(X0),math.floor(Y0));return mundo(PT[n]),mundo(AN[n])
def risco(c,x,y,vx,vy,l,g,cor,al):
    n=math.hypot(vx,vy)+1e-5;vx/=n;vy/=n;p=np.array([(x+vx*l*.3,y+vy*l*.3),(x-vy*g,y+vx*g),(x-vx*l,y-vy*l),(x+vy*g,y-vx*g)])*S
    x0,y0=np.floor(p.min(0)).astype(int)-2;w,h=(np.ceil(p.max(0)).astype(int)+3-(x0,y0));o=np.zeros((h,w,4),np.float32);cv2.fillConvexPoly(o,((p-(x0,y0))*16).astype(int),(*cor[::-1],1),cv2.LINE_AA,4);over(c,o,x0,y0,al)
def estilhaco(c,t,t0,x,y,cores,n,sem,f=1,g=520):
    q=t-t0
    if not 0<=q<1.25:return
    r=np.random.default_rng(sem).random((n,6))
    for a in r:
        vida=.45+.75*a[0]
        if q>vida:continue
        an=-math.pi*(.02+.96*a[1]);v=(170+330*a[2])*f;vx=math.cos(an)*v;vy=math.sin(an)*v;fr=(1-math.exp(-q*2.2))/2.2
        px,py_=x+vx*fr,y+vy*fr+.5*g*q*q;k=1-q/vida;risco(c,px,py_,vx*math.exp(-q*2.2),vy*math.exp(-q*2.2)+g*q,4+13*k*a[3]+2,(.8+1.9*a[4])*min(1,k*2.2),cores[int(a[5]*len(cores))],min(1,k*2.5))
def junta(c,t,a,b,x,y,cores,sem,R=78):
    if not a<t<b:return
    for z in np.random.default_rng(sem).random((26,4)):
        q=((t-a)*(.9+.5*z[1])+z[0])%1;an=z[2]*6.283+q*1.6;r=R*(1-q)**1.4*(.5+.5*z[3]);k=min(1,q*4)*min(1,(t-a)*3);risco(c,x+math.cos(an)*r,y+math.sin(an)*r,-math.cos(an),-math.sin(an),3+6*q,.9+1.1*q,cores[int(z[3]*len(cores))],k)
RX=((.78,.45,1),(.5,.16,.85),(.95,.8,1),(.2,.06,.35));AZ=((.55,.85,1),(.9,.98,1),(.15,.5,.95));FG=((1,.62,.15),(1,.9,.5),(.95,.3,.08))
def quadro(t):
    c=bg0.copy();i1,i2,i3,i4=3.0,5.9,7.9,10.55;L4=10.02
    tens=e(t,8.6,10)*(1-e(t,10.9,11.6))+.55*e(t,10.9,11.6)*(1-e(t,14.1,15.7));c*=(1-.2*tens)
    if t>14:c=c*(1+.07*e(t,14.5,16.3))
    for a in NV[:30]:
        y=(a[1]*900+t*(26+34*a[2]))%800-20;x=(a[0]*820+14*math.sin(t*.8+a[3]*6)-t*9*a[4])%800-15;floco(c,x,y,.7+1.1*a[2])
    nev=None;fn=f'nv/{int(round((t-.5)*FPS)):04d}.npz'
    if os.path.exists(fn):nev=pinta(np.load(fn)['d'],t=t-.5)
    # tempos de cada corpo: prepara devagar, solta rapido, volta com calma
    def golpe(a,s):return e(t,a,s-.12)*(1-e(t,s-.02,s+.16)),pulso(t,s-.02,.14,.75)
    p1,s1=golpe(1.1,2.42);p4,s4=golpe(8.6,L4);e2,z2=golpe(4.3,5.32);e4,z4=golpe(8.7,L4);m2,y2=golpe(6.4,7.32);m4,y4=golpe(8.7,L4)
    h1=pulso(t,i1,.06,.9);d2=pulso(t,i2,.06,.6);d3=pulso(t,i3,.06,.6);d4=pulso(t,i4,.06,1.0);perde=e(t,11.1,12.0);tr=math.sin(t*41)*1.1*perde
    ca=p1+p4*1.15;so=s1+s4;dor=max(d2,d3,d4*1.3);pisca=max(d2,d3,d4);er=dict(th=-30*ca+16*so+8*dor+9*perde+tr,ph=-13*ca+20*so-7*dor-4*perde,th2=27*ca-12*so-10*dor-14*perde+tr,inc=-5*ca+8*so-9*dor-5*perde+tr,dy=-4*ca-5*dor+10*e(t,12.6,13.1),vento=1+1.8*ca+1.5*dor+1.6*perde,flash=pisca*.9,cor=(.6,.85,1) if d2>.02 else (1,.75,.35))
    fra=e(t,i1+.2,i1+.7)*(1-e(t,4.2,4.6));cam=e(t,12.84,13.12)   # troca de pose por dentro da nevoa
    ced=(384,590,t,0)
    if nev is not None:over(c,nev,0,0,.9)
    if cam<1:
        luz(c,384,470,210,(.55,.12,.45),.30*ca);q=c.copy() if cam>0 else c;CRp,_=lanca(q,'er',*ced,**er)
        if cam>0:c[:]=c*cam+q*(1-cam)
        ap=1-e(t,11.0,11.8);luz(c,*CRp,46,(1,.15,.2),((.30+.12*math.sin(t*5))*ap+.5*ca)*(1-cam))
    else:CRp,_=lanca(c,'er',*ced,so=True)
    if cam>0:
        u=e(t,12.8,13.6);q=c.copy();boneco(q,'ej',388,603,t,0,inc=-3+3*u,vento=.5,dy=-12*(1-u),esc=1.06-.06*u);c[:]=c*(1-cam)+q*cam
    if nev is not None:over(c,nev,0,0,.25+.7*e(t,11.7,12.6)*(1-.45*e(t,13.4,14.1)))
    ho=dict(flash=h1*.9,cor=(.8,.5,1),vento=1+2*h1)
    am=dict(th=26*(m2+m4)-9*(y2+y4)-7*h1,ph=20*(m2+m4)*.55+17*(y2+y4)-8*h1,inc=-5*(m2+m4)+11*(y2+y4)-14*h1,dx=-8*h1+5*(y2+y4),dy=-3*(y2+y4))
    ae=dict(th=26*(e2+e4)-9*(z2+z4)-7*h1-6*fra,ph=19*(e2+e4)*.55+15*(z2+z4)-8*h1+5*fra,inc=3*(e2+e4)-10*(z2+z4)+13*h1+7*fra,dx=8*h1-5*(z2+z4),dy=-3*(z2+z4))
    MAp,ANp=lanca(c,'mago',158,752,t,1.3,so=True,**am);ELp,_=lanca(c,'elaor',608,752,t,3.1,so=True,**ae)
    lanca(c,'mago',158,752,t,1.3,**am,**ho);lanca(c,'elaor',608,752,t,3.1,**ae,**ho)
    def ponta(q,a,s):  # de onde saiu: guarda a ponta no instante do disparo
        return q
    nasce=lambda a,b:e(t,a,b)
    def disparo(nome,cau,a,s,im,tip,alvo,d0,d1,d2_,arco,cores,sem,lz):
        if not a<t<im:return
        junta(c,t,a,s-.05,*tip,cores,sem);luz(c,*tip,74,lz,.5*nasce(a,s)*(1-e(t,s,s+.2)))
        x,y,v,q=voo(t,s,im,tip,alvo,arco);bola(c,nome,t,x,y,d0+d1*nasce(a,s-.08)+d2_*q,v if cau and q>.06 else None,cau)
    disparo('fv_bolaa','fv_cometaa',1.25,2.44,i1,(CRp[0],CRp[1]-6),(384,640),5,36,88,18,RX,11,(.7,.3,1))
    if t>=i1:luz(c,384,640,340,(.6,.25,.9),.5*pulso(t,i1,.05,.55))
    boom(c,'fv_fogoa',t,i1,384,628,480,.85);estilhaco(c,t,i1+.02,384,640,RX,70,21,1.15)
    disparo('fv_orbe',None,4.45,5.34,i2,(ELp[0],ELp[1]),PEITO,5,38,32,78,AZ,12,(.3,.7,1))
    if t>=i2:luz(c,*PEITO,210,(.4,.75,1),.45*pulso(t,i2,.05,.5))
    boom(c,'fv_agua',t,i2,384,446,280);estilhaco(c,t,i2+.02,384,440,AZ,60,22)
    disparo('fv_bola','fv_cometa',6.5,7.34,i3,(MAp[0],MAp[1]),PEITO,5,38,32,66,FG,13,(1,.6,.2))
    if t>=i3:luz(c,*PEITO,210,(1,.65,.25),.45*pulso(t,i3,.05,.5))
    boom(c,'fv_fogo',t,i3,384,440,300);estilhaco(c,t,i3+.02,384,440,FG,60,23)
    M=(384,478);ic=10.4
    if t<i4:
        disparo('fv_bolaa',None,8.75,L4,i4,(CRp[0],CRp[1]-6),(M[0]-2,M[1]-44),6,62,24,6,RX,14,(.7,.3,1))
        disparo('fv_orbe',None,8.75,L4,i4,(ELp[0],ELp[1]),(M[0]+36,M[1]+16),5,52,20,10,AZ,15,(.3,.7,1))
        disparo('fv_bola',None,8.75,L4,i4,(MAp[0],MAp[1]),(M[0]-36,M[1]+16),5,52,20,10,FG,16,(1,.6,.2))
        luz(c,*M,160,(1,.85,.9),.6*e(t,10.42,i4))
    boom(c,'fv_fogoa',t,i4,384,452,350,.8);boom(c,'fv_agua',t,i4+.03,436,470,310,.8);boom(c,'fv_fogo',t,i4+.06,334,470,330,.85)
    for z,(co,sm) in enumerate(((RX,24),(AZ,25),(FG,26))):estilhaco(c,t,i4+.02,384+(-20,24,-30)[z],470,co,55,sm,1.25)
    if t>=i4:luz(c,*M,380,(1,.95,.95),.36*pulso(t,i4,.04,.5))
    an=pulso(t,15.8,.5,1.3)
    if an:
        R=ANp;luz(c,*R,40,(1,.95,.8),.8*an);l=17*an;risco(c,*R,1,0,l,1.5,(1,1,1),1);risco(c,*R,-1,0,l,1.5,(1,1,1),1);risco(c,*R,0,1,l,1.5,(1,1,1),1);risco(c,*R,0,-1,l,1.5,(1,1,1),1)
    for a in NV[30:]:
        y=(a[1]*900+t*(70+50*a[2]))%820-20;x=(a[0]*820+22*math.sin(t*.9+a[3]*6)-t*16*a[4])%800-15;floco(c,x,y,1.6+1.3*a[2])
    z=1.0+.05*e(t,.2,2.6)*(1-e(t,3.8,5))+.08*e(t,8.6,10.1)*(1-e(t,10.9,11.7))+.17*e(t,13.7,16.3);tm=sum(pulso(t,i,.03,.45)*f for i,f in((i1,7),(i2,3.5),(i3,3.5),(i4,11)))
    cy=384+90*e(t,13.7,16.3);A=np.array([[z,0,(384-384*z)*S+tm*math.sin(t*71)],[0,z,(384-cy*z)*S+tm*math.cos(t*63)]],np.float32)
    if z-1>.012:A[1,2]=min(0,max(A[1,2],W-W*z))
    return cv2.warpAffine(c,A,(W,W),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
if __name__=='__main__':
    cv2.setNumThreads(1);i,n=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('qf',exist_ok=True)
    fr=[int(float(x)*FPS) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(int(DUR*FPS))
    for k in list(fr)[i::n]:cv2.imwrite(f'qf/{k:04d}.jpg',np.clip(quadro(k/FPS)*255,0,255).astype('uint8'),[1,95])
