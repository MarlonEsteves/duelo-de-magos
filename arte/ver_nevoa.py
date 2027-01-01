import numpy as np,cv2
from nevoa_cor import pinta
bg=cv2.resize(cv2.imread('fim_arena2e.png').astype(np.float32)/255,(1080,1080));o=[]
for t in(11.2,11.7,12.2,12.7,13.2,13.7,14.3,15):
    p=pinta(np.load(f'nv/{int(t*30):04d}.npz')['d'],t=t);c=bg*(1-p[...,3:])+p[...,:3];o.append(cv2.resize(c,(500,500),interpolation=cv2.INTER_AREA))
cv2.imwrite('../rasc.png',(np.vstack([np.hstack(o[:4]),np.hstack(o[4:])])*255).clip(0,255).astype('uint8'))
