from PIL import Image,ImageDraw
import glob,sys,os
f=sorted(glob.glob('pq/q_*.webp'),key=lambda x:x)
f=[x for x in f if any(x.endswith(e+'.webp') for e in sys.argv[1].split(','))]
n=8;o=Image.new('RGB',(200*n,216*((len(f)+n-1)//n)),(12,58,70));d=ImageDraw.Draw(o)
for i,x in enumerate(f):
  im=Image.open(x).convert('RGBA').resize((196,196));o.paste(im,(i%n*200,i//n*216),im);d.text((i%n*200+4,i//n*216+200),x[5:-5],fill='white')
o.save('ol.png')
