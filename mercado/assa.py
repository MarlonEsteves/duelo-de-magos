# 3) gera tudo que o jogo usa: figuras prontas, máscaras, partes (rótulos), cabeças com chapéu e a loja, num arquivo só
import sys,io,base64,json,re,os
from camadas import *
import montar2
from PIL import Image
D=os.environ.get('SAI','/home/user/duelo/arte/');S0=.56;NAVY=np.float32([30,47,107])/255
ORIG={'mago':'o_mago','mg3':'o_mg3','maga':'o_maga','ma3':'o_ma3'}
old=json.loads('{'+open('../rt/antes/atelie_dados.js').read().split('ATM={',1)[1].split('}',1)[0]+'}')
ant=lambda n:np.asarray(Image.open(io.BytesIO(base64.b64decode(old[n].split(',',1)[1]))).convert('L')).astype(int)//60
MAOS={'mg1_c':[(.82,1,.25,.45),(.05,.3,.42,.6)],'ma3_f':[(0,.3,.2,.42),(.55,.8,.42,.62)],'apr_c':[(.68,1,.25,.5)]}
def rot(n,m):
    """1 capa 2 cabelo 3 chapéu 4 botas 5 pele, na tela com folga"""
    W,H=m['w'],m['h'];bw=int(round(W/K/2)*2);ox=(W-bw)//2;oy=H-H0;R=m['r'].copy();R[(m['k']>.5)&(m['a2']<.5)]=1
    c=(m['c']*255).astype('uint8');h=cv2.cvtColor(c,cv2.COLOR_RGB2HSV).astype(int);Y,X=np.mgrid[:H,:W];y=(Y-oy)/H0;x=(X-ox)/bw
    if n=='mago_f':b=(y>.84)&(h[...,0]<20)&(h[...,1]>70)&(m['a']>.5)&(m['k']<.3);b=cv2.morphologyEx(b.astype('uint8'),cv2.MORPH_CLOSE,np.ones((9,9)))>0
    else:o=ant(n);b=np.zeros((H,W),bool);q=cv2.resize((o==4).astype('float32'),(bw,H0),interpolation=cv2.INTER_LINEAR)>.5;b[oy:,ox:ox+bw]=q
    R[b&(m['k']<.5)&(m['a']>.5)&(R==0)]=4
    for a0,a1,b0,b1 in MAOS.get(n,[]):
        p=(x>a0)&(x<a1)&(y>b0)&(y<b1)&(h[...,0]<17)&(h[...,1]>40)&(h[...,1]<185)&(h[...,2]>120)&(m['a']>.5)&(R==0);p=cv2.morphologyEx(p.astype('uint8'),cv2.MORPH_OPEN,np.ones((3,3)));p=cv2.morphologyEx(p,cv2.MORPH_CLOSE,np.ones((7,7)));N,lb,st,_=cv2.connectedComponentsWithStats(p)
        for i in range(1,N):
            if st[i,4]>120:R[lb==i]=5
    # a pele do corpo é só o pescoço e as mãos: sem fiapo na gola nem nos enfeites
    q=cv2.morphologyEx(((R==5)&(m['a2']<.5)).astype('uint8'),cv2.MORPH_OPEN,np.ones((5,5)));N,lb,st,_=cv2.connectedComponentsWithStats(q);z=np.zeros_like(q)
    for i in range(1,N):
        if st[i,4]>90:z[lb==i]=1
    z=cv2.dilate(z,np.ones((5,5)))>0;R[(R==5)&(m['a2']<.5)&~z]=0
    R[m['a']<.3]=0;return R
