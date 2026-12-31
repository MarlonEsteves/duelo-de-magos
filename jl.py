from PIL import Image
import os,sys
p=sys.argv[1];W=Image.new('RGB',(2760,1430))
for i in range(7):
    a=f'{p}_390_{i+1}.png';b=f'{p}_740_{i+1}.png'
    if os.path.exists(a):W.paste(Image.open(a).convert('RGB'),(i*393,0))
    if os.path.exists(b):W.paste(Image.open(b).convert('RGB'),((i%4)*690,705+(i//4)*364))
W.save('ol.png')
