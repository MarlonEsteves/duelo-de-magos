import numpy as np
from PIL import Image,ImageFilter,ImageDraw
a=np.asarray(Image.open('anel_62.png').convert('RGB')).astype(float)/255;h,w,_=a.shape;S=4
def m(fn,b=1.2):
    i=Image.new('L',(w*S,h*S));fn(ImageDraw.Draw(i));return np.asarray(i.resize((w,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(b))).astype(float)/255
CX,CY,RX,RY=321,245,82,107
ped=m(lambda d:d.ellipse([(CX-RX)*S,(CY-RY)*S,(CX+RX)*S,(CY+RY)*S],fill=255),.8)
yy,xx=np.mgrid[:h,:w]
dir=1/(1+np.exp(-(xx-CX)/.7))
L=a@[.3,.59,.11];l3=L[...,None]
# metade escura da pedra: mesmas facetas, tom negro com fundo violeta
g=np.clip((L-.5)/.5,0,1);g=np.clip((g-.15)/.85,0,1)
neg=np.array([.025,.02,.04])+np.array([.17,.15,.215])*(g[...,None]**2.4)
# brilho pequeno nas facetas claras do alto
br=np.clip((g-.88)/.12,0,1)*np.exp(-(((xx-372)/26)**2+((yy-190)/30)**2));neg+=br[...,None]*.5
# metade escura do aro: chumbo fosco
met=np.clip(l3**1.12*np.array([.60,.62,.70])*1.02,0,1)
sat=a.max(2)-a.min(2);q=Image.fromarray(((sat>.05)*255).astype('uint8'))
q=q.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.MinFilter(13)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))
k=np.asarray(q)>0
# sujeira quadriculada da pintura fora do aro: fica só o que também existe no espelho do lado claro
e=np.zeros_like(k);xs=np.clip(2*CX-np.arange(w),0,w-1);esp=k[:,xs]
e[:,:]=np.asarray(Image.fromarray((esp*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)))>0
k&=e
aro=np.asarray(Image.fromarray((k*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.9)))/255.
o=a.copy()
def mix(o,n,k):return o*(1-k[...,None])+n*k[...,None]
o=mix(o,met,aro*dir*(1-ped));o=mix(o,neg,ped*dir)
# metade clara com um toque de pérola quente
pe=np.clip(a*np.array([1.02,1.0,.975]),0,1);o=mix(o,pe,ped*(1-dir))
# emenda das duas metades: fio escuro e reflexo ao lado
em=ped*np.exp(-((xx-CX)/.9)**2);o=mix(o,np.array([.12,.1,.13])*np.ones_like(o),em*.75)
rf=ped*np.exp(-((xx-CX-2.6)/.9)**2);o=mix(o,np.array([.75,.7,.85])*np.ones_like(o),rf*.45)
Image.fromarray((np.clip(o,0,1)*255).astype('uint8')).save('anel_final.png')
