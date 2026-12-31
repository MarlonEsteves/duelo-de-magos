(timeout 60 node ct.js 390x844 a 16 & timeout 60 node ct.js 360x640 b 2 & timeout 60 node ct.js 740x360 c 16 & timeout 60 node eq.js 390x844 a 16 >eqo.txt & wait); tail -4 eqo.txt
arte/ve/bin/python -c "
from PIL import Image
W=Image.new('RGB',(1990,1500));I=lambda n:Image.open(f'ct_{n}.png').convert('RGB')
for i in range(5):W.paste(I(f'a_{i+1}'),(i*398,0))
W.paste(I('b_1'),(0,855));W.paste(I('b_3'),(370,855));W.paste(I('c_1'),(740,855));W.paste(I('c_3').resize((490,238)),(1490,855))
W.save('ol.png')"
