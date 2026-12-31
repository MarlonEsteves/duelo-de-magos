import sys;from PIL import Image
L=[Image.open(f+'.png') for f in sys.argv[2:]];W=max(i.width for i in L);o=Image.new('RGB',(W,sum(i.height for i in L)),(38,96,100));y=0
for i in L:o.paste(i,(0,y),i);y+=i.height
o.save(sys.argv[1])
