# Abissal menos preto: escamas em roxo acinzentado, com volume; chifres, olho, boca e cristais quase não mudam
import sys,numpy as np,cv2
src,out,ch=sys.argv[1:4];I=cv2.imread(src).astype(np.float32)/255;H,W=I.shape[:2];bg=np.median(I[:10].reshape(-1,3),0)
L=I@np.array([.11,.59,.30],np.float32);mx,mn=I.max(2),I.min(2);sat=(mx-mn)/np.maximum(mx,.02)
f=(np.abs(I-bg).max(2)>.16).astype(np.uint8);f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((5,5)));n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+s[1:,4].argmax()).astype(np.uint8)
# sombra no chão fica fora
ch_=((sat<.10)&(np.arange(H)[:,None]>545)&(L>.22)&(cv2.blur(np.abs(cv2.Laplacian(L,cv2.CV_32F)),(9,9))<.012)).astype(np.uint8);f=f*(1-ch_)
m=cv2.GaussianBlur(f.astype(np.float32),(0,0),.8)
G=lambda s:cv2.GaussianBlur(L*m,(0,0),s)/(cv2.GaussianBlur(m,(0,0),s)+1e-3)
det=L-G(10);y=np.clip(L,0,1)
a=.155+.80*np.power(y,.62)*.78+det*.55                       # luz nova: sobe a sombra e guarda o detalhe
esc=np.clip((.42-y)/.22,0,1)                                    # só onde era escuro
cor=np.array([1.42,.83,1.02],np.float32);cor=cor/(cor@np.array([.11,.59,.30],np.float32))
novo=np.clip(a,0,1)[...,None]*cor;viva=np.clip((sat-.38)/.25,0,1)*np.clip((mx-.16)/.2,0,1) # roxo que já existia só ganha luz
clar=I*(1+.55*np.clip(1-mx/.6,0,1))[...,None]
novo=novo*(1-viva[...,None])+clar*viva[...,None]
hz=np.zeros((H,W),np.uint8) # chifres e boca
for p in([(100,262),(88,250),(120,150),(160,85),(152,140),(130,225)],[(160,240),(175,205),(262,190),(300,130),(350,80),(340,110),(312,165),(262,215),(190,262)],[(48,328),(100,318),(160,298),(168,318),(140,360),(118,392),(84,396),(84,360)]):cv2.fillPoly(hz,[np.array(p,np.int32)],1)
k=m*esc*(1-.62*cv2.GaussianBlur(hz.astype(np.float32),(0,0),4))*float(ch)
o=I*(1-k[...,None])+novo*k[...,None];cv2.imwrite(out,(np.clip(o,0,1)*255).round().astype(np.uint8))
