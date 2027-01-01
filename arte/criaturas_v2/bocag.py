# encaixa a boca fechada em cada pintura e guarda a boca aberta à parte (bocag.py [lista])
import cv2,json,os,sys,numpy as np
from PIL import Image
from fecha import K
from gira import gira
FORA=150
def faz(k,src=None):
    ab=f'rec_v1/{k}_aberta.webp'
    if not os.path.exists(ab):Image.open(f'rec/{k}.webp').save(ab,lossless=True)
    im=np.asarray(Image.open(ab).convert('RGBA')).copy();HH,WW=im.shape[:2];x,y,w,h,W,H=K[k][:6]
    fg=cv2.imread(f'fg_{k}.png');fb=cv2.imread(f'fb_{k}.png');n=cv2.imread(src or f'fc_{k}.png').astype('f4')
    # lugar que mudou: só ele é trocado, o resto da pintura fica igual ao aprovado
    d=(np.abs(fg.astype(int)-fb).max(2)>14).astype('u1');d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3)));r=W//70;d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((r*2+1,)*2));d=cv2.dilate(d,cv2.getStructuringElement(2,(r*2+1,)*2))
    if k=='n00':cv2.fillPoly(d,[np.array([(a*W/100,b*H/100) for a,b in[(12,55),(16,68),(36,68),(38,58)]]).round().astype('i4')],1)
    g=lambda q:cv2.cvtColor(q.clip(0,255).astype('u1'),cv2.COLOR_BGR2GRAY);m=(1-d)*((np.abs(fb.astype(int)-FORA).max(2)>12))*255
    M=np.eye(2,3,dtype='f4');c,M=cv2.findTransformECC(g(fb),g(n),M,cv2.MOTION_AFFINE,(3,120,1e-6),m.astype('u1'),3);n=cv2.warpAffine(n,M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    # mesma cor da pintura aprovada, medida em volta do lugar trocado
    an=cv2.dilate(d,np.ones((W//12,)*2))*(m>0);L=lambda q:cv2.cvtColor((q.clip(0,255)/255).astype('f4'),cv2.COLOR_BGR2LAB);ln,lb=L(n),L(fb.astype('f4'));s=an>0
    for i in range(3):
        e=np.clip(lb[s][:,i].std()/max(ln[s][:,i].std(),1e-3),.85,1.2);ln[...,i]=(ln[...,i]-ln[s][:,i].mean())*e+lb[s][:,i].mean()
    z=np.load(f'fm_{k}.npz');J=cv2.erode(z['J'],np.ones((9,9)));G=L(fg.astype('f4'));sj=J>.9
    if k!='m11':  # pele verdadeira no maxilar e nos dentes; a pintura nova só onde a guia era mancha lisa
        for i in range(3):
            e=np.clip(G[sj][:,i].std()/max(ln[sj][:,i].std(),1e-3),.7,1.5);v=(ln[...,i]-ln[sj][:,i].mean())*e+G[sj][:,i].mean();pj=cv2.GaussianBlur(cv2.dilate(z['J'],np.ones((31,31))),(0,0),8);ln[...,i]=ln[...,i]*(1-pj)+v*pj
        vz=(np.abs(fg.astype(int)-FORA).max(2)<6).astype('f4');liso=np.maximum(z['C']*(1-(z['J']>.5)),vz);w0=1-cv2.GaussianBlur(cv2.dilate(liso,np.ones((9,9))),(0,0),2.5);w0=np.clip(w0,0,1)[...,None]*.92;lf=ln*(1-w0)+G*w0;esc=(ln[...,0]<16)&(w0[...,0]<.9);ln=np.where(esc[...,None],ln,lf).astype('f4')
    else:  # a mecha sob o queixo é da juba escura
        ver=cv2.GaussianBlur(((ln[...,1]>14)&(np.arange(H)[:,None]>H*.55)&(np.arange(W)[None]<W*.5)).astype('f4'),(0,0),2)[...,None];q=ln.copy();q[...,0]*=.62;q[...,1]=q[...,1]*.42;q[...,2]=q[...,2]*.38;ln=(ln*(1-ver)+q*ver).astype('f4');cl=np.clip((ln[...,0]-25)/25,0,1)*(1-ver[...,0]);ln[...,0]-=4*cl;ln[...,1]+=4*cl;ln[...,2]+=5*cl;rg=np.random.default_rng(3).normal(0,1,(H,W)).astype('f4');ln[...,0]+=cv2.GaussianBlur(rg,(0,0),2.2)*9*cl
    nc=cv2.cvtColor(ln,cv2.COLOR_LAB2BGR).clip(0,1)*255
    # fundo cinza de volta a transparente
    bd=n[(d==0)&(np.abs(fb.astype(int)-FORA).max(2)<4)];bg=np.median(bd,0) if len(bd) else np.full(3,FORA);z=(np.abs(n-bg).max(2)<(8 if k=='n00' else 20)).astype('u1');z=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((3,3)));q,lab,st,_=cv2.connectedComponentsWithStats(z);fundo0=(np.abs(fb.astype(int)-FORA).max(2)<4)&(d==0);F=np.isin(lab,[i for i in range(1,q) if st[i,4]>60 and (fundo0&(lab==i)).any()]);F=cv2.dilate(F.astype('u1'),np.ones((3,3)))
    if k=='n00':cv2.fillPoly(F,[np.array([(a*W/100,b*H/100) for a,b in[(16.8,57.5),(17.6,61.6),(19.6,64.4),(24,66),(29,65),(33,64),(35,58),(20,54)]]).round().astype('i4')],0)
    q,lab,st,_=cv2.connectedComponentsWithStats((F==0).astype('u1'));F[(lab>0)&(st[lab,4]<W*H*.004)]=1
    a=1.-F;p=cv2.resize(np.dstack([nc*a[...,None],a]),(w,h),interpolation=cv2.INTER_AREA);na=p[...,3];nn=p[...,:3]/np.maximum(na,1e-3)[...,None]
    dd=cv2.resize(d.astype('f4'),(w,h),interpolation=cv2.INTER_AREA);t=cv2.GaussianBlur(dd,(0,0),1.3);t=np.clip(t*1.6-.3,0,1)
    if k=='m11':
        u=cv2.GaussianBlur(dd,(0,0),4);u=np.clip(u*2-1,0,1);xx,yy=np.meshgrid(np.arange(w)/w,np.arange(h)/h);f=np.clip((xx-.36)/.06,0,1)*(yy<.7);t=t*(1-f)+u*f
    t=t[...,None].astype('f4')
    o=im[y:y+h,x:x+w].astype('f4');oa=o[...,3:]/255;ta=oa*(1-t)+na[...,None]*t;cor=(o[...,2::-1]*oa*(1-t)+nn*na[...,None]*t)/np.maximum(ta,1e-3)
    R=im.copy();R[y:y+h,x:x+w,:3]=cor[...,::-1].clip(0,255);R[y:y+h,x:x+w,3]=(ta[...,0]*255).clip(0,255)
    ys,xs=np.where(t[...,0]>0);X0,X1,Y0,Y1=[int(v) for v in(max(0,xs.min()-2+x),min(WW,xs.max()+3+x),max(0,ys.min()-2+y),min(HH,ys.max()+3+y))]
    q,lab,st,_=cv2.connectedComponentsWithStats((R[...,3]>40).astype('u1'));so=(lab>0)&(st[lab,4]<120);so[:y]=0;so[y+h:]=0;so[:,:x]=0;so[:,x+w:]=0;R[so,3]=0
    Image.fromarray(R).save(f'rec/{k}.webp',quality=92,method=6);Image.fromarray(im[Y0:Y1,X0:X1]).save(f'rec/{k}b.webp',quality=92,method=6)
    B=json.load(open('../bocas.json')) if os.path.exists('../bocas.json') else {};B[k]=[round(X0/WW,4),round(Y0/HH,4),round((X1-X0)/WW,4),round((Y1-Y0)/HH,4)];json.dump(B,open('../bocas.json','w'))
    print(k,'encaixe',round(c,3),'troca',B[k],os.path.getsize(f'rec/{k}b.webp')//1024,'KB');v=R[y:y+h,x:x+w].astype('f4');A=v[...,3:]/255;return (v[...,2::-1]*A+np.array([120,110,200.])*(1-A)).astype('u1')
if __name__=='__main__':
    V=[faz(k) for k in sys.argv[1:]];cv2.imwrite('../r1.png',np.hstack([cv2.resize(v,(int(v.shape[1]*640/v.shape[0]),640),interpolation=cv2.INTER_CUBIC) for v in V]))
