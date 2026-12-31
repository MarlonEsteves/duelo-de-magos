import cv2,numpy as np
from PIL import Image
i=cv2.imread('arte/cmd_1.png');h,w=i.shape[:2];m=np.zeros((h+2,w+2),np.uint8);q=i.copy();fl=4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE
for s in((2,2),(w-3,2),(2,h-3),(w-3,h-3)):cv2.floodFill(q,m,s,0,(26,)*3,(26,)*3,fl)
A=(m[1:-1,1:-1]!=255).astype(np.uint8)*255;n,l,st,_=cv2.connectedComponentsWithStats(A);k=1+st[1:,4].argmax();A=(l==k).astype(np.uint8)*255
A=cv2.erode(A,np.ones((3,3)));A=cv2.GaussianBlur(A,(0,0),.8);ys,xs=np.where(A>128);b=(max(0,ys.min()-6),ys.max()+7,max(0,xs.min()-6),xs.max()+7)
C=Image.fromarray(np.dstack([i[...,::-1],A]),'RGBA').crop((b[2],b[0],b[3],b[1]));s=max(C.size);W=Image.new('RGBA',(s,s));W.paste(C,((s-C.width)//2,(s-C.height)//2));W.resize((160,160),3).save('/home/user/duelo/arte/i_comida.webp',quality=88)
B=Image.new('RGB',(420,420),(12,50,60));x=W.resize((400,400),3);B.paste(x,(10,10),x);B.save('ol.png')
