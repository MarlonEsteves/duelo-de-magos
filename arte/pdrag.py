# ajuste dos dois dragões principais: parte da pintura que já está no jogo; cores e desenho ficam, muda só o necessário
import json
from PIL import Image
from padrao_arte import ABRE,ESTILO
for n in 'ac':
    m=Image.open(f'/home/user/duelo/arte/drag{n}.webp').convert('RGBA');k=min(720/m.width,610/m.height);m=m.resize((round(m.width*k),round(m.height*k)),3)
    o=Image.new('RGB',(768,656),(205,206,210));o.paste(m,((768-m.width)//2,656-m.height-20),m);o.save(f'ref_{n}.png')
FICA=" Keep everything else exactly the same: the same dragon, same colours, same horns, same wings, same body, same legs, same tail, same position, size and pose."
C="this same white and gold dragon, but its mouth is now wide open in a roar, showing sharp teeth, pink tongue and deep throat. Pearl ivory white scales and polished gold details with crisp visible scale texture."
A="this same black dragon with glowing purple cracks, but its mouth is now wide open in a roar, showing sharp teeth, tongue and deep throat. The black scales are slightly lighter so that every scale, muscle and leg can be clearly read, with soft violet light on the edges."
L=[dict(o=f'q_{n}_{s}.png',w=768,h=656,s=s,p=4,ref=f'ref_{n}.png',t=ABRE+t+FICA+ESTILO) for n,t,s in[('c',C,211),('a',A,211),('c',C,212),('a',A,212)]]
json.dump(L,open('lpdrag.json','w'))
