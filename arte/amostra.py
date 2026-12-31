# exemplo do manto trocado, sem o recorte por IA (que disputa memória com a pintura)
import numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageFont
im=Image.open('mago0k.png').convert('RGB');c=np.asarray(im,np.float32)/255;r,g,b=c[...,0],c[...,1],c[...,2];mx=c.max(2)
k=np.clip(((np.minimum(r,b)-g)/np.maximum(mx,.05)-.22)/.2,0,1);k=np.asarray(Image.fromarray((k*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)),np.float32)/255
v=np.maximum(r,b)*.75+g*.5;p=np.percentile(v[k>.5],[2,98]);v=np.clip((v-p[0])/(p[1]-p[0]),0,1)
R=np.random.default_rng(3);H,W=v.shape
def fb(fx,fy):
    s=0;a=.5
    for i in range(5):
        n=(R.random((int(fy*2**i)+2,int(fx*2**i)+2))*255).astype('uint8');s=s+a*np.asarray(Image.fromarray(n).resize((W,H),Image.BICUBIC),np.float32)/255;a/=2
    return s
y=np.linspace(0,1,H)[:,None];mix=lambda a,b,t:np.array(a)*(1-t[...,None])+np.array(b)*t[...,None];st=lambda a,b,x:np.clip((x-a)/(b-a),0,1)
def fogo():
    q=fb(9,5)*.9+y*.42+v*.25-.35;o=mix([.12,.012,.01],[.85,.13,.02],st(.12,.5,q));o=mix([0,0,0],[1,.5,.06],st(.45,.74,q))+o*(1-st(.45,.74,q))[...,None];o=o*(1-st(.74,1,q))[...,None]+mix([0,0,0],[1,.9,.5],st(.74,1,q));return o*(.45+v*.8)[...,None]
def agua():return mix([.01,.07,.22],[.06,.42,.85],v)+st(.5,.56,fb(7,12))[...,None]*(1-st(.56,.63,fb(7,12)))[...,None]*np.array([.35,.6,.7])*(.3+v[...,None])
def ar():
    q=fb(3,16);return mix([.1,.3,.31],[.72,.95,.89],v)+(st(.47,.53,q)*(1-st(.55,.62,q)))[...,None]*.45
def pedra():
    q=fb(9,11);w=np.abs(q-.5);n=fb(40,48);return mix([.13,.08,.04],[.72,.5,.25],v)*(.6+n*.7)[...,None]*st(.0,.03,w)[...,None]+np.array([1,.62,.15])*(1-st(.0,.025,w))[...,None]
S=[im]
for f in(fogo,agua,ar,pedra):S.append(Image.fromarray((np.clip(c*(1-k[...,None])+np.clip(f(),0,1)*k[...,None],0,1)*255).astype('uint8')))
o=Image.new('RGB',(5*420,504))
for i,x in enumerate(S):o.paste(x.resize((420,504),Image.LANCZOS),(420*i,0))
o.save('/home/user/duelo/exemplo_manto.png')
