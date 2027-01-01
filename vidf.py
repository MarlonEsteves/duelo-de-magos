import cv2,glob,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
O=[('100','Salamandra'),('111','Cérbero'),('121','Ifrit'),('101','Escaravelho'),('110','Quimera'),('120','Fênix'),('021','Leviatã'),('010','Hidra'),('001','Tarasca'),('000','Sereia'),('020','Kraken'),('K','Kraken')]
F='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';ft=ImageFont.truetype(F,34)
p=None
for c,n in O:
    L=sorted(glob.glob('t46/vf020eu/*.png' if c=='K' else f't46/f{c}eu/*.png'));L=L[:1]*8+L+L[-1:]*6
    for f in L:
        a=cv2.imread(f);h,w=a.shape[:2];h-=h%2
        if p is None:W,H=w,h;p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart ataques_criaturas.mp4'.split(),stdin=subprocess.PIPE)
        a=a[:H,:W]
        if a.shape!=(H,W,3):a=cv2.resize(a,(W,H))
        im=Image.fromarray(a[...,::-1]);ImageDraw.Draw(im).text((W-16,H-12),n,font=ft,anchor='rs',fill='white',stroke_width=4,stroke_fill='#222');p.stdin.write(np.array(im)[...,::-1].tobytes())
p.stdin.close();p.wait();print(W,H)
