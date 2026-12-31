# linhas roxas acesas do corpo do Abissal: some o contorno das articulações, sobra um roxo escuro e fino. olho, coroa e cristais não mudam
import sys,numpy as np,cv2
src,out=sys.argv[1:3];I=cv2.imread(src);c=I.astype(np.float32)/255;B,G,R=c[...,0],c[...,1],c[...,2];H,W=B.shape
hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
l=((h>268)&(h<325)&(s>.42)&(v>.30)).astype(np.uint8)
z=np.zeros((H,W),np.uint8) # corpo: pescoço, ombro, pernas, barriga, rabo
cv2.fillPoly(z,[np.array(p,np.int32) for p in([(212,262),(262,258),(300,212),(312,232),(360,246),(364,330),(440,304),(505,372),(520,420),(620,478),(700,335),(740,400),(720,520),(560,520),(570,640),(150,640),(200,440),(196,372),(206,320)],)],1)
asa=np.zeros((H,W),np.uint8);cv2.fillPoly(asa,[np.array([(370,20),(768,20),(768,320),(366,320),(364,246),(430,130)],np.int32)],1);cv2.fillPoly(asa,[np.array([(40,30),(140,40),(290,150),(280,175),(215,125),(160,140)],np.int32)],1)
# a linha continua nítida: perde a luz e vira um entalhe roxo-escuro
forte=np.clip((np.minimum(R,B)-G-.10)/.14,0,1)*((h>262)|(h<330))*(z|asa)
forte=np.where((asa>0)&(v<.5),0,forte)
forte=forte.copy();forte[275:347,592:690]=0 # cristais do rabo não mudam
br=cv2.GaussianBlur(forte.astype(np.float32),(0,0),.7);br=np.maximum(br,forte)[...,None].clip(0,1)
teto=np.where(asa>0,.40,.34).astype(np.float32);ombro=np.zeros((H,W),np.uint8);cv2.fillPoly(ombro,[np.array([(262,250),(300,222),(372,240),(368,400),(276,404),(262,320)],np.int32)],1);teto=np.where(ombro>0,.25,teto);teto=cv2.GaussianBlur(teto,(0,0),5)
k=np.minimum(1,teto/np.maximum(v,.01))[...,None];lum=(c@np.array([.11,.59,.3],np.float32))[...,None];o=((c*.72+lum*.28)*k)*br+c*(1-br)
cv2.imwrite(out,(np.clip(o,0,1)*255).round().astype(np.uint8))
