cd /tmp/claude-0/s/806285010649/scratchpad; (Q=300,480,640,800 M=m02,m22,m00 timeout 100 node at.js & Q=300,480,640,800 M=m01,m11,m12 timeout 100 node at.js & wait; Q=300,480,640,800 M=m20,m21 timeout 100 node at.js & Q=300,480,640,800 M=m30,m32 timeout 100 node at.js & wait)
python3 -c "
from PIL import Image
L=['m00','m01','m02','m11','m12','m20','m21','m22','m30','m32']
m=Image.new('RGB',(1660,1720))
for r,k in enumerate(L):
  for c,q in enumerate([300,480,640,800]):
    try:m.paste(Image.open(f'at_{k}_{q}.png').convert('RGB').resize((205,170)),((r%2)*830+c*206,(r//2)*344//2*2//1))
    except Exception as e:print(e)
m.crop((0,0,1660,1720)).save('n36.png')"
