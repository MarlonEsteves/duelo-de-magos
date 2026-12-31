# corta.py nome... : recorta o fundo, separa o manto (magenta) e faz as máscaras. sai em /home/user/duelo/arte/nome.webp e nomem.webp
import sys,os,numpy as np,onnxruntime as rt
from PIL import Image,ImageFilter
D='/home/user/duelo/arte/';os.makedirs(D,exist_ok=True);S=rt.InferenceSession('biref.onnx',rt.SessionOptions(),providers=['CPUExecutionProvider'])
def alfa(im):
    x=np.asarray(im.resize((1024,1024),Image.LANCZOS),np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=S.run(None,{S.get_inputs()[0].name:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    return np.asarray(Image.fromarray((y*255).astype(np.uint8)).resize(im.size,Image.LANCZOS),np.float32)/255
bl=lambda a,r:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
for n in sys.argv[1:]:
    o=n+'k' if os.path.exists(n+'k.png') else n;im=Image.open(o+'.png').convert('RGB');A=alfa(im);c=np.asarray(im,np.float32)/255
    # tira a cor do fundo das bordas
    bg=np.median(np.concatenate([c[:8].reshape(-1,3),c[:,:8].reshape(-1,3)]),0);a3=np.clip(A,.02,1)[...,None];c=np.where(A[...,None]<.98,np.clip((c-bg*(1-a3))/a3,0,1),c)
    r,g,b=c[...,0],c[...,1],c[...,2];mx=c.max(2);mg=np.minimum(r,b)-g;k=np.clip((mg/np.maximum(mx,.05)-.22)/.2,0,1)*A if o.endswith('k') else A*0
    k=bl(k,.8);v=np.maximum(r,b)*.75+g*.5;m=k>.5
    if m.sum()>500:p1,p2=np.percentile(v[m],[2,98]);v=np.where(k>.05,np.clip((v-p1)/(p2-p1),0,1)*.86+.06,c@[.3,.59,.11])
    else:v=c@np.array([.3,.59,.11])
    # sobra de rosa refletida fora do manto
    s=np.clip(np.minimum(r,b)-g,0,1)*(1-k)
    if o.endswith('k'):c=c-np.stack([s*.8,s*0,s*.8],-1)
    alt=sum(bl(A,q)*w for q,w in[(6,.2),(16,.3),(34,.5)])*A
    ys,xs=np.where(A>.5);y0,y1,x0,x1=max(ys.min()-6,0),min(ys.max()+2,A.shape[0]),max(xs.min()-14,0),min(xs.max()+14,A.shape[1])
    f=lambda q:q[y0:y1,x0:x1];C=Image.fromarray((np.dstack([np.clip(f(c),0,1),f(A)])*255).astype(np.uint8),'RGBA');M=Image.fromarray((np.dstack([f(k),f(alt),f(v)])*255).astype(np.uint8),'RGB')
    if n.endswith('_f'):
        # retrato da escolha: já sai com o manto neutro, sem a marcação rosa
        t=k[...,None];nv=np.array([.05,.07,.13])*(1-v[...,None])+np.array([.40,.46,.62])*v[...,None];q=np.clip(c*(1-t)+nv*t,0,1);C=Image.fromarray((np.dstack([f(q),f(A)])*255).astype(np.uint8),'RGBA');C.thumbnail((420,460),Image.LANCZOS);C.save(D+n+'.webp',quality=86,method=6);print(n,C.size);continue
    M.putalpha(255);C.save(D+n+'.webp',quality=88,method=6);M=M.convert('RGB')
    # a máscara guarda o alfa no canal A para a sombra
    M=Image.merge('RGBA',[*M.split(),Image.fromarray((f(A)*255).astype(np.uint8))]);M.save(D+n+'m.webp',quality=82,method=6,exact=True)
    print(n,C.size,os.path.getsize(D+n+'.webp')//1024,'KB',os.path.getsize(D+n+'m.webp')//1024,'KB','manto',round(float((k>.5).sum()/(A>.5).sum()),2))
