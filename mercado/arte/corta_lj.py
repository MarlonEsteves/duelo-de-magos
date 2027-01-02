# recorta bags, chapéus e coroas: sai PNG com fundo transparente, justo na peça
import sys,numpy as np,onnxruntime as rt
from PIL import Image,ImageFilter
S=rt.InferenceSession('biref.onnx',providers=['CPUExecutionProvider'])
for n in sys.argv[1:]:
    im=Image.open(f'lj/{n}.png').convert('RGB');x=np.asarray(im.resize((1024,1024),3),np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=S.run(None,{S.get_inputs()[0].name:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    A=np.asarray(Image.fromarray((y*255).astype(np.uint8)).resize(im.size,3),np.float32)/255;A=np.clip((A-.12)/.76,0,1);c=np.asarray(im,np.float32)/255
    bg=np.median(np.concatenate([c[:8].reshape(-1,3),c[:,:8].reshape(-1,3)]),0);a=np.clip(A,.05,1)[...,None];c=np.where(A[...,None]<.98,np.clip((c-bg*(1-a))/a,0,1),c)
    ys,xs=np.where(A>.3);b=(max(xs.min()-3,0),max(ys.min()-3,0),min(xs.max()+4,im.width),min(ys.max()+4,im.height))
    Image.fromarray((np.dstack([c,A])*255).astype(np.uint8),'RGBA').crop(b).save(f'lj/r_{n}.png');print(n,b,flush=True)
