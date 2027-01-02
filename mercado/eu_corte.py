# 1ª parte: recorta as pinturas grandes do jogador. sai eu/<nome>.npz com cor limpa, alfa, manto (k) e sombra (v), já na caixa do corpo de antes, com 760 de altura
import sys,os,numpy as np,cv2,onnxruntime as rt
from PIL import Image,ImageFilter
S=rt.InferenceSession('biref.onnx',rt.SessionOptions(),providers=['CPUExecutionProvider'])
def alfa(im):
    x=np.asarray(im.resize((1024,1024),Image.LANCZOS),np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=S.run(None,{S.get_inputs()[0].name:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    return np.asarray(Image.fromarray((y*255).astype(np.uint8)).resize(im.size,Image.LANCZOS),np.float32)/255
bl=lambda a,r:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
def caixa(n):
    f=f'eu/{n}_cx.npy'
    if os.path.exists(f):return np.load(f)
    im=Image.open(n+'k.png').convert('RGB');A=alfa(im);ys,xs=np.where(A>.5);b=np.array([max(xs.min()-14,0),max(ys.min()-6,0),min(xs.max()+14,A.shape[1]),min(ys.max()+2,A.shape[0]),*im.size]);np.save(f,b);return b
for o in sys.argv[1:]:
    n=o.split('_',1)[1];sai=f'eu/{o}.npz'
    if os.path.exists(sai):continue
    b=caixa(n);im=Image.open(o+'.png').convert('RGB');A=alfa(im);c=np.asarray(im,np.float32)/255
    bg=np.median(np.concatenate([c[:8].reshape(-1,3),c[:,:8].reshape(-1,3)]),0);a3=np.clip(A,.02,1)[...,None];c=np.where(A[...,None]<.98,np.clip((c-bg*(1-a3))/a3,0,1),c)
    r,g,z=c[...,0],c[...,1],c[...,2];mx=c.max(2);mg=np.minimum(r,z)-g;k=np.clip((mg/np.maximum(mx,.05)-.22)/.2,0,1)*A;k=bl(k,.8);v=np.maximum(r,z)*.75+g*.5;m=k>.5;p1,p2=np.percentile(v[m],[2,98]);v=np.where(k>.05,np.clip((v-p1)/(p2-p1),0,1)*.86+.06,c@[.3,.59,.11])
    s=np.clip(np.minimum(r,z)-g,0,1)*(1-k);c=c-np.stack([s*.8,s*0,s*.8],-1)
    # a mesma caixa de antes: a mão, os pés e o manto ficam no lugar
    sx,sy=im.width/b[4],im.height/b[5];x0,y0,x1,y1=b[0]*sx,b[1]*sy,b[2]*sx,b[3]*sy;h=760;w=int(round((b[2]-b[0])*h/(b[3]-b[1])/2)*2);M=np.float32([[w/(x1-x0),0,-x0*w/(x1-x0)],[0,h/(y1-y0),-y0*h/(y1-y0)]])
    W=lambda q:cv2.warpAffine(q.astype('float32'),M,(w,h),flags=cv2.INTER_AREA if h<y1-y0 else cv2.INTER_CUBIC)
    AP=W(A);C=W(c*A[...,None])/np.maximum(AP[...,None],.02)
    np.savez_compressed(sai,c=np.clip(C,0,1).astype('float16'),a=np.clip(AP,0,1).astype('float16'),k=np.clip(W(k),0,1).astype('float16'),v=np.clip(W(v),0,1).astype('float16'));print(o,w,h,'escala',round(h/(y1-y0),3),flush=True)
