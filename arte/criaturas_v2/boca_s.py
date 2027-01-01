import cv2,json,numpy as np
from PIL import Image
im=np.asarray(Image.open('rec3/m00.webp').convert('RGBA'));a=im[...,3:]/255.;o=(im[...,2::-1]*a+150*(1-a)).astype('uint8')
print(o.shape);x,y,w=120,40,200
cv2.imwrite('bs_guia.png',cv2.resize(o[y:y+w,x:x+w],(768,768),interpolation=cv2.INTER_LANCZOS4))
t="Edit this picture: the woman's mouth is now closed, calm firm closed lips, natural jaw closed, serious regal expression. Everything else stays exactly the same: same face, same eyes, same nose, same three quarter angle, same coral crown, same hair, same armour, same skin colour, same ink outlines, same hand drawn comic style, same size and same place in the picture."
json.dump([dict(o='bs_1.png',w=768,h=768,s=77,p=4,ref='bs_guia.png',t=t)],open('lbs.json','w'))
