# tira as bolinhas da cauda do dragão de Água (a cauda em si não muda)
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
im=Image.open('el0t_1601.png').convert('RGB');B=(540,220,740,480);z=im.crop(B).resize((1000,1300),3)
fora=[(100,125),(200,130),(290,180),(370,222),(450,272),(510,322),(575,380),(632,432),(692,505),(727,565),(757,642),(773,712),(781,790),(779,870),(764,945),(740,1000)]
den=[(480,1000),(560,860),(578,790),(577,740),(565,680),(545,615),(503,535),(440,460),(372,388),(290,308),(205,240),(100,185)]
T=Image.new('L',z.size,0);ImageDraw.Draw(T).polygon(fora+den,fill=255);C=Image.new('L',z.size,0);d=ImageDraw.Draw(C)
for x,y,r in[(278,150,36),(342,182,28),(438,248,28),(482,285,36),(608,375,44),(733,530,44),(790,665,56),(812,795,46),(797,930,50),(182,262,38),(288,328,25),(370,400,62),(490,555,32),(525,592,22),(546,672,30),(570,755,14)]:d.ellipse((x-r,y-r,x+r,y+r),fill=255)
m=(np.asarray(C)>0)&(np.asarray(T)==0);m=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2))
a=np.asarray(z,float);bg=np.median(a[560:700,150:400].reshape(-1,3),0);k=np.asarray(m,float)[...,None]/255;a=a*(1-k)+bg*k
# a bolinha em cima da cauda: cobre com o pedaço vizinho da própria cauda
p=a[720:800,595:705].copy();e=Image.new('L',(110,80),0);ImageDraw.Draw(e).ellipse((8,6,102,74),fill=255);e=np.asarray(e.filter(ImageFilter.GaussianBlur(5)),float)[...,None]/255
a[810:890,595:705]=a[810:890,595:705]*(1-e)+p*e
o=np.asarray(im,float).copy();n=np.asarray(Image.fromarray(a.clip(0,255).astype('uint8')).resize((200,260),1),float);ch=np.asarray(Image.fromarray(((np.abs(a-np.asarray(z,float)).max(-1)>1)*255).astype('uint8')).resize((200,260),1),float)[...,None]/255
r=o[220:480,540:740];o[220:480,540:740]=r*(1-ch)+n*ch;Image.fromarray(o.astype('uint8')).save('drg0.png')
