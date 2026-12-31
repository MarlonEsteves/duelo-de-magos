from PIL import Image,ImageDraw
import sys
f,x0,y0,x1,y1,k,o=sys.argv[1],*map(int,sys.argv[2:7]),sys.argv[7]
m=Image.open(f).convert('RGB').crop((x0,y0,x1,y1)).resize(((x1-x0)*k,(y1-y0)*k),3);d=ImageDraw.Draw(m)
for x in range(x0//20*20+20,x1,20):d.line([((x-x0)*k,0),((x-x0)*k,m.height)],fill=(255,0,0) if x%100==0 else (90,90,200));d.text(((x-x0)*k+2,2),str(x),fill=(255,0,0))
for y in range(y0//20*20+20,y1,20):d.line([(0,(y-y0)*k),(m.width,(y-y0)*k)],fill=(255,0,0) if y%100==0 else (90,90,200));d.text((2,(y-y0)*k+2),str(y),fill=(255,0,0))
m.save(o)
