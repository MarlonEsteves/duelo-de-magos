# Ifrit em peças: corpo sem braços, braço e antebraço de cada lado, ombreiras por cima
import cv2,json,os,sys,numpy as np
from PIL import Image
D='/home/user/duelo/arte/';C=np.asarray(Image.open(D+'n12.webp').convert('RGBA')).astype('f4');MM=np.asarray(Image.open('rec/n12m.webp').convert('RGBA').resize((C.shape[1],C.shape[0]),Image.LANCZOS)).astype('f4');H,W=C.shape[:2];yy,xx=np.mgrid[:H,:W].astype('f4')
def aa(f):m=np.zeros((H*4,W*4),'u1');f(m);return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
P4=lambda P:(np.array(P,'f4')*4).round().astype('i4')
pol=lambda P,s=.5:(lambda m:cv2.GaussianBlur(m,(0,0),s) if s else m)(aa(lambda m:cv2.fillPoly(m,[P4(P)],255)))
lin=lambda P,w=2.2:aa(lambda m:cv2.polylines(m,[P4(P)],0,255,int(w*4),cv2.LINE_AA))
def sobre(a,b):x,y=a[...,3:]/255,b[...,3:]/255;z=y+x*(1-y);return np.dstack([(b[...,:3]*y+a[...,:3]*x*(1-y))/np.maximum(z,1e-4),z*255])
def corta(I,m):r=I.copy();r[...,3]*=m;return r
def cor(m,c):v=np.zeros_like(C);v[...,:3]=c;v[...,3]=m*255;return v
E_=[(203,289),(214,287),(231,282.5),(236,288),(246,300),(256,311),(263,325),(266,330),(258,346),(247,361),(262,372),(246,385),(246,400),(222,432),(212,436),(209,450),(180,452),(140,475),(145,500),(135,560),(0,560),(0,440),(70,425),(94,422),(104,405),(127,372),(128,362),(132,358),(139,362),(134,341),(140,340),(144,352),(148,347),(144,334),(150,343),(152,335),(156,341),(168,333),(185,326),(190,312),(194,297),(199,290)]
D_=[(446,252),(480,250),(519,254),(540,231),(552,238),(562,252),(572,270),(579,281),(586,281),(594,293),(600,302),(612,294),(625,312),(622,330),(630,362),(650,385),(650,400),(612,440),(606,465),(625,520),(620,560),(580,585),(573,577),(562,566),(536,581),(534,577),(543,564),(524,552),(506,569),(504,565),(510,546),(516,532),(523,492),(513,478),(498,478),(495,490),(484,502),(466,508),(463,504),(470,482),(468,467),(482,457),(497,449),(528,436),(530,420),(514,385),(516,350),(523,340),(520,333),(498,327),(478,314),(460,295),(450,280),(446,264)]
aE,aD=pol(E_),pol(D_)
oE=pol([(215,170),(232,180),(229,255),(231,282),(203,290),(192,291),(186,282),(184,240),(190,205)]);oD=pol([(440,124),(458,128),(464,142),(500,155),(530,200),(545,222),(521,257),(450,251),(400,222),(380,212),(380,190),(405,150)])
_z=(C[...,:3].min(2)>120)&(np.ptp(C[...,:3],2)<45)&(xx>572)&(xx<598)&(yy>272)&(yy<302);C[...,3]*=1-cv2.dilate(_z.astype('u1'),np.ones((5,5)))*(pol(D_,0)<.5);_w=cv2.dilate(_z.astype('u1'),np.ones((5,5)))*(pol(D_,0)>=.5);C[...,:3]=np.where(_w[...,None]>0,np.array([26,18,14.]),C[...,:3])
# corpo: o que os braços escondiam
K=corta(C,np.clip(1-aE-aD,0,1))
def tapa(K,P,c=None,linhas=(),s=.8):
    m=pol(P,s)
    if c is None:
        v=(K[...,3]<200).astype('u1')*(m>0);g=cv2.inpaint(K[...,:3].clip(0,255).astype('u1'),cv2.dilate(v.astype('u1'),np.ones((5,5))),7,cv2.INPAINT_TELEA).astype('f4');V=np.dstack([g,m*255])
    else:V=cor(m,np.array(c,'f4'))
    for l in linhas:V=sobre(V,cor(lin(l),np.array([16,11,9.])))
    return sobre(V,K)
