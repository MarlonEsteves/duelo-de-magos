import numpy as np,cv2
G=cv2.imread('b_guia.png').astype(np.float32);C=cv2.resize(cv2.imread('b_cab_1.png'),(264,226),interpolation=cv2.INTER_AREA).astype(np.float32);A=cv2.imread('b_a.png').astype(np.float32)
F=G.copy();F[186:412,26:290]=C;bg=np.median(G[:10].reshape(-1,3),0);bc=np.median(C[:40,:40].reshape(-1,3),0)
F=np.power(np.clip(F*(bg/bc),0,255)/255,1.12)*255;F=np.where((np.abs(F-F[200,40]).max(2)<9)[...,None],bg,F)
P=lambda p,s:cv2.GaussianBlur(cv2.fillPoly(np.zeros(G.shape[:2],np.uint8),[np.array(p,np.int32)],1).astype(np.float32),(0,0),s)[...,None]
v=[(26+x*264/768,186+y*226/656) for x,y in[(300,175),(330,160),(362,155),(380,190),(425,215),(440,270),(478,270),(440,335),(425,352),(380,362),(300,372)]]
a=P(v,1.0);o=G*(1-a)+F*a
hs=cv2.cvtColor(A/255,cv2.COLOR_BGR2HSV);t=P([(44,398),(60,400),(82,398),(84,412),(70,424),(46,422)],1)*cv2.GaussianBlur((hs[...,2]>.55).astype(np.float32)*(np.abs(A-np.median(A[:10].reshape(-1,3),0)).max(2)>14),(0,0),.6)[...,None]
o=o*(1-t)+A*t;cv2.imwrite('j_a.png',np.clip(o,0,255).round().astype(np.uint8))
