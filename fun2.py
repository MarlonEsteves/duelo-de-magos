# fundos novos na mesma luz dos antigos: python fun.py (só os que já foram pintados)
import numpy as np,os
from PIL import Image
D='/home/user/duelo/arte/';ref=np.mean([np.asarray(Image.open(D+f'fundo{n}.webp').convert('L'),float).mean() for n in(3,)])
for i,s,al in [*[(q,'',.41) for q in range(15,17)],(0,'b',.36),(1,'b',.42),(2,'b',.3),(4,'b',.4),(5,'b',.36)]:
    if not os.path.exists(f'arte/fundo{i}{s}.png'):continue
    a=np.asarray(Image.open(f'arte/fundo{i}{s}.png').convert('RGB'),float)/255;m=a.mean()
    g=np.log(al)/np.log(m) if m>al else 1;b=a**g;b*=(.93-.0*b)
    y=np.linspace(0,1,a.shape[0])[:,None,None];b*=1-.22*np.clip(1-y/.35,0,1)
    l=b.mean(2,keepdims=True);b=l+(b-l)*1.06;Image.fromarray((b.clip(0,1)*255).astype('uint8')).save(D+f'fundo{i}.webp',quality=86,method=6);print(i,round(m,2),round(b.mean(),2))
print([round(np.asarray(Image.open(D+f'fundo{n}.webp').convert('L'),float).mean()/255,2) for n in range(6)])
