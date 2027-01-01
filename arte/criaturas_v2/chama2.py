# fogo e água vivos: o calor é levado pelo vento do sopro e por redemoinhos que andam junto; depois vira pintura em camadas lisas
# chama2.py sopro|jorro|labareda
import sys,cv2,os,numpy as np
cv2.setNumThreads(1);tipo=sys.argv[1];rng=np.random.default_rng(5);AG=tipo=='jorro';LB=tipo=='labareda'
W,H=(256,128) if LB else (384,192);NF=16 if LB else 36;PP=3
Y,X=np.mgrid[:H,:W].astype('f4');T=np.zeros((H,W),'f4');M=512
def fbm(s):
    n=np.zeros((M,M),'f4')
    for o,a in((1,1),(2,.55),(4,.28)):
        k=max(2,round(M/(s/o)));g=rng.standard_normal((k,k)).astype('f4');g=np.pad(g,3,mode='wrap');z=cv2.resize(g,None,fx=M/k,fy=M/k,interpolation=cv2.INTER_CUBIC);q=round(3*M/k);n+=a*z[q:q+M,q:q+M]
    return n/n.std()
P1,P2,P3=fbm(74),fbm(40),fbm(26)
am=lambda P,x,y:cv2.remap(P,np.mod(x,M-1).astype('f4'),np.mod(y,M-1).astype('f4'),cv2.INTER_LINEAR)
yc=H*.5;dy=Y-yc
if LB:b=17+.0*X;U=np.full_like(X,7.2)
elif AG:b=11+.115*X;U=15.5*(11/b)**.35
else:b=9+.235*X;U=16*(9/b)**.34
dbx=np.gradient(b,axis=1);perf=np.exp(-(dy/b)**2*.55)
def vento(t):
    c=.72*np.mean(U[:,:W//2]) if not LB else 5.6
    sx=X-c*t;cresce=np.clip(X/(W*.45),.12,1.25)
    psi=am(P1,sx,Y+t*.25)*15*cresce+am(P2,sx*1.0+90,Y-t*.35+40)*8.5*cresce+am(P3,sx+200,Y+99)*3.2*cresce
    gy,gx=np.gradient(psi);f={True:.55}.get(AG,1.15)*(1.25 if LB else 1)
    u=U*perf+gy*f;v=U*perf*dbx*dy/np.maximum(b,1)+ -gx*f
    if not AG:v-=(.9 if LB else 1.15)*cresce       # o fogo sobe: as línguas lambem para cima
    return u.astype('f4'),v.astype('f4')
bd=np.maximum.reduce([np.clip((16-Y)/16,0,1),np.clip((Y-H+17)/16,0,1),np.clip((X-W+25)/24,0,1)])
F=[];aq=30 if LB else 0;fim=10**6 if LB else int(NF*.66)*PP
for t in range(-aq*PP,NF*PP):
    u,v=vento(t+400)
    if LB:
        r2=((X-30)/(17+7*(X<30)))**2+(dy/(13+2.5*np.sin(t*.5)))**2*(1+np.clip((30-X)/22,0,1)*1.6);s=np.exp(-r2*1.5)
        if True:T=np.maximum(T,s*1.15)
    elif t<fim:
        n=am(P2,X*0+t*3.,Y*1.5+t*2);s=np.exp(-(dy/(10.5 if AG else 8.5))**2*.9)*np.clip((26-X)/8,0,1);T=np.maximum(T,s*(1.12+.12*n))
    hx=cv2.remap(T,X-u*.5,Y-v*.5,cv2.INTER_LINEAR);T=cv2.remap(hx,X-u*.5,Y-v*.5,cv2.INTER_LINEAR)
    if not LB and t>=fim:T[:, :2]=0
    esf=(.022 if LB else .0075 if AG else .0098);n=am(P2,X-t*9.,Y*1.6);T=np.clip(T-esf*(1+.55*n)-.010*(1-np.clip(T,0,1))*(.6 if AG else 1)-(.008 if t>=fim else 0),0,1.25)
    T=np.clip(T-.16*bd**1.5,0,None)
    if t>=0 and t%PP==PP-1:F.append(T.copy())
ES=(1.25 if LB else 4/3);w,h=int(W*ES),int(H*ES);SS=3
if AG:cor=[(.05,(8,34,104),.95),(.11,(16,92,206),1),(.25,(42,160,246),1),(.45,(124,214,255),1),(.8,(206,242,255),1),(1.04,(255,255,255),1)]
else:cor=[(.06,(74,8,8),.95),(.12,(208,36,10),1),(.25,(250,100,14),1),(.44,(255,168,32),1),(.66,(255,226,104),1),(.88,(255,250,214),1)]
def pinta(T):
    t=cv2.GaussianBlur(cv2.resize(T,(w*SS,h*SS),interpolation=cv2.INTER_CUBIC),(0,0),3.2)
    o=np.zeros((h*SS,w*SS,4),'f4')
    for i,(l,c,a) in enumerate(cor):
        k=np.clip((t-l)/(.02+.012*i)+.5,0,1)[...,None];o[...,:3]=o[...,:3]*(1-k)+np.array(c[::-1],'f4')*k;o[...,3:]=np.maximum(o[...,3:],k*a*255)
    o[...,:3]*=o[...,3:]/255;o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA);a=o[...,3:];o[...,:3]=np.where(a>1,o[...,:3]*255/np.maximum(a,1),0);return o.clip(0,255).astype('u1')
if LB:       # laço sem salto: o fim se mistura ao começo
    k=4;n=len(F)
Q=[pinta(x) for x in F];NF=len(Q);C=2048//w;L=-(-NF//C);A=np.zeros((L*h,C*w,4),'u1')
for i,q in enumerate(Q):A[i//C*h:i//C*h+h,i%C*w:i%C*w+w]=q
n=f'fw_{tipo}.webp';cv2.imwrite(n,A,[cv2.IMWRITE_WEBP_QUALITY,82]);print(n,A.shape,(w,h),C,L,NF,os.path.getsize(n)//1024,'KB')
g=lambda q:(q[...,:3]*(q[...,3:]/255.)+np.array([70,45,60])*(1-q[...,3:]/255.)).astype('u1')
S=[g(Q[i]) for i in np.linspace(1,NF-2,9).astype(int)];cv2.imwrite(f'../r_{tipo}.png',np.vstack([np.hstack(S[i:i+3]) for i in range(0,9,3)]))