def cor(m):t=m['k'][...,None];z=np.clip(m['v']/.55,0,1.6)[...,None];return np.clip(m['c']*(1-t)+np.clip(NAVY*z+np.clip(z-1.1,0,1)*.12,0,1)*t,0,1)
rgba=lambda c,a:Image.fromarray((np.dstack([c,a])*255+.5).astype('uint8'),'RGBA')
def capuz(n):
    """o aprendiz como ele é: capuz na cabeça"""
    F=montar2.FONTE;montar2.FONTE=lambda x:'g_'+x;c,A=limpa('g_'+n);montar2.FONTE=F;d=CP[n];r,g,z=c[...,0],c[...,1],c[...,2];mx=c.max(2)
    k=np.clip(((np.minimum(r,z)-g)/np.maximum(mx,.05)-.22)/.2,0,1)*A;k=np.maximum(k,np.clip((.46-g/np.maximum(r,.01))/.14,0,1)*np.clip((r-.04)/.05,0,1)*np.clip((z-g*.95+.02)/.03,0,1)*A);bo=(A>.3)&(cv2.erode((A>.5).astype('uint8'),np.ones((13,13)))==0)&(cv2.dilate((k>.6).astype('uint8'),np.ones((11,11)))>0)&((np.minimum(r,z)-g>.03)|((r-g>.13)&(z>g*.9)));k=bl(np.maximum(k,bo*A),.8);v=np.maximum(r,z)*.75+g*.5;p1,p2=d['p12'];v=np.where(k>.05,np.clip((v-p1)/(p2-p1),0,1)*.86+.06,c@np.float32([.3,.59,.11]));s=np.clip(np.minimum(r,z)-g,0,1)*(1-k);c=c-np.stack([s*.8,s*0,s*.8],-1)
    bw=d['bw'];W=int(round(bw*K/2)*2);Hh=int(round(H0*K));M=d['M'].copy();M[0,2]+=(W-bw)/2;M[1,2]+=Hh-H0;f=lambda q:cv2.warpAffine(q.astype('float32'),M,(W,Hh),flags=cv2.INTER_AREA);a=np.clip(f(A),0,1)
    C=np.clip(f(c*A[...,None])/np.maximum(a,.02)[...,None],0,1);r5=np.zeros((Hh,W),'uint8')
    if n=='apr_f':  # o rosto na sombra do capuz também é pele
        h=cv2.cvtColor((C*255).astype('uint8'),cv2.COLOR_RGB2HSV).astype(int);Y,X=np.mgrid[:Hh,:W];y=(Y-(Hh-H0))/H0;cx=M[0,0]*d['cx']+M[0,2];s=((h[...,0]<22)|(h[...,0]>170))&(h[...,1]>45)&(h[...,2]>26)&(np.abs(X-cx)<.065*H0)&(y>.04)&(y<.215)&(f(k)<.3);s=cv2.morphologyEx(s.astype('uint8'),cv2.MORPH_CLOSE,np.ones((7,7)));N,lb,st,_=cv2.connectedComponentsWithStats(s);i=1+int(st[1:,4].argmax());r5[lb==i]=5;print('rosto do capuz',st[i])
    return dict(c=C,a=a,k=np.clip(f(k),0,1),v=f(v),r=r5,a2=np.zeros((Hh,W),'float32'),w=W,h=Hh)
def nua(n):
    """só o corpo, com o pescoço e a sombra da cabeça"""
    d=CP[n];v=n[-1];sx='a' if n[:3] in('ma1','ma3') or n.startswith('maga') else 'o';g=globals();j=g['junto']
    import camadas as C
    o=C.junto;ult={}
    def z(*q):a=o(*q);return a
    m=finaliza(d,sx,v,None)
    # refaz sem a cabeça por cima, mas com a sombra dela
    C.junto=lambda s,v,k:(lambda r:(r[0],r[1]*0,r[2]*0))(o(s,v,k));m2=finaliza(d,sx,v,None);C.junto=o;s=np.clip(bl(np.roll(m['a2'],10,0),7),0,1)*.5;m2['c']=m2['c']*(1-s[...,None]);m2['v']=m2['v']*(1-s);return m2,m
def pacote(cels,W,y=0):
    """coloca retângulos em linhas"""
    P={};x=h=0
    for k,(w,a) in sorted(cels.items(),key=lambda z:-z[1][1]):
        if x+w>W:x=0;y+=h+4;h=0
        P[k]=(x,y);x+=w+4;h=max(h,a)
    return P,y+h
