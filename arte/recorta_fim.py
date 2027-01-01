import numpy as np,onnxruntime as rt
from PIL import Image
S=rt.InferenceSession('biref.onnx',providers=['CPUExecutionProvider'])
for n in('um_costas','ua_costas','elaor_costas2','eremir_luta'):
    im=Image.open(n+'.png').convert('RGB');x=np.asarray(im.resize((1024,1024),Image.LANCZOS),np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=S.run(None,{S.get_inputs()[0].name:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    A=np.asarray(Image.fromarray((y*255).astype(np.uint8)).resize(im.size,Image.LANCZOS),np.float32)/255;A=np.clip((A-.15)/.8,0,1)
    c=np.asarray(im,np.float32)/255;bg=np.median(c[:8].reshape(-1,3),0);a3=np.clip(A,.05,1)[...,None];c=np.where(A[...,None]<.99,np.clip((c-bg*(1-a3))/a3,0,1),c)
    o=Image.fromarray((np.dstack([c,A])*255).astype(np.uint8),'RGBA');o.crop(o.getchannel('A').point(lambda v:255*(v>40)).getbbox()).save(n+'_r.png')
    print(n,flush=True)
