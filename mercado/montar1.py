# 1) recortes (usa o recortador uma vez por pintura) -> eu/a_<arquivo>.npy ; rodar sem pintor ligado
import sys,os,numpy as np,onnxruntime as rt
from PIL import Image
S=rt.InferenceSession('biref.onnx',providers=['CPUExecutionProvider'])
for f in sys.argv[1:]:
    o=f'eu/a_{f}.npy'
    if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f+'.png'):continue
    im=Image.open(f+'.png').convert('RGB');x=np.asarray(im.resize((1024,1024),Image.LANCZOS),np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=S.run(None,{S.get_inputs()[0].name:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    np.save(o,(np.asarray(Image.fromarray((y*255).astype(np.uint8)).resize(im.size,Image.LANCZOS))));print(f,flush=True)
