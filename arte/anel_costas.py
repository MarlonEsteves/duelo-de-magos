import numpy as np,cv2
from PIL import Image
A=Image.open('anel_solto.png').convert('RGBA');A=A.crop(A.getchannel('A').getbbox());print(A.size)
# posicoes do recorte na folha (medidas pelo poe_cajado): mago 120,51 ; elaor 112,68
def off(n):
    im=cv2.imread(n+'.png')[...,1].astype(np.float32);R=np.asarray(Image.open(n+'_r.png')).astype(np.float32);b=(R[600:800,:,3]>250).astype(np.float32)
    _,_,_,(x,y)=cv2.minMaxLoc(cv2.matchTemplate(im[400:1300],R[600:800,:,1]*b,cv2.TM_CCORR_NORMED,mask=b));return x,y+400-600
vs=[]
h0=A.height;H=A.crop((0,int(h0*.27),A.width,int(h0*.73)))
from PIL import ImageDraw,ImageFilter
m=Image.new('L',H.size,0);ImageDraw.Draw(m).ellipse((H.width*.03,H.height*.03,H.width*.97,H.height*.97),fill=255);H.putalpha(Image.fromarray(np.minimum(np.asarray(m),np.asarray(H.getchannel('A')))))
for n,cx,cy,ang,h,tilt in(('um_costas',909,674,-14,19,1),('ua_costas',926,637,-10,18,1)):
    x,y=off(n);f=Image.open(n+'_r.png');K=6
    # pedra vista de lado: estreita na direcao para fora do dedo
    g=H.rotate(90,expand=True,resample=Image.BICUBIC).resize((round(h*.62*K),h*K),Image.LANCZOS)
    L=Image.new('RGBA',(60*K,60*K));d=ImageDraw.Draw(L);c=30*K
    # aro: duas faixas finas que abracam o dedo, clara em cima e escura embaixo
    for a0,a1,cor,lz in((-80,0,(196,150,62),(246,214,130)),(0,80,(52,54,64),(120,124,140))):
        b=(c-17*K,c-9*K,c+2*K,c+9*K);d.arc(b,a0,a1,fill=(30,20,18),width=int(4.6*K));d.arc((b[0]+K*.7,b[1]+K*.7,b[2]-K*.7,b[3]-K*.7),a0,a1,fill=cor,width=int(3*K));d.arc((b[0]+K*1.3,b[1]+K*1.3,b[2]-K*1.3,b[3]-K*1.3),a0,a1,fill=lz,width=int(.9*K))
    L.alpha_composite(g,(c-round(g.width*.2),c-g.height//2));L=L.rotate(ang,resample=Image.BICUBIC).resize((60,60),Image.LANCZOS)
    f.alpha_composite(L,(cx-x-30,cy-y-30));f.save(n+'_r2.png');q=Image.new('RGBA',f.size,(120,110,140,255));q.alpha_composite(f);vs.append(q.crop((cx-x-75,cy-y-75,cx-x+50,cy-y+50)))
n='elaor_costas2';x,y=off(n);f=np.asarray(Image.open(n+'_r.png')).copy();im=cv2.imread(n+'.png')[:,:,::-1]
ve=cv2.imread('elaor_costas.png')[:,:,::-1];mm=(im[...,0].astype(int)-im[...,2]<34)&(np.arange(im.shape[0])[:,None]<676)&(np.arange(im.shape[0])[:,None]>560);mm[:,:880]=0;im=np.where(mm[...,None],ve,im)
X0,X1,Y0,Y1=868,985,500,674;c=im[Y0:Y1,X0:X1].astype(np.float32);bg=np.median(c[60:,-8:].reshape(-1,3),0);m=(np.abs(c-bg).sum(2)>48).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));q,l,s,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(s[1:,4])).astype(np.float32);m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),.9)
z=f[Y0-y:Y1-y,X0-x:X1-x];h=m>.02;z[h,:3]=c[h];z[...,3]=np.maximum(z[...,3]*(1-h),m*255).astype('uint8')
g=Image.fromarray(f);g.save(n+'_r2.png');q=Image.new('RGBA',g.size,(120,110,140,255));q.alpha_composite(g);vs.append(q.crop((920-x-75,600-y-75,920-x+75,600-y+75)))
o=Image.new('RGB',(1500,500));[o.paste(v.convert('RGB').resize((500,500),3),(i*500,0)) for i,v in enumerate(vs)];o.save('../rasc.png')
