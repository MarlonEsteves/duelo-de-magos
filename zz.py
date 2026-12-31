from PIL import Image
o=Image.new('RGB',(1640,1640))
for e in(0,1):
    for i,n in enumerate('012 024 040 054 058 060 062 064'.split()):
        m=Image.open(f't46/g{e}/{n}.png').convert('RGB');k=m.width/390;o.paste(m.crop(tuple(int(v*k) for v in(110,90,260,240))).resize((405,405),3),(i%4*410,e*820+i//4*410))
o.save('z.png')
