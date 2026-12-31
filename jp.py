import sys,glob
from PIL import Image,ImageDraw
p,o=sys.argv[1:3];c=int(sys.argv[3]);h=int(sys.argv[4]);L=sorted(glob.glob(p+'_*.png'));W=Image.open(L[0]).width;s=230/W;q=Image.new('RGB',(c*232,-(-len(L)//c)*(int(h*s)+2)))
for i,f in enumerate(L):
    im=Image.open(f).convert('RGB').crop((0,0,W,h)).resize((230,int(h*s)));ImageDraw.Draw(im).text((5,int(h*s)-14),f[-6:-4],fill='red');q.paste(im,(i%c*232,i//c*(int(h*s)+2)))
q.save(o)
