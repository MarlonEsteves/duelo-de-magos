import numpy as np,cv2,sys,math,os
from PIL import Image
FPS=60;DUR=18.0;S=1080/768;W=1080;G='/home/user/duelo/arte/'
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

# ---- tempos ----
TS1,I1=2.42,2.76          # Eremir solta / acerta os dois
TS2,I2=5.32,5.68          # Elaor: torrente de agua
TS3,I3=7.5,7.76           # mago: fogo
TS4,I4,I5=10.15,10.15,10.5 # os dois juntos / chegam na barreira / a barreira quebra
NO=.5                    # atraso da nevoa
ALM,ALE=(203,492),(563,492)
def corpos(t):
    def golpe(a,s,fim=0):return e(t,a,s-.12)*(1-e(t,s-.02,s+.16)),max(pulso(t,s-.02,.14,.75),(e(t,s-.02,s+.14)*(1-e(t,fim,fim+.5))) if fim else 0)
    p1,s1=golpe(1.1,TS1);e2,z2=golpe(4.3,TS2);e4,z4=golpe(8.8,TS4);m2,y2=golpe(6.6,TS3);m4,y4=golpe(8.8,TS4)
    h1=pulso(t,I1,.06,1.0);d2=pulso(t,I2,.08,.9);d3=pulso(t,I3,.06,.8);d5=pulso(t,I5,.06,1.1);perde=e(t,11.1,12.0)
    seg=e(t,9.3,10.2)*(1-e(t,I5-.02,I5+.1));tr=math.sin(t*41)*(1.1*perde+1.0*seg);dor=max(d2,d3,d5*1.3);ca=p1;so=s1
    er=dict(th=-30*ca+16*so+8*dor+9*perde-12*seg+tr,ph=-13*ca+20*so-7*dor-4*perde+14*seg,th2=27*ca-12*so-10*dor-14*perde+22*seg+tr,inc=-5*ca+8*so-10*dor-5*perde-5*seg+tr,dy=-4*ca-6*dor+10*e(t,12.6,13.1),vento=1+1.8*ca+1.8*dor+1.6*perde+2.4*seg,flash=max(d2,d3,d5)*.9,cor=(.6,.85,1) if d2>.02 else (1,.75,.35))
    fra=e(t,I1+.25,I1+.8)*(1-e(t,4.2,4.6));f=m4+y4*0;trm=math.sin(t*37)*.5*y4*(1 if t>TS4 else 0)
    am=dict(th=26*(m2+m4)-9*(y2+y4)-9*h1+trm*0,ph=20*(m2+m4)*.55+17*(y2+y4)-9*h1,inc=-5*(m2+m4)+11*(y2+y4)-19*h1,dx=-13*h1+5*(y2+y4),dy=-3*(y2+y4),vento=1+2.6*h1+1.2*y4,flash=h1*.55,cor=(.8,.5,1))
    ae=dict(th=26*(e2+e4)-9*(z2+z4)-9*h1-6*fra,ph=19*(e2+e4)*.55+15*(z2+z4)-9*h1+5*fra,inc=3*(e2+e4)-10*(z2+z4)+18*h1+7*fra,dx=13*h1-5*(z2+z4),dy=-3*(z2+z4),vento=1+2.6*h1+1.2*z4,flash=h1*.55,cor=(.8,.5,1))
    return er,am,ae,ca,seg,perde
PE=(384,590);PM=(158,752);PL=(608,752)
def ponta(n,t):
    er,am,ae,*_=corpos(t)
    if n=='er':p=lanca(None,'er',*PE,t,0,so=True,**er)[0];return p[0],p[1]-4
    if n=='mao':z=e(t,1.1,TS1-.12)*(1-e(t,TS1-.02,TS1+.16));return 462+8*z,424-16*z
    return lanca(None,'mago',*PM,t,1.3,so=True,**am)[0] if n=='mago' else lanca(None,'elaor',*PL,t,3.1,so=True,**ae)[0]