K=tapa(K,[(228,245),(230,285),(246,320),(280,345),(290,250)],(74,44,32))
K=tapa(K,[(112,290),(127,368),(143,350),(160,352),(178,334),(205,338),(222,318),(246,322),(252,300),(236,250),(188,250)],(80,63,49),[[(112,295),(127,367),(143,350),(160,352),(178,334),(205,338),(222,318),(246,322)]])
K=tapa(K,[(440,250),(460,300),(476,318),(500,308),(520,326),(548,312),(572,332),(596,318),(622,334),(640,314),(620,270),(560,220),(500,215)],(74,56,45),[[(470,310),(478,318),(500,308),(520,326),(548,312),(572,332),(596,318),(622,334)]])
K=tapa(K,[(482,455),(499,447),(511,480),(516,520),(506,520),(502,492),(495,474)],(70,22,28),[[(498,447),(511,480),(516,521)]])
K=tapa(K,[(455,455),(482,458),(497,475),(503,492),(508,530),(495,540),(450,530)],None,[[(480,456),(497,475),(504,495),(508,535)]])
K=tapa(K,[(500,520),(509,518),(520,530),(536,541),(546,556),(557,582),(556,620),(500,600)],None,[[(508,520),(520,530),(536,541),(546,556),(557,582)]])
q,lb,st,_=cv2.connectedComponentsWithStats((K[...,3]>60).astype('u1'));K[...,3]*=cv2.dilate((lb==1+st[1:,4].argmax()).astype('u1'),np.ones((3,3)))
# juntas
J=dict(E=((222,272),(205,352),(66,490)),D=((500,238),(568,318),(560,505)))
def membro(a,S,Eb,r,rs,lado):
    B=corta(C,a);d=np.array(Eb,'f4')-S;n=np.hypot(*d);d/=n;t=(xx-Eb[0])*d[0]+(yy-Eb[1])*d[1];return B
def disco(c,r,s=.5):return cv2.GaussianBlur(aa(lambda m:cv2.circle(m,tuple(int(v*4) for v in c),int(r*4),255,-1,cv2.LINE_AA)),(0,0),s)
def encher(B,ds):  # junta redonda de pele, com contorno, por baixo do que já existe
    V=np.zeros_like(C)
    for (cx,cy),r,c in ds:
        d=np.hypot(xx-cx,yy-cy);l=np.clip(1.05-.38*np.clip(((xx-cx)*.5+(yy-cy)*.9)/r,-1,1),.6,1.35)[...,None];v=np.zeros_like(C);v[...,:3]=np.array(c,'f4')*l;k=np.clip((d-(r-2.6))/1.1,0,1)[...,None];v[...,:3]=v[...,:3]*(1-k)+np.array([18,12,9.])*k;v[...,3]=255*np.clip(r+.5-d,0,1);V=sobre(V,v)
    return sobre(V,B)
