# dragão em partes: asa de trás, mandíbula, corpo e asa da frente, tudo tirado da pintura aprovada (j_k). o que ficava escondido vem de w_k (mesma pintura sem asas)
# sai drgKp.webp (atlas 2x2: asa de trás | mandíbula / corpo | asa da frente) e drgKpm.webp (relevo e claro-escuro). mesmo enquadramento de drgK.webp
import sys,os,numpy as np,cv2
from PIL import Image
from poligonos import POL
import poli_c as PC,json
POL['a'],POL['c']=PC.A,PC.C
D='../drn/'
def alfa(nome):
    c=f'a_{nome}.npy'
    if os.path.exists(c) and os.path.getmtime(c)>os.path.getmtime(nome+'.png'):return np.load(c)
    import onnxruntime as rt
    global S
    try:S
    except NameError:S=rt.InferenceSession('biref.onnx',rt.SessionOptions(),providers=['CPUExecutionProvider'])
    im=Image.open(nome+'.png').convert('RGB');x=np.asarray(im.resize((1024,1024),Image.LANCZOS),np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=S.run(None,{S.get_inputs()[0].name:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    a=np.asarray(Image.fromarray((y*255).astype(np.uint8)).resize(im.size,Image.LANCZOS),np.float32)/255;np.save(c,a);return a
def limpa(nome,A):
    c=np.asarray(Image.open(nome+'.png').convert('RGB'),np.float32)/255;bg=np.median(np.concatenate([c[:8].reshape(-1,3),c[:,:8].reshape(-1,3)]),0);a=np.clip(A,.02,1)[...,None]
    return np.where(A[...,None]<.98,np.clip((c-bg*(1-a))/a,0,1),c)
def pol(P,W,H,f):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array(P,np.int32)],255);m=m.astype(np.float32)/255;return cv2.GaussianBlur(m,(0,0),f) if f else m
def claro(rgb):
    L=rgb@np.array([.3,.59,.11],np.float32);g=L+.34*L*np.clip(1-L/.5,0,1)*1.5+.012;return np.clip(rgb*(g/np.maximum(L,.012))[...,None].clip(1,1.6),0,1)
for k in sys.argv[1:]:
    A,B=alfa('jn_'+k),alfa('wj_'+k);H,W=A.shape;J=limpa('jn_'+k,A);N=limpa('wj_'+k,B);P=PC.C;nome='drag'+k if k in 'ac' else 'drg'+k;
    if P.get('apagaW'):B=B*(1-pol(P['apagaW'],W,H,1.5))
    if P.get('cinza'):
        x0,y0,x1,y1=P['cinza'];s=np.s_[y0:y1,x0:x1];q=J[s];mx,mn=q.max(2),q.min(2);A=A.copy();A[s]*=1-np.clip((.22-(mx-mn)/np.maximum(mx,.01))/.08,0,1)*(mx>.42)
    P=dict(P,trasCheia=[(45,62),(108,92),(140,95),(230,155),(295,225),(324,294),(296,318),(214,326),(186,262),(150,245),(122,275),(118,200),(112,120)],tras=[(30,55),(140,85),(240,155),(305,225),(328,296),(298,310),(250,304),(210,302),(165,272),(118,284),(112,180),(100,105)])
    if k=='1':
        P['boca']=P['boca'][:5]+[(160,402),(170,412),(171,440)]+P['boca'][7:];P['bocaTira']=P['bocaTira'][:6]+[(160,402),(171,411),(172,441)]+P['bocaTira'][8:]
    frente=pol(P['frente'],W,H,1.2);raiz=pol([(318,352),(345,350),(378,352),(415,372),(408,400),(330,400)],W,H,5);fr=frente*np.clip(1-raiz,0,1)
    aF=A*fr
    # corpo: a pintura aprovada, menos asas; atrás da asa da frente entra o corpo sem asas
    tras=pol(P['tras'],W,H,1.0);corpoB=B>.5;tr=tras*(cv2.GaussianBlur((~cv2.dilate(corpoB.astype(np.uint8),np.ones((3,3)))).astype(np.float32)*0+1-cv2.dilate(np.clip(B,0,1),np.ones((3,3))),(0,0),.8).clip(0,1))
    mf=cv2.dilate((frente>.02).astype(np.uint8),np.ones((5,5))).astype(np.float32);mf=cv2.GaussianBlur(mf,(0,0),2.5)
    mr=cv2.GaussianBlur((raiz>.5).astype(np.float32),(0,0),6)*0
    t=mf[...,None];cC=J*(1-t)+N*t;aC=A*(1-mf)+B*mf;zona=cv2.dilate((frente>.02).astype(np.uint8),np.ones((17,17)))>0;zona[212:,585 if 0 else 999:]=False;aC=np.where(zona&(cv2.dilate(B,np.ones((3,3)))<.5),np.minimum(aC,B),aC);aC=np.where(tras>.5,np.minimum(aC,np.maximum(B,0)),aC)
    sb=np.s_[240:325,150:348];aC[sb]=np.minimum(aC[sb],np.clip((cv2.GaussianBlur(B,(0,0),.7)[sb]-.25)/.5,0,1))   # sobra da asa entre os espinhos das costas
    # asa de trás: buracos por onde passavam chifre e crina são refeitos por dentro da própria asa
    vis=((tras>.5)&(A>.6)&(cv2.dilate((B>.25).astype(np.uint8),np.ones((7,7)))==0)).astype(np.uint8)
    dentro=(pol(P['trasCheia'],W,H,0)>.5)&(cv2.dilate((B>.1).astype(np.uint8),np.ones((9,9)))>0);cr=((J[...,0]-J[...,2]>.62)&(J[...,1]>.30)&False).astype(np.uint8);ruim=((J[...,0]-J[...,2]<.10)&(J.max(2)>.30)&(k=='1')).astype(np.uint8);vis=vis&(1-cv2.dilate(ruim,np.ones((5,5))));vis=vis&(1-cv2.dilate(cr,np.ones((3,3))));fonte=cv2.erode(vis,np.ones((3,3)));bur=np.zeros((H,W),np.uint8);q0,q1,q2,q3=P.get('bur',(20,270,30,320));bur[q0:q1,q2:q3]=((fonte==0)[q0:q1,q2:q3]*255).astype(np.uint8)
    base=(J*255).astype(np.uint8);cT=cv2.inpaint(base,bur,5,cv2.INPAINT_TELEA).astype(np.float32)/255;aT=np.maximum(cv2.GaussianBlur((dentro).astype(np.float32),(0,0),1.0),A*vis*tras)
    aT=np.where((tras>.5)&(A>.5)&~dentro,np.maximum(aT,A),aT);aT=np.where(vis>0,A,aT);aT*=(cv2.GaussianBlur(((A>.4)|dentro).astype(np.float32),(0,0),.8))
    if k=='3':np.save('../drn/t3.npy',np.dstack([cT,aT]).astype(np.float32))
    if k=='1':   # asa de trás: onde o chifre cobria, usa a mesma asa do dragão de Terra (mesmo desenho) na cor desta
        z=np.load('../drn/t3.npy');e,aT=z[...,:3],z[...,3];bom=((aT>.95)&(A>.95)&(cv2.dilate((B>.2).astype(np.uint8),np.ones((11,11)))==0)&(pol(P['trasCheia'],W,H,0)>.5)).astype(np.uint8)
        chif=cv2.dilate(((J.max(2)<.30)&(np.arange(H)[:,None]>205)).astype(np.uint8),np.ones((9,9)));bom&=(1-chif);claro_=cv2.dilate(((J[...,2]>.45)&(J[...,0]<.85)).astype(np.uint8),np.ones((7,7)));bom&=(1-claro_);bom=cv2.erode(bom,np.ones((3,3)))
        q=np.linspace(1,99,30);n=np.stack([np.interp(e[...,c],np.percentile(e[bom>0][:,c],q),np.percentile(J[bom>0][:,c],q)) for c in range(3)],2);m=cv2.GaussianBlur(bom.astype(np.float32),(0,0),3);m=np.clip(m*2-1,0,1);yy=np.arange(H)[:,None]*np.ones((1,W));xx=np.arange(W)[None]*np.ones((H,1));m=np.maximum(m,np.clip((212-yy)/10,0,1));m=np.maximum(m,np.clip((xx-187)/5,0,1)*np.clip((250-yy)/12,0,1)*(1-chif))[...,None];cT=n*(1-m)+J*m
    # mandíbula: sai do corpo só o osso; a pele da garganta continua no corpo por trás dela
    j=pol(P['boca'],W,H,1.0);jf=pol(P['bocaTira'],W,H,1.0);aJ=A*j;cJ=J;aC=aC*(1-jf)
    def solto(a,mn=900):
        n,l,s,_=cv2.connectedComponentsWithStats((a>.12).astype(np.uint8));ok=np.zeros(n,bool);ok[1:]=s[1:,4]>mn;return a*cv2.GaussianBlur(cv2.dilate(ok[l].astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),.6)
    aC,aF=solto(aC),solto(aF)
    ys,xs=np.where(A>.5);y0,y1,x0,x1=max(ys.min()-6,0),min(ys.max()+2,H),max(xs.min()-14,0),min(xs.max()+14,W);x0,y0,x1,y1=23,44,768,636;f=lambda q:q[y0:y1,x0:x1]
    def par(c,a):
        c=claro(np.clip(c,0,1));a=np.clip(a,0,1);alt=sum(cv2.GaussianBlur(a,(0,0),q)*w for q,w in[(6,.2),(16,.3),(34,.5)])*a
        return f(np.dstack([c,a])),f(np.dstack([a*0,alt,c@np.array([.3,.59,.11],np.float32),a]))
    u=par(J,A)
    for z,n in((0,''),(1,'m')):Image.fromarray((u[z]*255).round().astype(np.uint8),'RGBA').save(D+f'{nome}{n}.webp',quality=90 if z==0 else 82,method=6,exact=True)
    L=[par(cT,aT),par(cJ,aJ),par(cC,aC),par(J,aF)];h,w=y1-y0,x1-x0
    for i,n in((0,'p'),(1,'pm')):
        o=np.vstack([np.hstack([L[0][i],L[1][i]]),np.hstack([L[2][i],L[3][i]])]);Image.fromarray((o*255).round().astype(np.uint8),'RGBA').save(D+f'{nome}{n}.webp',quality=90 if i==0 else 80,method=6,exact=True)
    v=[Image.fromarray((np.dstack([l[0][...,:3]*l[0][...,3:]+np.array([.55,.35,.6])*(1-l[0][...,3:])])*255).astype(np.uint8)) for l in L];q=Image.new('RGB',(w*2,h*2));[q.paste(m,(i%2*w,i//2*h)) for i,m in enumerate(v)];q.save(f'../drn/pt{k}.png')
    Im=0;print(k,'quadro',(x0,y0,w,h),'base',Im,os.path.getsize(D+f'{nome}p.webp')//1024,'KB')

    if 1:
        c=lambda p:[round((p[0]-x0)/h,4),round(1-(p[1]-y0)/h,4)];q=lambda p:[round((p[0]-x0)/w,4),round(1-(p[1]-y0)/h,4)];b=PC.BOCA['c']
        json.dump(dict(img=nome+'p',J={n:c(v) for n,v in PC.JC.items()},g=q(b['g']),d1=q(b['d1']),d2=q(b['d2']),lar=w/h),open(f'../drn/junta_{k}.json','w'))
