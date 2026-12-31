# Abissal: corpo e pescoço travados; só os dois chifres de cima e a cauda mudam. uso: chifre_cauda.py entra sai
import sys,numpy as np,cv2
B=cv2.imread(sys.argv[1]).astype(np.float32)/255;K=cv2.imread('velhas/abissal_recusado/pescoco_curto/k_a_281.png').astype(np.float32)/255
h,w=B.shape[:2];bgB=np.median(B[:10].reshape(-1,3),0);bgK=np.median(K[:10].reshape(-1,3),0)
P=lambda p:cv2.fillPoly(np.zeros((h,w),np.uint8),[np.array(p,np.int32)],1)
g=lambda m,s=.8:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
# cor: tira o contorno azul e aproxima do chumbo do corpo
v=cv2.cvtColor(K,cv2.COLOR_BGR2HSV);roxo=((v[...,0]>262)&(v[...,1]>.25)).astype(np.float32);roxo=cv2.GaussianBlur(roxo,(0,0),1)[...,None]
gr=K.mean(2,keepdims=True);gr=np.clip(np.power(gr,.86)*1.12,0,1);Kc=gr*np.array([1.04,.98,1.0])*(1-roxo)+np.clip(K*1.15,0,1)*roxo
soK=(np.abs(K-bgK).max(2)>.13).astype(np.uint8)
def leva(pol,de,para,s,rot=0,solto=True):
    m=P(pol)*(soK if solto else 1);n,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(st[1:,4])).astype(np.uint8);m=cv2.erode(m,np.ones((3,3)))
    M=cv2.getRotationMatrix2D(de,rot,s);M[0,2]+=para[0]-de[0];M[1,2]+=para[1]-de[1]
    return cv2.warpAffine(Kc.astype(np.float32),M,(w,h),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC),cv2.warpAffine(g(m,.7)[...,0],M,(w,h))[...,None]
o=B.copy()
# cauda
perna=[(479,378),(497,405),(502,434),(501,484),(516,489),(524,498),(530,512),(533,540)]
velha=P([(500,430),(514,428)]+[(540,425),(690,400),(720,410),(700,470),(600,545),(533,533)]+perna[::-1][1:6]);fundo=g(velha,.8);o=o*(1-fundo)+bgB*fundo
c,a=leva([(503,372),(520,375),(560,410),(600,440),(640,440),(690,400),(560,380),(590,270),(700,270),(740,400),(720,530),(560,530),(534,510),(531,487),(514,487),(503,455)],(503,375),(501,421),.85)
frente=1-g(P([(400,300)]+perna+[(533,600),(400,600)]),.7);a=a*frente;o=o*(1-a)+np.clip(c,0,1)*a
# chifres: apaga os antigos e põe os grandes
m=((P([(66,352),(70,335),(80,300),(86,262),(94,262),(104,300),(97,348),(94,356)])|P([(134,322),(155,296),(163,254),(174,254),(176,292),(160,312),(146,330)]))).astype(np.uint8)
o=cv2.inpaint((np.clip(o,0,1)*255).astype(np.uint8),m,3,cv2.INPAINT_TELEA).astype(np.float32)/255*g(m)+o*(1-g(m))
# atrás do chifre antigo: fundo limpo à esquerda da borda da asa, asa lisa à direita
f=g(P([(120,300),(136,280),(154,262),(163,282),(171,298),(172,322),(110,345),(104,318)]),.8);o=o*(1-f)+bgB*f
f=g(P([(87,328),(113,328),(110,342),(102,348),(92,351),(87,350)]),.8);o=o*(1-f)+bgB*f
for pol,de,para,s,r in(([(176,244),(168,230),(178,215),(205,204),(240,193),(262,177),(279,157),(296,131),(318,102),(348,86),(332,104),(318,130),(305,156),(290,180),(266,211),(235,229),(212,243),(196,262),(184,258)],(186,246),(87,357),.76,37),
 ([(176,244),(168,230),(178,215),(205,204),(240,193),(262,177),(279,157),(296,131),(318,102),(348,86),(332,104),(318,130),(305,156),(290,180),(266,211),(235,229),(212,243),(196,262),(184,258)],(186,246),(126,352),.94,0)):
    c,a=leva(pol,de,para,s,r,False);o=o*(1-a)+np.clip(c,0,1)*a
# a base do chifre vem junto com a sobrancelha dela, com borda macia, para nascer da testa
b=np.array([(168,226),(160,236),(146,243),(148,256),(168,262),(186,270),(200,268),(200,240),(182,226)],np.int32);M=np.float32([[.94,0,126-186*.94],[0,.94,352-246*.94]])
a=cv2.warpAffine(g(cv2.erode(P(b),np.ones((3,3))),2.0)[...,0],M,(w,h))[...,None];c=cv2.warpAffine(Kc.astype(np.float32),M,(w,h),flags=cv2.INTER_CUBIC);o=o*(1-a)+np.clip(c,0,1)*a
cv2.imwrite(sys.argv[2],(np.clip(o,0,1)*255).round().astype(np.uint8))
