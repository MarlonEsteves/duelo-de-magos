import json
from PIL import Image
B=Image.open('elaor_costas.png').convert('RGB');F=Image.open('elaor_301.png').convert('RGB').resize((1152,1664),Image.LANCZOS)
# nome: figura, canto x,y, lado (na escala 1152x1664)
C={'ce':(B,60,740,280),'cd':(B,760,620,280),'fd':(F,190,500,280),'fe':(F,680,740,280)}
R="Extreme old age: thin wrinkled parchment skin with deep creases, prominent raised blue veins, bony knuckles, visible tendons, brown age spots, short nails. No rings."
S=" Painterly realistic dark fantasy illustration, crisp sharp focus, plain light grey background. Keep exactly the same pose, the same position, the same number of fingers, the same sleeve, the same objects. Correct human anatomy."
T={'ce':"Close up of the bare left hand of a very old one hundred year old man hanging relaxed at his side, iron chain on the wrist, brown leather cuff with gold knotwork, dark green sleeve. ",
'cd':"Close up of the bare right hand of a very old one hundred year old man gripping a twisted wooden staff, seen from behind, iron chain on the wrist, brown leather cuff. ",
'fd':"Close up of the bare right hand of a very old one hundred year old man gripping a twisted wooden staff, dark green sleeve with gold embroidery. ",
'fe':"Close up of the bare left hand of a very old one hundred year old man hanging relaxed, dark green sleeve with gold embroidery and ivory lining. "}
L=[]
for k,(im,x,y,l) in C.items():
    im.crop((x,y,x+l,y+l)).resize((512,512),Image.LANCZOS).save(f'gv_{k}.png');L.append(dict(o=f'mv_{k}.png',w=512,h=512,s=341,p=4,t=T[k]+R+S,ref=f'gv_{k}.png'))
json.dump(L,open('l217.json','w'))
o=Image.new('RGB',(2048,512));[o.paste(Image.open(f'gv_{k}.png'),(i*512,0)) for i,k in enumerate(C)];o.save('../rasc.png')
