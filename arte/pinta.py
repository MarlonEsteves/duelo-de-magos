# uso: pinta.py saida WxH semente passos "texto" [referencia.png]
import sys,time,numpy as np,openvino as ov,openvino_genai as g
from PIL import Image
o,t,sd,ps,tx=sys.argv[1:6];w,h=map(int,t.split('x'));a=time.time()
kw=dict(width=w,height=h,num_inference_steps=int(ps),generator=g.TorchGenerator(int(sd)) if 0 else g.CppStdGenerator(int(sd)))
if len(sys.argv)>6:
    p=g.Image2ImagePipeline('mix','CPU');im=Image.open(sys.argv[6]).convert('RGB').resize((w,h));r=p.generate(tx,ov.Tensor(np.array(im)[None]),**kw)
else:p=g.Text2ImagePipeline('mix','CPU');r=p.generate(tx,**kw)
Image.fromarray(r.data[0]).save(o);print(o,round(time.time()-a),'s',flush=True)