def main():
    fig={};ATM={};CAB={'K':K,'p':{},'r':{},'h':{}};cel={};lab={}
    for b in FI:
        for v in 'fc':
            n=f'{b}_{v}';CP[n]=corpo(n);nu,_=nua(n);m=capuz(n) if b=='apr' else monta(n,ORIG.get(b));
            W,H=m['w'],m['h'];bw=int(round(W/K/2)*2);ox=(W-bw)//2;oy=H-H0;R=rot(n,m);RN=rot(n,nu);rgba(cor(m),m['a']).save(D+n+'.webp',quality=90,method=5)
            if v=='c':alt=sum(bl(m['a'],q*760/900)*w for q,w in[(6,.2),(16,.3),(34,.5)])*m['a'];Image.fromarray((np.clip(np.dstack([m['k'],alt,m['v'],m['a']]),0,1)*255).astype('uint8')[oy:,ox:ox+bw],'RGBA').save(D+n+'m.webp',quality=84,method=5,exact=True)
            q=Image.fromarray((R[oy:,ox:ox+bw]*40).astype('uint8'));z=io.BytesIO();q.convert('RGB').save(z,'WEBP',lossless=True,quality=100,method=6);ATM[n]='data:image/webp;base64,'+base64.b64encode(z.getvalue()).decode()
            dif=(np.abs(cor(m)*m['a'][...,None]-cor(nu)*nu['a'][...,None]).max(2)>.035)|(np.abs(m['a']-nu['a'])>.03);dif=cv2.morphologyEx(dif.astype('uint8'),cv2.MORPH_OPEN,np.ones((3,3)));Y,X=np.where(dif);x0,x1,y0,y1=max(X.min()-3,0),min(X.max()+4,W),max(Y.min()-3,0),min(Y.max()+4,H)
            cel['r_'+n]=rgba(cor(nu),nu['a']).crop((x0,y0,x1,y1));lab['r_'+n]=RN[y0:y1,x0:x1];CAB['r'][n]=[int(x0-ox),int(y0-oy)]
            # ponto da cabeça na caixa do corpo e a escala em relação às células
            _m=finaliza(CP[n],'a' if b in('ma1','maga','ma3') else 'o',v,None);N=_m['N'];CAB['p'][n]=[round(float(N[0,2]+TOPO[0]*N[0,0]-ox),1),round(float(N[1,2]+TOPO[1]*N[1,1]-oy),1),round(float(N[0,0]/S0),4)]
            print(n,(W,H),os.path.getsize(D+n+'.webp')//1024,'KB troca',(x1-x0,y1-y0),flush=True)
    for sx in 'oanm':
        for v in 'fc':
            for k in(None,*[k for k in NOMES if k[0]=='h'],*{'n':('o_maga','o_ma3'),'m':('o_mago','o_mg3')}.get(sx,())):
                c,a,R=junto(sx,v,k);w,h=int(LW*S0),int(LH*S0);M=np.float32([[S0,0,0],[0,S0,0]]);f=lambda z:cv2.warpAffine(z.astype('float32'),M,(w,h),flags=cv2.INTER_AREA)
                aa=np.clip(f(a),0,1);cc=np.clip(f(c*a[...,None])/np.maximum(aa,.02)[...,None],0,1);rr=cv2.warpAffine(R,M,(w,h),flags=cv2.INTER_NEAREST);rr[aa<.5]=0;Y,X=np.where(aa>.02);x0,x1,y0,y1=X.min(),X.max()+1,Y.min(),Y.max()+1;q=f'{sx}{v}_{k or "-"}';cel[q]=rgba(cc,aa).crop((x0,y0,x1,y1));lab[q]=rr[y0:y1,x0:x1];CAB['h'][q]=[float(x0-TOPO[0]*S0),float(y0-TOPO[1]*S0)]
    np.save('assa_tmp.npy',np.array([dict(cel={k:np.asarray(v) for k,v in cel.items()},lab=lab,CAB=CAB,ATM=ATM)],dtype=object),allow_pickle=True)
if __name__=='__main__':main()
