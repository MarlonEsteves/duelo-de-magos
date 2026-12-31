import numpy as np,os
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
VIRA=['prof_aponta']
def viva(im,g=.8,s=1.22):
    a=np.asarray(im.convert('RGB'),float)/255;a=a**g;m=a.mean(2,keepdims=True);a=np.clip(m+(a-m)*s,0,1);r=Image.fromarray((a*255).astype('uint8'))
    if im.mode=='RGBA':r.putalpha(im.getchannel('A'))
    return r
D='/home/user/duelo/arte/';fs=[]
for n in['mestre','prof_aponta','prof_festa','prof_pensa','prof_magia']:
    if not os.path.exists(n+'.png'):continue
    im=Image.open(n+'.png').convert('RGB');W,H=im.size;a=np.asarray(im,float)
    # fundo cinza claro sem cor: tudo que parece com ele e está ligado à borda
    yy=np.linspace(0,1,H)[:,None,None];tp=np.median(a[:60].reshape(-1,3),0);ld=np.concatenate([a[200:500,:20].reshape(-1,3),a[200:500,-20:].reshape(-1,3)]);ld=ld[((ld.max(1)-ld.min(1))<14)&(ld.min(1)>130)];bx=np.median(ld,0) if len(ld)>200 else tp;bg=tp*(1-yy)+bx*yy
    df=np.abs(a-bg).max(2);sat=a.max(2)-a.min(2);f=(df<34)&(sat<26)
    lb,_=nd.label(f);b=set(np.unique(np.r_[lb[0],lb[:,0],lb[:,-1]]))-{0};bgm=np.isin(lb,list(b))
    g=(df<30)&(sat<14)&(np.arange(H)[:,None]>H*.45);g=nd.binary_opening(g,iterations=1);l2,k2=nd.label(g);t2=nd.sum(g,l2,range(1,k2+1));vaos=np.isin(l2,1+np.flatnonzero(t2>70));bgm|=nd.binary_dilation(vaos,iterations=1);m=~bgm;m=nd.binary_opening(m,iterations=1);lb,k=nd.label(m);t=nd.sum(m,lb,range(1,k+1));m=lb==1+int(np.argmax(t));m=nd.binary_fill_holes(m)&~vaos;m=nd.binary_erosion(m,iterations=2)
    al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1));im.putalpha(al);im=im.crop((6,10,506,505))
    if n in VIRA:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    im=im.resize((380,376),Image.LANCZOS);im=viva(im);im.save(D+n+'.webp',quality=88,method=6);fs.append(im)
    h=np.asarray(im.convert('RGB').convert('HSV')).astype(int);A=np.asarray(im)[...,3];hh=h[...,0]
    k=np.clip((hh-52)/14,0,1)*np.clip((140-hh)/12,0,1)*np.clip((h[...,1]-22)/30,0,1);nv=h.copy();nv[...,0]=249;nv[...,1]=np.clip(h[...,1]*1.1+18,0,215);nv[...,2]=np.clip(h[...,2]*1.12,0,255)
    v=np.asarray(Image.fromarray(nv.astype('uint8'),'HSV').convert('RGB'),float);o=np.asarray(im.convert('RGB'),float);r=Image.fromarray((o+(v-o)*k[...,None]).astype('uint8'));r.putalpha(Image.fromarray(A));n2='mestre2' if n=='mestre' else n.replace('prof_','prof2_');r.save(D+n2+'.webp',quality=88,method=6);fs.append(r)
S=Image.new('RGB',(390*len(fs),380),(24,90,96))
for i,x in enumerate(fs):S.paste(x,(i*390,2),x)
S.save('../v7.png')
