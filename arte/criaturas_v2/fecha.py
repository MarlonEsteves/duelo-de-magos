# guias para pintar a boca fechada de cada criatura
import os,cv2,json,numpy as np
from PIL import Image
# x,y,w,h em pixels da pintura; tamanho pintado
K=dict(m11=(0,43,275,275,768,768,"the lion's mouth"),m10=(0,71,257,257,768,768,"the fire lizard's mouth"),n04=(0,57,273,273,768,768,"the sea dragon's mouth"),n00=(0,100,257,257,768,768,"the stone skinned lion beast's mouth"),
 m12=(0,182,218,218,768,768,"the phoenix's beak"),n11=(0,10,758,320,1216,512,"the mouths of all three rottweiler heads"),m01=(0,0,909,440,1280,624,"the mouths of all the green hydra heads"),n10=(42,176,253,253,768,768,"the armoured beetle beast's mouth"))
def crop(k,q='rec'):
    im=np.asarray(Image.open(f'rec_v1/{k}_aberta.webp' if os.path.exists(f'rec_v1/{k}_aberta.webp') else f'{q}/{k}.webp').convert('RGBA'));x,y,w,h=K[k][:4];c=im[y:y+h,x:x+w];a=c[...,3:]/255.;return im,c,(c[...,2::-1]*a+150*(1-a)).astype('u1')
if __name__=='__main__':
    L=[]
    for k,(x,y,w,h,W,H,n) in K.items():
        _,_,o=crop(k);cv2.imwrite(f'fb_{k}.png',cv2.resize(o,(W,H),interpolation=cv2.INTER_LANCZOS4))
        ex={'m12':'the upper and lower beak pressed together in one clean line, no tongue visible','n11':'each muzzle calmly shut, lips together, only the tip of a fang showing, no tongue visible, each head stays in its own place','m01':'each snout shut with lips together, only small fang tips showing, no tongue visible, every head and every neck stays in its own place','n10':'the heavy dark armoured jaw raised and shut tight against the helmet, a few fang tips showing, no tongue, no open throat visible'}.get(k,'the lower jaw raised and shut against the upper jaw, lips together, only the fang tips showing over the lip, no tongue visible')
        L.append(dict(o=f'fc_{k}.png',w=W,h=H,s=77,p=4,ref=f'fb_{k}.png',t=f"Edit this picture: {n} {'are' if k in('n11','m01') else 'is'} now completely closed, {ex}. Serious, calm, menacing look. Everything else stays exactly the same: same head shape, same eyes, same snout, same angle, same horns, fur and scales, same colours, same ink outlines, same hand drawn comic style, same size and same place in the picture, plain flat grey background."))
    json.dump(L,open('lfc.json','w'));print(len(L))
