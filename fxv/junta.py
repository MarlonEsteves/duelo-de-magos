from PIL import Image
import os
A='/home/user/duelo/arte/'
o=Image.new('RGBA',(1728,720))
for j,i in enumerate((0,1,2,9,10)):o.paste(Image.open(f'pd{i}.png'),(0,j*144))
o.save('fv_pedra.png')
for n in 'fogo bola cometa ar orbe agua po pedra'.split():
    Image.open(f'fv_{n}.png').save(A+f'fv_{n}.webp',quality=82,alpha_quality=88,method=6);print(n,os.path.getsize(A+f'fv_{n}.webp')//1024,'KB')
