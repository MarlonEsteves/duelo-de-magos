# tira pedacinhos soltos do corpo (brasas, gotas pintadas que ficariam paradas no ar): python3 solto.py nome...
import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
D='/home/user/duelo/arte/'
for n in sys.argv[1:]:
    c=Image.open(D+n+'.webp').convert('RGBA');m=Image.open(D+n+'m.webp').convert('RGBA');A=np.asarray(c).copy();B=np.asarray(m).copy();l,k=nd.label(A[...,3]>40);s=nd.sum(np.ones_like(l),l,range(1,k+1));g=1+int(np.argmax(s));perto=nd.binary_dilation(l==g,iterations=3);A[~perto,3]=0;B[~perto,3]=0
    Image.fromarray(A).save(D+n+'.webp',quality=88,method=6);Image.fromarray(B).save(D+n+'m.webp',quality=82,method=6,exact=True);print(n,'pedaços tirados',k-1)
