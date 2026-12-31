# uso: lote.py lista.json ; [{o,w,h,s,p,t,ref?}] carrega uma vez e pinta tudo que ainda não existe
import sys,os,json,time,numpy as np,openvino as ov,openvino_genai as g
from PIL import Image
L=[x for x in json.load(open(sys.argv[1])) if not os.path.exists(x['o'])];a=time.time();P={}
for x in L:
    k='ref' in x
    if k not in P:P.clear();P[k]=(g.Image2ImagePipeline if k else g.Text2ImagePipeline)('mix','CPU');print('carregou',round(time.time()-a),flush=True)
    b=time.time();kw=dict(width=x['w'],height=x['h'],num_inference_steps=x['p'],generator=g.CppStdGenerator(x['s']),callback=lambda s,n,l:print(' passo',s+1,n,round(time.time()-b),flush=True) or False)
    r=P[k].generate(x['t'],ov.Tensor(np.array(Image.open(x['ref']).convert('RGB').resize((x['w'],x['h'])))[None]),**kw) if k else P[k].generate(x['t'],**kw)
    Image.fromarray(r.data[0]).save(x['o']);print(x['o'],round(time.time()-b),'s',flush=True)
