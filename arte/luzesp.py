# luzesp.py nome alfa: deixa o corpo levemente translúcido, mais embaixo do que na cabeça
import sys,numpy as np
from PIL import Image
D='/home/user/duelo/arte/'
for n in sys.argv[1:]:
    for s in('','m'):
        p=D+n+s+'.webp';a=np.asarray(Image.open(p).convert('RGBA')).astype(float);h=a.shape[0];k=np.interp(np.arange(h)/h,[0,.45,1],[.95,.88,.62])[:,None];a[...,3]*=k;Image.fromarray(a.astype(np.uint8),'RGBA').save(p,quality=88,method=6,exact=True)
