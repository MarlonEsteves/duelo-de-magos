import sys,glob
from PIL import Image
f=sorted(glob.glob(f'cid_{sys.argv[1]}_*.png'));A=int(sys.argv[2]) if len(sys.argv)>2 else 0;f=f[A:A+8]
i=[Image.open(x).convert('RGB') for x in f];w,h=i[0].size;W=Image.new('RGB',((w+6)*min(4,len(i)),(h+6)*((len(i)+3)//4)))
[W.paste(x,((k%4)*(w+6),(k//4)*(h+6))) for k,x in enumerate(i)];W.save('ol.png')
