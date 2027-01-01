import cv2,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont
ft=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',34)
O=[('f100eu','Salamandra'),('f111eu','Cérbero'),('f121eu','Ifrit'),('f101eu','Escaravelho'),('f110eu','Quimera'),('f120eu','Fênix'),('f021eu','Leviatã'),('f010eu','Hidra'),('f001eu','Tarasca'),('f000eu','Sereia'),('f020eu','Kraken')]
L=[]
def p(a,n):
    a=cv2.resize(a,(780,596))[90:560,250:780];im=Image.fromarray(a[...,::-1].copy());ImageDraw.Draw(im).text((514,458),n,anchor='rs',font=ft,fill='white',stroke_width=4,stroke_fill='#222');L.append(np.pad(np.array(im)[...,::-1],((3,3),(3,3),(0,0))))
for d,n in O:p(cv2.imread(sorted(glob.glob(f't46/{d}/*.png'))[-1]),n)
v=cv2.VideoCapture('dragoes_movimento.mp4');N=int(v.get(7));
for i in range(4):
    v.set(1,int(N*(i+.16)/4));p(v.read()[1],'Dragão '+['da Água','do Fogo','do Ar','da Terra'][i])
L.append(L[0]*0+190)
cv2.imwrite('folha_jogo.jpg',np.vstack([np.hstack(L[i:i+4]) for i in range(0,16,4)]),[1,90])
