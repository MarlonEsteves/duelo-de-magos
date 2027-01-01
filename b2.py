from brasao import *
L=[('trigo','#ffd663','#2f6b3a','#b9743f',None,'med0'),('lobo','#e9eef2','#1f3f8f','#c9ced6',None,'med0'),('aguia','#ffd663','#8c1f24','#e0b04a','#1d1d26','med1'),('dragao','#ff8a3c','#22202b','#8d8f98',None,'med1'),('arvore','#d9f0c0','#6b3f8f','#e0b04a',None,'med0'),('cervo','#ffe9b0','#0f6f73','#c98a4b','#0b3d52','med0')]
o=[]
for a in L:
    i=brasao(*a[:5],fo=a[5],n=300);al=i[...,3:]/255.;o.append((i[...,:3]*al+45*(1-al)).astype('uint8'))
cv2.imwrite('r1.png',np.vstack([np.hstack(o[:3]),np.hstack(o[3:])]))
