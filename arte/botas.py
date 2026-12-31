# corpo (manto fechado) e uma bota, separados, para cada pé andar sozinho
import numpy as np,cv2
from PIL import Image
D='/home/user/duelo/arte/';a=np.array(Image.open('velho/passo.webp').convert('RGBA')).astype(np.float32);H,W=a.shape[:2];c=W//2
m=a.copy();d=a[:,c:W];m[:,c-d.shape[1]:c]=d[:,::-1];y0=int(H*.785);ys0=y0
per=a[y0+8:,int(W*.42):int(W*.62)].copy()
yy=np.arange(H)[:,None];b=(m[...,2]>m[...,0]*1.05)&(m[...,3]>40);f=((yy<y0-6)&(m[...,3]>10))|b
f=cv2.morphologyEx(f.astype('uint8'),cv2.MORPH_OPEN,np.ones((3,3)));n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+s[1:,4].argmax())
f=cv2.GaussianBlur(f.astype(np.float32),(0,0),.8);m[...,3]*=np.where(yy<y0-20,1,f)
g=cv2.GaussianBlur(m[...,:3],(0,0),sigmaX=16,sigmaY=5);w=(np.clip((yy-135)/40,0,1)*np.clip((ys0-yy)/25,0,1)*np.clip((62-abs(np.arange(W)[None]-c))/25,0,1)*.7)[...,None];m[...,:3]=m[...,:3]*(1-w)+g*w
ys=np.where(m[...,3].max(1)>40)[0].max()+3;m=m[:ys]
topo=np.repeat(per[2:3],46,0);topo[...,:3]*=.75;p=np.vstack([topo,per[2:]]);bb=np.where(p[...,3].max(1)>60)[0].max()+3;p=p[:bb]
xs=np.where(p[60:,:,3].max(0)>60)[0];p=p[:,max(0,xs.min()-3):xs.max()+4];p[:3,:,3]=0
for q,nm in((m,'corpo'),(p,'bota')):Image.fromarray(q.clip(0,255).astype('uint8'),'RGBA').save(D+nm+'.webp',quality=90,method=6,exact=True);print(nm,q.shape)
z=Image.new('RGB',(560,500),(90,130,90))
C=Image.open(D+'corpo.webp').convert('RGBA');B=Image.open(D+'bota.webp').convert('RGBA')
for i,(u,v) in enumerate(((0,0),(-50,8))):
    X=20+i*270
    for sx,dy in((-1,u),(1,v)):
        k=B if sx>0 else B.transpose(0);z.paste(k,(X+c-B.width//2+sx*24,470+dy-B.height),k)
    z.paste(C,(X,5),C)
z.save('../v73.png')
