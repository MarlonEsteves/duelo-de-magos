import sys
from PIL import Image
a=[Image.open(f).convert('RGB').crop((0,0,780,725)) for f in sys.argv[2:]]
o=Image.new('RGB',(800*len(a)-20,725),'white')
for i,x in enumerate(a):o.paste(x,(800*i,0))
o.save(sys.argv[1])
