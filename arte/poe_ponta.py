import numpy as np
from PIL import Image,ImageFilter,ImageDraw
B={'um_45':(0,0,540),'ua_32':(10,30,606)}
for n,(x,y,cut) in B.items():
    im=Image.open(n+'_anel.png').convert('RGB');g=np.asarray(Image.open(f'gp_{n}.png').convert('RGB')).astype(float)
    p=np.asarray(Image.open(f'pn_{n}_81.png').convert('RGB').resize((640,640),Image.LANCZOS)).astype(float)
    # fundo da pintura nova igualado ao da figura
    fp=np.median(p[20:120,20:180].reshape(-1,3),0);fo=np.median(np.asarray(Image.open(f'pt_{n}.png').convert('RGB'))[20:120,20:180].reshape(-1,3),0)
    luz=p.mean(2);k=np.clip((luz-(fp.mean()-28))/22,0,1)[...,None];p=p*(1-k)+(p-fp+fo)*k
    m=np.zeros((640,640));m[:cut-30]=1
    for j in range(60):m[cut-30+j]=1-(j+1)/60
    lado=np.ones(640);lado[:150]=0;lado[540:]=0
    for j in range(40):lado[150+j]=j/40;lado[539-j]=min(lado[539-j],j/40)
    topo=np.clip(np.arange(640)/20,0,1)
    m=m*lado[None]*topo[:,None]
    pt=np.asarray(Image.open(f'pt_{n}.png').convert('RGB')).astype(float)
    r=pt*(1-m[...,None])+p*m[...,None]
    r=Image.fromarray(np.clip(r,0,255).astype('uint8'));r.save(f'pf_{n}.png')
    im.paste(r.resize((400,400),Image.LANCZOS),(x*2,y*2));im.save(n+'_final.png')
o=Image.new('RGB',(1152*2,1664))
for i,n in enumerate(B):o.paste(Image.open(n+'_final.png'),(1152*i,0))
o.save('../ultimo_mago_3.png');z=Image.new('RGB',(1152+640,832));z.paste(o.resize((1152,832)),(0,0))
for i,n in enumerate(B):z.paste(Image.open(f'pf_{n}.png').resize((416,416)),(1152+100,i*416))
z.save('../zz.png')
