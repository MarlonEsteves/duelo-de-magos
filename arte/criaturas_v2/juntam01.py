# junta as duas metades pintadas da Hidra, cada uma alinhada à guia
import cv2,numpy as np
g=cv2.imread('fg_m01.png');H,W=g.shape[:2];o=np.zeros_like(g);G=lambda q:cv2.cvtColor(q,cv2.COLOR_BGR2GRAY)
for s,a in(('e',0),('d',W//2)):
    r=g[:,a:a+W//2];n=cv2.resize(cv2.imread(f'fc_m01{s}.png'),(W//2,H),interpolation=cv2.INTER_AREA);M=np.eye(2,3,dtype='f4');c,M=cv2.findTransformECC(G(r),G(n),M,cv2.MOTION_AFFINE,(3,120,1e-6),None,3);print(s,round(c,3));o[:,a:a+W//2]=cv2.warpAffine(n,M,(W//2,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
for P in([(69,30.2),(70.2,30.4),(71.6,30),(71.8,34),(69,34)],[(87.3,51.6),(89.6,51.4),(89.6,54),(87.3,54)]):cv2.fillPoly(o,[np.array([(x*W/100,y*H/100) for x,y in P]).round().astype('i4')],[int(v) for v in np.median(o[:60,:60].reshape(-1,3),0)])
cv2.imwrite('fc_m01.png',o)