def bez(a,b,c,q):return tuple((1-q)**2*a[i]+2*q*(1-q)*b[i]+q*q*c[i] for i in(0,1))

# ---- cometas e explosoes pintados, com as chamas correndo para tras ----
def endireita(n,cab,cauda,esc=.62):
    a=cv2.imread(n).astype(np.float32)/255;ang=math.degrees(math.atan2(cab[1]-cauda[1],cab[0]-cauda[0]));M=cv2.getRotationMatrix2D(cab,ang,esc);hx,hy=900,210;M[:,2]+=(hx-cab[0],hy-cab[1]);b=cv2.warpAffine(a,M,(1060,420),flags=cv2.INTER_AREA);return b
def solido(b,esc=0.0):
    """tira do preto: o brilho vira opacidade; esc = corpo escuro atras das chamas"""
    m=b.max(2);al=np.clip((m-.035)/.26,0,1);al=al*al*(3-2*al)
    if esc:
        z=cv2.GaussianBlur(al,(0,0),9);z=np.clip((z-.10)*3.2,0,1)*esc;o=b+(np.array((.16,.03,.09),np.float32)*(z*(1-al))[...,None]);al=np.maximum(al,z);b=o
    return np.dstack([np.minimum(b,al[...,None]),al]).astype(np.float32)
def miolo(b,hx,hy,R,cor):
    """a cabeca deixa de ser branco chapado: brasa no miolo, cor forte na borda"""
    y,x=np.mgrid[0:b.shape[0],0:b.shape[1]].astype(np.float32);d=np.hypot(x-hx,y-hy)/R;k=np.clip((d-.35)/.75,0,1)*np.clip((b.min(2)-.45)/.4,0,1);k=k[...,None]*.9;return b*(1-k)+b.max(2,keepdims=True)*np.array(cor[::-1],np.float32)*k
CM={'fg':solido(miolo(endireita('cf1_1.png',(1175,264),(0,470)),900,210,62,(1,.84,.30))),
    'az':solido(miolo(endireita('ca1_1.png',(1187,231),(0,455)),900,210,62,(.55,.93,1))),
    'rx':solido(miolo(endireita('cr1_2.png',(1177,254),(0,488)),900,210,50,(.90,.62,1)),.9)}
_rn=np.random.default_rng(9)
def _tira(kx,ky):
    a=cv2.resize(_rn.random((ky,kx)).astype(np.float32),(2048,420),interpolation=cv2.INTER_CUBIC);b=a[:,:256].copy();w=np.linspace(0,1,256,dtype=np.float32)[None];a[:,-256:]=a[:,-256:]*(1-w)+b[:,::1]*w;return a*2-1
