import sys
from PIL import Image
e=sys.argv[1];L=sys.argv[2:];o=Image.new('RGB',(1500,420*((len(L)+2)//3)))
for i,n in enumerate(L):
    m=Image.open(f't46/g{e}/{n}.png').convert('RGB');w,h=m.size;c=m.crop((int(.1*w),int(.28*h),int(.72*w),int(.9*h))).resize((500,415),3);o.paste(c,(i%3*500,i//3*420))
o.save(f'z{e}.png')
