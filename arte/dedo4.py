import cv2,numpy as np
out=[]
for n,pol,(dx,dy),ang,esc,(x,y),mao in(
 ('um',[(172,225),(212,205),(212,345),(168,345)],(27,-17),-7,.97,(70,740),[(90,140),(215,105),(300,185),(312,310),(220,360),(85,320)]),
 ('ua',[(684,225),(724,205),(724,345),(680,345)],(36,-4),16,.82,(80,780),[(640,190),(690,112),(810,175),(822,305),(730,392),(640,360)])):
    a=cv2.imread(f'mv_{n}.png').astype(np.float32);o=512 if n=='ua' else 0
    pol=np.array([(p[0]-o,p[1]) for p in pol]);mao=np.array([(p[0]-o,p[1]) for p in mao])
    bg=np.median(a[400:500,50:250].reshape(-1,3),0);fig=np.clip((np.abs(a-bg).sum(2)-20)/50,0,1)
    m=np.zeros((512,512),'uint8');cv2.fillPoly(m,[pol],255);al=(m/255.)*fig
    src=cv2.imread('mv_um.png').astype(np.float32);sf=np.clip((np.abs(src-np.median(src[400:500,50:250].reshape(-1,3),0)).sum(2)-20)/50,0,1);al=(m/255.)*sf
    c=pol.mean(0);M=cv2.getRotationMatrix2D((float(c[0]),float(c[1])),ang,esc);M[0,2]+=dx;M[1,2]+=dy
    d=cv2.warpAffine(src,M,(512,512),flags=cv2.INTER_CUBIC);da=cv2.warpAffine(al.astype(np.float32),M,(512,512))
    k=(da*(1-fig))[...,None];a=a*(1-k)+d*(.74 if n=='um' else np.array([.8,.72,.66]))*k
    cv2.imwrite(f'mv_{n}4.png',a)
    F=cv2.imread(n+'_c1d.png');r=F[y:y+280,x:x+280].astype(float);h=cv2.resize(a,(280,280),interpolation=cv2.INTER_AREA);w=np.zeros((512,512),'uint8');cv2.fillPoly(w,[mao],255)
    w=cv2.GaussianBlur(cv2.resize(w,(280,280)),(0,0),2.5)[...,None]/255.;h=h+(np.median(r[-60:,:60].reshape(-1,3),0)-np.median(h[-60:,:60].reshape(-1,3),0))
    F[y:y+280,x:x+280]=np.clip(r*(1-w)+h*w,0,255);cv2.imwrite(n+'_costas.png',F);out.append(cv2.resize(F[y:y+280,x:x+280],(560,560),interpolation=cv2.INTER_CUBIC))
cv2.imwrite('../rasc.png',np.hstack(out))