RA,RB,RC=_tira(26,7),_tira(60,16),_tira(34,12)
yy_,xx_=np.mgrid[0:420,0:1060].astype(np.float32)
def fatia(R,d):return np.take(R,(np.arange(1060)+int(d))%2048,axis=1)
def cometa(c,n,t,x,y,dx,dy,k,ini=None,fim=None,enc=1.0,al=1.0):
    """cabeca em (x,y) indo na direcao (dx,dy); k=tamanho; ini/fim = onde nasce e onde bate"""
    if k<=.01:return
    a=CM[n];u=np.clip((900-xx_)/900,0,1);v=t*1500
    ox=fatia(RA,v)*60*u+fatia(RB,v*1.5)*22*u;oy=fatia(RC,v*.9)*(5+30*u)+fatia(RB,v*1.3)*(2+9*u)
    if n=='az':ox*=.7;oy*=.55
    q=cv2.remap(a,xx_+ox,yy_+oy,cv2.INTER_LINEAR,borderValue=0)
    som=np.clip((1.12-u*1.12+.22*fatia(RB,v*1.2)*np.clip(u*2,0,1))*4,0,1)   # cauda termina em pontas
    L=math.hypot(dx,dy)+1e-6;dx/=L;dy/=L
    if ini is not None:
        ate=((x-ini[0])*dx+(y-ini[1])*dy)/(k*enc);som=som*np.clip((ate+14-(900-xx_)+16*fatia(RB,v))/34,0,1)
    if fim is not None:
        ate=((fim[0]-x)*dx+(fim[1]-y)*dy)/(k*enc);som=som*np.clip((ate+24-(xx_-900)+16*fatia(RB,v))/34,0,1)
    q=q*(som*al)[...,None];kS=k*S;cs=np.array([[dx*kS*enc,-dy*kS],[dy*kS*enc,dx*kS]])
    if dx<0:cs[:,1]*=-1
    pts=(cs@np.array([[-900,160,-900,160],[-210,-210,210,210]])).T+(x*S,y*S);x0,y0=np.floor(pts.min(0)).astype(int);x1,y1=np.ceil(pts.max(0)).astype(int);x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,W),min(y1,W)
    if x1-x0<2 or y1-y0<2:return
    M=np.hstack([cs,(np.array([x*S-x0,y*S-y0])-cs@np.array([900,210]))[:,None]]);o=cv2.warpAffine(q,M.astype(np.float32),(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA if kS<.5 else cv2.INTER_LINEAR);over(c,np.clip(o,0,1),x0,y0)
EX={}
def prepara():
    for n,f,cor,es in(('fg',EFG,(1,.86,.36),0),('az',EAZ,(.6,.94,1),0),('rx',ERX,(.9,.66,1),.95)):
        a=cv2.imread(f[0]).astype(np.float32)/255;a=cv2.resize(a,(832,832));M=np.float32([[1,0,416-f[1]],[0,1,416-f[2]]]);a=cv2.warpAffine(a,M,(832,832));EX[n]=solido(miolo(a,416,416,90,cor),es)
YE,XE=np.mgrid[0:832,0:832].astype(np.float32);RE=np.hypot(XE-416,YE-416)+1e-3;AE=np.arctan2(YE-416,XE-416);UE=(XE-416)/RE;VE=(YE-416)/RE
NE=cv2.resize(_rn.random((26,26)).astype(np.float32),(832,832),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(_rn.random((62,62)).astype(np.float32),(832,832),interpolation=cv2.INTER_CUBIC)*.4
RM=cv2.resize(_rn.random((14,48)).astype(np.float32),(1024,1024),interpolation=cv2.INTER_CUBIC)*2-1;RM=RM*.5+RM[:,::-1]*.5
def explode(c,n,t,t0,x,y,d,ang=0,dur=.85,al=1.0,ex=1.0):
    """estouro pintado: abre num tranco, as linguas correm para fora e ele se rasga do centro para a borda"""
    q=(t-t0)/dur
    if not 0<=q<1:return
    ab=1-(1-min(1,q*2.1))**3;esc=(.30+.62*ab+.16*q);r=RE/esc
    nn=cv2.remap(RM,((AE/6.2832+.5)*1023),(r*1.1-q*520)%1023,cv2.INTER_LINEAR);r2=r+nn*(8+34*q);w=.05*nn
    px=416+(UE*np.cos(w)-VE*np.sin(w))*r2;py=416+(VE*np.cos(w)+UE*np.sin(w))*r2
    o=cv2.remap(EX[n],px,py,cv2.INTER_LINEAR,borderValue=0)
    ras=np.clip((q-.30)/.70,0,1);lim=ras*1.75-.28-.55*np.clip(r/390,0,1)*(1-ras*.6);o=o*np.clip((NE-lim)/.07,0,1)[...,None]*al
    if q<.16:o[...,:3]=np.minimum(o[...,:3]*(1+.8*(1-q/.16)),o[...,3:])
    k=d*S/832;M=cv2.getRotationMatrix2D((416,416),-ang,k);M=M.astype(np.float64);D=np.array([[ex,0],[0,1]])
    n2=int(d*S*max(1,ex)*1.02)+4;M[:,2]+=n2/2-416;over(c,np.clip(cv2.warpAffine(o,M.astype(np.float32),(n2,n2),flags=cv2.INTER_AREA),0,1),x*S-n2/2,y*S-n2/2)
def jorra(c,t,t0,x,y,dx,dy,cores,n,sem,f=1,g=420,ab=1.1):
    """faiscas que seguem na direcao do golpe"""
    q=t-t0
    if not 0<=q<1.1:return
    a0=math.atan2(dy,dx)
    for a in np.random.default_rng(sem).random((n,6)):
        vida=.3+.7*a[0]
        if q>vida:continue
        an=a0+(a[1]-.5)*2*ab;v=(200+460*a[2])*f;vx,vy=math.cos(an)*v,math.sin(an)*v;h=math.exp(-q*3);fr=(1-h)/3;k=1-q/vida;risco(c,x+vx*fr,y+vy*fr+.5*g*q*q,vx*h,vy*h+g*q,5+20*k*a[3],(.8+2.0*a[4])*min(1,k*2.2),cores[int(a[5]*len(cores))],min(1,k*2.5))
EFG=('ef1_1.png',423,443);EAZ=('ea1_1.png',431,443);ERX=('er1_1.png',413,431)
LZ={'rx':(.62,.28,1),'fg':(1,.58,.2),'az':(.3,.7,1)};CO={'rx':RX,'fg':FG,'az':AZ}
# golpes: quem, cor, comeca a juntar, solta, acerta, alvo, tamanho na saida e na chegada, tamanho do estouro
GO=[('er','rx',1.2,TS1,I1,ALM,.15,.34,250),('mao','rx',1.2,TS1,I1,ALE,.15,.34,250),('elaor','az',4.45,TS2,I2,PEITO,.38,.28,300),('mago','fg',6.65,TS3,I3,PEITO,.38,.29,310),
    ('mago','fg',8.95,TS4,I5,(376,446),.50,.38,0),('elaor','az',8.95,TS4,I5,(392,446),.50,.38,0)]
SAI={}
BOLA=os.environ.get('BOLA','1')=='1'
BN={'rx':'fv_bolaa','fg':'fv_bola','az':'fv_orbe'}
_sv={}
def viva(n):
    """bola do jogo com cor mais forte e miolo mais quente"""
    if n not in _sv:
        o=[]
        for a in sheet(BN[n],4,3):
            a=a.copy();al=a[...,3:];c=a[...,:3]/np.maximum(al,1e-3);m=c.mean(2,keepdims=True);c=np.clip(m+(c-m)*(1.45 if n!='rx' else 1.25),0,1);c=np.clip(c*(1.16 if n!='rx' else 1.25),0,1);h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot(x-w/2,y-h/2)/(w/2)
            k=(np.clip(1-d/(.42 if n!='rx' else .5),0,1)**1.2)[...,None];q=np.array({'fg':(1,.97,.72),'az':(.80,1,1),'rx':(.80,.42,1)}[n][::-1],np.float32);c=1-(1-c)*(1-k*.8*q);o.append(np.dstack([c*al,al]).astype(np.float32))
        _sv[n]=o
    return _sv[n]
def esfera(c,n,t,x,y,d):
    """bola cheia, girando rapido, com miolo em brasa"""
    if d<3:return
    luz(c,x,y,d*1.3,LZ[n],.8);spr(c,viva(n)[int(t*26)%12],x,y,d*(1+.05*math.sin(t*57)),(t*-540)%360 if n!='az' else (t*260)%360)
def golpes(c,t,frente):
    for z,(q,n,a,s,im,alvo,k0,k1,d) in enumerate(GO):
        if t<a:continue
        if t<s+.03 and frente==(q in('er','mao')):    # brasa viva na ponta do cajado
            p=ponta(q,t);g=e(t,a,s-.1)*(1-.0);junta(c,t,a,s-.04,*p,CO[n],11+z,R=84);esfera(c,n,t,p[0],p[1],(k0*205 if n!='rx' else 52)*(.12+.88*g)*(1+.04*math.sin(t*31))) if BOLA else cometa(c,n,t*.55,p[0],p[1]+2,.12*math.sin(t*7),1,(k0*(.25+.75*g)*.72 if n!='rx' else .34*(.3+.7*g)*.72)*(1+.05*math.sin(t*31)),enc=.30)
        if not frente and s<=t<im+.34:
            if z not in SAI:SAI[z]=ponta(q,s+.01)
            o=SAI[z];u=(t-s)/(im-s);dx,dy=alvo[0]-o[0],alvo[1]-o[1];k=k0+(k1-k0)*min(1,u)
            if BOLA:
                if u<1:esfera(c,n,t,o[0]+dx*u,o[1]+dy*u,k*(225 if n!='rx' else 300))
            else:cometa(c,n,t,o[0]+dx*u,o[1]+dy*u,dx,dy,k,ini=o,fim=alvo if u>.6 else None,enc=.92 if n!='fg' else .85)
def quadro(t):
    c=bg0.copy();er,am,ae,ca,seg,perde=corpos(t)
    tens=e(t,8.8,10)*(1-e(t,10.9,11.7))+.55*e(t,11.0,11.7)*(1-e(t,14.1,15.7));c*=(1-.26*tens-.12*(e(t,1.1,2.3)*(1-e(t,3.1,4))+e(t,4.4,5.2)*(1-e(t,6,6.6))+e(t,6.7,7.4)*(1-e(t,8,8.7))))
    if t>14.5:c=c*(1+.07*e(t,14.5,16.3))
    for a in NV[:30]:
        y=(a[1]*900+t*(26+34*a[2]))%800-20;x=(a[0]*820+14*math.sin(t*.8+a[3]*6)-t*9*a[4])%800-15;floco(c,x,y,.7+1.1*a[2])
    nev=None;fi=(t-NO)*30;f0=int(math.floor(fi));A_,B_=f'nv/{f0:04d}.npz',f'nv/{f0+1:04d}.npz'
    if os.path.exists(A_) and os.path.exists(B_):w=fi-f0;nev=pinta(np.load(A_)['d'].astype(np.float32)*(1-w)+np.load(B_)['d'].astype(np.float32)*w,t=t-NO)
    cam=e(t,12.84,13.12);ced=(*PE,t,0)
    if nev is not None:over(c,nev,0,0,.9)
    if cam<1:
        luz(c,384,470,210,(.55,.12,.45),.30*ca+.3*seg);q=c.copy() if cam>0 else c;CRp,_=lanca(q,'er',*ced,**er)
        if cam>0:c[:]=c*cam+q*(1-cam)
        ap=1-e(t,11.0,11.8);luz(c,*CRp,46,(1,.15,.2),((.30+.12*math.sin(t*5))*ap+.4*ca)*(1-cam))
    if cam>0:
        u=e(t,12.8,13.6);q=c.copy();boneco(q,'ej',388,603,t,0,inc=-3+3*u,vento=.5,dy=-12*(1-u),esc=1.06-.06*u);c[:]=c*(1-cam)+q*cam
    if nev is not None:over(c,nev,0,0,.25+.7*e(t,11.7,12.6)*(1-.45*e(t,13.4,14.1)))
    for z,(q,n,a,s,im,alvo,k0,k1,d) in enumerate(GO):    # cada poder ilumina a cena por onde passa
        if t<a:continue
        p=ponta(q,t);luz(c,*p,105,LZ[n],.62*e(t,a,s-.1)*(1-e(t,s,s+.2))*(.5 if z<2 else 1))
        if s<t<im:u=(t-s)/(im-s);luz(c,p[0]+(alvo[0]-p[0])*u,p[1]+(alvo[1]-p[1])*u,150,LZ[n],.6)
        luz(c,*alvo,270 if z<4 else 360,LZ[n],(.66 if z<4 else .36)*pulso(t,im,.04,.8))
    golpes(c,t,False)
    for al_,sg in((ALM,-1),(ALE,1)):
        boom(c,'fv_fogoa',t,I1,*al_,300,.75);explode(c,'rx',t,I1,*al_,330,18*sg,.6);jorra(c,t,I1,*al_,sg*.5,1,RX,46,70+sg,1)
    boom(c,'fv_agua',t,I2,*PEITO,270);explode(c,'az',t,I2,*PEITO,330,15,.65);jorra(c,t,I2,*PEITO,-1,.1,AZ,80,73,1,620,1.9)
    boom(c,'fv_fogo',t,I3,*PEITO,300,.8);explode(c,'fg',t,I3,*PEITO,340,-10,.6);jorra(c,t,I3,*PEITO,1,.1,FG,90,74,1.1,300,1.9)
    boom(c,'fv_fogoa',t,I5+.04,384,430,420,.9);explode(c,'rx',t,I5+.05,384,440,540,20,.9);explode(c,'az',t,I5+.02,412,452,430,-25,.95);boom(c,'fv_fogo',t,I5,370,452,340,.85);explode(c,'fg',t,I5,366,448,470,8,.8)
    for co,sm in((FG,75),(AZ,76),(RX,77)):jorra(c,t,I5,384,448,0,-1,co,80,sm,1.45,380,3.1)
    golpes_f=[g for g in GO]
    lanca(c,'mago',*PM,t,1.3,**am);lanca(c,'elaor',*PL,t,3.1,**ae)
    golpes(c,t,True);brasas(c,t)
    for al_,sg in((ALM,-1),(ALE,1)):jorra(c,t,I1,*al_,sg*.3,.6,RX,24,80+sg,.9,420,2.2)
    an=pulso(t,15.9,.5,1.3)
    if an:
        R=lanca(None,'mago',*PM,t,1.3,so=True,**am)[1];luz(c,*R,40,(1,.95,.8),.8*an);l=17*an
        for d in((1,0),(-1,0),(0,1),(0,-1)):risco(c,*R,*d,l,1.5,(1,1,1),1)
    for a in NV[30:]:
        y=(a[1]*900+t*(70+50*a[2]))%820-20;x=(a[0]*820+22*math.sin(t*.9+a[3]*6)-t*16*a[4])%800-15;floco(c,x,y,1.6+1.3*a[2])
    z=1.0+.05*e(t,.2,2.6)*(1-e(t,3.8,5))+.06*e(t,6.9,7.6)*(1-e(t,8.2,8.9))+.11*e(t,9.0,10.4)*(1-e(t,11.2,12.0))+.17*e(t,13.7,16.3);tm=sum(pulso(t,i,.03,.45)*f for i,f in((I1,10),(I2,7),(I3,8),(I5,15)))
    cy=384+90*e(t,13.7,16.3);A=np.array([[z,0,(384-384*z)*S+tm*math.sin(t*71)],[0,z,(384-cy*z)*S+tm*math.cos(t*63)]],np.float32)
    if z-1>.012:A[1,2]=min(0,max(A[1,2],W-W*z))
    return cv2.warpAffine(c,A,(W,W),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def brasas(c,t):pass
if __name__=='__main__':
    prepara();cv2.setNumThreads(1);i,n=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('qf',exist_ok=True)
    fr=[int(float(x)*FPS) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(int(DUR*FPS))
    for k in list(fr)[i::n]:cv2.imwrite(f'qf/{k:04d}.jpg',np.clip(quadro(k/FPS)*255,0,255).astype('uint8'),[1,95])
