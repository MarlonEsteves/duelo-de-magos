# mede cada recorte e escreve fig.json (proporção, mão, cristal)
import glob,os,json,numpy as np
from PIL import Image
D='/home/user/duelo/arte/';F={};AJ=json.load(open('ajuste.json')) if os.path.exists('ajuste.json') else {}
for p in sorted(glob.glob(D+'*.webp')):
    n=os.path.basename(p)[:-5]
    if n.startswith('fundo') or n.endswith('_f') or (n.endswith('m') and os.path.exists(D+n[:-1]+'.webp')):continue
    im=Image.open(p).convert('RGBA');W,H=im.size;A=np.asarray(im)[...,3]>128;f={'lar':round(W/H,3)}
    if n.startswith('caj'):f['orb']=[.5,.88]
    elif n.endswith('_c') or (n.startswith('mago')):
        # a mão é a ponta do braço esticado: para a direita de costas, para a esquerda de frente
        dirt=n.endswith('_c');faixa=A[int(H*.25):int(H*.68)];xs=np.where(faixa.any(0))[0];x=xs.max() if dirt else xs.min();r=int(W*.045);cx=x-r if dirt else x+r
        ys=np.where(faixa[:,cx])[0];f['mao']=[round(cx/W,3),round(1-(ys.mean()+int(H*.25))/H,3)]
    f.update(AJ.get(n,{}));F[n]=f
json.dump(F,open('fig.json','w'));print(F)
