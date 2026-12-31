# junta os dois reinos novos em cima do mapa de três reinos; escreve ../mapa5.json com a altura
import numpy as np,json,os,shutil
from PIL import Image,ImageFilter
D='/home/user/duelo/arte/'
if not os.path.exists('orig/mapa_3reinos.webp'):shutil.copy(D+'mapa.webp','orig/mapa_3reinos.webp')
v=np.asarray(Image.open('orig/mapa_3reinos.webp').convert('RGB'),float);n=Image.open('mapa2.png').convert('RGB').crop((50,0,463,896));W=804;f=W/n.width;hn=round(896*f)
n=n.resize((W,hn),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2));n=np.asarray(n,float);ov=190;H=hn+v.shape[0]-ov
o=np.zeros((H,W,3));o[:hn]=n;o[hn:]=v[ov:]
r=np.random.default_rng(5);z=sum(np.asarray(Image.fromarray((r.random((a,a))*255).astype('uint8')).resize((W,ov),Image.BICUBIC),float)/255*w for a,w in((5,.6),(11,.4)))
y=np.linspace(0,1,ov)[:,None];m=np.clip((y-.5+(z-.5)*.7)/.34+.5,0,1);m=(m*m*(3-2*m))[...,None]
# nuvem clara e fria no encontro da neve com o céu do vulcão
b=n[-ov:]*(1-m)+v[:ov]*m;nu=(np.clip(1-np.abs(y-.55+(z-.5)*.5)/.4,0,1)**1.5)[...,None]*.6;o[hn-ov:hn]=b*(1-nu)+np.array([176,160,178])*nu
Image.fromarray(o.clip(0,255).astype('uint8')).save(D+'mapa.webp',quality=82,method=6);print(H,os.path.getsize(D+'mapa.webp')//1024,'KB')
P=lambda x,y:[round((x-50)/413*100,1),round(y*f/H*100,2)]
N=[(150,800),(268,742),(388,690),(285,620),(392,520),(150,455),(400,335),(272,325)]
json.dump({'h':H,'e':H-v.shape[0],'n':[P(*q) for q in N]},open('../mapa5.json','w'))
