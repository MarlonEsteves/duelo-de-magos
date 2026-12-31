from PIL import Image
import os
W=Image.new('RGB',(394*6,740))
for i in range(6):
    if os.path.exists(f'bt_a_{i+1}.png'):W.paste(Image.open(f'bt_a_{i+1}.png').convert('RGB'),(i*394,0))
W.save('ol.png');W=Image.new('RGB',(1490,1095))
for i in range(6):
    if os.path.exists(f'bt_b_{i+1}.png'):W.paste(Image.open(f'bt_b_{i+1}.png').convert('RGB'),(i%2*748,i//2*365))
W.save('ol2.png')
