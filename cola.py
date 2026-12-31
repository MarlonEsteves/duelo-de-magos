import sys
from PIL import Image
o=sys.argv[1];n=int(sys.argv[2]);a=[Image.open(f).convert('RGB') for f in sys.argv[3:]];w=max(x.width for x in a)+8;h=max(x.height for x in a)+8
s=Image.new('RGB',(w*n,h*-(-len(a)//n)))
for i,x in enumerate(a):s.paste(x,(i%n*w,i//n*h))
s.save(o)
