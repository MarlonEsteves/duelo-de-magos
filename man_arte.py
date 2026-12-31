from PIL import Image
import numpy as np,os
D='/home/user/duelo/arte/'
y,x=np.mgrid[0:512,0:512];d=np.hypot(x-256,y-240)/256
for i,c in enumerate([(20,70,150),(150,40,10),(40,120,110),(120,80,15)]):
    a=np.asarray(Image.open(f'arte/i_man{i}_811.png').convert('RGB')).astype(float)
    g=np.clip(1-d*.95,0,1)[...,None]**1.4*np.array(c)
    Image.fromarray((255-(255-a)*(255-g*.75)/255).clip(0,255).astype('uint8')).resize((440,440),Image.LANCZOS).save(D+f'i_man{i}.webp',quality=86)
if os.path.exists('arte/i_esca_821.png'):Image.open('arte/i_esca_821.png').resize((256,256),Image.LANCZOS).save(D+'i_esca.webp',quality=88)
