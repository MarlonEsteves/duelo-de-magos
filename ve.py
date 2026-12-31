import sys,os
from PIL import Image
S=[a.split(':') for a in sys.argv[1:]]
o=Image.new('RGB',(4*468,len(S)*390))
for r,(d,F) in enumerate(S):
  for c,f in enumerate(F.split(',')):
    p=d+f'_{int(f):03d}.jpg'
    if os.path.exists(p):o.paste(Image.open(p),(c*468,r*390))
o.save('n36.png')
