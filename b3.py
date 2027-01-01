from pers2 import *
import os
W=lambda f,i:cv2.imwrite(D+f+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,92])
for k in('cfog','cagu','cter','car'):
    i=cv2.imread(D+'br_'+k+'.png');g=cv2.GaussianBlur(cv2.cvtColor(i,6),(0,0),2)
    c=cv2.HoughCircles(g,cv2.HOUGH_GRADIENT,1.5,400,param1=90,param2=30,minRadius=185,maxRadius=250)[0][0];x,y,r=c;print(k,c);r-=3;n=200
    M=np.float32([[n/2/r,0,n/2-x*n/2/r],[0,n/2/r,n/2-y*n/2/r]]);o=cv2.warpAffine(i,M,(n,n),flags=cv2.INTER_AREA);Y,X=np.mgrid[:n,:n]+.5
    W(k,np.dstack([o,(np.clip(n/2-1-np.hypot(X-n/2,Y-n/2),0,1)*255).astype('uint8')]))
V=('trigo','#ffd663','#2f6b3a','#b9743f')
v=brasao(*V,n=512);W('vila',v)
S=['trigo','cajado','arvore','lobo','aguia','urso','cervo','montanha','moinho','espada','livro','dragao']
for s in S:
    g,a=simbolo(s,120);W('m_'+s,np.dstack([np.clip(tinge(g*.93,'#ffd663' if s=='trigo' else '#d9dedc'),0,255).astype('uint8'),(a*255).astype('uint8')]))
for j,(f,c2,d) in enumerate([('med0',None,0),('med0','#e0b04a',0),('med0','#e0b04a',1),('med1',None,0),('med1','#e0b04a',0),('med1','#e0b04a',1)]):
    # só o fundo, sem símbolo
    import brasao as Q;sv=Q.simbolo;Q.simbolo=lambda k,z:(np.zeros((z,z)),np.zeros((z,z)));W(f'f{j}',Q.brasao('x',V[1],V[2],V[3],c2,f,n=120,div=d));Q.simbolo=sv
ex=[('lobo','#e9eef2','#1f3f8f','#c9ced6',None,'med0'),('aguia','#ffd663','#8c1f24','#e0b04a','#1d1d26','med1'),('dragao','#ff8a3c','#22202b','#8d8f98',None,'med1'),('arvore','#d9f0c0','#6b3f8f','#e0b04a',None,'med0')]
for j,e in enumerate(ex):W(f'ex{j}',brasao(*e[:5],fo=e[5],n=200))
P=figura('mago_c',dict(capa='#1e2f6b',cabelo='#6b3a1e',chapeu='#2a2b36',botas='#6b3a1e'),v,POS['mago_c'],3);W('eu',cv2.resize(P,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
P=figura('maga_c',dict(capa='#7c1f26',cabelo='#d9a441'),brasao('aguia','#ffd663','#8c1f24','#e0b04a','#1d1d26','med1'),POS['maga_c'],3);W('ela',cv2.resize(P,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
