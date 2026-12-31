# devolve as cores originais: o claro-escuro fino vem da pintura nova, a cor e a luz largas vêm da pintura que já estava no jogo
import sys,numpy as np,cv2
n,src,out=sys.argv[1:4];boca=[tuple(map(int,p.split(','))) for p in sys.argv[4].split()] # contorno da boca nova, que não recebe a cor antiga
N=cv2.imread(src).astype(np.float32)/255;R=cv2.imread(f'ref_{n}.png').astype(np.float32)/255;H,W=N.shape[:2]
dif=lambda c:(np.abs(c-np.median(np.concatenate([c[:8].reshape(-1,3),c[:,:8].reshape(-1,3)]),0)).max(2))
mr=(np.abs(R-R[2,2]).max(2)>.02).astype(np.float32)
b=np.zeros((H,W),np.uint8);cv2.fillPoly(b,[np.array(boca,np.int32)],1);m=mr*(1-b);G=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
L=lambda c:cv2.cvtColor(np.clip(c,0,1),cv2.COLOR_BGR2LAB);ln,lr=L(N),L(R);s=9
w=G(m,s)+1e-3;an=G(ln*m[...,None],s)/w[...,None];ar=G(lr*m[...,None],s)/w[...,None]
f=float(sys.argv[5]) if len(sys.argv)>5 else .85;d=(ar-an);d[...,0]*=f
o=ln+d*G(m*(1-G(b.astype(np.float32),4)),1.2)[...,None]
cv2.imwrite(out,(np.clip(cv2.cvtColor(o,cv2.COLOR_LAB2BGR),0,1)*255).round().astype(np.uint8))
