# python recorte_cab.py prep|cola nome...   troca só a região da cabeça por um manequim, sem tocar no resto
import sys,json,numpy as np
from PIL import Image,ImageFilter
S=384
LIM={'mg1_c':(0,262,0,300),'ma1_c':(0,262,0,384)}
def topo(im):
    a=np.asarray(im.convert('RGB')).astype(int);m=(abs(a-a[:,:6].mean(1,keepdims=True)).sum(2)>110);y=np.where(m.sum(1)>25)[0][0];xs=np.where(m[y+30])[0];return int(np.median(xs)),int(y)
def caixa(n):
    im=Image.open(f'g_{n}.png').convert('RGB');cx,y=topo(im);return im,cx-S//2,y-40
if sys.argv[1]=='prep':
    L=[]
    for n in sys.argv[2:]:
        im,x,y=caixa(n);e=Image.new('RGB',(im.width,im.height+200),im.getpixel((im.width//2,2)));e.paste(im,(0,200));e.crop((x,y+200,x+S,y+200+S)).resize((640,640),3).save(f'ref_m_{n}.png')
        cs=n.endswith('_c')
        t=("Replace the head, all the hair"+("" if cs else " and the beard")+" with a smooth plain grey egg-shaped mannequin head on a plain grey neck, no face, no hair, no crown. "+("Seen from behind. " if cs else "The chest of the outfit is fully visible where the beard and hair were. ")+"The magenta cape is not raised as a hood, its collar rests low on the shoulders around the neck. Everything else identical and in the same position: shoulders, "+("golden armor, " if "g3" in n or "a3" in n else "the magenta cape covers the shoulders and arms, no armor, ")+"cape, clothes, plain light grey background. Sharp clean painted fantasy game art, crisp edges, rich detail.")
        L.append(dict(o=f'm_{n}.png',ref=f'ref_m_{n}.png',w=640,h=640,s=7,p=4,t=t))
    print(json.dumps(L))
else:
    import cv2
    for n in sys.argv[2:]:
        im,x,y=caixa(n);H=200;e=Image.new('RGB',(im.width,im.height+H),im.getpixel((im.width//2,2)));e.paste(im,(0,H));e=np.asarray(e,np.float32);p=np.asarray(Image.open(f'm_{n}.png').convert('RGB').resize((S,S),3),np.float32);o=e[y+H:y+H+S,x:x+S]
        # alinha pela borda de baixo e dos lados, onde nada devia mudar
        g=lambda q:cv2.cvtColor(q.astype('uint8'),cv2.COLOR_RGB2GRAY).astype('float32');M=np.eye(2,3,dtype='float32');mk=np.zeros((S,S),'uint8');mk[S*2//3:]=255;mk[S//3:,:60]=255;mk[S//3:,-60:]=255
        try:cc,M=cv2.findTransformECC(g(o),g(p),M,cv2.MOTION_TRANSLATION,(3,80,1e-5),mk,5);p=cv2.warpAffine(p,M,(S,S),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        except cv2.error:cc=0
        f=(np.ptp(o,2)<14)&(np.ptp(p,2)<14)&(o.mean(2)>170)&(p.mean(2)>170)&(np.arange(S)[:,None]<S*.6);p=p+np.median((o-p)[f],0)
        d=abs(g(np.clip(o,0,255))-g(np.clip(p,0,255)));D=cv2.GaussianBlur((cv2.GaussianBlur(d,(0,0),4)>9).astype('float32'),(0,0),9);D=np.clip(D*3,0,1);b=np.ones((S,S),'float32');r=34
        for i in range(r):b[S-1-i]*=i/r;b[:,i]=np.minimum(b[:,i],i/r);b[:,S-1-i]=np.minimum(b[:,S-1-i],i/r)
        if n in LIM:
            q=np.zeros((S,S),'float32');a0,a1,b0,b1=LIM[n];q[b0:b1,a0:a1]=1;D=D*cv2.GaussianBlur(q,(0,0),7)
        D=(D*b)[...,None];print(n,'encaixe',round(float(cc),3),'desvio',M[:,2].round(1),'mexido %.0f%%'%(D.mean()*100));e[y+H:y+H+S,x:x+S]=p*D+o*(1-D);Image.fromarray(np.clip(e,0,255).astype('uint8')[H:]).save(f'n_{n}.png')
