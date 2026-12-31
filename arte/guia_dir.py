import numpy as np,cv2,json
from PIL import Image,ImageDraw,ImageFilter
a=Image.open('dir_111.png').convert('RGB').crop((90,150,340,400)).resize((1000,1000),3)
m=Image.new('L',(1000,1000));d=ImageDraw.Draw(m)
d.polygon([(555,545),(600,535),(640,600),(640,650),(605,692),(560,670)],fill=255);d.polygon([(308,684),(325,672),(384,676),(386,690),(378,715),(376,800),(335,800),(308,740)],fill=255)
n=np.asarray(a)[...,::-1].copy();n=cv2.inpaint(n,np.asarray(m),9,cv2.INPAINT_TELEA);a=Image.fromarray(n[...,::-1].copy())
d=ImageDraw.Draw(a)
for P in([(545,533),(600,533),(660,540)],[(560,702),(605,703),(650,698)],[(290,664),(340,680),(400,697)]):d.line(P,fill=(30,14,12),width=8,joint='curve')
a.save('dir_sem.png')
# anel na base do anelar
yy,xx=np.mgrid[:1000,:1000].astype(float);GX,GY=335,586;t=np.radians(-7);u=(xx-GX)*np.cos(t)+(yy-GY)*np.sin(t);v=-(xx-GX)*np.sin(t)+(yy-GY)*np.cos(t)
q=np.asarray(a).astype(float)
def mix(k,c):
    global q;k=np.clip(k,0,1)[...,None];q=q*(1-k)+np.asarray(c,float)*k
b=np.clip(v/2+.5,0,1)[...,None]
C=lambda x,y:np.array(x)*(1-b)+np.array(y)*b
R=94;cen=-22*(1-np.clip(v/R,-1,1)**2)   # o aro acompanha a volta do dedo
def banda(w):return np.clip((w-np.abs(u-cen-8))/1.5+.5,0,1)*np.clip((R-np.abs(v))/1.5+.5,0,1)
mix(np.exp(-((u-cen-10)/34)**4)*(np.abs(v)<R)*.45,(70,28,18))
mix(banda(20),(26,16,12));e=np.exp(-((u-cen-1)/6)**2)[...,None]
mix(banda(15),C((176,122,44),(62,64,76))+C((75,85,80),(85,88,100))*e-np.abs(v[...,None]/R)**3*50)
el=lambda x,y:np.clip((1-np.sqrt(((u+12)/x)**2+(v/y)**2))*min(x,y)/1.5+.5,0,1)
l=np.clip(.55-((u+12)*.6+v*.4)/90,0,1)[...,None]
mix(el(46,58),(24,15,11));mix(el(42,54),C((150,100,34),(52,54,66))+C((95,95,80),(80,84,98))*l);mix(el(33,45),(24,16,14));mix(el(30,42),C((222,216,202),(20,17,28))+C((30,32,38),(44,38,62))*l)
mix(np.exp(-((u+21)/8)**2-((v+20)/7)**2)*.95,(255,255,255));mix(np.exp(-((u+2)/12)**2-((v-26)/5)**2)*.45,(130,120,165))
g=Image.fromarray(np.clip(q,0,255).astype('uint8'));g.save('dir_g.png')
T="Keep this hand, its pose, the thumb, the wooden staff and the ring in exactly the same position. Painterly realistic fantasy illustration of the wrinkled right hand of an old wizard gripping a wooden staff: natural old skin with fine wrinkles, veins and soft shading, thin soft contours instead of thick black outlines. Only one ring: the gold and gunmetal ring at the base of the finger with one oval gem, upper half pearl white, lower half black, metal reflecting light, snug on the skin with a soft contact shadow. No other rings. Crisp focus, plain light grey background."
json.dump([dict(o=f'dirf_{s}.png',w=640,h=640,s=s,p=4,t=T,ref='dir_g.png') for s in(121,)],open('l209.json','w'))
