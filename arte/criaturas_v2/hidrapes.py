import cv2,json,numpy as np
a=cv2.imread('d6_m01_6.png')
A=[(632,389),(650,381),(668,370),(685,357),(698,344),(703,338),(740,300),(775,290),(781,291),(789,302),(800,312),(812,322),(823,329),(820,334),(810,336),(806,341),(801,346),(797,352),(796,358),(780,362),(740,386),(700,408),(660,416),(652,413),(645,405),(632,397)]
B=[(790,298),(800,302),(812,306),(823,309),(823,296),(800,292)]
D=[(634,166),(630,180),(628,190),(625,200),(620,212),(617,222),(611,235),(604,246),(598,255),(588,265),(578,277),(571,288),(572,290),(580,291),(590,293),(597,299),(601,304),(628,272),(645,235),(645,166)]
S=8;m=np.zeros((a.shape[0]*S//2,a.shape[1]*S//2),np.uint8)
for p in(A,B,D):cv2.fillPoly(m,[(np.array(p)*S//2)],255)
m=cv2.resize(m,a.shape[1::-1],interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
bg=np.zeros_like(a,float)
# fundo: cor do cinza ao lado
bg[:]=np.median(a[230:330,640:655].reshape(-1,3),0)
bg[330:]=np.median(a[395:415,700:760].reshape(-1,3),0)
bg=cv2.GaussianBlur(bg,(0,0),25)
o=a*(1-m)+bg*m
cv2.imwrite('gp_m01.png',o.clip(0,255).astype('uint8'))
z=lambda x,y,s:cv2.resize(o[y:y+s,x:x+s].clip(0,255).astype('uint8'),(768,768),interpolation=3)
x=z(714,255,192);y=z(520,120,192);cv2.imwrite('gp1.png',x);cv2.imwrite('gp2.png',y);cv2.imwrite('../rasc.png',np.hstack([x,y]))
