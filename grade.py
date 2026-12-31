import sys
from PIL import Image,ImageDraw
o=sys.argv[1];I=[]
for f in sys.argv[2:]:
    m=Image.open(f).convert('RGB');d=ImageDraw.Draw(m)
    for i in range(0,768,64):d.line([(i,0),(i,656)],fill=(255,0,255) if i%128==0 else (90,170,90));d.text((i+2,2),str(i),fill=(0,0,0))
    for i in range(0,656,64):d.line([(0,i),(768,i)],fill=(255,0,255) if i%128==0 else (90,170,90));d.text((2,i+2),str(i),fill=(0,0,0))
    I.append(m)
q=Image.new('RGB',(768*2,656*((len(I)+1)//2)))
for i,m in enumerate(I):q.paste(m,(i%2*768,i//2*656))
q.save(o)
