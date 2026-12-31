import numpy as np,cv2
from PIL import Image
im=Image.open('granito.png').convert('RGB');c=np.asarray(im,np.float32)/255;H,W=c.shape[:2];bg=np.median(np.concatenate([c[:6].reshape(-1,3),c[-6:].reshape(-1,3)]),0)
d=np.abs(c-cv2.GaussianBlur(c,(0,0),1)).max(2)+np.abs(c-bg).max(2);m=cv2.morphologyEx((d>.09).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cs=sorted(cs,key=cv2.contourArea,reverse=True)[:4];cs=cs+cs[:2];print([int(cv2.contourArea(q)) for q in cs])
L=112;o=np.zeros((L*2,L*3,4),np.float32)
for i,q in enumerate(cs):
    a=np.zeros((H,W),np.uint8);cv2.drawContours(a,[q],-1,255,-1);a=cv2.erode(a,np.ones((5,5)));x,y,w,h=cv2.boundingRect(q);p=np.dstack([c,a.astype(np.float32)/255])[y:y+h,x:x+w];s=(L-12)/max(w,h);p=cv2.resize(p,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA)
    if i>3:p=np.rot90(p[:,::-1]).copy()
    X=i%3*L+(L-p.shape[1])//2;Y=i//3*L+(L-p.shape[0])//2;o[Y:Y+p.shape[0],X:X+p.shape[1]]=p
o[...,:3]=np.clip(o[...,:3]*np.array([.86,.80,.74])-.02,0,1)
Image.fromarray((o*255).astype(np.uint8),'RGBA').save('/home/user/duelo/arte/fs_gran.webp',quality=88)
v=o[...,:3]*o[...,3:]+np.array([.2,.42,.42])*(1-o[...,3:]);Image.fromarray((v*255).astype(np.uint8)).save('../gran.png')
