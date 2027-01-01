# acerta a máscara (m??m) no lugar da boca fechada
import json,numpy as np,os,sys
from PIL import Image,ImageFilter
D='/home/user/duelo/arte/';B=json.load(open('../bocas.json'))
for k in sys.argv[1:]:
    g=f'rec_v1/{k}m_aberta.webp'
    if not os.path.exists(g):Image.open(D+k+'m.webp').convert('RGBA').save(g,lossless=True,exact=True)
    M=np.asarray(Image.open(g)).astype('f4').copy();N=np.asarray(Image.open(f'rec/{k}.webp').convert('RGBA'));O=np.asarray(Image.open(f'rec_v1/{k}_aberta.webp').convert('RGBA'))
    H,W=N.shape[:2];x,y,w,h=[round(v) for v in np.array(B[k])*[W,H,W,H]];s=np.zeros((H,W),bool);s[y:y+h,x:x+w]=(np.abs(N[y:y+h,x:x+w].astype(int)-O[y:y+h,x:x+w]).max(2)>10);c=s&(N[...,3]>20)
    md=np.median(M[y:y+h,x:x+w][O[y:y+h,x:x+w,3]>250],0);M[c,:3]=md[:3];M[s,3]=N[s][:,3]
    Image.fromarray(M.clip(0,255).astype('u1')).save(D+k+'m.webp',quality=82,method=6,exact=True);print(k,md)
