import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
def taverna(img):# img RGB float 1024x576
    W,H=640,300;t=Image.new('L',(W,H),0);d=ImageDraw.Draw(t);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',104);d.text((W/2,H/2),'TAVERNA',font=f,fill=255,anchor='mm')
    k=3;q=np.float32([(479,520),(556,553),(556,606),(479,567)])*k;s=np.float32([(0,0),(W,0),(W,H),(0,H)])
    P=cv2.getPerspectiveTransform(s,q);m=cv2.warpPerspective(np.asarray(t),P,(576*k,1024*k),flags=cv2.INTER_AREA).astype(np.float32)/255
    sh=np.roll(m,(2,2),(0,1));r=lambda a:cv2.resize(a,(576,1024),interpolation=cv2.INTER_AREA)[...,None]
    o=img*(1-r(sh)*.45)+np.array([255,214,140])*0;a=r(m);return img*(1-np.maximum(a,r(sh)*.35))+np.array([58,28,10.])*np.maximum(a,r(sh)*.35)
if __name__=='__main__':
    i=np.asarray(Image.open('arte/pc_2.png').convert('RGB'),np.float32);o=Image.fromarray(np.clip(taverna(i),0,255).astype(np.uint8));o.crop((440,440,576,720)).resize((544,1120),3).save('ol.png')