# corte do cotovelo: o antebraço começa na borda da braçadeira, o braço termina redondo por baixo dela
cE=pol([(0,300),(120,340),(150,341),(163,343),(178,349),(190,360),(200,379),(209,388),(216,402),(217,418),(213,436),(209,460),(0,600)]);cD=pol([(500,345),(521,340),(536,328),(552,318),(566,313),(584,309),(604,312),(618,319),(700,300),(700,620),(440,620),(440,420)])
P={};P['corpo']=K
P['uE']=encher(corta(C,aE*(1-cE)),[((209,366),25,(104,68,50)),((224,276),25,(92,58,42))]);P['fE']=corta(C,aE*cE)
P['uD']=encher(corta(C,aD*(1-cD)),[((566,322),38,(112,74,55)),((498,246),38,(98,62,46))]);P['fD']=corta(C,aD*cD)
P['bE']=encher(corta(C,aE),[((224,276),25,(92,58,42))]);P['bD']=encher(corta(C,aD),[((498,246),38,(98,62,46))])
P['oE'],P['oD']=corta(C,oE),corta(C,oD)
P['barba']=corta(C,pol([(234,190),(229,255),(232,283),(246,300),(256,311),(263,325),(266,345),(285,375),(302,335),(325,262),(345,215),(352,262),(362,250),(352,190),(300,150),(238,160)])*(1-aE))
def limpa(Q):q,lb,st,_=cv2.connectedComponentsWithStats((Q[...,3]>60).astype('u1'));Q[...,3]*=cv2.dilate((lb==1+st[1:,4].argmax()).astype('u1'),np.ones((3,3)));return Q
for k in P:P[k]=limpa(P[k])
P['fE'][...,3]*=1-pol([(196,378),(220,378),(262,360),(262,410),(219,436),(216,402)],.4)*0
OR=['corpo','bE','oE','barba','bD','oD']
def folha():
    R={};L={};x=y=4;lin=0;LW=1004
    for n in OR:ys,xs=np.where(P[n][...,3]>6);R[n]=[max(0,xs.min()-2),max(0,ys.min()-2),min(W,xs.max()+3),min(H,ys.max()+3)]
    for n in sorted(OR,key=lambda n:-(R[n][3]-R[n][1])):
        w,h=R[n][2]-R[n][0],R[n][3]-R[n][1]
        if x+w+4>LW:x=4;y+=lin+6;lin=0
        L[n]=(x,y);x+=w+6;lin=max(lin,h)
    LH=(y+lin+7)//4*4;f=np.zeros((LH,LW,4),'f4');fm=f.copy();cob=(MM[...,3]>200)&(C[...,3]>200)
    for n in OR:
        x0,y0,x1,y1=R[n];a,b=L[n];s=(slice(b,b+y1-y0),slice(a,a+x1-x0));q=P[n][y0:y1,x0:x1].copy();v=(q[...,3]<8).astype('u1');g=cv2.inpaint(q[...,:3].clip(0,255).astype('u1'),v,3,cv2.INPAINT_TELEA);q[v>0,:3]=g[v>0];f[s]=q
        m=MM[...,:3].clip(0,255).astype('u1');falta=(~cob&(P[n][...,3]>0)).astype('u1')
        if n=='corpo':falta|=(np.maximum(aE,aD)>0).astype('u1')
        m=cv2.inpaint(m,falta,3,cv2.INPAINT_TELEA).astype('f4');fm[s]=np.dstack([m,P[n][...,3]])[y0:y1,x0:x1]
    I=lambda f:Image.fromarray(f.clip(0,255).astype('u1'));I(f).save('rec/n12p.webp',quality=92,method=6);I(fm).resize((LW//2,LH//2),Image.LANCZOS).save('rec/n12pm.webp',quality=84,method=6,exact=True)
    json.dump(dict(w=int(W),h=int(H),lw=int(LW),lh=int(LH),o=OR,r={n:[int(v) for v in(*R[n],*L[n])] for n in OR}),open('../ipecas.json','w'));print(LW,LH,[os.path.getsize(f'rec/n12p{k}.webp')//1024 for k in('','m')])
if __name__=='__main__':
    folha()
    def rot(p,o,a):c,s=np.cos(a),np.sin(a);return np.array([[c,s,o[0]-c*o[0]-s*o[1]],[-s,c,o[1]+s*o[0]-c*o[1]],[0,0,1]])
    def pinta(Q,M,Z):
        R=Q.copy();R[...,:3]*=R[...,3:]/255;R=cv2.warpAffine(R,M[:2],(W+160,H),flags=cv2.INTER_LINEAR);R[...,:3]/=np.maximum(R[...,3:]/255,1e-3);return sobre(Z,R)
    def cena(a):  # ângulos: ombro e cotovelo de cada lado (positivo = anti-horário)
        T=np.array([[1,0,160],[0,1,0],[0,0,1.]]);Z=np.zeros((H,W+160,4),'f4');Z=pinta(P['corpo'],T,Z);M={}
        for l in 'ED':S,Eb,_=J[l];s=a[l]+[0]*6;m=T@np.array([[1,0,s[2]],[0,1,s[3]],[0,0,1.]])@rot(0,S,a[l][0]);M['u'+l]=m;M['f'+l]=m@rot(0,Eb,a[l][1])@(lambda e:np.array([[e,0,Eb[0]*(1-e)],[0,e,Eb[1]*(1-e)],[0,0,1]]))(1+s[4])
        Z=pinta(P['uE'],M['uE'],Z);Z=pinta(P['barba'],T,Z);Z=pinta(P['uD'],M['uD'],Z)
        for l in 'ED':Z=pinta(P['o'+l],T,Z)
        for k in a.get('o',('fD','fE')):Z=pinta(P[k],M[k],Z)
        v=Z[...,3:]/255;return (Z[...,2::-1]*v+np.array([170,140,190.])*(1-v)).clip(0,255).astype('u1')
    def ik(l,alvo,dobra,desl=(0,0),esc=1):  # mão no alvo; dobra = lado do cotovelo
        S,Eb,M=[np.array(v,float) for v in J[l]];S2=S+desl;u=np.hypot(*(Eb-S));f=np.hypot(*(M-Eb))*esc;d=np.array(alvo,float)-S2;n=min(np.hypot(*d),u+f-.5);n=max(n,abs(f-u)+.5);b=np.arctan2(d[1],d[0]);c=np.arccos(np.clip((u*u+n*n-f*f)/(2*u*n),-1,1))*dobra;E2=S2+u*np.array([np.cos(b+c),np.sin(b+c)]);h=S2+d/np.hypot(*d)*n
        an=lambda v:np.arctan2(v[1],v[0]);w=lambda a:(a+np.pi)%(2*np.pi)-np.pi;a1=-w(an(E2-S2)-an(Eb-S));a2=-w(an(h-E2)-an(M-Eb))-a1;return[round(float(w(a1)),3),round(float(w(a2)),3),desl[0],desl[1],round(esc-1,3)]
    poses=[{k:(ik(k,**v) if isinstance(v,dict) else v) for k,v in p.items()} for p in json.loads(sys.argv[1])];print(json.dumps(poses));cv2.imwrite('../r1.png',np.hstack([cv2.resize(cena(p),None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA) for p in poses]))
