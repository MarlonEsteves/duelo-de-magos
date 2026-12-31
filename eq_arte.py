from PIL import Image
import numpy as np,os,sys
S=dict(x.split('=') for x in sys.argv[1:]);C=dict(chapeu0=(20,80,180),chapeu3=(140,90,15),colar2=(30,130,115),colar1=(170,50,15),bota=(170,70,15),roupa=(30,90,180),anel=(20,130,60),livro=(100,40,180),reino=(170,110,25),boss=(170,30,30),pvp=(90,60,190),rank=(170,120,20),livre=(20,120,70))
y,x=np.mgrid[0:512,0:512];g=np.clip(1-np.hypot(x-256,y-250)/310,0,1)[...,None]**1.3
for k,c in C.items():
    f=f'arte/q_{k}_{S.get(k,"961")}.png'
    if not os.path.exists(f):print('falta',k);continue
    a=np.asarray(Image.open(f).convert('RGB')).astype(float);l=g*np.array(c)*.7
    Image.fromarray((255-(255-a)*(255-l)/255).clip(0,255).astype('uint8')).resize((288,288),Image.LANCZOS).save(f'/home/user/duelo/arte/q_{k}.webp',quality=86)
