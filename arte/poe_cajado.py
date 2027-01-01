import numpy as np,cv2
from PIL import Image
# nome, caixa do cajado (fundo liso): tudo que difere do cinza é madeira
for n,(x0,y0,x1,y1) in(('elaor_costas2',(925,540,1120,690)),):
    im=cv2.imread(n+'.png')[:,:,::-1].astype(np.float32);r=Image.open(n+'_r.png');
    import onnxruntime  # alfa original refeito pela posicao do recorte
    R=np.asarray(r).astype(np.float32)
    g=cv2.matchTemplate(im[...,1][300:1500].astype(np.float32),np.where(R[500:900,:,3]>250,R[500:900,:,1],0).astype(np.float32),cv2.TM_CCORR_NORMED,mask=(R[500:900,:,3]>250).astype(np.float32))
    _,_,_,(ox,oy)=cv2.minMaxLoc(g);oy=oy+300-500
    H,W=im.shape[:2];F=np.zeros((H,W,4),np.float32);F[oy:oy+R.shape[0],ox:ox+R.shape[1]]=R
    c=im[y0:y1,x0:x1];bg=np.median(np.concatenate([c[:,-12:].reshape(-1,3)]),0);d=np.abs(c-bg).sum(2);sat=c.max(2)-c.min(2)
    a=np.clip((np.maximum(d-45,(sat-16)*3))/70,0,1);m=(a>.3).astype('uint8');q,lab,st,_=cv2.connectedComponentsWithStats(m);keep=np.isin(lab,[i for i in range(1,q) if st[i,4]>400]);a*=cv2.dilate(keep.astype('uint8'),np.ones((5,5)))
    a=a*255;z=F[y0:y1,x0:x1];u=a>z[...,3];al=np.clip(a/255,.1,1)[...,None];cc=np.clip((c-bg*(1-al))/al,0,255);z[u,:3]=cc[u];z[...,3]=np.maximum(a,z[...,3])
    o=Image.fromarray(F.astype('uint8'),'RGBA');o.crop(o.getchannel('A').point(lambda v:255*(v>40)).getbbox()).save(n+'_r.png');print(n,ox,oy,o.getbbox())
