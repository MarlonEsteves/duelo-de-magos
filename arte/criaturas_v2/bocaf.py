# junta a boca fechada no rosto da Sereia e guarda a boca aberta à parte
import cv2,json,os,numpy as np
from PIL import Image
if not os.path.exists('rec_v1/m00_aberta.webp'):Image.open('rec3/m00.webp').save('rec_v1/m00_aberta.webp',lossless=True)
im=np.asarray(Image.open('rec_v1/m00_aberta.webp').convert('RGBA')).copy();x,y,w=120,40,200
n=cv2.resize(cv2.imread('bs_1.png'),(w,w),interpolation=cv2.INTER_AREA).astype('f4');o=im[y:y+w,x:x+w,2::-1].astype('f4');a=im[y:y+w,x:x+w,3]
# alinha o rosto novo ao antigo usando olhos, coroa e cabelo (sem a boca)
g=lambda q:cv2.cvtColor(q.astype('u1'),cv2.COLOR_BGR2GRAY);m=(a>200).astype('u1')*255;m[105:150,45:95]=0
M=np.eye(2,3,dtype='f4');c,M=cv2.findTransformECC(g(o),g(n),M,cv2.MOTION_AFFINE,(3,200,1e-6),m,3);print('alinha',round(c,3),M.round(3).tolist())
n=cv2.warpAffine(n,M,(w,w),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite('../r1.png',cv2.resize(np.hstack([o*(a[...,None]/255.)+150*(1-a[...,None]/255.),n]).clip(0,255).astype('u1'),(1536,768),interpolation=3))
np.save('bs_al.npy',n)
L=lambda q:cv2.cvtColor((q/255).astype('f4'),cv2.COLOR_BGR2LAB);lo,ln=L(o),L(n.clip(0,255))
# pele do rosto: mesma cor média e mesmo contraste
ck=np.zeros((w,w),bool);ck[92:135,78:100]=1;ck&=(lo[...,0]>45)&(ln[...,0]>45)
print('pele',lo[ck].mean(0).round(1),ln[ck].mean(0).round(1))
pl=(ln[...,1]>2)&(ln[...,2]>6);d=lo[ck].mean(0)-ln[ck].mean(0);esc=np.clip(ln[...,0]/60,0,1)[...,None]
q=ln+d*esc;nao=cv2.GaussianBlur(((ln[...,1]<9)&(ln[...,2]<5)).astype('f4'),(0,0),.8)[...,None]*(np.arange(w)[:,None,None]>138);q=q*(1-nao)+nao*np.stack([ln[...,0]*.42,ln[...,1]*0-1,ln[...,2]*0-9],-1);lab=np.clip((q[...,1]-30)/8,0,1);q[...,1]-=lab*5;q[...,0]-=lab*3;nb=cv2.cvtColor(q.astype('f4'),cv2.COLOR_LAB2BGR).clip(0,1)*255
# região: do meio do nariz ao queixo
P=np.array([[50,93],[62,88],[74,91],[92,97],[107,106],[108,130],[100,146],[84,156],[62,157],[56,142],[51,118]],'i4');k=np.zeros((w,w),'f4');cv2.fillPoly(k,[P],1);k=cv2.GaussianBlur(k,(0,0),2.2)
fora=((np.hypot(ln[...,1],ln[...,2])<7)&(ln[...,0]>60)).astype('u1');nc,lb=cv2.connectedComponents(fora);fora=(lb==lb[110,20])&(lb>0);fa=cv2.GaussianBlur(1-cv2.dilate(fora.astype('f4'),np.ones((2,2))),(0,0),.7)
na=a/255.*(1-k)+np.minimum(np.maximum(a/255.,(k>.5)*1.),fa)*k
out=o*(1-k[...,None])+nb*k[...,None]
R=im.copy();R[y:y+w,x:x+w,:3]=out[...,::-1].clip(0,255);R[y:y+w,x:x+w,3]=(na*255).clip(0,255)
Image.fromarray(R).save('rec3/m00.webp',quality=92,method=6)
bx=(x+40,y+76,80,88);H,W=im.shape[:2];Image.fromarray(im[bx[1]:bx[1]+bx[3],bx[0]:bx[0]+bx[2]]).save('rec3/m00b.webp',quality=92,method=6)
json.dump([round(bx[0]/W,4),round(bx[1]/H,4),round(bx[2]/W,4),round(bx[3]/H,4)],open('../boca_m00.json','w'))
z=R[y:y+w,x:x+w];al=z[...,3:]/255.;v=z[...,2::-1]*al+np.array([150,140,60])*(1-al);cv2.imwrite('../r1.png',cv2.resize(v.astype('u1'),(800,800),interpolation=3))
