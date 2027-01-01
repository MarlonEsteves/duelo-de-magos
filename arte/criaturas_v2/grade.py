import cv2,numpy as np,sys
from PIL import Image
# grade.py arquivo x0 y0 x1 y1 escala passo saida  (pixels)
f,x0,y0,x1,y1,s,p,o=sys.argv[1],*map(int,sys.argv[2:8]),sys.argv[8]
im=np.asarray(Image.open(f).convert('RGBA')).astype('f4');a=im[...,3:]/255;v=(im[...,2::-1]*a+np.array([170,140,190.])*(1-a)).astype('u1')[y0:y1,x0:x1];v=cv2.resize(v,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
for x in range((x0//p+1)*p,x1,p):X=(x-x0)*s;cv2.line(v,(X,0),(X,v.shape[0]),(255,0,255),1);cv2.putText(v,str(x),(X+2,12),0,.45,(0,0,255),1)
for y in range((y0//p+1)*p,y1,p):Y=(y-y0)*s;cv2.line(v,(0,Y),(v.shape[1],Y),(255,0,255),1);cv2.putText(v,str(y),(2,Y-2),0,.45,(0,0,255),1)
cv2.imwrite(o,v)
