from PIL import Image
import glob,sys
for t in sys.argv[1:]:
    f=sorted(glob.glob(f'xa_{t}_*.png'));a=Image.open(f[0]);w=260;h=int(a.height*w/a.width);W=Image.new('RGB',(6*(w+4),2*(h+4)))
    f=f[int(len(f)*.0):12]
    for i,x in enumerate(f):W.paste(Image.open(x).convert('RGB').resize((w,h)),(i%6*(w+4),i//6*(h+4)))
    W.save(f'fl_{t}.png')
