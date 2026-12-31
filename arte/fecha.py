# fecha.py m00 m11 ... : junta a cabeça de boca fechada à pintura, recorta igual à antiga e guarda a boca aberta como remendo (nomeb.webp)
import sys,os,json,numpy as np,onnxruntime as rt
from PIL import Image,ImageFilter
D='/home/user/duelo/arte/';V='antigas/bocas_abertas/';Q=json.load(open('bq.json'));B=json.load(open('bocas.json')) if os.path.exists('bocas.json') else {}
S=rt.InferenceSession('biref.onnx',rt.SessionOptions(),providers=['CPUExecutionProvider'])
def alfa(im):
    x=np.asarray(im.resize((1024,1024),3),np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=S.run(None,{S.get_inputs()[0].name:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    return np.asarray(Image.fromarray((y*255).astype(np.uint8)).resize(im.size,3),np.float32)/255
bl=lambda a,r:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
for n in sys.argv[1:]:
    G=np.asarray(Image.open(n+'.png').convert('RGB'),np.float32)/255;C=G.copy();T=np.zeros(G.shape[:2],np.float32)
    for k in Q:
        if k[:3]!=n:continue
        X,Y,L,ox,oy=Q[k];N=np.asarray(Image.open(f'bf_{k}.png').convert('RGB').resize((L,L),3),np.float32)/255;O=G[Y:Y+L,X:X+L]
        N=N+(np.median(O-N,(0,1)));d=bl(np.abs(N-O).max(2),2.5)
        m=np.asarray(Image.fromarray(((d>.075)*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4)),np.float32)/255
        e=np.minimum(np.arange(L),np.arange(L)[::-1])/(L*.08);e=np.clip(e,0,1);ey=e.copy();
        if Y<30:ey[:L//2]=1
        m=m*np.minimum(e[None],ey[:,None]);C[Y:Y+L,X:X+L]=O*(1-m[...,None])+N*m[...,None];T[Y:Y+L,X:X+L]=np.maximum(T[Y:Y+L,X:X+L],m)
    C=np.clip(C,0,1);im=Image.fromarray((C*255).astype(np.uint8));im.save(n+'_fechada.png');A=alfa(im);c=C
    bg=np.median(np.concatenate([c[:8].reshape(-1,3),c[:,:8].reshape(-1,3)]),0);a3=np.clip(A,.02,1)[...,None];c=np.where(A[...,None]<.98,np.clip((c-bg*(1-a3))/a3,0,1),c)
    v=c@np.array([.3,.59,.11]);alt=sum(bl(A,q)*w for q,w in[(6,.2),(16,.3),(34,.5)])*A
    old=Image.open(V+n+'.webp').convert('RGBA');oM=Image.open(V+n+'m.webp').convert('RGBA');W,H=old.size;f=lambda q:q[oy:oy+H,ox:ox+W]
    t=f(T);ys,xs=np.where(t>.02);x0,x1,y0,y1=max(0,xs.min()-4),min(W,xs.max()+5),max(0,ys.min()-4),min(H,ys.max()+5);t=np.clip(bl(t,3)*1.6,0,1)[...,None]
    mist=lambda a,b:(a*(1-t)+b*t)
    oa=np.asarray(old,np.float32)/255;na=np.dstack([np.clip(f(c),0,1),f(A)]);pa=np.concatenate([oa[...,:3]*oa[...,3:],oa[...,3:]],2);pn=np.concatenate([na[...,:3]*na[...,3:],na[...,3:]],2);p=mist(pa,pn);p[...,:3]/=np.maximum(p[...,3:],1e-3)
    Image.fromarray((np.clip(p,0,1)*255).astype(np.uint8),'RGBA').save(D+n+'.webp',quality=88,method=6)
    mm=mist(np.asarray(oM,np.float32)/255,np.dstack([f(A)*0,f(alt),f(v),f(A)]));Image.fromarray((np.clip(mm,0,1)*255).astype(np.uint8),'RGBA').save(D+n+'m.webp',quality=82,method=6,exact=True)
    old.crop((x0,y0,x1,y1)).save(D+n+'b.webp',quality=86,method=6);B[n]=[round(z,4) for z in(x0/W,y0/H,(x1-x0)/W,(y1-y0)/H)];json.dump(B,open('bocas.json','w'));print(n,B[n],os.path.getsize(D+n+'b.webp')//1024,'KB',flush=True)
